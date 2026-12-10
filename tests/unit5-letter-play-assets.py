"""Native asset integrity; no educational/phonetic certification."""
from pathlib import Path
from PIL import Image
import hashlib,json
R=Path(__file__).resolve().parents[1];A=R/'assets/unit5/lesson5'
manifest=json.loads((A/'manifest-assets.json').read_text(encoding='utf-8'))
for row in manifest['files']:
 p=R/row['file'];assert hashlib.sha256(p.read_bytes()).hexdigest()==row['sha256'],p
 if p.suffix in ['.png','.webp','.gif']:
  with Image.open(p) as im:im.verify()
with Image.open(A/'motion/host.gif') as im:
 assert im.n_frames==6 and 'loop' not in im.info
 total=0
 for i in range(6):im.seek(i);total+=im.info['duration']
 assert total==900
for ch in 'NnOo':
 p=A/'letters'/f'{ch.lower()}-{"upper" if ch.isupper() else "lower"}-idle.png'
 with Image.open(p) as im:assert im.mode=='RGBA' and im.getchannel('A').getextrema()[0]==0
audio=json.loads((A/'audio/manifest.json').read_text(encoding='utf-8'))
assert len(audio['clips'])==12
for c in audio['clips'].values():
 assert c['transcriptMatch'] and c['alignmentValid']
 assert hashlib.sha256((R/c['src']).read_bytes()).hexdigest()==c['sha256']
 assert all(0<=w['start']<w['end']<=c['duration']+.05 for w in c['words'])
result={'status':'PASS','assetFiles':len(manifest['files']),'wholeHiggsClips':12,'gifPoses':6,'gifMs':900,'looping':False,'bookWords':['nose','neck','orange','octopus'],'limits':'File/glyph/whole-word transcript and timing QA. Isolated phonemes, human voice approval and learning efficacy are not certified.'}
(R/'docs/game-plans/unit5-letter-pinball/asset-audit.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(result)
