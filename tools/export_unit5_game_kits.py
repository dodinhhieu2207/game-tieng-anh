"""Export five distinct kits from original imagegen art; shared actors/voice stay intact."""
from pathlib import Path
from PIL import Image
import json,hashlib,shutil,sys
import export_unit5_feelings_assets as codec
ROOT=Path(__file__).resolve().parents[1];OLD=ROOT/'assets/unit5/lesson2';OUT=OLD/'game-kits/v2';codec.OUT=OUT;codec.manifest={'assets':[]}
MODES=['explorer','changes','fix','builder','maker']
PROP_NAMES={'changes':['camera','magnifier','before-card','after-card','compare-handle','camera-seal'],'fix':['bookstand','feather','tape','tray','bookmark','stamp'],'maker':['closed-book','open-book','microphone','clips','comic-frame','play-token']}
def save(im,path):
 p=OUT/path;p.parent.mkdir(parents=True,exist_ok=True);im.save(p,**({'quality':94,'method':6} if p.suffix=='.webp' else {}));return p
def tiles(im,cols=3,rows=2):return [im.crop((round(i%cols*im.width/cols),round(i//cols*im.height/rows),round((i%cols+1)*im.width/cols),round((i//cols+1)*im.height/rows))) for i in range(cols*rows)]
def trim(im):
 b=im.getchannel('A').point(lambda a:255 if a>150 else 0).getbbox()
 if not b:raise ValueError('Empty cell')
 return im.crop(b)
def copy(src,dest):
 p=OUT/dest;p.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,p)
def export():
 generations=json.loads((OUT/'sources/generations.json').read_text(encoding='utf-8'));native={}
 for g in generations:
  p=OUT/'sources'/(g['key']+'.png')
  if not p.exists():shutil.copy2(g['source'],p)
  g.update(workspaceSource=p.relative_to(ROOT).as_posix(),sha256=hashlib.sha256(p.read_bytes()).hexdigest());native[g['key']]=p
 (OUT/'sources/generations.json').write_bytes((json.dumps(generations,ensure_ascii=False,indent=2)+'\n').encode())
 config={'version':'20261201-kits2','modes':{},'sharedActors':'assets/unit5/lesson2/park-assets.js','sharedContractionAudio':'assets/unit5/lesson1/audio/clips.js','builderFullFormAudio':'assets/unit5/lesson2/sentence-builder/audio/clips.js'}
 for mode in MODES:
  base='assets/unit5/lesson2/game-kits/v2/'+mode+'/'
  kit={'base':base,'background':base+'scene.webp','cover':base+'cover.webp','ui':{},'props':{},'reward':{'motion':base+'reward/motion.gif','still':base+'reward/final.webp','durationMs':1320,'frames':6,'frameDurations':[160,180,220,240,240,280],'anchor':[200,360],'contactMs':{'explorer':800,'changes':340,'fix':340,'builder':1040,'maker':800}[mode]},'cue':base+'audio/confirm.wav'}
  if mode=='explorer':
   copy(OLD/'backgrounds/park.webp',mode+'/scene.webp');copy(OLD/'covers/explorer.webp',mode+'/cover.webp')
   for name in ['button-blue','button-gold','speech','avatar','photo','progress']:copy(OLD/'ui'/(name+'.webp'),mode+'/ui/'+name+'.webp');kit['ui'][name]=base+'ui/'+name+'.webp'
   for p in (OLD/'props').glob('*.webp'):copy(p,mode+'/props/'+p.name);kit['props'][p.stem]=base+'props/'+p.name
   kit['artStatus']='Approved Explorer kit retained; new discovery motion. Shared actors unchanged.'
  else:
   save(Image.open(native[mode+'-background']).convert('RGB'),mode+'/scene.webp');save(Image.open(native[mode+'-cover']).convert('RGB'),mode+'/cover.webp')
   key=mode+'-ui-final' if mode+'-ui-final' in native else mode+'-ui-clean' if mode+'-ui-clean' in native else mode+'-ui'
   names=['tile-pronoun','tile-verb','tile-feeling','slot','tray','button-blue'] if mode=='builder' else ['button-blue','button-gold','speech','avatar','photo','progress']
   for name,im in zip(names,tiles(Image.open(native[key]).convert('RGBA'))):save(trim(im),mode+'/ui/'+name+'.webp');kit['ui'][name]=base+'ui/'+name+'.webp'
   if mode=='builder':
    for dest,src in [('button-gold','tile-verb'),('speech','slot'),('avatar','tile-pronoun'),('photo','slot'),('progress','tray')]:copy(OUT/(mode+'/ui/'+src+'.webp'),mode+'/ui/'+dest+'.webp');kit['ui'][dest]=base+'ui/'+dest+'.webp'
   else:
    key=mode+'-props-clean' if mode+'-props-clean' in native else mode+'-props'
    for name,im in zip(PROP_NAMES[mode],tiles(Image.open(native[key]).convert('RGBA'))):save(trim(im),mode+'/props/'+name+'.webp');kit['props'][name]=base+'props/'+name+'.webp'
   kit['artStatus']='Original dedicated scene, surfaces, task props/tiles, cover and motion; actors shared explicitly.'
  # Constant scale and bottom anchor preserve actual object hinges/contact between authored poses.
  poses=[trim(x) for x in tiles(Image.open(native[mode+'-reward']).convert('RGBA'))];scale=min(336/max(x.height for x in poses),360/max(x.width for x in poses));frames=[]
  for i,im in enumerate(poses):
   im=im.resize((round(im.width*scale),round(im.height*scale)),Image.Resampling.LANCZOS);f=Image.new('RGBA',(400,400));f.alpha_composite(im,((400-im.width)//2,360-im.height));frames.append(f);save(f,mode+f'/reward/frame-{i+1:02}.png')
  path=OUT/mode/'reward/motion.gif';codec.encode_gif(frames,path,kit['reward']['frameDurations'],loop=False);save(frames[-1],mode+'/reward/final.webp')
  cue={'explorer':'complete','changes':'photo-clip','fix':'photo-turn','maker':'photo-collected','builder':'tile-snap'}[mode];copy(ROOT/'assets/unit5/lesson1/audio/sfx'/(cue+'.wav'),mode+'/audio/confirm.wav');kit['cueSource']='assets/unit5/lesson1/audio/sfx/'+cue+'.wav'
  config['modes'][mode]=kit
 (OUT/'kits.js').write_bytes(('window.Unit5ParkKits='+json.dumps(config,separators=(',',':'))+';\n').encode())
 finalise(config)
def finalise(config):
 records=[]
 for p in OUT.rglob('*'):
  if p.is_file() and p.suffix in ['.js','.json','.md','.html','.css','.svg']:p.write_bytes(p.read_bytes().replace(b'\r\n',b'\n'))
 for p in sorted(OUT.rglob('*')):
  if p.is_file() and p!=OUT/'manifest.json':
   e={'file':p.relative_to(OUT).as_posix(),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size}
   if p.suffix in ['.webp','.png','.gif']:
    im=Image.open(p);e.update(width=im.width,height=im.height,frames=getattr(im,'n_frames',1))
   records.append(e)
 (OUT/'manifest.json').write_bytes((json.dumps({'version':config['version'],'modes':config['modes'],'assets':records,'shared':'Approved Ben/Mia expressions and voice remain explicitly shared; each mode owns scene/UI/task art/cover/reward.','tools':'Built-in image_gen sources; native Pillow crop/register/GIF export. No Penpot/OpenToonz editor execution claimed.','sound':'Exact finite Kenney CC0 cues reused per game; see each cueSource and existing Lesson1 source manifest.'},indent=2)+'\n').encode())
 print('Exported five kits:',len(records),'files')
if __name__=='__main__':
 if '--manifest-only' in sys.argv:finalise(json.loads((OUT/'kits.js').read_text().split('=',1)[1].strip().rstrip(';')))
 else:export()
