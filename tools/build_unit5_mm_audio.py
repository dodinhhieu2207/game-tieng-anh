"""Finite Mm lesson voices using the approved Higgs/Belinda pipeline; no old clip replaced."""
from pathlib import Path
import json
import build_unit5_feelings_audio as engine
ROOT=Path(__file__).resolve().parents[1];engine.OUT=ROOT/'assets/unit5/lesson3/audio'
NOUNS=['man','mango','pencil','notebook','robot','plane']
engine.TEXTS={
 'letter/name':'M.',
 **{'words/'+w:w.capitalize()+'.' for w in NOUNS},
 **{'models/'+w:"It's a "+w+'.' for w in NOUNS},
 **{'questions/'+form+'-'+w:('Is this a ' if form=='this' else 'Is it a ')+w+'?' for form in ['this','it'] for w in NOUNS},
 'answers/yes':'Yes, it is.','answers/no':"No, it isn't.",
 'instructions/meet':'Listen, look, and say.',
 'instructions/find-upper':'Find the big M.',
 'instructions/find-lower':'Find the small m.',
 'instructions/reveal':'Open it. What is it?',
 'feedback/correct':'Well done!',
 'feedback/try':'Look again. Listen, then try again.'}
if __name__=='__main__':
 repaired=(engine.OUT/'voice-repair/registration.json').exists()
 if repaired:engine.TEXTS.pop('letter/name',None)
 engine.main();p=engine.OUT/'manifest.json';data=json.loads(p.read_text());data['version']='20261203-mm-voice2' if repaired else '20261203-mm1';data['scope']='Letter name M is distinct from the isolated nasal sound; words, grounded object questions and full answers are separate recordings.'
 p.write_bytes((json.dumps(data,indent=2)+'\n').encode());(engine.OUT/'clips.js').write_bytes(('window.Unit5MmClips='+json.dumps(data,separators=(',',':'))+';\n').encode())
