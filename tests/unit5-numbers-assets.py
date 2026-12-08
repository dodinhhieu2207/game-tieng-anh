from pathlib import Path
from PIL import Image
import json,hashlib
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'assets/unit5/lesson4'
d=json.loads((OUT/'manifest.json').read_text());conf=d['config']
for a in d['assets']:
 p=OUT/a['file'];assert p.exists(),p;assert p.stat().st_size==a['bytes'],p;assert hashlib.sha256(p.read_bytes()).hexdigest()==a['sha256'],p
assert len({m['scene'] for m in conf['modes'].values()})==3
for key,m in conf['motion'].items():
 gif=Image.open(ROOT/m['gif']);assert gif.n_frames==6,key;times=[]
 for i in range(6):gif.seek(i);times.append(gif.info['duration'])
 assert times==m['frameDurations'];assert sum(times)==m['durationMs'];atlas=json.loads((ROOT/m['atlas']).read_text());sheet=Image.open(ROOT/m['texture']).convert('RGBA')
 for i in range(6):
  r=atlas['frames']['f'+str(i)]['frame'];actual=sheet.crop((r['x'],r['y'],r['x']+r['w'],r['y']+r['h']));native=Image.open((ROOT/m['texture']).parent/f'frame-{i+1:02}.png').convert('RGBA');assert actual.tobytes()==native.tobytes()
 assert Image.open(ROOT/m['idle']).size==Image.open(ROOT/m['still']).size==tuple(m['frameSize'])
for p in [*conf['ui'].values(),*conf['props'].values()]:
 im=Image.open(ROOT/p);assert im.mode=='RGBA' and im.getchannel('A').getextrema()[0]==0,p
audio=json.loads((OUT/'audio/manifest.json').read_text());old=json.loads((ROOT/'assets/unit5/lesson3/audio/manifest.json').read_text());assert audio['referenceSha256']==old['referenceSha256'];assert audio['engine'].startswith('Higgs');assert len(audio['clips'])==14
for k,c in audio['clips'].items():
 assert c['transcriptMatch'] and c['alignmentValid'],k;assert hashlib.sha256((ROOT/c['src']).read_bytes()).hexdigest()==c['sha256'];assert all(0<=w['start']<w['end']<=c['duration']+.06 for w in c['words'])
assert conf['motion']['parcel']['contact']['labelCenter']==[256,449]
report={'status':'PASS','files':len(d['assets']),'kits':3,'motions':len(conf['motion']),'wholeHiggsClips':14,'sameApprovedReference':True,'limits':'Technical asset/transcript/alignment validation; no child learning or independent human pronunciation judgment.'}
(ROOT/'docs/game-plans/unit5-numbers/asset-audit.json').write_text(json.dumps(report,indent=2),encoding='utf-8');print(report)
