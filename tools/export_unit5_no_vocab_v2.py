"""Slice original vocabulary art for all N/O activities; preserve previous book crops."""
from pathlib import Path
from PIL import Image
import json,shutil,hashlib
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'assets/unit5/lesson5/vocab-v2';GEN=Path('C:/Users/Admin/.codex/generated_images/01a10987-4d44-7173-9799-a54fd1ad82c7')
PEOPLE='exec-ae1f2ca0-4051-4921-9af2-63ad4ea1d544.png'
ORANGE='exec-69b7a664-6dea-4f23-9c3b-1302f24e476d.png'
OCTOPUS='exec-4db59b0a-d73e-4406-8a2d-dd45fbf9319a.png'
def main():
 (OUT/'sources').mkdir(parents=True,exist_ok=True)
 for key,src in [('people',PEOPLE),('orange',ORANGE),('octopus',OCTOPUS)]:shutil.copy2(GEN/src,OUT/'sources'/f'{key}.png')
 sheet=Image.open(OUT/'sources/people.png').convert('RGBA');assert sheet.size==(1536,1024)
 rows=[]
 for word,im in [('nose',sheet.crop((0,40,768,808))),('neck',sheet.crop((768,40,1536,808))),('orange',Image.open(OUT/'sources/orange.png').convert('RGBA')),('octopus',Image.open(OUT/'sources/octopus.png').convert('RGBA'))]:
  assert im.getchannel('A').getextrema()[0]==0
  im.save(OUT/f'{word}.webp',quality=96,method=6)
  rows.append({'word':word,'src':f'assets/unit5/lesson5/vocab-v2/{word}.webp','size':list(im.size),'sha256':hashlib.sha256((OUT/f'{word}.webp').read_bytes()).hexdigest(),'source':'original built-in imagegen','review':'nose fingertip on nose; neck fingertip below jaw on bare neck; whole fruit; eight connected octopus arms inspected'})
 (OUT/'manifest.json').write_text(json.dumps({'version':'20261210-original-vocab2','sameCharacter':['nose','neck'],'alpha':True,'registration':{'bodyCrop':[0,40,768,808],'noseContact':[.49,.53],'neckContact':[.43,.72]},'assets':rows},indent=2)+'\n',encoding='utf-8')
 print('Exported four original vocabulary sprites')
if __name__=='__main__':main()
