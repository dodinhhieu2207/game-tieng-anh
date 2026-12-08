# Number Match / Missing Number

Status: shipped; native/public gameplay, audio cue, touch and exact-file checks PASS.

## Scope and accepted direction

User rejected the ticket-booth/window idea and requested recognizable Wordwall/Academoo presentation, then explicitly authorized building the corrected two direct boards with Higgs and one bounce/flash on the read asset. Routes: number-match/u5numbermatch and missing-number/u5numbermissing, Unit5Lesson4. Previous three activities preserved.

## Reference and tool roles

- Directly played Wordwall Match up https://wordwall.net/resource/18033348/match-up-colors : large quiet board, equal tiles, swap via drag and per-pair marks on Submit. Deliberate adaptation: immediate local retry rather than submitting a whole board, for the new-learning task.
- Directly opened Academoo Track Builder ten-frame question: large teaching picture, four large choices, compact controls. Do not claim all their games reviewed or copy code/assets.
- Native HTML/Pointer Events/Web Animations: actual runtime for direct tiles/cues. No new engine. Prior Phaser3 remains for prior lesson games. MIT Phaser/Pixi repos were offered as alternatives; no Pixi or new Phaser scene needed for these two direct boards.
- frontend-design and interaction-design: actual skills read, restrained hierarchy, input ownership, local retry and audio-driven one-shot cue. imagegen built-in: actually generated two quiet surface assets with retained native sources. Pillow: original code-native precise Outfit glyph/card covers and registered cue GIF, not substitute AI character art. Cached local Higgs V3: actually generated three new whole takes; same approved Belinda SHA. ASR is technical QA, not independent phonetic approval.

## Visuals and motion

Blue felt/paper for Match; pale birch for Missing. Original surfaces quiet across90% of board. White same-size same-color tiles, navy#173f65 learning glyphs, jade settled correct and soft gold single voiced emphasis. Nunito18–24px UI, existing Baloo heading, Outfit actual glyph PNG assets. Numeral/word images share620x260 registration. No dashed catalogue frames or arbitrary success confetti.

On real media currentTime reaching measured10ms RMS speechStart once: translate glyph0,-6,-16,-18,-11,0,2,0 over480ms plus one gold emphasis. Same native glyph, same origin; registered read-once.gif and8 frames preview retained. Reduced motion keeps220ms color emphasis without translation. Short contact SFX ends before settled-card Higgs replay.

## State and learning gates

Intro → editing → select/hear native voice while tap/drag → drop → wait for native ended → wrong local retry OR settled pending card → contact → native Higgs replay/cue → matched card retained. Match completes after all pairs; Missing after one correct blank. Resolved → explicit Next →4 Match boards or6 balanced Missing boards → real completion event. Hint/model/incorrect attempt marks current board assisted. No time pressure or mastery claim.

Paused/failed/interrupted voice does not grant match or completion. Pause restores only genuinely completed slots; an interrupted pending placement must be tried again. Separate models are optional, do not grant score. One audio owner, cancel prior voice, no browser speech fallback.

## Checkpoints

- [x] Latest user direction and implementation choice recorded without re-asking.
- [x] Own two surfaces/covers, numeral+word glyph PNG/glow states, registered one-shot cue preview.
- [x] Three new whole Higgs takes/transcript checks and measured speech onset.
- [x] One playable matching board checked at running speed.
- [x] Both full flows, native input/audio/cue/error/cleanup and five widths.
- [x] Public delivery and exact files verified.


First native IAB board: real mouse drag eleven into11 succeeded with real audio and retained correct pair; no score for merely selecting. Visual review found the bank touching the lower pair and two non-ASCII control glyphs inheriting legacy document encoding. Added26px bank separation and replaced those control glyphs with SVG/HTML entity. Production teaching glyphs are exact PNGs and were unaffected.


Local verification findings: game flows, native onset cue, error recovery, keyboard, touch and all ten layout cases passed before catalogue failures. Corrected test selectors to target the visible model overlay; SPA Back leaves a hidden stage in the existing shell, so cleanup checks inspect the original disposed owner rather than require stage DOM removal. Fixed catalogue root-relative voice URLs (four parents at this nested path). Lesson4 metadata used a nonexistent generic play icon before swapping to its cover, triggering a transient404 on Back; changed only its two fallback icon keys to the existing matching icon, preserving covers/gameplay. Replaced legacy-decoded control glyphs with ASCII SVG/entity source. Full final replay follows these targeted fixes.


Final local gates PASS: four complete Match boards in both directions, optional ten review, six balanced Missing boards, wrong/local retry, optional model, native mouse drag/keyboard/tap, real completed events, blocked voice failure/retry, original owner cleanup on Back. All ten route/width cases320/390/768/1024/1366 decoded art, no overflow and48px controls;1366x768 footer visible. Measured native eleven onset cue at currentTime>=speechStart, negative glyph translation and active soft emphasis, exactly one cue per playback. Separate390px native touch drag/mute/unmute/resume and completed-result pause safety PASS; reduced motion removes translation. Catalogue all images/GIF and all three new voices PASS. Asset audit38 hashed files,12 glyph states,8 registered frames480ms/nonloop,3 whole Higgs takes with approved reference. Technical gates are not child-learning measurements or independent human voice approval.


## Final public delivery

Runtime revision b7d7a13; Pages run48003474085 completed successfully. Public integrity:31 integration/art/audio/catalogue files match committed bytes, public-files.json. Full public native replay PASS for four Match boards, six balanced Missing boards, wrong retry, native audio failure/retry, actual one-shot onset cue and negative glyph motion, model support, preserved matched cards, keyboard/mouse/touch, ten route/width layouts320/390/768/1024/1366,48px targets, no overflow,1366x768 controls and native fullscreen enter/exit, catalogue image/GIF decoding and all three voice playbacks. No page errors or missing responses; public/result.json. Separate native390px touchscreen drag, mute/unmute/resume, completed-result pause safety and reduced motion PASS; edges-public/result.json. Independent listening approval and child learning effects remain unmeasured.

The initial scoped commit000966c did not stage index integration because a documentation read used the Windows default codec. Immediately corrected with explicit UTF-8 and staged only the owned index hunk in b95813b; both earlier Pages runs were cancelled. The successful publication and exact-file/playback gates above target b7d7a13, which includes the integration and fullscreen styling. Unrelated Unit4 bench query tags and files remain uncommitted; prior three game scripts/art/voice were preserved.

Delivered the actual public Number Match tab, pressed Play to expose its board without completing an activity or changing the user's59stars. Public routes:
- https://dodinhhieu2207.github.io/game-tieng-anh/index.html?release=b7d7a13-boards#/unit/5/lesson/4?mode=practice&activity=number-match
- https://dodinhhieu2207.github.io/game-tieng-anh/index.html?release=b7d7a13-boards#/unit/5/lesson/4?mode=practice&activity=missing-number
- https://dodinhhieu2207.github.io/game-tieng-anh/assets/unit5/lesson4/number-boards/catalog.html

Source prompts: assets/unit5/lesson4/number-boards/prompts.json; generated native surfaces retained in sources; deterministic glyphs/registered cue frames and original raw Higgs takes retained with hashes. Full native recordings/videos and screenshots stay local; compact machine-readable public results are versioned.
