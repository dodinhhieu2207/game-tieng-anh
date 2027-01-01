from pathlib import Path
from html import escape
import json
root=Path('assets/unit6/lesson2')
parts=[('01_Big_Pictures','Picture Talk','Chiếu toàn cảnh. Cho trẻ chỉ và kể điều thấy.'),('02_Zoo_Backgrounds','Empty Zoo Map','Lớp nền trống để đặt các PNG con vật.'),('03_Animal_PNGs','Animal cutouts','Từng con riêng, toàn thân, nền trong suốt.'),('04_Singular_Plural_Flashcards','Flashcards','Mỗi thẻ có bản có chữ và bản chỉ hình.'),('05_One_and_Many','One and Many','So sánh một con và một nhóm cùng loài với kích thước con vật như nhau.'),('06_Storytelling','Tom’s Day at the Zoo','Bảy cảnh theo thứ tự đến cổng, hổ, hà mã, chim, gấu, cá sấu và ra về.'),('07_Wildlife_Photographs','Animal Discovery','Ảnh thật để nhận ra cùng loài ở cảnh đời thực.'),('08_Pronunciation','Buzz /z/','Cho trẻ nghe, ngân /z/, đọc từ rồi nói lại cả câu.'),('09_Shared_Reading','Shared Reading','Tranh rời để thêm câu bằng textbox trong PowerPoint.'),('10_Zoo_Journal','My Zoo Journal','Bản A4 cho mầm non và lớp 1.')]
html=['''<!doctype html><html lang="vi"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Zoo Lesson · Asset Library</title><style>
@font-face{font-family:Andika;src:url('font/Andika-Regular.ttf')}@font-face{font-family:Andika;src:url('font/Andika-Bold.ttf');font-weight:700}*{box-sizing:border-box}body{background:#f3efe3;color:#283c35;margin:0;font:17px/1.5 Andika,sans-serif}main{margin:auto;max-width:1160px;padding:20px}header{background:#dee9cf;padding:clamp(20px,5vw,44px);border-radius:18px}h1{font-size:clamp(30px,5vw,50px);line-height:1.1;margin:.2em 0}h2{margin-bottom:.2em}p{margin:.3em 0 1em}a{color:#244930;text-underline-offset:3px}nav{display:flex;gap:12px;flex-wrap:wrap}section{margin-block:28px}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(235px,100%),1fr));gap:12px}figure{margin:0;background:#fffaf0;padding:12px;border:1px solid #d7d6ba;border-radius:12px;overflow-wrap:anywhere}figure img{width:100%;height:210px;object-fit:contain;display:block}figcaption{margin-top:8px}small{display:block}audio{max-width:100%;width:300px}button{font:inherit}.hero{width:100%;display:block;margin-top:20px;border-radius:14px}
</style><main><header><div>Family and Friends Starter · Unit 6 · Lesson 2</div><h1>They’re bears!</h1><p>Hoạt động và bộ tranh dạy một con, nhiều con và âm cuối /z/.</p><nav><a href="../../../index.html?dev=zoo2#/unit/6/lesson/2?mode=class">Mở chế độ lớp</a><a href="../../../index.html?dev=zoo2#/unit/6/lesson/2?mode=practice">Mở các hoạt động</a></nav><img class="hero" src="01_Big_Pictures/picture-talk.webp" alt="Vườn thú với một hổ, hai gấu, ba chim, hai hà mã và hai cá sấu"></header>''']
photo_credits={x['file']:x for x in json.loads((root/'07_Wildlife_Photographs/credits.json').read_text(encoding='utf-8')) if 'file' in x}
for folder,title,use in parts:
 html.append(f'<section id="{folder}"><h2>{title}</h2><p>{use}</p><div class="grid">')
 for p in sorted((root/folder).iterdir()):
  if p.suffix not in ('.png','.jpg','.pdf') or (folder.startswith('07') and p.name not in photo_credits):continue
  f=escape(str(p.relative_to(root)).replace('\\','/'));name=escape(p.stem.replace('-',' '))
  preview=f'<img src="{f}" alt="{name}" loading="lazy">' if p.suffix!='.pdf' else ''
  html.append(f'<figure>{preview}<figcaption><a href="{f}">{name}{" · PDF A4" if p.suffix==".pdf" else ""}</a>')
  credit=photo_credits.get(p.name)
  if credit:
   license_link=credit['licenses'][0]; html.append(f'<small>{escape(credit["creator"])} · <a href="{escape(credit["source"])}">Nguồn ảnh</a> · <a href="{escape(license_link)}">Giấy phép</a></small>')
  html.append('</figcaption></figure>')
 if folder.startswith('08'):
  html.append('<figure><b>Buzz /z/</b><p>Giữ tiếng rung ở cổ và nghe mẫu trước khi nói lại cả câu.</p><audio controls preload="none" src="audio/phonics/z.mp3"></audio></figure>')
  for a in ('bear','bird','hippo','crocodile','tiger'):
   html.append(f'<figure><b>{a} → {a}s</b> <small>/z/</small><p>They’re {a}s.</p><audio controls preload="none" src="audio/many/{a}.mp3"></audio></figure>')
 html.append('</div></section>')
html.append('<section id="motion"><h2>Zoo Trail · Motion</h2><div class="grid">')
for asset, label in [('bee-flight.gif','Ong bay khi nghe /z/'),('gate-leaves.gif','Lá tung khi cổng mở'),('trail-meadow.webp','Cảnh đồng cỏ')]:
 html.append(f'<figure><img src="motion/{asset}" alt="{label}"><figcaption><a href="motion/{asset}">{label}</a></figcaption></figure>')
html.append('</div></section><section><h2>Zoo Trail · Speaking</h2><div class="grid"><figure><img src="08_Pronunciation/ranger-mic.svg" alt="Micro"><figcaption>Speak</figcaption></figure><figure><img src="08_Pronunciation/paw-stamp.svg" alt="Dấu chân"><figcaption>Đạt cả câu và âm cuối</figcaption></figure></div></section><section><h2>Build a Zoo</h2><img class="hero" src="motion/mission-board.webp" alt="Mission board"></section><section><h2>Zoo Trail · Safari</h2><div class="grid"><figure><img src="motion/trail-gate.webp" alt="gate"><figcaption>Gate</figcaption></figure><figure><img src="motion/trail-ranger.webp" alt="ranger"><figcaption>Ranger</figcaption></figure><figure><img src="motion/trail-tiger.webp" alt="tiger"><figcaption>Tiger</figcaption></figure><figure><img src="motion/trail-bear.webp" alt="bear"><figcaption>Bear</figcaption></figure><figure><img src="motion/trail-bird.webp" alt="bird"><figcaption>Bird</figcaption></figure><figure><img src="motion/trail-hippo.webp" alt="hippo"><figcaption>Hippo</figcaption></figure><figure><img src="motion/trail-crocodile.webp" alt="crocodile"><figcaption>Crocodile</figcaption></figure></div></section></main></html>')
(root/'catalog.html').write_text(''.join(html),encoding='utf-8')
