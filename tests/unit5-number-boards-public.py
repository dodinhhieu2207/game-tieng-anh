"""Compare the exact committed integration and production assets with GitHub Pages."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import hashlib,json,subprocess,urllib.request
R=Path(__file__).resolve().parents[1];base='assets/unit5/lesson4/number-boards/';sha=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R).decode().strip();origin='https://dodinhhieu2207.github.io/game-tieng-anh/'
m=json.loads((R/base/'manifest.json').read_text());files=['index.html','data/units.js','shared/unit5-number-boards.js','shared/unit5-number-boards.css',base+'manifest.json',base+'audio/manifest.json']+[base+r['file'] for r in m['assets'] if not r['file'].startswith('sources/') and '/frame-' not in r['file'] and '/raw/' not in r['file']];files=list(dict.fromkeys(files));expected={}
proc=subprocess.Popen(['git','-c','core.packedGitWindowSize=1m','-c','core.packedGitLimit=8m','cat-file','--batch'],cwd=R,stdin=subprocess.PIPE,stdout=subprocess.PIPE)
for f in files:
 proc.stdin.write((sha+':'+f+'\n').encode());proc.stdin.flush();h=proc.stdout.readline().decode().split();assert len(h)==3 and h[1]=='blob',(f,h);data=proc.stdout.read(int(h[2]));assert proc.stdout.read(1)==b'\n';expected[f]=hashlib.sha256(data).hexdigest()
proc.stdin.close();assert proc.wait()==0
def check(f):
 req=urllib.request.Request(origin+f+'?verify='+sha[:7]+'-boards',headers={'User-Agent':'Codex-Number-Boards-QA','Cache-Control':'no-cache'})
 with urllib.request.urlopen(req,timeout=30) as response:data=response.read()
 digest=hashlib.sha256(data).hexdigest();assert digest==expected[f],f
 return {'file':f,'sha256':digest,'matchesCommit':True}
rows=list(ThreadPoolExecutor(max_workers=2).map(check,files));(R/'docs/game-plans/unit5-number-boards/public-files.json').write_text(json.dumps({'status':'PASS','commit':sha,'origin':origin,'files':rows},indent=2)+'\n');print('PASS',len(rows),'public files match',sha[:7])
