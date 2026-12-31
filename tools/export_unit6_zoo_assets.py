"""Export compositions, cards and A4 sheets from the original zoo artwork."""
from pathlib import Path
import json
from PIL import Image, ImageDraw, ImageFont, ImageOps

root = Path('assets/unit6/lesson2')
sources = root / 'source-art'
sources.mkdir(parents=True, exist_ok=True)
paths = root / 'imagegen-sources.local.json'
if paths.exists():
    for name, path in json.loads(paths.read_text(encoding='utf-8-sig')).items():
        if not path:
            continue
        original = Image.open(path)
        original.save(sources / (name + '.png'), optimize=True)

folders = [
    '01_Big_Pictures','02_Zoo_Backgrounds','03_Animal_PNGs','04_Singular_Plural_Flashcards',
    '05_One_and_Many','06_Storytelling','07_Wildlife_Photographs','08_Pronunciation',
    '09_Shared_Reading','10_Zoo_Journal','covers'
]
for folder in folders:
    (root / folder).mkdir(exist_ok=True)
W, H = 1600, 900
animals = ['tiger','bear','bird','hippo','crocodile']
counts = dict(zip(animals, (1,2,3,2,2)))
palette = dict(zip(animals, ('#f3e3c6','#e3e9d1','#e0ebed','#e0e7ee','#e2ecdd')))
def load(name):
    return Image.open(sources / (name + '.png')).convert('RGBA')
def flat(im):
    return im.convert('RGB')
def fit(im, w, h):
    return ImageOps.fit(im, (w,h), Image.Resampling.LANCZOS)
def sprite(name):
    im = load(name)
    assert im.getchannel('A').getextrema()[0] == 0, name
    solid = im.getchannel('A').point(lambda a: 255 if a>16 else 0)
    return im.crop(solid.getbbox())
def put(canvas, im, cx, cy, w, h, flip=False):
    if flip:
        im = ImageOps.mirror(im)
    im = ImageOps.contain(im,(w,h),Image.Resampling.LANCZOS)
    canvas.alpha_composite(im,(int(cx-im.width/2),int(cy-im.height/2)))
def save(canvas, folder, name):
    path = root/folder/name
    if path.suffix=='.webp':
        flat(canvas).save(path, quality=90, method=5)
    else:
        canvas.save(path, optimize=True)
def words(draw, text, xy, size=75):
    font=ImageFont.truetype(root/'font/Andika-Bold.ttf',size)
    draw.text(xy,text,font=font,fill='#283c35',anchor='mm')
sprites = {a:sprite(a) for a in animals+['bee','visitors']}
for a in animals:
    save(sprites[a],'03_Animal_PNGs',a+'.png')
save(sprites['bee'],'08_Pronunciation','bee.png')
background = fit(load('map'), W,H)
save(background,'02_Zoo_Backgrounds','empty-zoo.png')
save(background,'02_Zoo_Backgrounds','empty-zoo.webp')
composite = background.copy()
zoo = {
    'tiger': [(280,270,320,185)],
    'bear': [(665,280,202,142),(875,296,202,142)],
    'bird': [(1175,248,110,115),(1305,252,110,115),(1435,249,110,115)],
    'hippo': [(298,587,217,145),(527,678,217,145)],
    'crocodile': [(1048,625,235,110),(1320,680,255,115)]
}
for a, coords in zoo.items():
    assert len(coords)==counts[a]
    for i, (x,y,w,h) in enumerate(coords):
        put(composite,sprites[a],x,y,w,h,flip=i%2==1)
put(composite,sprites['visitors'],795,452,108,125)
put(composite,sprites['visitors'],110,434,55,65,flip=True)
save(composite,'01_Big_Pictures','picture-talk.png')
save(composite,'01_Big_Pictures','picture-talk.webp')

