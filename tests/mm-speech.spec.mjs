import assert from 'node:assert/strict';
import worker from '../cloudflare/toy-buddy-speech/src/index.js';
const E=globalThis.ToySpeechEvaluator;let cases=0;
for(const q of E.mm)for(const d of E.mm){
 for(const [text,expected] of [['Yes, it is.',q===d?'CORRECT':'WRONG_LOGIC'],["No, it isn't.",q===d?'WRONG_LOGIC':'CORRECT'],['No, it is not.',q===d?'WRONG_LOGIC':'CORRECT'],['yes','INCOMPLETE'],['no','INCOMPLETE'],['it is','INCOMPLETE'],['noise','UNCLEAR']]){assert.equal(E.evaluate(text,q,d,'mm-yes-no').result,expected);cases++;}
 for(const w of E.mm){assert.equal(E.evaluate(w,q,d,'mm-word').result,w===d?'CORRECT':'WRONG_LOGIC');assert.equal(E.evaluate("It's a "+w,q,d,'mm-name').result,w===d?'CORRECT':'WRONG_LOGIC');cases+=2;}
 for(const text of ['mango',"it's a",'a man','it is man']){assert.equal(E.evaluate(text,q,d,'mm-name').result,'INCOMPLETE');cases++;}
}
const origin='http://127.0.0.1:8765';let seen;
async function request(text,q='mango',d='mango',type='mm-yes-no',segments=[{avg_logprob:-.2,no_speech_prob:.1}]){const form=new FormData();form.append('audio',new Blob([new Uint8Array(500)],{type:'audio/webm'}),'a.webm');form.append('questionToy',q);form.append('displayedToy',d);form.append('questionType',type);return worker.fetch(new Request('https://worker.example/api/speaking-check',{method:'POST',headers:{Origin:origin},body:form}),{ALLOWED_ORIGINS:origin,SPEECH_LIMITER:{limit:async()=>({success:true})},AI:{run:async(model,input)=>{seen=input;return{text,segments}}}});}
for(const type of ['mm-word','mm-name','mm-yes-no']){const r=await request(type==='mm-word'?'mango':type==='mm-name'?"It's a mango.":'Yes, it is.','mango','mango',type);assert.equal(r.status,200);assert.equal((await r.json()).result,'CORRECT');assert.equal(seen.initial_prompt,'English classroom vocabulary: man, mango, pencil, notebook, robot, plane.');}
assert.equal((await request('Yes, it is.','invalid')).status,400);assert.equal((await request('Yes, it is.','mango','mango','mm-invalid')).status,400);
assert.equal((await (await request('Yes, it is.','mango','mango','mm-yes-no',[{avg_logprob:-2,no_speech_prob:.1}])).json()).result,'UNCLEAR');
assert.equal((await (await request('No, it is not.','mango','robot')).json()).result,'CORRECT');
assert.equal((await (await request('Yes, he is.')).json()).result,'UNCLEAR');
console.log(`PASS ${cases} exact Mm word/name/polarity cases, worker vocabulary/uncertainty/validation. Mock ASR, not child accuracy.`);
