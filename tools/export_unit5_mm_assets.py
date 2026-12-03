"""Native art export: register source poses, produce the same GIF/Phaser atlas and preserve sources."""
from pathlib import Path
from PIL import Image
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
import json,hashlib,sys,statistics
import export_unit5_feelings_assets as codec
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'assets/unit5/lesson3';SRC=OUT/'sources';codec.OUT=OUT;codec.manifest={'assets':[]}
MODES=['meet','surprise','mix','picnic']
def save(im,rel):
 p=OUT/rel;p.parent.mkdir(parents=True,exist_ok=True);im.save(p,**({'quality':94,'method':6} if p.suffix=='.webp' else {}));return p
def tiles(im,cols=3,rows=2):
 return [im.crop((round(i%cols*im.width/cols),round(i//cols*im.height/rows),round((i%cols+1)*im.width/cols),round((i//cols+1)*im.height/rows))) for i in range(cols*rows)]
def crop(im):
 b=im.getchannel('A').point(lambda a:255 if a>150 else 0).getbbox();assert b,'empty source cell';return im.crop(b)
def motion(name,poses,actor=False,shared=False):
 size=(400,560) if actor else (512,560);bounds=[im.getchannel('A').point(lambda a:255 if a>150 else 0).getbbox() for im in poses]
 if shared:frames=poses;size=poses[0].size
 else:
  mid=poses[0].width/2;bottom=statistics.median(b[3] for b in bounds);extent=max(max(mid-b[0],b[2]-mid) for b in bounds);height=bottom-min(b[1] for b in bounds);scale=min((size[0]-24)/(extent*2),(size[1]-42)/height);frames=[]
  for im,b in zip(poses,bounds):
   # A common horizontal anchor preserves real wrist/torso alignment. Only rigid box base is vertically registered.
   anchor=b[3] if name=='parcel' else bottom;im=im.resize((round(im.width*scale),round(im.height*scale)),Image.Resampling.LANCZOS);f=Image.new('RGBA',size);f.alpha_composite(im,(round(size[0]/2-mid*scale),round(size[1]-24-anchor*scale)));frames.append(f)
 durations=[140,140,140,160,180,240] if not shared else [200]*6
 sheet=Image.new('RGBA',(size[0]*3,size[1]*2));records={}
 for i,f in enumerate(frames):
  save(f,f'motion/{name}/frame-{i+1:02}.png');sheet.alpha_composite(f,((i%3)*size[0],(i//3)*size[1]));records['f'+str(i)]={'frame':{'x':i%3*size[0],'y':i//3*size[1],'w':size[0],'h':size[1]},'rotated':False,'trimmed':False,'spriteSourceSize':{'x':0,'y':0,'w':size[0],'h':size[1]},'sourceSize':{'w':size[0],'h':size[1]}}
 save(sheet,f'motion/{name}/atlas.png');(OUT/f'motion/{name}/atlas.json').write_text(json.dumps({'frames':records,'meta':{'image':'atlas.png','scale':'1','size':{'w':sheet.width,'h':sheet.height}}},separators=(',',':')),encoding='utf-8')
 codec.encode_gif(frames,OUT/f'motion/{name}/motion.gif',durations,loop=False);save(frames[0],f'motion/{name}/idle.webp');save(frames[-1],f'motion/{name}/final.webp')
 return {'texture':f'assets/unit5/lesson3/motion/{name}/atlas.png','atlas':f'assets/unit5/lesson3/motion/{name}/atlas.json','gif':f'assets/unit5/lesson3/motion/{name}/motion.gif','idle':f'assets/unit5/lesson3/motion/{name}/idle.webp','still':f'assets/unit5/lesson3/motion/{name}/final.webp','frames':6,'frameDurations':durations,'durationMs':sum(durations),'frameSize':list(size),'anchor':[round(size[0]/2),size[1]-(12 if shared else 24)],'sourceScope':'Approved existing child frames, unchanged' if shared else 'Original imagegen full poses; common registered body/foot origin'}
def words():
 f=TTFont(ROOT/'assets/fonts/Outfit-ExtraBold.ttf');glyphs=f.getGlyphSet();cmap=f.getBestCmap();scale=56/f['head'].unitsPerEm;out=OUT/'words';out.mkdir(exist_ok=True)
 for name,text in [('man','man'),('mango','mango'),('mum','mum'),('capital-m','M'),('small-m','m')]:
  x=0;paths=[]
  for char in text:
   g=cmap[ord(char)];pen=SVGPathPen(glyphs);glyphs[g].draw(pen);paths.append(f'<path transform="translate({10+x*scale:.3f} 61) scale({scale:.6f} {-scale:.6f})" d="{pen.getCommands()}"/>');x+=f['hmtx'][g][0]
  (out/(name+'.svg')).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {x*scale+20:.2f} 80" role="img" aria-label="{text}"><title>{text}</title><g fill="#173f65">'+''.join(paths)+'</g></svg>\n',encoding='utf-8')
def export():
 conf={'version':'20261203-mm-voice2','modes':{},'motion':{},'props':{},'letters':{},'review':{'mum':'assets/family-treehouse-talk/portraits/mum.png','pencil':'assets/unit2-interactive/objects/pencil.png','notebook':'assets/unit2-interactive/objects/notebook.png','robot':'assets/unit3/toys/robot.webp','plane':'assets/unit3/toys/plane.webp'},'sound':'assets/unit5/lesson3/audio/phonics/m-higgs-v1.mp3'}
 covers=tiles(Image.open(SRC/'covers.png').convert('RGB'),2,2);ui=tiles(Image.open(SRC/'ui-surfaces.png').convert('RGBA'),4,3)
 for i,mode in enumerate(MODES):
  base=f'assets/unit5/lesson3/{mode}/';save(Image.open(SRC/(mode+'-scene.png')).convert('RGB'),mode+'/scene.webp');save(covers[i],mode+'/cover.webp');surfaces={}
  for row,name in enumerate(['primary','secondary','caption']):save(crop(ui[row*4+i]),mode+'/ui/'+name+'.webp');surfaces[name]=base+'ui/'+name+'.webp'
  conf['modes'][mode]={'base':base,'scene':base+'scene.webp','cover':base+'cover.webp','ui':surfaces}
 for name,im in zip(['mango','basket-closed','basket-open','frame','cart','wheel','sign','album'],tiles(Image.open(SRC/'props-clean.png').convert('RGBA'),4,2)):save(crop(im),'props/'+name+'.webp');conf['props'][name]='assets/unit5/lesson3/props/'+name+'.webp'
 for name,im in zip(['upper','lower','pair','upper-glow','lower-glow','wordplate'],tiles(Image.open(SRC/'letter-clean.png').convert('RGBA'))):save(crop(im),'letters/'+name+'.webp');conf['letters'][name]='assets/unit5/lesson3/letters/'+name+'.webp'
 for name,src in [('wave','man-wave-clean'),('walk','man-walk'),('eat','man-mango'),('portal','portal-clean'),('parcel','parcel-open')]:conf['motion'][name]=motion(name,tiles(Image.open(SRC/(src+'.png')).convert('RGBA')),actor=name in ['wave','walk','eat'])
 for role in ['ben','mia']:
  for emotion in ['sad','happy']:
   poses=[Image.open(ROOT/f'assets/unit5/lesson2/actors/{role}/{emotion}/frame-{i+1:02}.png').convert('RGBA') for i in range(6)];conf['motion'][role+'-'+emotion]=motion(role+'-'+emotion,poses,shared=True)
 conf['motion']['eat']['contact']={'frame':'f2','fruitCenter':[214,272],'fruitSize':[86,74],'reference':'Registered native frame-03.png; hand-held mango, in untrimmed 400x560 coordinates'}
 words();(OUT/'mm-assets.js').write_text('window.Unit5MmAssets='+json.dumps(conf,separators=(',',':'))+';\n',encoding='utf-8');manifest(conf)
def manifest(conf):
 rows=[]
 for p in OUT.rglob('*'):
  if p.is_file() and p.suffix in ['.js','.json','.md','.svg','.html','.css']:p.write_bytes(p.read_bytes().replace(b'\r\n',b'\n'))
 for p in sorted(OUT.rglob('*')):
  if p.is_file() and p!=OUT/'manifest.json':
   row={'file':p.relative_to(OUT).as_posix(),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size}
   if p.suffix in ['.png','.webp','.gif']:
    im=Image.open(p);row.update(width=im.width,height=im.height,frames=getattr(im,'n_frames',1))
   rows.append(row)
 (OUT/'manifest.json').write_text(json.dumps({'version':conf['version'],'config':conf,'assets':rows,'provenance':'Original built-in image_gen sources/JSON prompts retained; native crop/register/GIF/atlas export. Exact approved Outfit glyph outlines; Ben/Mia and review pictures explicitly shared. All active speech including the phoneme uses the same approved Higgs reference. Retired external reference is archived only.'},indent=2)+'\n',encoding='utf-8');print('Mm assets',len(rows),'hashed files')
if __name__=='__main__':
 if '--manifest-only' in sys.argv:manifest(json.loads((OUT/'mm-assets.js').read_text().split('=',1)[1].strip().rstrip(';')))
 else:export()
