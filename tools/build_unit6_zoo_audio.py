from pathlib import Path
import shutil
import build_unit5_feelings_audio as engine

engine.OUT = engine.ROOT / 'assets/unit6/lesson2/audio'
engine.FFMPEG = Path(shutil.which('ffmpeg'))
animals = ('bird', 'bear', 'hippo', 'crocodile', 'tiger')
engine.TEXTS = {
    'questions/one': "What's this?",
    'questions/many': 'What are they?',
    **{f'one/{word}': f"It's a {word}." for word in animals},
    **{f'many/{word}': f"They're {word}s." for word in animals},
    'story/happy': 'Tom is happy.',
    'phonics/zoo': 'Zoo.'
}
if __name__ == '__main__':
    engine.main()
    path = engine.OUT / 'clips.js'
    path.write_text(path.read_text(encoding='utf-8').replace('Unit5FeelingsClips', 'Unit6ZooClips', 1), encoding='utf-8')
