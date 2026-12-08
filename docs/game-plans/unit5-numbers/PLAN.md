# Unit 5 Lesson 4 — Number Wonder Fair

Status2026-12-08: all three activities implemented with original art, authored motion and same-reference Higgs; final native/public delivery gates in progress. Three activities only.

## Approved approach and tool roles

User's “va lam di” follows the recommended Phaser + HTML + GIF proposal and narrowed one-presentation/two-game scope. Existing vendored Phaser3.90 handles scene input, anchored sprites, tween/physics and the authored atlas; HTML handles readable words, semantic controls and teacher pacing. No framework migration. imagegen is the actual raster authoring tool; existing Pillow export is deterministic crop/register/GIF encoding of generated sources, not replacement artwork. frontend-design and interaction-design define quiet centered stages, large targets, explicit state ownership and causal feedback; design-critique/native browser review checks the result. Higgs V3 is actual local audio generation. Penpot/OpenToonz/Rive/Theatre/Pixi/GSAP/Howler/Hexi remain documented alternatives/reference in GAME_DESIGN_TOOLKIT, not falsely claimed integrations.

## Art direction / kits

Ink#173f65, jade#298d87, mango#ffc64a, coral#ed8866, ivory#fff9e7. Nunito controls18–22px, Baloo2 headings30–42px; Outfit number glyphs and learning captions28–42px. Stage has quiet central65%, fixed teaching caption above, action props below and minimal contextual controls. Each mode has its own generated backdrop and principal surface/prop; common UI skin is an explicitly shared local generated kit. Approved Unit3 robot/plane, Unit5 mango and actor identities are retained.

| Mode / stable route / key | Asset kit | Learning state flow |
|---|---|---|
| present / meet-eleven-twelve / u5numbersmeet | orchard pavilion, two-row counting tray, lever,11/12 number/word tiles | select numeral → reveal ten + extras → native number/full-model → count or hear again → next discovery; exposure only |
| mystery / mystery-crates / u5mysterycrates | blue toy pavilion, registered6-pose crate opening, latch, number plaques, toy surprise | native number → choose11/12 → local retry or unlocked latch → manual open → actual revealed quantity → count/full-model → manual toy surprise → next; finite balanced rounds |
| pack / pack-it-right / u5packitright | peach packing workshop,12-pocket tray, add/remove controls, registered6-pose closing parcel, stamp/send | native order → edit quantity → explicit check → retry at unchanged total or stamp/close unlock → manual send → retained collection → next |

## Audio / motion

New finite scripts: Eleven/Twelve; There are eleven/twelve mangoes/robots/planes; How many?; Let's count together; Listen and choose; Open the crate; Pack eleven/twelve mangoes. Same cached Belinda reference, original pitch, loudnorm. Use five original seeded procedural SFX for latch, tile contact, wood close and confirmation; no random stretched speech. All timings from actual files/pose contact events. Same pose canvas and foot/base anchor for idle/GIF/atlas/final. Crate stays opaque while locked; quantity is not drawn before opening. Reducing motion never bypasses answer/count/packing gates.

## Checkpoints

- [x] Scope, textbook target and recommended-stack acceptance recorded.
- [x] Three separate backdrops, principal props, UI, number/word assets, motion GIF/atlas, source/prompt/hash catalogue.
- [x] Finite same-reference Higgs clips with transcript/acoustic word alignment and failure handling.
- [x] One playable presentation/crate verified at native speed.
- [x] Pack activity and all three complete progress flows.
- [x] Native audio, retry/error, cancellation, touch/keyboard, reduced motion and five widths.
- [x] Scoped publication and exact public files/native replay.

No child learning efficacy, independent phonetic certification or speech AI performance is inferred from these implementation gates.


## Implementation / native review checkpoint

