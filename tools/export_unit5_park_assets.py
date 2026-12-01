"""Crop/register native imagegen poses and encode GIFs; never repaint illustrations."""
from pathlib import Path
from PIL import Image
import json, hashlib, shutil, sys
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'assets/unit5/lesson2'
sys.path.insert(0,str(ROOT/'tools'))
import export_unit5_feelings_assets as codec
codec.manifest={'assets':[]}
codec.OUT=OUT
records=[]
def save(im,p):
 p=OUT/p;p.parent.mkdir(parents=True,exist_ok=True)
 im.save(p,**({'quality':94,'method':6} if p.suffix=='.webp' else {}));return p
def cells(im,cols=3,rows=2):
 return [im.crop((round(n%cols*im.width/cols),round(n//cols*im.height/rows),round((n%cols+1)*im.width/cols),round((n//cols+1)*im.height/rows))) for n in range(cols*rows)]
def trim(im):
 box=im.getchannel('A').point(lambda a:255 if a>150 else 0).getbbox()
 if not box:raise ValueError('Empty source cell')
 return im.crop(box)
def actor(key,source):
 tiles=[trim(x) for x in cells(Image.open(source).convert('RGBA'))]
 scale=min(476/max(x.height for x in tiles),366/max(x.width for x in tiles))
 frames=[]
 for im in tiles:
  im=im.resize((round(im.width*scale),round(im.height*scale)),Image.Resampling.LANCZOS)
  a=np.array(im.getchannel('A'));ys,xs=np.where(a[int(im.height*.88):]>150)
  foot=(float(xs.min()+xs.max())/2 if len(xs) else im.width/2)
  f=Image.new('RGBA',(400,520));f.alpha_composite(im,(round(200-foot),508-im.height));frames.append(f)
 role,state=key.split('-');folder=OUT/'actors'/role/state;folder.mkdir(parents=True,exist_ok=True)
 # Wave, then settle hands near the chest: leave a readable resting silhouette on narrow screens.
 source_order=[0,1,2,4,5,3] if key=='mia-happy' else list(range(6))
 frames=[frames[i] for i in source_order]
 for n,f in enumerate(frames):save(f,f'actors/{role}/{state}/frame-{n+1:02}.png')
 durations=[120]*6 if state=='walk' else [140,160,200,220,220,260]
 codec.encode_gif(frames,folder/'motion.gif',durations,loop=state=='walk')
 save(frames[-1],f'actors/{role}/{state}/final.webp');save(frames[0],f'actors/{role}/{state}/start.webp')
 return {'motion':f'actors/{role}/{state}/motion.gif','still':f'actors/{role}/{state}/final.webp','start':f'actors/{role}/{state}/start.webp','durationMs':sum(durations),'frames':6,'sourceFrameOrder':source_order,'frameDurations':durations,'anchor':[200,508],'contactsMs':[0,360] if state=='walk' else [],'loop':state=='walk'}
def main():
 entries=json.loads((OUT/'sources/generations.json').read_text(encoding='utf-8'))
 extra=json.loads((OUT/'sources/pinwheel-generation.json').read_text(encoding='utf-8'))
 if not any(x['key']==extra['key'] for x in entries):entries.append(extra)
 for item in entries:
  p=OUT/'sources'/(item['key']+'.png')
  if not p.exists():shutil.copy2(item['source'],p)
  item['workspaceSource']=p.relative_to(ROOT).as_posix();item['sourceSHA256']=hashlib.sha256(p.read_bytes()).hexdigest()
 (OUT/'sources/generations.json').write_text(json.dumps(entries,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 active={x['key']:OUT/'sources'/(x['key']+'.png') for x in entries}
 save(Image.open(active['park']).convert('RGB'),'backgrounds/park.webp')
 config={'version':'20261201-park1','canvas':[400,520],'actors':{},'props':{},'covers':{}}
 for role in ['ben','mia']:
  config['actors'][role]={}
  for state in ['happy','sad','hungry','thirsty','hot','cold','walk']:
   key=role+'-'+state
   if key in ['ben-happy','mia-hungry']:
    old='happy' if role=='ben' else 'hungry';src=ROOT/'assets/unit5/lesson1/actors'/old
    folder=OUT/'actors'/role/state;folder.mkdir(parents=True,exist_ok=True)
    for n in range(1,7):shutil.copy2(src/f'frame-{n:02}.png',folder/f'frame-{n:02}.png')
    frames=[Image.open(folder/f'frame-{n:02}.png').convert('RGBA') for n in range(1,7)]
    codec.encode_gif(frames,folder/'motion.gif',[140,160,200,220,220,260],loop=False)
    save(frames[-1],f'actors/{role}/{state}/final.webp');save(frames[0],f'actors/{role}/{state}/start.webp')
    meta={'motion':f'actors/{role}/{state}/motion.gif','still':f'actors/{role}/{state}/final.webp','start':f'actors/{role}/{state}/start.webp','durationMs':1200,'frames':6,'frameDurations':[140,160,200,220,220,260],'anchor':[200,508],'reusedFrom':src.relative_to(ROOT).as_posix()}
   else:meta=actor(key,active.get(key+'-alpha',active.get(key)))
   config['actors'][role][state]=meta
 for n,name in enumerate(['sun','pinwheel','balloons','picnic','fountain','footprints']):
  save(trim(cells(Image.open(active['props']).convert('RGBA'))[n]),f'props/{name}.webp');config['props'][name]=f'props/{name}.webp'
 for n,name in enumerate(['button-blue','button-gold','speech','avatar','photo','progress']):save(trim(cells(Image.open(active.get('ui-alpha',active['ui'])).convert('RGBA'))[n]),f'ui/{name}.webp')
 for n,name in enumerate(['pinwheel-rotor','pinwheel-stand']):save(trim(cells(Image.open(active['pinwheel-layers']).convert('RGBA'),2,1)[n]),f'props/{name}.webp')
 for n,name in enumerate(['lesson','explorer','changes','fix','maker','finish']):
  save(cells(Image.open(active['covers']).convert('RGB'),2,3)[n],f'covers/{name}.webp');config['covers'][name]=f'covers/{name}.webp'
 # Code-native semantic vector icons match the existing icon language. Illustrations stay raster.
 shapes={'listen':'M10 14H5v12h5l8 7V7z M24 12q12 8 0 16 M24 18q4 2 0 5','next':'M7 20h25 M22 9l11 11-11 11','back':'M33 20H8 M18 9 7 20l11 11','play':'m14 8 20 12-20 12z','keep':'M9 8h22v25H9z M14 8v10h12V8 M14 33V23h12v10','mic':'M15 8a5 5 0 0 1 10 0v12a5 5 0 0 1-10 0z M10 18v3a10 10 0 0 0 20 0v-3 M20 31v6 M13 37h14','help':'M14 12a7 7 0 1 1 10 7q-4 2-4 7 M20 32v1','replay':'M10 13a13 13 0 1 1-2 15 M5 5v11h11','music':'M17 30V10l16-4v20 M8 30a5 4 0 1 0 10 0a5 4 0 1 0-10 0 M24 26a5 4 0 1 0 10 0a5 4 0 1 0-10 0','done':'m7 21 9 9L34 9','swap':'M6 13h25l-7-7 M34 27H9l7 7','stop':'M10 10h20v20H10z','remove':'M10 10l20 20 M30 10 10 30'}
 for name,d in shapes.items():
  p=OUT/'ui/icons'/f'{name}.svg';p.parent.mkdir(parents=True,exist_ok=True);p.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40"><path d="{d}" fill="none" stroke="#173f65" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>',encoding='utf-8')
 (OUT/'park-assets.js').write_bytes(('window.Unit5ParkAssets='+json.dumps(config,separators=(',',':'))+';\n').encode())
 finalise(config)
def finalise(config):
 records.clear()
 # Hash the same LF bytes Git/Pages will serve, including nested audio provenance.
 for p in OUT.rglob('*'):
  if p.is_file() and p.suffix in ['.json','.js','.svg','.md']:
   p.write_bytes(p.read_bytes().replace(b'\r\n',b'\n'))
 for p in sorted(OUT.rglob('*')):
  if p.is_file() and p!=OUT/'manifest.json':
   x={'file':p.relative_to(OUT).as_posix(),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size}
   if p.suffix in ['.png','.webp','.gif']:
    im=Image.open(p);x.update(width=im.width,height=im.height,frames=getattr(im,'n_frames',1));a=np.array(im.convert('RGBA').getchannel('A'));x['transparentFraction']=round(float((a==0).mean()),4)
   records.append(x)
 (OUT/'manifest.json').write_bytes((json.dumps({'version':config['version'],'assets':records,'actors':config['actors'],'voice':'Reuse exact twelve approved Higgs/Belinda sentence recordings from assets/unit5/lesson1/audio/manifest.json. No regeneration.','sourceTool':'Built-in image_gen; Pillow native crop/register/GIF export. Penpot/OpenToonz editors not executed.'},indent=2)+'\n').encode('utf-8'))
 print('Exported',len(records),'assets,',sum(x['bytes'] for x in records),'bytes')
if __name__=='__main__':
 if '--manifest-only' in sys.argv:finalise(json.loads((OUT/'park-assets.js').read_text().split('=',1)[1].strip().rstrip(';')))
 else:main()
