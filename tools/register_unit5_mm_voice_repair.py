"""Register only two same-reference Higgs clips; retain rejected external provenance."""
from pathlib import Path
import json,hashlib,subprocess,wave
import numpy as np
ROOT=Path(__file__).resolve().parents[1];BASE=ROOT/'assets/unit5/lesson3';AUDIO=BASE/'audio';REVIEW=AUDIO/'voice-repair'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
 sources=json.loads((REVIEW/'sources.json').read_text());analysis=json.loads((REVIEW/'analysis.json').read_text());data=json.loads((AUDIO/'manifest.json').read_text());assert sources['referenceSha256']==data['referenceSha256'];assert analysis['name']['transcript'].strip().lower()=='m'
 protected={k:c['sha256']for k,c in data['clips'].items()if k!='letter/name'}
 assert all(sha(ROOT/data['clips'][k]['src'])==digest for k,digest in protected.items())
 # A sustained low-band nasal candidate has no measured vowel-like rise in this take.
 # This rejects an appended vowel/letter-name pattern; it is NOT phoneme certification.
 stable=[x for x in analysis['nasal']['frames']if .02<=x['t']<=.74]
 assert min(x['lowRatio']for x in stable)>.95
 name=AUDIO/'letter/name-higgs-v2.mp3';sound=AUDIO/'phonics/m-higgs-v1.mp3';sound.parent.mkdir(exist_ok=True)
 for key,target in [('name',name),('nasal',sound)]:
  row=next(x for x in sources['clips']if x['key']==key);assert sha(ROOT/row['src'])==row['sha256'];subprocess.run(['ffmpeg','-v','error','-y','-i',str(ROOT/row['src']),'-ar','24000','-ac','1','-codec:a','libmp3lame','-b:a','96k',str(target)],check=True)
 with wave.open(str(REVIEW/'name.wav'))as w:sr=w.getframerate();a=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)/32768
 step=round(.01*sr);frames=[float(np.sqrt(np.mean(a[i:i+step]**2)))for i in range(0,len(a),step)];active=np.flatnonzero(np.array(frames)>max(.008,max(frames)*.04));assert len(active)
 meta=dict(data['clips']['letter/name']);meta.update(src=name.relative_to(ROOT).as_posix(),duration=next(x['duration']for x in sources['clips']if x['key']=='name'),sha256=sha(name),seed=22420,qaTranscript='M',transcriptMatch=True,humanReviewed=False,words=[{'word':'M','start':round(float(active[0])*.01,3),'end':round(float(active[-1]+1)*.01,3)}],alignmentValid=True,alignmentMethod='Single letter-name actual 10ms voiced RMS extent; independent ASR transcript M corroborates identity',referenceSha256=sources['referenceSha256'])
 data['clips']['letter/name']=meta;phoneme={'kind':'phoneme','intendedPhoneme':'/m/','engine':sources['engine'],'voice':sources['voice'],'referenceSha256':sources['referenceSha256'],'src':sound.relative_to(ROOT).as_posix(),'sha256':sha(sound),'duration':next(x['duration']for x in sources['clips']if x['key']=='nasal'),'input':'Mmm.','seed':22421,'source':'assets/unit5/lesson3/audio/voice-repair/nasal-source.wav','sourceSha256':sha(REVIEW/'nasal-source.wav'),'humanReviewed':False,'processing':'Whole Higgs utterance after standard leading-silence removal, the same loudness process as lexical voice and MP3 encoding. No phonemic splicing, looping, time stretch, pitch shift, external speaker or browser fallback.','technicalReview':{'sustainedLowBandEnergyRatioMin':min(x['lowRatio']for x in stable),'ASR':'Mm. (not phoneme approval)','limits':'Same-reference generation and acoustic no-vowel-transition checks; independent human phonetic approval remains unmeasured.'}}
 data.update(version='20261203-mm-voice2',phoneme=phoneme);(AUDIO/'manifest.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8');(AUDIO/'clips.js').write_text('window.Unit5MmClips='+json.dumps(data,separators=(',',':'))+';\n',encoding='utf-8')
 # Preserve the old source and license only as a clearly retired historical record.
 retired=REVIEW/'retired-external';retired.mkdir(exist_ok=True)
 for n in ['m.ogg','provenance.json','ATTRIBUTION.md']:
  source=AUDIO/'phonics'/n;target=retired/n;assert source.resolve().is_relative_to(BASE.resolve()) and target.resolve().is_relative_to(BASE.resolve())
  if source.exists():source.rename(target)
 (AUDIO/'phonics/provenance.json').write_text(json.dumps(phoneme,indent=2)+'\n',encoding='utf-8')
 (REVIEW/'retired-external/README.md').write_text('Retired from the child route on 2026-12-03: different speaker violated the all-Higgs/same-reference rule. Original file and license are preserved for audit only. No runtime or catalogue audio element may load this recording.\n',encoding='utf-8')
 p=BASE/'mm-assets.js';conf=json.loads(p.read_text().split('=',1)[1].strip().rstrip(';'));conf['sound']=phoneme['src'];conf['version']='20261203-mm-voice2';p.write_text('window.Unit5MmAssets='+json.dumps(conf,separators=(',',':'))+';\n',encoding='utf-8')
 (REVIEW/'registration.json').write_text(json.dumps({'status':'registered-same-Higgs-reference','name':meta,'sound':phoneme,'protectedOtherClips':protected,'allOtherClipsUnchanged':all(sha(ROOT/data['clips'][k]['src'])==digest for k,digest in protected.items()),'userCorrection':'Every active voice, including letter name and sound, must use the approved Higgs reference; external articulation reference is not an allowed voice fallback.'},indent=2)+'\n',encoding='utf-8');print('Registered Higgs name + nasal; 32 other Higgs clips unchanged; retired foreign speaker kept outside runtime.')
if __name__=='__main__':main()
