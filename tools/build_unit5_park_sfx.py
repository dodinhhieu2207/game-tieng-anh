"""Finite excerpts of already licensed recordings. No synthesized oscillators."""
from pathlib import Path
import subprocess,json,hashlib,shutil
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'assets/unit5/lesson2/audio';OUT.mkdir(parents=True,exist_ok=True)
FFMPEG=Path('D:/VoiceStudioApp/ffmpeg.exe')
items=[('breeze',ROOT/'assets/playful-foley/cloth4.ogg',.8,'Kenney RPG Audio','CC0-1.0','https://kenney.nl/assets/rpg-audio'),('balloon',ROOT/'assets/playful-foley/cloth1.ogg',.55,'Kenney RPG Audio','CC0-1.0','https://kenney.nl/assets/rpg-audio'),('water',ROOT/'assets/magic-jug/pour.ogg',1.35,'Arthur — Running water','CC-BY-SA-3.0','https://opengameart.org/content/running-water')]
records=[]
for name,src,duration,creator,license,url in items:
 dest=OUT/(name+'.wav');subprocess.run([str(FFMPEG),'-hide_banner','-loglevel','error','-y','-i',str(src),'-t',str(duration),'-af',f'highpass=f=100,loudnorm=I=-28:TP=-8:LRA=7,afade=t=in:d=0.025,afade=t=out:st={duration-.08}:d=0.08','-ar','44100','-ac','1',str(dest)],check=True)
 records.append({'file':dest.relative_to(ROOT).as_posix(),'source':src.relative_to(ROOT).as_posix(),'sourceSHA256':hashlib.sha256(src.read_bytes()).hexdigest(),'sha256':hashlib.sha256(dest.read_bytes()).hexdigest(),'creator':creator,'license':license,'sourceURL':url,'durationMax':duration,'processing':'Finite trim, highpass100Hz, loudnorm I=-28 TP=-8,25ms in80ms out,mono44.1kHz; gameplay gain0.20. Not new speech.'})
(OUT/'manifest.json').write_text(json.dumps({'clips':records,'otherSFX':'Reuse exact existing Lesson1 tap/retry/answer-confirm/photo-collected CC0 clips. Voice/music source manifests remain authoritative in Lesson1.'},indent=2)+'\n',encoding='utf-8')
print('Exported 3 finite park recordings')
