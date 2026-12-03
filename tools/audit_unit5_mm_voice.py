"""Technical nasal/name audit; ASR and low-band checks are not human phonetic approval."""
from pathlib import Path
import json,numpy as np,soundfile as sf
from scipy.signal import welch
from faster_whisper import WhisperModel
r=Path('assets/unit5/lesson3/audio/voice-repair');qa=WhisperModel('base.en',device='cpu',compute_type='int8',download_root='C:/Users/Admin/.cache/learning-higgs/whisper',local_files_only=True);out={}
for key in ['name','nasal','sequence']:
 p=r/(key+'.wav');seg,_=qa.transcribe(str(p),language='en',word_timestamps=True,condition_on_previous_text=False,beam_size=5);ss=list(seg);print(key,[(s.text,[(w.word,round(w.start,3),round(w.end,3))for w in s.words])for s in ss]);a,sr=sf.read(p);rows=[]
 for t in np.arange(.02,len(a)/sr-.06,.04):
  z=a[int(t*sr):int((t+.06)*sr)];f,pow=welch(z,sr,nperseg=512);den=pow[(f>60)&(f<6000)].sum();low=pow[(f>60)&(f<500)].sum()/max(den,1e-12);mid=pow[(f>=500)&(f<3000)].sum()/max(den,1e-12);rows.append({'t':round(t,3),'rms':round(float(np.sqrt(np.mean(z*z))),4),'lowRatio':round(float(low),3),'midRatio':round(float(mid),3)})
 out[key]={'transcript':' '.join(s.text.strip()for s in ss),'words':[{'word':w.word.strip(),'start':w.start,'end':w.end}for s in ss for w in s.words],'frames':rows};print('active frames',sum(x['rms']>.008 for x in rows))
(r/'analysis.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