Created three original scene backgrounds, common generated UI/prop sheets, four6-pose motions (crate, closing parcel, reference-preserving robot dance, pulling lever), registered GIF/atlas/idle/final and exact local-font number/word assets.122 hashed files;14 whole Higgs clips generated with the exact approved Belinda reference/original pitch and acoustic word timing,14 raw takes retained. Existing one–ten audio, object words/questions/YesNo, mango and toy pictures are explicitly reused; original art not replaced. SFX are five original seeded procedural recordings; music retains its prior credited source. The stale cached venv launcher referenced removed Python3.11.15; generation instead used the existing cached3.11.16 interpreter with the same installed packages/model/reference, no new provider/download or global environment change.

First native full browser run passed two introductions, real count11, six balanced crate choices with whole models and authored surprises, optional correctly grounded Yes/No, four varied near-target packing rounds, actual check/stamp/close/send and retained collection. Visual review removed robot/plane decoration from the mystery background to avoid extra countable copies, corrected UI sheet crops crossing cell edges, narrowed the counting columns, made the lever an authored GIF, quoted the native canvas font and anchored parcel quantity/stamp to inspected pose coordinates. Singled-out bonus object uses a small arrow ABOVE the picture, with the remaining objects dimmed.

Physics uses native Arcade gravity and per-item collision stops for the introduction. Authored mechanism movements finish on native animationcomplete; watchdogs use the owned Phaser scene clock so throttled rendering cannot trigger a premature wall-clock failure. IAB's initially hidden preview was observed to advance frames too slowly for the old watchdog, without granting progress; complete native clocked browser runs and final public replay remain the release evidence. No timer is used to guess the end of speech. On a completed-round pause, Continue advances to the next round instead of scoring the completed one twice. Short desktop stages adapt to viewport height while preserving large portrait count images and48px controls.

Edges PASS: native failed number audio earns no discovery; actual word-light positions follow measured currentTime; music recovers; interrupted lever cannot earn exposure; real touchscreen crate/parcel interactions; failed surprise word cannot score; pause after a completed round does not duplicate; exact parcel-label anchor; same-page Back to activities destroys the old owner/audio/scene. An initial edge test used full navigation then inspected a newly empty current owner; corrected the test to exercise real SPA Back and inspect the original disposed owner.

Asset audit PASS:122 hashes,3 distinct kits,4 native GIF/atlas motions,14 same-reference whole clips with transcript/acoustic alignment. The glyph assets are actually used by presentation choices. Full source prompts and the pre-edit mystery original are retained. Catalogue has scenes/covers/controls/props/four replayable GIFs and fourteen voices with live word glow.

Publication scope is only this lesson's art/audio/scripts, three new routes/keys, Lesson4 availability and its cache tags. Earlier unrelated Unit4/index bench changes remain outside commits. A fallback consists of reverting these owned integration/runtime changes; existing learned progress and prior artwork/audio are preserved. Independent human voice approval, child outcomes and educational effectiveness remain unmeasured. No AI speech API or scoring was added/changed.


Final local gates PASS: two complete introductions, count11, six balanced mystery rounds including two Yes/No bonus checks, four packing rounds, fifteen route/width cases, reduced motion, catalogue14 voices/four GIFs,1366x768 main dock visible, zero page errors/missing files. Separate native mobile390 touch/error/glow/music/owner cleanup checks PASS. Evidence native/result.json, edges/result.json, asset-audit.json and their native screenshots/videos. A later small arrow above the bonus focus disambiguates the singular object question; final exact-public replay validates that final source.


First public attempt: Pages deployment47967773609 succeeded; all89 runtime/media byte checks matched ad9edd8. All three native game flows, fifteen route/width cases, short-desktop dock and public mobile error/touch/glow/cleanup gates passed. The suite failed only when the standalone catalogue resolved four parent paths and escaped the GitHub project subdirectory. Changed its project-root links from four parents to three; the two-parent font link was already correct. Raw first result retained at public-first/result.json. Final public retest follows this targeted catalogue fix; runtime/gameplay JS/CSS/index/data remain unchanged from ad9edd8.


## Final public release verification

