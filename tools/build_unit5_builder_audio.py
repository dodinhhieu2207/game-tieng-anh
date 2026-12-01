"""Separate full-form catalogue. Reuse exact approved local Higgs/Belinda generator.
Never concatenate word recordings or replace the other games' contraction clips.
"""
from pathlib import Path
import json
import build_unit5_feelings_audio as engine
ROOT=Path(__file__).resolve().parents[1]
engine.OUT=ROOT/'assets/unit5/lesson2/sentence-builder/audio'
engine.TEXTS={**{f'words/{w}':w.capitalize()+'.' if w!='is' else 'Is.' for w in ['he','she','is']},**{f'sentences/{p}-{w}':f'{p.capitalize()} is {w}.' for w in engine.WORDS for p in ['he','she']}}
if __name__=='__main__':
 engine.main()
 p=engine.OUT/'manifest.json';data=json.loads(p.read_text());data['version']='20261201-full-forms-v1';data['scope']='Exactly three tokens: He/She + is + feeling. Own full-sentence recordings; approved adjective word clips are reused separately.'
 p.write_bytes((json.dumps(data,indent=2)+'\n').encode('utf-8'))
 (engine.OUT/'clips.js').write_bytes(('window.Unit5BuilderClips='+json.dumps(data,separators=(',',':'))+';\n').encode('utf-8'))
