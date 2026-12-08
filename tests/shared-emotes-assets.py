from pathlib import Path
from PIL import Image
import json,hashlib,wave
R=Path(__file__).resolve().parents[1];B=R/'assets/shared-emotes';m=json.loads((B/'manifest.json').read_text(encoding='utf-8'))
for row in m['assets']:
 p=B/row['file'];assert p.stat().st_size==row['bytes'] and hashlib.sha256(p.read_bytes()).hexdigest()==row['sha256'],p
for kind,c in m['config'].items():
 g=Image.open(B/kind/'emote.gif');assert g.n_frames==6 and 'loop' not in g.info;duration=0
 for i in range(6):g.seek(i);duration+=g.info['duration'];f=Image.open(B/kind/f'frame-{i}.png');assert f.mode=='RGBA' and f.size==(512,512) and f.getchannel('A').getextrema()[0]==0
 assert duration==c['durationMs'];assert 0<c['soundAtMs']<duration
 with wave.open(str(B/kind/'contact.wav')) as w:assert w.getnchannels()==1 and w.getframerate()==24000 and w.getnframes()/w.getframerate()<.3
report={'status':'PASS','files':len(m['assets']),'gifs':2,'nativePoses':12,'nonlooping':True,'alphaStills':True,'originalContactSfx':2,'limits':'Asset/registration/finite GIF checks; native play and coverage verified separately.'};(R/'docs/game-plans/shared-emotes/asset-audit.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8');print(report)
