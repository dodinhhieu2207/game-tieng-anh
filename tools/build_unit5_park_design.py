"""Editable SVG component/storyboard handoff. Not a claim of executing Penpot."""
from pathlib import Path
import base64,html
ROOT=Path(__file__).resolve().parents[1];BASE=ROOT/'assets/unit5/lesson2';OUT=ROOT/'docs/game-plans/unit5-park'
def image(path,x,y,w,h):
 p=BASE/path;data=base64.b64encode(p.read_bytes()).decode();mime='image/svg+xml' if p.suffix=='.svg' else 'image/webp'
 return f'<image x="{x}" y="{y}" width="{w}" height="{h}" href="data:{mime};base64,{data}"/>'
def text(s,x,y,size=22,weight=800):return f'<text x="{x}" y="{y}" font-family="Nunito, sans-serif" font-size="{size}" font-weight="{weight}" fill="#173f65">{html.escape(s)}</text>'
def rect(x,y,w,h,fill='#fff8e5',r=22):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"/>'
def button(label,x,y,w=220,kind='gold'):
 return image(f'ui/button-{kind}.webp',x,y,w,65)+text(label,x+25,y+40,21)
def stage(x,y,w,h,word='hot',role='ben'):
 s=image('backgrounds/park.webp',x,y,w,h)
 for r,p in [('ben',.28),('mia',.72)]:s+=image(f'actors/{r}/{word if r==role else "happy"}/final.webp',x+w*p-100,y+h-290,200,260)
 s+=image('ui/speech.webp',x+w/2-150,y+15,300,85)+text(('He’s' if role=='ben' else 'She’s')+' '+word+'.',x+w/2-108,y+64,32)
 return s
def main():
 s=rect(0,0,1600,2260,'#e7f6ff',0)+text('FEELINGS AT THE PARK',45,55,36)+text('Unit 5 · Lesson 2 / editable component and interaction handoff',45,94,22)
 s+=rect(30,125,1010,770,'#fff')+text('01 / Desktop: action → scene → sentence',55,165,25)+stage(55,185,960,500)+button('Hear this moment',285,715,250)+button('Keep this moment',555,715,250,'blue')+text('Native readable controls stay outside the moving world.',65,840,20)
 s+=rect(1070,125,500,770,'#fff')+text('02 / Mobile, 390 px',1095,165,25)+stage(1100,185,390,450,'cold','mia')+button('Balloons',1100,655,180)+button('Breeze',1300,655,180)+button('Hear this moment',1160,740,260)
 s+=rect(30,925,1540,340,'#fff')+text('03 / Actual surface kit and component states',55,968,25)
 for i,name in enumerate(['button-blue','button-gold','speech','avatar','photo','progress']):
  x=55+i*250;s+=image('ui/'+name+'.webp',x,990,215,135)+text(name,x,1164,20)
 s+=text('Focus: 4 px blue outline / pressed: 2 px down / disabled: desaturated / errors: words + warm panel.',55,1220,21)
 s+=rect(30,1295,1540,430,'#fff')+text('04 / Four tasks, four decisions',55,1340,25)
 boards=[('Explorer','Choose friend + action','Walk GIF → cause → emotion → full model'),('Who Changed?','Scrub before/after','Choose changed person → choose He’s/She’s'),('Fix the Story','Hear mistaken full narration','Replace wrong chunk → check against scene'),('Our Mini Story','Keep / reorder / replace','3 unique scenes, both actors → actual replay')]
 for i,(title,trigger,flow) in enumerate(boards):
  y=1380+i*75;s+=rect(55,y-25,1490,66,'#eef7f5',14)+text(title,75,y,23)+text(trigger,340,y,22)+text(flow,750,y,21)
 s+=rect(30,1755,1540,450,'#fff')+text('05 / Timing, recovery and evidence',55,1800,25)
 lines=['Walk: 6 authored poses × 120 ms. Contact frames 0 / 3. Emotion: 140 / 160 / 200 / 220 / 220 / 260 ms.',
 'Camera: 760 ms in → 1.12× focus → real full model → 580 ms out. Geometry and actor share one world.',
 'Voice: 12 existing complete Higgs / Belinda clips. Word glow follows recorded acoustic alignment and currentTime.',
 'Wrong / supported: scene truth remains visible; no award. UNCLEAR / service failure: no speaking score.',
 'Mute / hidden / restart / route exit / recording: cancel audio, GIF URLs, tweens, effects and pending callbacks.',
 'Reduced motion: matching final pose + immediate placement; listening/repair completion still waits for Audio.ended.',
 'Tool provenance: image_gen + native crop/register/GIF export + Phaser3. Penpot-compatible SVG; no editor execution claimed.']
 for i,line in enumerate(lines):s+=text(line,55,1850+i*45,20,600)
 (OUT/'design.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="2260" viewBox="0 0 1600 2260">'+s+'</svg>\n',encoding='utf-8')
 print('Wrote self-contained editable design.svg')
if __name__=='__main__':main()
