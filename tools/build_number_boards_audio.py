"""Three new whole Higgs number takes with the approved original-pitch Belinda reference."""
from pathlib import Path
import hashlib,json,re,shutil,subprocess
import build_unit5_feelings_audio as engine
ROOT=Path(__file__).resolve().parents[1]
engine.OUT=ROOT/'assets/unit5/lesson4/number-boards/audio'
engine.TEXTS={f'numbers/{w}':w.capitalize()+'.' for w in ['ten','eleven','twelve']}
old_norm=engine.norm
engine.norm=lambda s:old_norm(re.sub(r'\b(10|11|12)\b',lambda m:{'10':'ten','11':'eleven','12':'twelve'}[m[0]],s))
if __name__=='__main__':
 engine.main()
 import numpy as np
 import soundfile as sf
 p=engine.OUT/'manifest.json';d=json.loads(p.read_text());d['version']='20261208-boards1'
 for key,record in d['clips'].items():
  source=engine.CACHE/f'unit5-{key.replace("/","-")}.wav'
  raw=engine.OUT/'raw';raw.mkdir(exist_ok=True)
  if source.exists():shutil.copy2(source,raw/(key.replace('/','-')+'.wav'))
  wav=engine.OUT/'measured.wav'
  subprocess.run([str(engine.FFMPEG),'-v','error','-y','-i',str(ROOT/record['src']),'-ar','16000',str(wav)],check=True)
  a,sr=sf.read(wav);frame=160;rms=np.array([np.sqrt(np.mean(a[i:i+frame]**2)) for i in range(0,len(a),frame)])
  indices=np.flatnonzero(rms>max(.003,float(rms.max())*.06));assert len(indices)
  record['speechStart']=round(max(0,int(indices[0])*frame/sr-.02),3)
  record['speechEnd']=round(min(len(a)/sr,(int(indices[-1])+1)*frame/sr),3)
  record['speechTimingMethod']='Measured 10ms RMS voiced extent; one isolated number, used only for the one-shot visual cue, not scoring'
  wav.unlink()
 d['scope']='New whole isolated ten, eleven and twelve recordings; native ended gates hearing, measured speech onset triggers one visual bounce/soft flash.'
 p.write_text(json.dumps(d,indent=2)+'\n',encoding='utf-8')
 (engine.OUT/'clips.js').write_text('window.NumberBoardsVoice='+json.dumps(d,separators=(',',':'))+';\n',encoding='utf-8')
