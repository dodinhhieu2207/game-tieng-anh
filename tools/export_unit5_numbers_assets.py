"""Deterministic sprite extraction/registration and game-ready export of original imagegen art."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,re,shutil,hashlib,math,random,wave,struct
import export_unit5_mm_assets as motion_codec
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'assets/unit5/lesson4';SRC=OUT/'sources'
motion_codec.OUT=OUT;motion_codec.codec.OUT=OUT
def save(im,name):
 p=OUT/name;p.parent.mkdir(parents=True,exist_ok=True);im.save(p,**({'quality':94,'method':6} if p.suffix=='.webp' else {}));return p
def cells(im):return [im.crop((i%3*512,i//3*512,i%3*512+512,i//3*512+512)) for i in range(6)]
def trim(im):
 box=im.getchannel('A').point(lambda a:255 if a>150 else 0).getbbox();assert box;return im.crop(box)
def wav(name,kind):
 sr=24000;duration={'unlock':.24,'open':.48,'stamp':.22,'slide':.55,'pop':.18}[kind];rng=random.Random(113+len(kind));samples=[];low=0
 for i in range(int(sr*duration)):
  t=i/sr;low=.75*low+.25*rng.uniform(-1,1);env=math.exp(-t/({'open':.2,'slide':.2}.get(kind,.06)))
  v=(.6*low+.22*math.sin(2*math.pi*(390 if kind=='unlock' else 180)*t)+.12*math.sin(2*math.pi*620*t))*env*.4
  samples.append(int(max(-1,min(1,v))*32767))
 p=OUT/f'audio/sfx/{name}.wav';p.parent.mkdir(parents=True,exist_ok=True)
 with wave.open(str(p),'wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(struct.pack('<'+'h'*len(samples),*samples))
def main():
 prompts=json.loads((SRC/'prompts.json').read_text());sources={}
 for a in prompts['assets']:
  path=Path(re.search(r'as (C:\\[^\n]+?\.png)',a['hint'])[1]);assert path.exists(),path
  dest=SRC/(a['name']+'.png');shutil.copy2(path,dest);sources[a['name']]=Image.open(dest).convert('RGBA')
 for mode,key in [('present','present-scene'),('mystery','mystery-scene'),('pack','packing-scene')]:save(sources[key].convert('RGB'),mode+'/scene.webp')
 # Explicit inspected crop bounds exclude neighbour artwork crossing nominal cells.
 ui_bounds=[(8,130,526,410),(530,160,1016,410),(1018,160,1536,410),(65,510,460,960),(600,535,950,960),(1145,435,1525,970)]
 for name,bounds in zip(['caption','primary','secondary','number-tile','latch','lever'],ui_bounds):save(trim(sources['ui-kit'].crop(bounds)),'ui/'+name+'.webp')
 prop_bounds=[(0,125,535,420),(555,40,985,490),(1010,80,1536,440),(75,525,455,1010),(540,525,1010,1010),(1030,535,1536,1024)]
 for name,bounds in zip(['tray','pedestal','shipping-label','stamp-up','stamp-down','ribbon'],prop_bounds):save(trim(sources['props-kit'].crop(bounds)),'props/'+name+'.webp')
 motions={k:motion_codec.motion(k,cells(sources[key])) for k,key in [('crate','crate-motion'),('parcel','parcel-motion'),('robot-dance','robot-motion'),('lever-pull','lever-motion')]}
 for m in motions.values():
  for key in ['texture','atlas','gif','idle','still']:m[key]=m[key].replace('/lesson3/','/lesson4/')
 motions['parcel']['contact']={'labelCenter':[256,449],'stampPoint':[342,325],'source':'Inspected registered final parcel pose; coordinates in512x560 canvas'}
 # Exact native font outlines for editable learning word/number assets.
 font=ImageFont.truetype(str(ROOT/'assets/fonts/Outfit-ExtraBold.ttf'),74)
 for text in ['11','12','eleven','twelve']:
  im=Image.new('RGBA',(420,120));d=ImageDraw.Draw(im);d.text((210,60),text,font=font,fill='#173f65',anchor='mm');save(trim(im),'words/'+text+'.webp')
  (OUT/'words'/f'{text}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="420" height="120" viewBox="0 0 420 120"><title>{text}</title>'+motion_codec.codec.text_path(text,74,210,86)+'</svg>',encoding='utf-8')
 for mode,title in [('present','Meet 11 & 12'),('mystery','Mystery Crates'),('pack','Pack It Right')]:
  bg=sources[{'present':'present-scene','mystery':'mystery-scene','pack':'packing-scene'}[mode]].convert('RGB').resize((900,600));bg=bg.crop((0,75,900,525)).convert('RGBA');d=ImageDraw.Draw(bg)
  d.rounded_rectangle((26,24,590,126),radius=28,fill='#fff9e7',outline='#eeb94e',width=4)
  d.text((48,40),'Unit 5 · Lesson 4',font=ImageFont.truetype(str(ROOT/'assets/fonts/Outfit-Bold.ttf'),24),fill='#296d79')
  d.text((48,75),title,font=ImageFont.truetype(str(ROOT/'assets/fonts/Outfit-ExtraBold.ttf'),42),fill='#173f65')
  if mode=='present':
   for x,n in [(160,'11'),(430,'12')]:
    tile=Image.open(OUT/'ui/number-tile.webp');tile.thumbnail((210,240));bg.alpha_composite(tile,(x,160));ImageDraw.Draw(bg).text((x+tile.width/2,160+tile.height/2),n,font=font,fill='#173f65',anchor='mm')
  else:
   prop=Image.open(OUT/f'motion/{"crate" if mode=="mystery" else "parcel"}/idle.webp');prop.thumbnail((420,340));bg.alpha_composite(prop,(280,110))
  save(bg,mode+'/cover.webp')
 for name in ['unlock','open','stamp','slide','pop']:wav(name,name)
 conf={'version':'20261208-number-fair1','modes':{mode:{'scene':f'assets/unit5/lesson4/{mode}/scene.webp','cover':f'assets/unit5/lesson4/{mode}/cover.webp'} for mode in ['present','mystery','pack']},'motion':motions,'props':{n:f'assets/unit5/lesson4/props/{n}.webp' for n in ['tray','pedestal','shipping-label','stamp-up','stamp-down','ribbon']},'ui':{n:f'assets/unit5/lesson4/ui/{n}.webp' for n in ['caption','primary','secondary','number-tile','latch','lever']},'shared':{'mango':'assets/unit5/lesson3/props/mango.webp','robot':'assets/unit3/toys/robot.webp','plane':'assets/unit3/toys/plane.webp'},'music':'assets/unit5/lesson1/audio/music/feelings-room-loop.wav'}
 (OUT/'numbers-assets.js').write_text('window.Unit5NumberAssets='+json.dumps(conf,separators=(',',':'))+';\n',encoding='utf-8')
 (OUT/'CREDITS.md').write_text('Original backgrounds/UI/props/6-pose motion created with built-in image_gen2026-12-08; full sources and prompts retained. Export only crops/registers/encodes those sources. Covers compose those same sources with local licensed Outfit. Familiar mango and Unit3 toys are unchanged shared approved art. New SFX are original procedural recordings, seed/source in tools/export_unit5_numbers_assets.py. Speech uses cached local Higgs V3, approved Belinda reference/original pitch. Common music retains its original Unit5Lesson1 provenance. Phaser MIT vendored3.90; no external Academoo art/code.\n',encoding='utf-8')
 rows=[]
 for p in sorted(OUT.rglob('*')):
  if p.is_file() and p!=OUT/'manifest.json':
   row={'file':p.relative_to(OUT).as_posix(),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
   if p.suffix in ['.png','.webp','.gif']:
    im=Image.open(p);row.update(size=list(im.size),frames=getattr(im,'n_frames',1))
   rows.append(row)
 (OUT/'manifest.json').write_text(json.dumps({'version':conf['version'],'config':conf,'assets':rows},indent=2)+'\n',encoding='utf-8');print('Exported',len(rows),'files /4 native motions /3 kits')
if __name__=='__main__':main()
