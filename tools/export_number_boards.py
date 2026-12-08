"""Original restrained board kit; exact local Outfit teaching glyphs and registered motion preview."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageEnhance
import shutil,json,hashlib
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'assets/unit5/lesson4/number-boards';OUT.mkdir(parents=True,exist_ok=True)
sources={'match':'exec-ce759736-f620-4541-84bc-15b7f8721fe8.png','missing':'exec-bdf34c93-3d2f-47d1-8269-91c72f6a45d9.png'}
GEN=Path('C:/Users/Admin/.codex/generated_images/01a10987-4d44-7173-9799-a54fd1ad82c7')
font=ROOT/'assets/fonts/Outfit-ExtraBold.ttf'
def save(im,path):
 p=OUT/path;p.parent.mkdir(parents=True,exist_ok=True);im.save(p,**({'quality':92} if p.suffix=='.webp' else {}));return p
for mode,source in sources.items():
 (OUT/'sources').mkdir(exist_ok=True);shutil.copy2(GEN/source,OUT/'sources'/f'{mode}-generated.png')
 im=Image.open(GEN/source).convert('RGB');save(im,mode+'/surface.webp')
 cover=im.resize((960,540));d=ImageDraw.Draw(cover)
 d.text((52,38),'Number Match' if mode=='match' else 'Missing Number',font=ImageFont.truetype(font,57),fill='#173f65')
 for i,t in enumerate(['11','eleven'] if mode=='match' else ['10','?','12']):
  width=360 if mode=='match' else 240;x=60+i*(width+20)
  d.rounded_rectangle((x,180,x+width,440),radius=22,fill='#ffffff',outline='#75b4d0',width=3)
  f=ImageFont.truetype(font,90 if len(t)<3 else 65);box=d.textbbox((0,0),t,font=f);d.text((x+(width-(box[2]-box[0]))/2,310-(box[3]+box[1])/2),t,font=f,fill='#173f65')
 save(cover,mode+'/cover.webp')
for n,w in [(10,'ten'),(11,'eleven'),(12,'twelve')]:
 for text,kind in [(str(n),'numeral'),(w,'word')]:
  im=Image.new('RGBA',(620,260));d=ImageDraw.Draw(im);f=ImageFont.truetype(font,165 if kind=='numeral' else 140);box=d.textbbox((0,0),text,font=f)
  d.text(((620-box[2]+box[0])/2,130-(box[3]+box[1])/2),text,font=f,fill='#173f65');save(im,f'glyphs/{n}-{kind}.png')
  glow=Image.new('RGBA',im.size);gd=ImageDraw.Draw(glow);gd.rounded_rectangle((14,14,606,246),radius=28,fill='#fff0a3');glow.alpha_composite(im);save(glow,f'glyphs/{n}-{kind}-glow.png')
# Single bounce/soft flash, no repeating GIF. Same 620x320 registration for every frame.
motion=[(0,1),( -6,1.03),(-16,1.07),(-18,1.08),(-11,1.04),(0,1),(2,1),(0,1)]
frames=[];sprite=Image.open(OUT/'glyphs/11-numeral.png')
for i,(y,brightness) in enumerate(motion):
 canvas=Image.new('RGB',(620,320),'#ffffff');base=Image.new('RGBA',canvas.size)
 if i in [1,2,3,4]:ImageDraw.Draw(base).rounded_rectangle((14,34,606,286),radius=28,fill='#fff0a3')
 base.alpha_composite(sprite,(0,30+y));canvas.paste(base,(0,0),base);frames.append(canvas)
 save(canvas,f'motion/frame-{i}.png')
frames[0].save(OUT/'motion/read-once.gif',save_all=True,append_images=frames[1:],duration=[50,60,70,60,70,60,50,60],disposal=2)
(OUT/'motion/timing.json').write_text(json.dumps({'frames':8,'durationsMs':[50,60,70,60,70,60,50,60],'offsetsY':[v[0] for v in motion],'durationMs':480,'trigger':'native audio currentTime >= measured speechStart, once per playback','peakFlashFrame':3,'anchor':[310,160],'repeat':False,'runtime':'Web Animations of exact glyph PNG, same bounce path; reduced motion uses brief color emphasis only'},indent=2))
files=[{'file':p.relative_to(OUT).as_posix(),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in sorted(OUT.rglob('*')) if p.is_file() and p.name!='manifest.json']
(OUT/'manifest.json').write_text(json.dumps({'version':'20261208-boards1','assets':files,'sources':sources,'font':'assets/fonts/Outfit-ExtraBold.ttf','fontSha256':hashlib.sha256(font.read_bytes()).hexdigest(),'scope':'Two quiet original surfaces, covers, equal visual glyph assets, one-shot registered read motion; no borrowed site assets.'},indent=2))
print('Exported',len(files),'original board assets')
