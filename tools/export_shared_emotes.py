"""Register original complete emote poses; export true nonlooping GIF, alpha stills and original SFX."""
from pathlib import Path
from PIL import Image
import json,shutil,hashlib,math,random,wave,struct
R=Path(__file__).resolve().parents[1];B=R/'assets/shared-emotes';G=Path('C:/Users/Admin/.codex/generated_images/01a10987-4d44-7173-9799-a54fd1ad82c7')
sources={'correct':'exec-ef5dd3c7-c84d-46e3-9d9a-c984beb95718.png','retry':'exec-a60786a3-f81d-409f-b589-152344873fd6.png'}
durations={'correct':[90,90,140,90,100,190],'retry':[100,120,140,120,100,160]}
config={}
for kind,source in sources.items():
 out=B/kind;out.mkdir(parents=True,exist_ok=True);(B/'sources').mkdir(exist_ok=True);shutil.copy2(G/source,B/'sources'/(kind+'.png'))
 im=Image.open(G/source).convert('RGBA');assert im.size==(1536,1024);rgba=[]
 for i in range(6):
  frame=im.crop((i%3*512,i//3*512,i%3*512+512,i//3*512+512));frame.save(out/f'frame-{i}.png');rgba.append(frame.resize((256,256),Image.Resampling.LANCZOS))
 rgba[0].save(out/'idle.webp',quality=95);rgba[-1].save(out/'final.webp',quality=95)
 # Shared palette and explicit alpha mask. Uniform complete pose canvas; no per-frame recentering.
 rgb=[]
 for f in rgba:
  bg=Image.new('RGB',f.size,'white');bg.paste(f,mask=f.getchannel('A'));rgb.append(bg)
 paletteImage=Image.new('RGB',(256*6,256))
 for i,f in enumerate(rgb):paletteImage.paste(f,(256*i,0))
 palette=paletteImage.quantize(colors=254);pal=[0,0,0]+palette.getpalette()[:254*3];pal+=([0]*(768-len(pal)))
 gif=[]
 for f,alpha in zip(rgb,rgba):
  q=f.quantize(palette=palette,dither=Image.Dither.NONE);q=q.point(lambda i:i+1);q.putpalette(pal);mask=alpha.getchannel('A').point(lambda a:255 if a<110 else 0);q.paste(0,mask=mask);q.info['transparency']=0;gif.append(q)
 gif[0].save(out/'emote.gif',save_all=True,append_images=gif[1:],duration=durations[kind],transparency=0,disposal=2,optimize=False)
 sr=24000;length=.21 if kind=='correct' else .19;rng=random.Random(1208 if kind=='correct' else 1210);samples=[]
 for i in range(int(length*sr)):
  t=i/sr;f=784 if kind=='correct' else 523.25;env=math.exp(-t/.055)*(1-math.exp(-t/.004));v=(math.sin(2*math.pi*f*t)+.35*math.sin(2*math.pi*f*1.5*t)+.05*rng.uniform(-1,1))*env*.17;samples.append(int(max(-1,min(1,v))*32767))
 with wave.open(str(out/'contact.wav'),'wb') as w:w.setparams((1,2,sr,len(samples),'NONE','not compressed'));w.writeframes(struct.pack('<'+'h'*len(samples),*samples))
 config[kind]={'gif':f'assets/shared-emotes/{kind}/emote.gif','idle':f'assets/shared-emotes/{kind}/idle.webp','still':f'assets/shared-emotes/{kind}/final.webp','sound':f'assets/shared-emotes/{kind}/contact.wav','frames':6,'frameDurations':durations[kind],'durationMs':sum(durations[kind]),'soundAtMs':180 if kind=='correct' else 100,'anchor':[256,285],'frameSize':[512,512],'loop':False,'meaning':'correct answer or completed checked task' if kind=='correct' else'gentle retry for an actual answer; never microphone/network/UNCLEAR'}
(B/'emotes.js').write_text('window.LearningEmoteAssets='+json.dumps(config,separators=(',',':'))+';\n',encoding='utf-8')
files=[{'file':p.relative_to(B).as_posix(),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size} for p in sorted(B.rglob('*')) if p.is_file() and p.name!='manifest.json']
(B/'manifest.json').write_text(json.dumps({'version':'20261208-emotes1','assets':files,'config':config,'provenance':'Original built-in imagegen full poses; original seeded procedural non-speech chimes; existing Higgs recordings untouched'},indent=2)+'\n',encoding='utf-8');print('Exported',len(files),'shared emote assets')