for a in animals:
    for label,n in [('one',1),('many',max(2,counts[a]))]:
        for variant in ('picture','label'):
            card=Image.new('RGBA',(1200,680),palette[a])
            available=1200//n
            for i in range(n):
                put(card,sprites[a],(i+.5)*available,318 if variant=='picture' else 270,min(530,available-48),460 if variant=='picture' else 395)
            if variant=='label':
                words(ImageDraw.Draw(card),'a '+a if n==1 else a+'s',(600,567))
            save(card,'04_Singular_Plural_Flashcards',f'{a}-{label}-{variant}.png')
    comparison=Image.new('RGBA',(1600,900),palette[a])
    ImageDraw.Draw(comparison).line([(800,86),(800,814)],fill='#adbaa6',width=3)
    n=max(2,counts[a])
    avail=760//n
    put(comparison,sprites[a],400,450,avail-24,278)
    for i in range(n):
        put(comparison,sprites[a],820+avail*(i+.5),450,avail-24,278)
    save(comparison,'05_One_and_Many',a+'.png')

gate=fit(load('entry'),W,H)
page=gate.copy()
put(page,sprites['visitors'],360,652,400,438)
save(page,'06_Storytelling','arrive.png')
save(page,'06_Storytelling','arrive.webp')
for name, a, region in [
    ('tiger','tiger',(0,.08,.43,.50)), ('hippos','hippo',(0,.49,.53,.99)),
    ('birds','bird',(.61,.03,1,.46)), ('bears','bear',(.28,.03,.69,.46)),
    ('crocodiles','crocodile',(.47,.49,1,.99))
]:
    crop = background.crop(tuple(int(v*(W if i%2==0 else H)) for i,v in enumerate(region)))
    scene = fit(crop,W,H)
    n=counts[a]
    field = 1110 // n
    for i in range(n):
        put(scene,sprites[a],470+(i+.5)*field,325 if a=='bird' else 475+i*50,min(field-36,620),300,flip=i%2==1)
    put(scene,sprites['visitors'],270,667,345,380)
    save(scene,'06_Storytelling',name+'.png')
    save(scene,'06_Storytelling',name+'.webp')
last=ImageOps.mirror(gate)
home_sprite=sprite('home') if (sources/'home.png').exists() else ImageOps.mirror(sprites['visitors'])
put(last,home_sprite,1040,671,392,433)
save(last,'06_Storytelling','home.png')
save(last,'06_Storytelling','home.webp')

for name,a,is_plural in [('its-a-tiger','tiger',False),('theyre-bears','bear',True),
    ('theyre-birds','bird',True),('its-a-hippo','hippo',False),('theyre-crocodiles','crocodile',True)]:
    sheet = Image.open(root/'04_Singular_Plural_Flashcards'/f"{a}-{'many' if is_plural else 'one'}-picture.png")
    save(fit(sheet,W,H),'09_Shared_Reading',name+'.png')
save(last,'09_Shared_Reading','tom-is-happy.png')

def journal(im,name):
    im.save(root/'10_Zoo_Journal'/(name+'.png'),optimize=True,dpi=(300,300))
    im.save(root/'10_Zoo_Journal'/(name+'.pdf'),resolution=300)
preschool=Image.new('RGB',(2480,3508),'white')
pencil=ImageOps.contain(load('journal').convert('L'),(2230,3240))
preschool.paste(pencil,(int((2480-pencil.width)/2),175))
journal(preschool,'preschool')
grade=Image.new('RGBA',(2480,3508),'white')
d=ImageDraw.Draw(grade)
words(d,'My Zoo Journal',(1240,203),120)
d.rounded_rectangle((160,350,2320,2100),radius=38,outline='black',width=6)
for i,a in enumerate(animals):
    outline=ImageOps.grayscale(sprites[a]).convert('RGBA')
    outline.putalpha(sprites[a].getchannel('A'))
    put(grade,outline,400+i*420,2330,320,200)
    words(d,a,(400+i*420,2490),60)
for i,line in enumerate(("It’s a","They’re")):
    y=2730+i*375
    d.text((170,y-45),line,fill='black',font=ImageFont.truetype(root/'font/Andika-Regular.ttf',85))
    d.line((550,y+40,2290,y+40),fill='black',width=4)
journal(flat(grade),'grade-1')

for name,art in {'picture':composite, 'story':page,'build':background, 'buzz':Image.open(root/'05_One_and_Many/bear.png')}.items():
    save(fit(art,900,500),'covers',name+'.webp')
print('Exported 5 species, 20 flashcard PNGs, 5 comparison cards, 7 story scenes, 6 reading illustrations, 2 A4 journals.')
