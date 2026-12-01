"""Hash public runtime against committed bytes. Full source hashes are in the asset audit."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess,json,urllib.request,hashlib
ROOT=Path(__file__).resolve().parents[1];ORIGIN='https://dodinhhieu2207.github.io/game-tieng-anh/'
sha=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT).decode().strip()
manifest=json.loads((ROOT/'assets/unit5/lesson2/manifest.json').read_text())
files=['index.html','data/units.js','shared/unit5-park.js','shared/unit5-park.css','assets/unit5/lesson2/manifest.json']
files+=['assets/unit5/lesson2/'+a['file'] for a in manifest['assets'] if not a['file'].startswith('sources/') and '/frame-' not in a['file']]
clips=json.loads((ROOT/'assets/unit5/lesson1/audio/manifest.json').read_text())['clips']
files+=['assets/unit5/lesson1/audio/clips.js']+[c['src'] for k,c in clips.items() if k.startswith('sentences/')]
kit=json.loads((ROOT/'assets/unit5/lesson2/game-kits/v2/manifest.json').read_text())
files+=['assets/unit5/lesson2/game-kits/v2/'+a['file'] for a in kit['assets'] if not a['file'].startswith('sources/') and '/frame-' not in a['file']]
files+=['assets/unit5/lesson2/game-kits/v2/manifest.json','shared/unit5-park-kits.css','shared/unit5-sentence-builder.css','shared/unit5-sentence-builder.js','assets/unit5/lesson2/sentence-builder/audio/clips.js','assets/unit5/lesson2/sentence-builder/audio/manifest.json']
newclips=json.loads((ROOT/'assets/unit5/lesson2/sentence-builder/audio/manifest.json').read_text())['clips']
files += [c['src'] for c in newclips.values()]

# One bounded Git reader avoids mapping the repository pack in six simultaneous children.
paths=list(dict.fromkeys(files));expected={}
proc=subprocess.Popen(['git','-c','core.packedGitWindowSize=1m','-c','core.packedGitLimit=8m','cat-file','--batch'],cwd=ROOT,stdin=subprocess.PIPE,stdout=subprocess.PIPE)
for f in paths:
 proc.stdin.write((sha+':'+f+'\n').encode());proc.stdin.flush();header=proc.stdout.readline().decode().strip().split();assert len(header)==3 and header[1]=='blob',(f,header)
 size=int(header[2]);left=size;digest=hashlib.sha256()
 while left:
  part=proc.stdout.read(min(left,1024*1024));assert part;digest.update(part);left-=len(part)
 assert proc.stdout.read(1)==b'\n';expected[f]=(digest.hexdigest(),size)
proc.stdin.close();assert proc.wait()==0

def check(f):
 req=urllib.request.Request(ORIGIN+f+'?verify='+sha[:7],headers={'User-Agent':'Codex-park-native-asset-check','Cache-Control':'no-cache'})
 with urllib.request.urlopen(req,timeout=30) as r:
  digest=hashlib.sha256();size=0;status=r.status
  while True:
   part=r.read(1024*1024)
   if not part:break
   digest.update(part);size+=len(part)
 assert (digest.hexdigest(),size)==expected[f],f
 return {'file':f,'status':status,'bytes':size,'sha256':digest.hexdigest(),'matchesCommit':True}
results=list(ThreadPoolExecutor(max_workers=2).map(check,paths))
out=ROOT/'docs/game-plans/unit5-park/public-files.json';out.write_text(json.dumps({'status':'PASS','commit':sha,'origin':ORIGIN,'runtimeFiles':len(results),'files':results},indent=2)+'\n',encoding='utf-8')
print('PASS',len(results),'public runtime/voice files match committed bytes',sha[:7])
