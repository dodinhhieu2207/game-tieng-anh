"""Compare deployed exact production bytes; native replay is a separate check."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess,urllib.request,json,hashlib,os
G=['git','-c','core.packedGitWindowSize=1m','-c','core.packedGitLimit=8m'];rev=os.environ.get('NO_REV') or subprocess.check_output(G+['rev-parse','HEAD']).decode().strip()
origin='https://dodinhhieu2207.github.io/game-tieng-anh/'
files=['index.html','data/units.js','shared/unit5-letter-play.js','shared/unit5-letter-play.css','shared/vendor/planck/planck.min.js','shared/vendor/planck/LICENSE.txt','shared/vendor/planck/provenance.json']
files +=[p for p in subprocess.check_output(G+['ls-tree','-r','--name-only',rev,'assets/unit5/lesson5']).decode().splitlines() if '/sources/' not in p and '/raw/' not in p]
def check(p):
 expected=subprocess.check_output(G+['show',rev+':'+p])
 try:
  actual=urllib.request.urlopen(urllib.request.Request(origin+p+'?release='+rev[:7],headers={'User-Agent':'Codex-Letter-Play-QA'}),timeout=35).read()
  return {'file':p,'match':actual==expected,'sha256':hashlib.sha256(actual).hexdigest(),'expected':hashlib.sha256(expected).hexdigest()}
 except Exception as e:return {'file':p,'match':False,'error':str(e)}
with ThreadPoolExecutor(max_workers=2) as pool:rows=list(pool.map(check,files))
r={'status':'PASS' if all(x['match'] for x in rows) else 'FAIL','revision':rev,'origin':origin,'files':rows,'limits':'Exact file bytes only; not native playback or learning efficacy.'};p=Path('docs/game-plans/unit5-letter-pinball/public');p.mkdir(parents=True,exist_ok=True);(p/'files.json').write_text(json.dumps(r,indent=2)+'\n',encoding='utf-8');print(r['status'],len(rows),'files',[x['file'] for x in rows if not x['match']]);raise SystemExit(0 if r['status']=='PASS' else 1)
