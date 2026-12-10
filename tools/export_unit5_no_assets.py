"""Export native authored pieces, book crops, local-font glyphs and original finite foley."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import json,hashlib,shutil,math,wave,struct,random
ROOT=Path(__file__).resolve().parents[1];A=ROOT/'assets/unit5/lesson5';GEN=Path('C:/Users/Admin/.codex/generated_images/01a10987-4d44-7173-9799-a54fd1ad82c7')
def source(name,src):
 p=A/name;p.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(GEN/src,p);return Image.open(p).convert('RGBA')
def parts():
 sheet=source('pinball/sources/parts.png','exec-ce1d0740-1db1-4053-b649-86fea9d616f3.png')
 for i,key in enumerate(['ball','wheel','flipper','bell','plunger','host']):
  im=sheet.crop((i%3*512,i//3*512,(i%3+1)*512,(i//3+1)*512));alpha=im.getchannel('A');box=alpha.point(lambda a:255 if a>120 else 0).getbbox();box=(max(0,box[0]-6),max(0,box[1]-6),min(512,box[2]+6),min(512,box[3]+6));im.crop(box).save(A/'pinball'/f'{key}.webp',quality=94)
 sheet=source('ui/sources/sheet.png','exec-cde0b20c-45f4-4ba5-b9f0-b58c32f353e3.png')
 for i,key in enumerate(['carriage','caption','action','audio','bell','sign']):
  im=sheet.crop((i%3*512,i//3*512,(i%3+1)*512,(i//3+1)*512));(im.crop((8,188,512,354)) if key=='caption' else im).save(A/'ui'/f'{key}.webp',quality=94)
def glyphs():
 out=A/'letters';out.mkdir(exist_ok=True);font=ROOT/'assets/fonts/Nunito.ttf'
 for ch in 'NnOo':
  for state in ['idle','glow']:
   im=Image.new('RGBA',(320,360));d=ImageDraw.Draw(im);f=ImageFont.truetype(str(font),275);f.set_variation_by_axes([850]);b=d.textbbox((0,0),ch,font=f,stroke_width=3);x=(320-(b[2]-b[0]))/2-b[0];y=(360-(b[3]-b[1]))/2-b[1]
   if state=='glow':
    halo=Image.new('RGBA',im.size);ImageDraw.Draw(halo).text((x,y),ch,font=f,fill='#ffd65e',stroke_width=14,stroke_fill='#ffd65e');im.alpha_composite(halo.filter(ImageFilter.GaussianBlur(9)));d=ImageDraw.Draw(im)
   d.text((x,y+7),ch,font=f,fill='#2e767e',stroke_width=3,stroke_fill='#2e767e');d.text((x,y),ch,font=f,fill='#38b8b1' if ch.lower()=='n' else '#f3b23f',stroke_width=3,stroke_fill='#174561');im.save(out/f'{ch.lower()}-{"upper" if ch.isupper() else "lower"}-{state}.png')
def foley():
 out=A/'sfx';out.mkdir(exist_ok=True)
 for key,freq,dur in [('pull',190,.18),('launch',400,.18),('contact',760,.09),('bell',1200,.32),('return',330,.20),('snap',680,.12)]:
  rng=random.Random(key);data=[]
  for i in range(int(24000*dur)):
   t=i/24000;env=math.sin(math.pi*min(t/.012,1)/2)*math.exp(-t/(dur*.24));f=freq*(1+(.8*t/dur if key=='launch' else 0));v=(math.sin(2*math.pi*f*t)+.22*math.sin(2*math.pi*f*1.5*t)+.06*rng.uniform(-1,1))*.20*env;data.append(struct.pack('<h',max(-32767,min(32767,int(v*32767)))))
  with wave.open(str(out/(key+'.wav')),'wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(24000);w.writeframes(b''.join(data))
def motion():
 sheet=source('motion/sources/host-sheet.png','exec-21b07a7d-827b-4535-9f7c-6171e2e3c3cc.png');out=A/'motion';frames=[]
 for i in range(6):
  im=sheet.crop((i%3*512,i//3*512,(i%3+1)*512,(i//3+1)*512));im.save(out/f'frame-{i}.png');frames.append(im)
 frames[0].save(out/'idle.webp',quality=94)
 palette=Image.new('RGB',(768,512),'white')
 for i,im in enumerate(frames):palette.paste(im.resize((256,256)).convert('RGB'),(i%3*256,i//3*256))
 palette=palette.quantize(colors=255);gif=[]
 for im in frames:
  im=im.resize((256,256));q=im.convert('RGB').quantize(palette=palette,dither=Image.Dither.NONE);q.paste(255,mask=im.getchannel('A').point(lambda a:255 if a<100 else 0));q.info['transparency']=255;gif.append(q)
 gif[0].save(out/'host.gif',save_all=True,append_images=gif[1:],duration=[100,140,160,140,160,200],disposal=2,transparency=255,optimize=False)
 (out/'timing.json').write_text(json.dumps({'frames':6,'nativeFrame':[512,512],'anchor':[256,460],'durationMs':900,'clapContactMs':240,'loop':False}),encoding='utf-8')
def scenes():
 for name,src in [('meet','exec-bd145dc3-84f8-42ae-8616-65ed3370848d.png'),('switch','exec-8f84d8c1-1294-4172-8fed-8902e05257f7.png')]:
  im=source(name+'/sources/scene.png',src);im.convert('RGB').save(A/name/'scene.webp',quality=93)
 for name,title in [('meet','Meet Nn & Oo'),('pinball','Letter Pinball'),('switch','Letter Switch')]:
  p=A/name/('board.webp' if name=='pinball' else 'scene.webp')
  if not p.exists():continue
  im=Image.open(p).convert('RGBA').resize((768,384))
  def paste(path,box):
   pic=Image.open(A/path).convert('RGBA');pic.thumbnail((box[2],box[3]));im.alpha_composite(pic,(box[0]+(box[2]-pic.width)//2,box[1]+(box[3]-pic.height)//2))
  if name=='meet':
   for ch,x in [('N',175),('n',270),('O',475),('o',570)]:paste('letters/'+ch.lower()+'-'+('upper' if ch.isupper() else 'lower')+'-idle.png',(x-45,82,90,110))
   for word,x in [('nose',145),('neck',255),('orange',445),('octopus',555)]:paste('vocab-v2/'+word+'.webp',(x-36,215,100,112))
  elif name=='pinball':
   for ch,x in [('N',200),('O',465)]:paste('letters/'+ch.lower()+'-upper-idle.png',(x,85,88,100))
   paste('pinball/wheel.webp',(450,205,110,110));paste('pinball/plunger.webp',(640,170,55,140));paste('pinball/ball.webp',(590,230,48,48));paste('motion/idle.webp',(55,220,110,132));paste('vocab-v2/orange.webp',(230,225,110,110))
  else:
   for word,x in zip(['nose','neck','orange','octopus'],[110,260,410,560]):
    paste('ui/carriage.webp',(x-8,170,150,160));paste('vocab-v2/'+word+'.webp',(x+23,204,83,72))
   paste('motion/idle.webp',(12,265,75,95))
  d=ImageDraw.Draw(im);f=ImageFont.truetype(str(ROOT/'assets/fonts/Nunito.ttf'),43);f.set_variation_by_axes([900]);b=d.textbbox((0,0),title,font=f);tw=b[2]-b[0];x=(768-tw)/2
  d.rounded_rectangle((x-24,14,x+tw+24,82),radius=23,fill='#fff7dd',outline='#e7ae34',width=3);d.text((x,17),title,font=f,fill='#153f60')
  im.convert('RGB').save(A/name/'cover-v3.webp',quality=95)
  im.convert('RGB').save(A/name/'cover.webp',quality=95)

def manifest():
 rows=[]
 for p in sorted(A.rglob('*')):
  if p.is_file() and p.name not in ['manifest-assets.json'] and p.suffix.lower() in ['.png','.webp','.gif','.wav','.mp3']:rows.append({'file':p.relative_to(ROOT).as_posix(),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
 (A/'manifest-assets.json').write_text(json.dumps({'source':'Original built-in imagegen toy and vocabulary kits; local Nunito glyphs; original seeded foley. Legacy book crops retained but unused by current lesson.','files':rows},indent=2)+'\n',encoding='utf-8')
if __name__=='__main__':parts();glyphs();foley();motion();scenes();manifest();print('Exported parts/glyphs/foley/motion/scenes')
