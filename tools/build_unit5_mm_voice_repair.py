"""Same-reference Higgs auditions for the M name/sound repair; no external voice.
Phoneme is never certified by ASR. Retain original full takes and crop provenance.
"""
from pathlib import Path
import os,json,hashlib,subprocess
import build_unit5_feelings_audio as base
ROOT=base.ROOT;OUT=ROOT/'assets/unit5/lesson3/audio/voice-repair';OUT.mkdir(parents=True,exist_ok=True)
def main():
 os.environ['HF_HOME']='D:/AI_Models/HF_Cache';os.environ['HF_HUB_OFFLINE']='1'
 import torch,soundfile as sf
 from transformers import AutoModelForCausalLM,AutoTokenizer
 reference=base.CACHE/'unit3-belinda-reference.wav';reference_text="It's a plane. It's a puppet. It's a robot. It's a balloon. It's a teddy."
 tok=AutoTokenizer.from_pretrained(base.MODEL,local_files_only=True)
 print('Loading existing Higgs V3 and the same approved Belinda reference',flush=True)
 model=AutoModelForCausalLM.from_pretrained(base.MODEL,trust_remote_code=True,dtype=torch.bfloat16,local_files_only=True).to('cuda').eval();model.config.audio_tokenizer_id=str(base.TOKENIZER)
 ref,sr=sf.read(reference);codes=model._encode_reference(torch.tensor(ref,dtype=torch.float32),sr).cpu();rows=[]
 for key,text,seed in [('name','M.',22420),('nasal','Mmm.',22421),('sequence','M. Mmm. Man. Mango.',22422)]:
  torch.manual_seed(seed);raw=OUT/(key+'-source.wav');wav=model.generate_speech(text,tok,reference_codes=codes,reference_text=reference_text,temperature=.55,top_p=.95,top_k=50,max_new_tokens=600);sf.write(raw,wav.numpy(),24000)
  target=OUT/(key+'.wav');subprocess.run([str(base.FFMPEG),'-v','error','-y','-i',str(raw),'-af','silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.04,loudnorm=I=-18:TP=-1.5:LRA=7','-ar','24000','-ac','1',str(target)],check=True)
  a,sr=sf.read(target);rows.append({'key':key,'text':text,'seed':seed,'src':target.relative_to(ROOT).as_posix(),'duration':len(a)/sr,'sha256':hashlib.sha256(target.read_bytes()).hexdigest(),'status':'generated-for-phonetic-review','humanReviewed':False});print(key,round(len(a)/sr,3),'seconds',flush=True)
 (OUT/'sources.json').write_text(json.dumps({'engine':'Higgs Audio V3 local cached weights','voice':'Same approved Unit3 Belinda reference as the current Unit5 vocabulary','referenceSha256':hashlib.sha256(reference.read_bytes()).hexdigest(),'processing':'Native 24kHz mono, same loudness normalization, no pitch shifting, no external speaker','clips':rows},indent=2)+'\n',encoding='utf-8')
if __name__=='__main__':main()
