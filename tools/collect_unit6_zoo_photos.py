"""Restore the selected Commons photos using the verified source/credit catalogue."""
import json
from pathlib import Path
from urllib.request import Request, urlopen

photos = Path(__file__).resolve().parents[1] / 'assets/unit6/lesson2/07_Wildlife_Photographs'
for entry in json.loads((photos / 'credits.json').read_text(encoding='utf-8')):
    target = photos / entry['file']
    if target.exists():
        continue
    request = Request(entry['original'], headers={'User-Agent': 'LetterLandZoo/1.0 (educational project)'})
    with urlopen(request, timeout=25) as image:
        target.write_bytes(image.read())
