"""Dedicated kit provenance, native alpha, GIF poses/contact timing and exact full-form voice QA."""
from pathlib import Path
from PIL import Image
import json,hashlib,re
ROOT=Path(__file__).resolve().parents[1];K=ROOT/'assets/unit5/lesson2/game-kits/v2';m=json.loads((K/'manifest.json').read_text());scenes=[];rewards=[]
for item in m['assets']:
 p=K/item['file'];assert hashlib.sha256(p.read_bytes()).hexdigest()==item['sha256'],str(p)
for mode,kit in m['modes'].items():
 scenes.append(hashlib.sha256((ROOT/kit['background']).read_bytes()).hexdigest());rewards.append(hashlib.sha256((ROOT/kit['reward']['motion']).read_bytes()).hexdigest())
 im=Image.open(ROOT/kit['reward']['motion']);assert im.n_frames==6;frames=[];durations=[]
 for i in range(im.n_frames):im.seek(i);frames.append(hashlib.sha256(im.convert('RGBA').tobytes()).hexdigest());durations.append(im.info['duration'])
 assert len(set(frames))==6;assert durations==kit['reward']['frameDurations'];assert sum(durations)==1320;assert 0<kit['reward']['contactMs']<1320
 for p in [*kit['ui'].values(),*kit['props'].values()]:
  im=Image.open(ROOT/p).convert('RGBA');assert im.getchannel('A').getextrema()[1]>=250;assert im.width>0 and im.height>0
assert len(set(scenes))==5;assert len(set(rewards))==5
audio=json.loads((ROOT/'assets/unit5/lesson2/sentence-builder/audio/manifest.json').read_text())['clips'];assert len(audio)==15
for key,c in audio.items():
 assert hashlib.sha256((ROOT/c['src']).read_bytes()).hexdigest()==c['sha256'];assert c['transcriptMatch'] and c['alignmentValid'];assert not c['humanReviewed']
 if key.startswith('sentences/'):
  assert re.fullmatch(r'(He|She) is (happy|sad|hungry|thirsty|hot|cold)\.',c['text']),c['text'];assert len(c['words'])==3
  assert [x['word'].lower().strip('.') for x in c['words']]==c['text'].lower().strip('.').split()
  assert all(0<=x['start']<x['end']<=c['duration'] for x in c['words'])
assert len(list((K/'builder/words').glob('*.svg')))==9
out=ROOT/'docs/game-plans/unit5-park/kits-asset-audit.json';out.write_text(json.dumps({'status':'PASS','hashedKitFiles':len(m['assets']),'distinctScenes':5,'distinctFeedbackGIFs':5,'sixActualPosesEach':True,'contactCueTimingRecorded':True,'newHiggsFullForms':12,'newTokenClips':3,'wordSVGs':9,'humanAudioReview':False,'nativeSources':len(list((K/'sources').glob('*.png')))},indent=2)+'\n',encoding='utf-8');print(out.read_text())
