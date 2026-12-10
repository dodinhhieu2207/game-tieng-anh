"""Finite verified-book N/O catalogue, existing approved local Higgs reference."""
from pathlib import Path
import json,shutil
import build_unit5_feelings_audio as engine
ROOT=Path(__file__).resolve().parents[1]
engine.OUT=ROOT/'assets/unit5/lesson5/audio'
engine.TEXTS={
 'letters/n':'Letter N.','letters/o':'Letter O.',
 **{'words/'+w:w.capitalize()+'.' for w in ['nose','neck','orange','octopus']},
 'models/nose':'This is my nose.','models/neck':'This is my neck.',
 'models/orange':"It's an orange.",'models/octopus':"It's an octopus.",
 'cue/play':'Listen. Choose a letter. Then launch the ball.',
 'cue/switch':'Listen. Find the matching picture.'}
if __name__=='__main__':
 engine.main()
 p=engine.OUT/'manifest.json';d=json.loads(p.read_text(encoding='utf-8'));d['version']='20261210-no1';d['curriculum']='Printed42: N nose/neck, O orange/octopus';d['phonics']='Letter names and words are whole Higgs takes. Isolated phonemes are not silently substituted with letter names.'
 raw=engine.OUT/'raw';raw.mkdir(exist_ok=True)
 for k in engine.TEXTS:
  q=engine.CACHE/f'unit5-{k.replace("/","-")}.wav'
  if q.exists():shutil.copy2(q,raw/(k.replace('/','-')+'.wav'))
 p.write_text(json.dumps(d,indent=2)+'\n',encoding='utf-8')
 (engine.OUT/'clips.js').write_text('window.Unit5NoClips='+json.dumps(d,separators=(',',':'))+';\n',encoding='utf-8')