Runtime/art/audio published in ad9edd8; standalone catalogue project-root links fixed in c7526b1429efe11ce91dcac111917342377c438f. GitHub Pages deployment47998590732 completed successfully for c7526b1. Public integrity check: all89 runtime/media files match that commit byte for byte. Final public native replay PASS: two number introductions and count11; six balanced mystery rounds, wrong-choice retry, manual latch/open/surprise and two grounded Yes/No bonuses; four balanced packing rounds with reversible edits and explicit check/seal/send. All fifteen route/viewport cases320/390/768/1024/1366, reduced motion and1366x768 action-dock visibility PASS, with zero page errors or missing responses. See public/result.json and public-files.json.

Focused standalone catalogue public check PASS: every preview decoded, all14 voice buttons/four replayable GIFs present, actual number and full-sentence native playback completed, play links stay within /game-tieng-anh/, no missing responses/page errors; see catalog-public.json. Separate edges-public/result.json PASS covers real390px touchscreen actions, audio error/retry, currentTime word glow, music recovery, pause scoring safety, parcel contact anchor and original-owner cleanup on SPA Back. These are technical/playability observations, not independent voice approval or measured child-learning outcomes.

Public delivery: https://dodinhhieu2207.github.io/game-tieng-anh/index.html?release=c7526b1-numberfair#/unit/5/lesson/4?mode=practice . Asset/GIF/audio catalogue: https://dodinhhieu2207.github.io/game-tieng-anh/assets/unit5/lesson4/catalog.html . No changes to AI speech scoring. Prior dirty Unit4/index bench work remains outside the scoped release.


## User correction: direct matching and missing-number layout (2026-12-08)

User rejected the proposed ticket booth/window/curtain/latch/character chain as overcomplicated and requested recognizable Academoo/Wordwall game presentation. This supersedes the unimplemented Missing Number Windows concept, not the shipped three activities. The supplementary activity remains design-only in this checkpoint; no new route, progress key, runtime changes or publication is claimed.

Direct browser reference: Wordwall Match up, https://wordwall.net/resource/18033348/match-up-colors . Played native full-screen board; dragged the white picture tile to the White row, visibly swapped the blue tile, and submitted. The placed White pair received a local green check while incorrect pairs received local crosses. Large content, same-size tiles, quiet background, a small instruction and minimal controls are the relevant layout reference. Actual example validates on Submit; do not falsely call all Wordwall templates immediate-validation games. For this project's first-learning mode, explicit local retry can deliberately differ.

Academoo reference: Counting with Ten Frames set c2c0472c-4649-4879-8832-9fa9730a60ac in Track Builder level1 (https://www.academoo.com/play/rail-quest/play?setId=c2c0472c-4649-4879-8832-9fa9730a60ac&levelId=rail-quest-v1). Opened real game, dismissed instructions, chose Straight Track to see question. Large ten-frame image and four large answer panels; tried wrong9 for a ten-dot picture, observed mistake count increment and return to board. This narrow observation is not a review of every Academoo game or proof of its full correct-answer timing.

Revised concrete direction: two plain, separately selectable boards in one supplementary activity. Match numbers to words with two or three pairs per board; missing item board shows a short numeral/word row with one empty slot and shuffled choices. Start11/12 with explicit model/help, optional10 review later. Use the same neutral tile shape/color across answers, original quiet background and local approved fonts, numeral/word art and Higgs. Short lift/drag/snap/contact sound at the actual slot; retry return is local, success remains visible; no extra latch, character reveal or additional celebration action. Keep writing/reading glyphs large; no time pressure. Mechanics/layout reference is explicit; original art/content remain the project's.

Skill roles: frontend-design for restrained visual hierarchy and scale; interaction-design for direct touch/drag, local feedback, retry and reduced motion. Do not reopen app framework selection for visual revisions to the existing lesson. No new engine or provider is authorized/needed by this correction. The requested new game's stack choice was not answered in the preceding proposal, so do not invent an approval or claim this game has been built.


Subsequent explicit user approval: build the corrected direct boards and create Higgs number voice with exactly one bounce/flash on the read asset. Implementation and gates are tracked separately in docs/game-plans/unit5-number-boards/PLAN.md; this expands Lesson4 with two supplemental routes without changing the original three game flows.
