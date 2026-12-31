// Worker keeps microphone samples on the device. Token order from Peacockery/HuBERT.
const runtime = 'https://cdn.jsdelivr.net/npm/onnxruntime-web@1.22.0/dist/';
const model = 'https://huggingface.co/ron-jo/hubert-base-phoneme-en-onnx/resolve/f3bb2cd6e990ec859a9a2f7bb5e29d083893dd41/hubert_phoneme_int8.onnx';
const vocabulary = 'AA AE AH AO AW AY B CH D DH EH ER EY F G HH IH IY JH K L M N NG OW OY P R S SH T TH UH UW V W Y Z ZH ? _ ? ?'.split(' ');
const stems = {
  tiger: /^T AY G (ER|AH R)$/,
  bear: /^B (EH|AE|ER)( R)?$/,
  bird: /^B (ER|AH R) D$/,
  hippo: /^HH IH (P|B) OW$/,
  crocodile: /^K R (AA|AH|AO) K (AH|IH) D AY L$/
};

function judge(phones, animal, many) {
  const final = phones.at(-1);
  const line = phones.map(p => p.name).join(' ');
  const prefix = many ? /^DH (EH|ER|AE)( R)? / : /^(IH|IY) T S (AH|EH) /;
  if (!prefix.test(line)) return 'frame';
  const stem = line.replace(prefix,'').replace(/ (Z|S)$/, '');
  if (!stems[animal].test(stem)) return 'animal';
  if (many) {
    if (final.name === 'S') return 'unvoiced';
    if (final.name !== 'Z' || final.probability < .78) return 'buzz';
  } else if (['S','Z'].includes(final.name)) return 'one';
  if (final.probability < .45) return 'unclear';
  return 'pass';
}

function decode({data,dims}) {
  const phones = [];
  const width = dims[2];
  let previous = -1;
  let weakArticle = 0;
  for (let pos=0; pos<data.length; pos+=width) {
    const row = data.subarray(pos,pos+width);
    const max = Math.max(...row);
    const id = row.indexOf(max);
    // A reduced article may be a secondary CTC candidate between /s/ and the noun.
    if (id === 40 && phones.at(-1)?.name === 'S') {
      const ah = Math.exp(row[2]-max)/row.reduce((sum,v)=>sum+Math.exp(v-max),0);
      weakArticle = Math.max(weakArticle,ah);
    }
    if (id !== 40) {
      if (weakArticle >= .065 && phones.length === 3 && id !== 28) {
        phones.push({name:'AH',probability:weakArticle});
      }
      weakArticle = 0;
      const probability = 1 / row.reduce((sum,v) => sum + Math.exp(v-max),0);
      if (id !== previous) phones.push({name:vocabulary[id],probability});
      else phones.at(-1).probability = Math.max(phones.at(-1).probability,probability);
    }
    previous = id;
  }
  return phones;
}

async function loadModel() {
  importScripts(runtime+'ort.wasm.min.js');
  ort.env.wasm.wasmPaths = runtime;
  ort.env.wasm.numThreads = 1;
  const cache = await caches.open('zoo-phonemes-v1').catch(()=>null);
  const saved = await cache?.match(model);
  const response = saved || await fetch(model,{credentials:'omit'});
  if (!response.ok) throw Error('model download');
  const bytes = await response.arrayBuffer();
  const hash = await crypto.subtle.digest('SHA-256',bytes);
  const hex = Array.from(new Uint8Array(hash),b=>b.toString(16).padStart(2,'0')).join('');
  if (hex !== '87d0debefeef6ebbc2b5e5bcdafeeebf171714c424abe517c66cedac198eba06') {
    await cache?.delete(model);
    throw Error('model integrity');
  }
  if (!saved) await cache?.put(model,new Response(bytes)).catch(()=>{});
  return ort.InferenceSession.create(bytes,{executionProviders:['wasm']});
}

let session;
onmessage = async ({data}) => {
  try {
    if (!session) session = await loadModel();
    if (!data.samples) return postMessage('ready');
    const x = data.samples;
    const mean = x.reduce((a,b)=>a+b,0)/x.length;
    const rms = Math.sqrt(x.reduce((sum,n)=>sum+(n-mean)**2,0)/x.length);
    if (x.length < 6500 || rms < .003) return postMessage('unclear');
    for (let i=0;i<x.length;i++) x[i]=(x[i]-mean)/rms;
    const input = new ort.Tensor('float32',x,[1,x.length]);
    const output = await session.run({input_values:input});
    postMessage(judge(decode(output.logits),data.animal,data.many));
  } catch (error) {
    console.warn('Zoo speech',error.message);
    postMessage('unavailable');
  }
};
