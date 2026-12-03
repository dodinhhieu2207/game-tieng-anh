"""Native assets, source retention, exact GIF/atlas timing and finite voice QA."""
from pathlib import Path
from PIL import Image
import json,hashlib,math
ROOT=Path(__file__).resolve().parents[1];base=ROOT/'assets/unit5/lesson3';manifest=json.loads((base/'manifest.json').read_text());conf=manifest['config'];rows=[]
for a in manifest['assets']:
 p=base/a['file'];assert p.is_file(),p;assert p.stat().st_size==a['bytes'],p;assert hashlib.sha256(p.read_bytes()).hexdigest()==a['sha256'],p
for k,m in conf['motion'].items():
 gif=Image.open(ROOT/m['gif']);assert gif.n_frames==6,k;times=[]
 for i in range(6):gif.seek(i);times.append(gif.info['duration'])
 assert times==m['frameDurations'],(k,times);assert sum(times)==m['durationMs'];atlas=json.loads((ROOT/m['atlas']).read_text());sheet=Image.open(ROOT/m['texture']).convert('RGBA')
 for i in range(6):
  frame=atlas['frames']['f'+str(i)]['frame'];im=sheet.crop((frame['x'],frame['y'],frame['x']+frame['w'],frame['y']+frame['h']));native=Image.open((ROOT/m['texture']).parent/f'frame-{i+1:02}.png').convert('RGBA');assert im.tobytes()==native.tobytes(),(k,i)
 assert Image.open(ROOT/m['idle']).size==tuple(m['frameSize']);rows.append({'motion':k,'frames':6,'durations':times,'nativeAtlasMatches':True,'anchor':m['anchor']})
for k in ['mango','frame','wheel','cart']:
 im=Image.open(ROOT/conf['props'][k]);assert im.mode=='RGBA' and im.getchannel('A').getextrema()[0]==0,k
for k in ['upper','lower','pair']:
 im=Image.open(ROOT/conf['letters'][k]);assert im.mode=='RGBA' and im.getchannel('A').getextrema()[0]==0,k
assert '<title>M</title>' in (base/'words/capital-m.svg').read_text();assert '<title>m</title>' in (base/'words/small-m.svg').read_text();assert (base/'words/capital-m.svg').read_bytes()!=(base/'words/small-m.svg').read_bytes()
audio=json.loads((base/'audio/manifest.json').read_text());assert len(audio['clips'])==33
for k,c in audio['clips'].items():
 assert c['transcriptMatch'] and c['alignmentValid'],k;assert hashlib.sha256((ROOT/c['src']).read_bytes()).hexdigest()==c['sha256'];assert c['words'],k
 assert all(math.isfinite(w['start']) and w['start']>=0 and w['end']>=w['start'] and w['end']<=c['duration']+.15 for w in c['words']),k
phoneme=audio['phoneme'];assert phoneme['engine'].startswith('Higgs');assert phoneme['referenceSha256']==audio['referenceSha256']==audio['clips']['letter/name']['referenceSha256'];assert conf['sound']==phoneme['src'];assert hashlib.sha256((ROOT/phoneme['src']).read_bytes()).hexdigest()==phoneme['sha256'];assert 'retired' not in conf['sound'] and not conf['sound'].endswith('.ogg')
registration=json.loads((base/'audio/voice-repair/registration.json').read_text());assert registration['allOtherClipsUnchanged'];assert len(registration['protectedOtherClips'])==32
for k,digest in registration['protectedOtherClips'].items():assert hashlib.sha256((ROOT/audio['clips'][k]['src']).read_bytes()).hexdigest()==digest,k
assert len({conf['modes'][k]['scene'] for k in conf['modes']})==4
for name in ['meet-scene','surprise-scene','mix-scene','picnic-scene','man-wave-clean','man-walk','man-mango','portal-clean','parcel-open','ui-surfaces','props-clean','letter-clean','covers']:assert (base/'sources'/f'{name}.png').exists() and (base/'sources'/f'{name}.json').exists(),name
out={'status':'PASS','hashedAssets':len(manifest['assets']),'motions':rows,'voiceClips':33,'voiceQA':'Automatic transcript and acoustic alignment; not independent human phonetic review.','childAccuracy':'NOT_MEASURED'}
(ROOT/'docs/game-plans/unit5-mm/asset-audit.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8');print('PASS',len(manifest['assets']),'hashes; 9 GIF/atlas motions, 33 aligned Higgs clips, original art/prompts and alpha')
