"""Bounded Git/public integrity for the exact deployed Number Wonder Fair runtime."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess,json,urllib.request,hashlib
ROOT=Path(__file__).resolve().parents[1];sha=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT).decode().strip();ORIGIN='https://dodinhhieu2207.github.io/game-tieng-anh/'
data=json.loads((ROOT/'assets/unit5/lesson4/manifest.json').read_text());base='assets/unit5/lesson4/'
files=['index.html','data/units.js','shared/unit5-numbers.js','shared/unit5-numbers.css',base+'manifest.json']+[base+r['file'] for r in data['assets'] if not r['file'].startswith('sources/') and '/frame-' not in r['file'] and '/raw/' not in r['file']]
files+=list(data['config']['shared'].values())+['assets/unit4-numbers/audio/'+w+'.mp3' for w in ['one','two','three','four','five','six','seven','eight','nine','ten']]+['shared/vendor/phaser/phaser.min.js']
files=list(dict.fromkeys(files));expected={};proc=subprocess.Popen(['git','-c','core.packedGitWindowSize=1m','-c','core.packedGitLimit=8m','cat-file','--batch'],cwd=ROOT,stdin=subprocess.PIPE,stdout=subprocess.PIPE)
for f in files:
 proc.stdin.write((sha+':'+f+'\n').encode());proc.stdin.flush();header=proc.stdout.readline().decode().strip().split();assert len(header)==3 and header[1]=='blob',(f,header);left=int(header[2]);size=left;digest=hashlib.sha256()
 while left:
  part=proc.stdout.read(min(left,1024*1024));assert part;digest.update(part);left-=len(part)
 assert proc.stdout.read(1)==b'\n';expected[f]=(digest.hexdigest(),size)
proc.stdin.close();assert proc.wait()==0
def check(f):
 req=urllib.request.Request(ORIGIN+f+'?verify='+sha[:7]+'-fair',headers={'User-Agent':'Codex-Number-Fair-QA','Cache-Control':'no-cache'})
 with urllib.request.urlopen(req,timeout=35) as r:
  digest=hashlib.sha256();size=0
  while True:
   part=r.read(1024*1024)
   if not part:break
   digest.update(part);size+=len(part)
 assert (digest.hexdigest(),size)==expected[f],f
 return {'file':f,'bytes':size,'sha256':digest.hexdigest(),'matchesCommit':True}
rows=list(ThreadPoolExecutor(max_workers=2).map(check,files));(ROOT/'docs/game-plans/unit5-numbers/public-files.json').write_text(json.dumps({'status':'PASS','commit':sha,'origin':ORIGIN,'files':rows},indent=2)+'\n',encoding='utf-8');print('PASS',len(rows),'public runtime/media files match committed bytes',sha[:7])
