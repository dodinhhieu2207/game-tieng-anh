"""New finite11/12 lesson clips; approved local Higgs reference, native whole takes."""
from pathlib import Path
import json,re,shutil
import build_unit5_feelings_audio as engine
ROOT=Path(__file__).resolve().parents[1]
engine.OUT=ROOT/'assets/unit5/lesson4/audio'
engine.TEXTS={
 'numbers/eleven':'Eleven.', 'numbers/twelve':'Twelve.',
 **{f'models/{n}-{noun}':f'There are {n} {plural}.' for n in ['eleven','twelve'] for noun,plural in [('mango','mangoes'),('robot','robots'),('plane','planes')]},
 'cue/count':"Let's count together.",'cue/choose':'Listen and choose.',
 'cue/open':'Open the crate.','cue/how-many':'How many?',
 'orders/eleven':'Pack eleven mangoes.','orders/twelve':'Pack twelve mangoes.'}
old_norm=engine.norm
engine.norm=lambda s:old_norm(re.sub(r'\b(11|12)\b',lambda m:{'11':'eleven','12':'twelve'}[m[0]],s))
if __name__=='__main__':
 engine.main()
 p=engine.OUT/'manifest.json';data=json.loads(p.read_text());data['version']='20261208-number-fair1';data['scope']='Whole finite number/quantity/order recordings; spoken cardinal number and written numeral are distinct teaching representations.'
 raw=engine.OUT/'raw';raw.mkdir(exist_ok=True)
 for key in engine.TEXTS:
  source=engine.CACHE/f'unit5-{key.replace("/","-")}.wav'
  if source.exists():shutil.copy2(source,raw/(key.replace('/','-')+'.wav'))
 p.write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
 (engine.OUT/'clips.js').write_text('window.Unit5NumbersClips='+json.dumps(data,separators=(',',':'))+';\n',encoding='utf-8')
