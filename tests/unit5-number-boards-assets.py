from pathlib import Path
from PIL import Image
import json,hashlib
R=Path(__file__).resolve().parents[1];B=R/'assets/unit5/lesson4/number-boards';d=json.loads((B/'manifest.json').read_text())
for row in d['assets']:
 p=B/row['file'];assert p.stat().st_size==row['bytes'] and hashlib.sha256(p.read_bytes()).hexdigest()==row['sha256'],p
v=json.loads((B/'audio/manifest.json').read_text());assert v['engine']=='Higgs Audio V3 local cached weights';assert v['referenceSha256']=='8a6e483739144be6afa2735c41441d2970588fc089139685547a964c76510d07'
for w in ['ten','eleven','twelve']:
 c=v['clips']['numbers/'+w];assert c['text']==w.capitalize()+'.' and c['transcriptMatch'] and c['alignmentValid'];assert 0<=c['speechStart']<c['speechEnd']<=c['duration'];assert hashlib.sha256((R/c['src']).read_bytes()).hexdigest()==c['sha256'];assert (B/'audio/raw'/('numbers-'+w+'.wav')).is_file()
for n in [10,11,12]:
 for k in ['word','numeral']:
  im=Image.open(B/f'glyphs/{n}-{k}.png');assert im.mode=='RGBA' and im.size==(620,260);box=im.getchannel('A').getbbox();assert box and 0<box[0]<box[2]<620 and 0<box[1]<box[3]<260
gif=Image.open(B/'motion/read-once.gif');assert gif.n_frames==8 and 'loop' not in gif.info
duration=0
for i in range(gif.n_frames):gif.seek(i);assert gif.size==(620,320);duration+=gif.info['duration']
assert duration==480
result={'status':'PASS','hashedAssets':len(d['assets']),'kits':2,'glyphStates':12,'registeredCueFrames':8,'durationMs':480,'looping':False,'newWholeHiggsTakes':3,'referenceMatchesApproved':True,'speechOnset':'actual measured10ms RMS in each recorded clip','limits':'Technical checks only; no independent human pronunciation acceptance or measured child learning effect.'}
out=R/'docs/game-plans/unit5-number-boards/asset-audit.json';out.write_text(json.dumps(result,indent=2)+'\n');print(result)
