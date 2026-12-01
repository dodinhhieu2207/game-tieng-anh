"""Editable vector learning word assets using the already approved Outfit glyph outlines."""
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'assets/unit5/lesson2/game-kits/v2/builder/words';OUT.mkdir(parents=True,exist_ok=True)
f=TTFont(ROOT/'assets/fonts/Outfit-ExtraBold.ttf');glyphs=f.getGlyphSet();cmap=f.getBestCmap();scale=56/f['head'].unitsPerEm
for key in ['he','she','is','happy','sad','hungry','thirsty','hot','cold']:
 text={'he':'He','she':'She'}.get(key,key);x=0;paths=[]
 for char in text:
  name=cmap[ord(char)];pen=SVGPathPen(glyphs);glyphs[name].draw(pen);paths.append(f'<path transform="translate({10+x*scale:.3f} 61) scale({scale:.6f} {-scale:.6f})" d="{pen.getCommands()}"/>');x+=f['hmtx'][name][0]
 width=round(x*scale+20,2)
 (OUT/(key+'.svg')).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} 80" role="img" aria-label="{text}"><title>{text}</title><g fill="#173f65">'+''.join(paths)+'</g></svg>\n',encoding='utf-8',newline='\n')
(OUT/'README.md').write_text('Original vector exports from the approved assets/fonts/Outfit-ExtraBold.ttf (SIL OFL, existing font provenance). Glyph outlines are unchanged; each word is an independent transparent SVG. CSS glow follows real native audio word timestamps.\n',encoding='utf-8')
