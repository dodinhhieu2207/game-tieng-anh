"""Compare deployed production bytes with an exact Git revision, not the dirty checkout."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import hashlib,json,subprocess,urllib.request,os
G=['git','-c','core.packedGitWindowSize=1m','-c','core.packedGitLimit=8m']
rev=os.environ.get('EMOTE_REV','8479cd7')
root='https://dodinhhieu2207.github.io/game-tieng-anh/'
files=['index.html','unit3-speech.js','shared/learning-emotes.css','shared/learning-emotes.js','shared/learning-feedback.js','shared/letter-workshop.js','shared/family-hide-seek.js','shared/juice-pipe-lab.js','shared/missing-key.js','shared/scene-director.js','shared/unit4-story.js']
files += [s for s in subprocess.check_output(G+['ls-tree','-r','--name-only',rev,'assets/shared-emotes']).decode().splitlines() if '/sources/' not in s]
def check(f):
 expected=subprocess.check_output(G+['show',rev+':'+f]);url=root+f+'?release='+rev
 try:
  actual=urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Codex-Shared-Emote-QA'}),timeout=40).read()
  return {'file':f,'match':actual==expected,'sha256':hashlib.sha256(actual).hexdigest(),'expected':hashlib.sha256(expected).hexdigest()}
 except Exception as e:return {'file':f,'match':False,'error':str(e)}
with ThreadPoolExecutor(max_workers=2) as pool:rows=list(pool.map(check,files))
result={'status':'PASS' if all(r['match'] for r in rows) else 'FAIL','revision':rev,'origin':root,'files':rows,'limits':'Exact bytes only; native gameplay is recorded separately.'}
p=Path('docs/game-plans/shared-emotes/public');p.mkdir(parents=True,exist_ok=True);(p/'files.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(result['status'],len(rows),'files', [r['file'] for r in rows if not r['match']]);raise SystemExit(0 if result['status']=='PASS' else 1)
