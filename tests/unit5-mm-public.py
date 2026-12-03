"""Read committed bytes with bounded Git, then stream two public downloads at a time."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess,json,urllib.request,hashlib
ROOT=Path(__file__).resolve().parents[1];ORIGIN='https://dodinhhieu2207.github.io/game-tieng-anh/'
sha=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT).decode().strip();manifest=json.loads((ROOT/'assets/unit5/lesson3/manifest.json').read_text());conf=manifest['config']
files=['index.html','data/units.js','shared/unit5-mm.js','shared/unit5-mm.css','shared/speech-evaluator.js','unit3-speech.js','assets/unit5/lesson3/manifest.json']
files+=['assets/unit5/lesson3/'+a['file'] for a in manifest['assets'] if not a['file'].startswith('sources/') and '/frame-' not in a['file']]
files+=list(conf['review'].values())
files+=['assets/unit5/lesson1/audio/sfx/'+n+'.wav' for n in ['tap','retry','answer-confirm','tile-snap','photo-turn','photo-clip','photo-collected','complete']]
files+=['assets/unit5/lesson1/audio/music/feelings-room-loop.wav','assets/unit5/lesson1/audio/sentences/he-happy.mp3','assets/unit5/lesson1/audio/sentences/she-happy.mp3','assets/family-album/audio/mum.mp3','shared/vendor/phaser/phaser.min.js']
paths=list(dict.fromkeys(files));expected={};proc=subprocess.Popen(['git','-c','core.packedGitWindowSize=1m','-c','core.packedGitLimit=8m','cat-file','--batch'],cwd=ROOT,stdin=subprocess.PIPE,stdout=subprocess.PIPE)
for f in paths:
 proc.stdin.write((sha+':'+f+'\n').encode());proc.stdin.flush();header=proc.stdout.readline().decode().strip().split();assert len(header)==3 and header[1]=='blob',(f,header)
 left=int(header[2]);size=left;digest=hashlib.sha256()
 while left:
  part=proc.stdout.read(min(left,1024*1024));assert part;digest.update(part);left-=len(part)
 assert proc.stdout.read(1)==b'\n';expected[f]=(digest.hexdigest(),size)
proc.stdin.close();assert proc.wait()==0
def check(f):
 request=urllib.request.Request(ORIGIN+f+'?verify='+sha[:7],headers={'User-Agent':'Codex-Mm-asset-check','Cache-Control':'no-cache'})
 with urllib.request.urlopen(request,timeout=35) as r:
  digest=hashlib.sha256();size=0
  while True:
   part=r.read(1024*1024)
   if not part:break
   digest.update(part);size+=len(part)
 assert (digest.hexdigest(),size)==expected[f],f
 return {'file':f,'bytes':size,'sha256':digest.hexdigest(),'matchesCommit':True}
results=list(ThreadPoolExecutor(max_workers=2).map(check,paths));out=ROOT/'docs/game-plans/unit5-mm/public-files.json';out.write_text(json.dumps({'status':'PASS','commit':sha,'origin':ORIGIN,'files':results},indent=2)+'\n',encoding='utf-8');print('PASS',len(results),'public runtime/media files match committed bytes',sha[:7])
