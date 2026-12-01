from pathlib import Path
from PIL import Image,ImageChops
import json,hashlib
ROOT=Path(__file__).resolve().parents[1];BASE=ROOT/'assets/unit5/lesson2';manifest=json.loads((BASE/'manifest.json').read_text())
for a in manifest['assets']:
 p=BASE/a['file'];assert p.exists(),p;assert hashlib.sha256(p.read_bytes()).hexdigest()==a['sha256'],p
actors=[]
for role,states in manifest['actors'].items():
 for name,m in states.items():
  im=Image.open(BASE/m['motion']);assert im.size==(400,520);assert im.n_frames==6;dur=[];frames=[]
  for i in range(im.n_frames):
   im.seek(i);dur.append(im.info['duration']);frames.append(im.convert('RGBA').copy())
  assert sum(dur)==m['durationMs'];assert len({hashlib.sha256(f.tobytes()).hexdigest() for f in frames})>=5
  assert frames[-1].getbbox()[3]<=509
  if name=='walk':assert im.info.get('loop')==0
  else:assert 'loop' not in im.info
  assert m['anchor']==[200,508]
  actors.append({'role':role,'state':name,'frames':6,'durationMs':sum(dur),'uniquePoses':len({hashlib.sha256(f.tobytes()).hexdigest() for f in frames}),'feetAnchor':m['anchor']})
assert len(actors)==14
voices=json.loads((ROOT/'assets/unit5/lesson1/audio/manifest.json').read_text())['clips'];voiceReport=[]
for role in ['he','she']:
 for word in ['happy','sad','hungry','thirsty','hot','cold']:
  c=voices[f'sentences/{role}-{word}'];p=ROOT/c['src'];assert hashlib.sha256(p.read_bytes()).hexdigest()==c['sha256'];assert c['alignmentValid'] and c['words'];assert all(0<=w['start']<w['end']<=c['duration']+.02 for w in c['words']);voiceReport.append({'key':role+'-'+word,'hashMatchesApprovedClip':True,'acousticAlignmentValid':True})
report={'status':'PASS','manifestFiles':len(manifest['assets']),'totalBytes':sum(x['bytes'] for x in manifest['assets']),'authoredGIFs':actors,'unchangedHiggsModels':voiceReport,'scope':'Source/file integrity and authored pose export; not live model accuracy, phonetic certification or child learning outcomes.'}
out=ROOT/'docs/game-plans/unit5-park/asset-audit.json';out.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8');print('PASS',len(actors),'six-pose GIFs, 12 unchanged aligned Higgs sentences,',len(manifest['assets']),'file hashes')
