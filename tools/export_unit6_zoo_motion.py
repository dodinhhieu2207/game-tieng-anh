"""Export registered six-pose Zoo motion GIFs from the original RGBA sheets."""
from pathlib import Path
import hashlib
import json
from PIL import Image

MOTION = Path(__file__).resolve().parents[1] / 'assets/unit6/lesson2/motion'
CLIPS = {'bee-flight': [50]*6, 'gate-leaves': [60,70,80,80,90,90]}

for name, timing in CLIPS.items():
    source = MOTION / f'{name}-sheet.png'
    sheet = Image.open(source).convert('RGBA')
    width, height = sheet.width // 3, sheet.height // 2
    frames = []
    for index in range(6):
        x, y = (index % 3) * width, (index // 3) * height
        pose = sheet.crop((x, y, x+width, y+height)).resize((224,224), Image.Resampling.LANCZOS)
        palette = pose.convert('RGB').quantize(colors=255)
        palette.paste(255, mask=pose.getchannel('A').point(lambda alpha: 255 if alpha < 100 else 0))
        frames.append(palette)
    destination = MOTION / f'{name}.gif'
    frames[0].save(destination, save_all=True, append_images=frames[1:], duration=timing,
                   transparency=255, disposal=2, optimize=False)
    with Image.open(destination) as gif:
        assert gif.n_frames == 6 and 'loop' not in gif.info
    (MOTION / f'{name}.json').write_text(json.dumps({
        'art':'Original ImageGen sprite sheet for Zoo Lesson 2',
        'source':source.name,'sourceSha256':hashlib.sha256(source.read_bytes()).hexdigest(),
        'gif':destination.name,'sha256':hashlib.sha256(destination.read_bytes()).hexdigest(),
        'frames':6,'frameMs':timing,'loop':False,
        'trigger':'Beginning of the /z/ clip' if name=='bee-flight' else 'Habitat gate fully opens'
    },indent=2)+'\n',encoding='utf-8')
