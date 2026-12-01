# Unit 5 Lesson 2 — Feelings at the Park

Status: DELIVERED — four playable activities, scoped GitHub push and public runtime verified at c5a294a, 2026-12-01. Scope is the four-part park lesson approved after the user asked for a less textbook-bound experience. Implement complete assets/voice/UI/interactions for all four parts; preserve Lesson1 and unrelated Unit4 work. Canonical checkout: C:/Users/Admin/Documents/GitHub/game-tieng-anh. Frontend publication to existing origin/main/Pages remains authorized by the ongoing project session.

## Approach and repositories

User's go-ahead delegates the recommended Phaser + GIF approach. Existing vendored Phaser3 owns travel paths, camera choreography and scene effects; native DOM controls preserve readable text, pointer/keyboard access and existing audio/speech/progress ownership. No framework migration. PixiJS/GSAP was the alternative proposed, not selected. Do not mix engines merely to claim a new stack.

Repository research: Penpot (MPL2) for component/state design and SVG/design-token handoff; OpenToonz (Modified BSD plus third-party notices) for frame/timeline preview; Rive, Theatre, RexUI and Pixi filters were reviewed alternatives. Penpot/OpenToonz are not initially installed/connected. Native execution is pending inspection, not claimed. Create actual editable SVG/UI specifications in the repository regardless; do not block core work on a separate hosted account or claim an editor was used if only its approach was consulted. If OpenToonz is used, record version/source/hash and actual render evidence separately.

Skills read/applied: frontend-design (hierarchy/tokens and component states), interaction-design (four state flows/gesture/audio ownership), imagegen (new raster pose sheets and scene/control assets). Design critique occurs against actual scene captures and motion before delivery. No subagents.

## Art direction and source specification

Palette: ink #173f65, sky #e7f6ff, gold #ffd65c, mint #cfeadf, cream #fff8e5, coral #ef9a79. Shared Nunito700/800 UI, Baloo2 titles, approved Outfit learning models. Large bright park clearing, edge furnishings and quiet central actor area; no murky wash. Preserve two approved Lesson1 character identities as reference edits: happy boy (coral pocket T-shirt/navy shorts) and hungry girl (purple T-shirt/coral skirt/teal leggings). Both get all six emotion states, so He’s/She’s must be understood independently of the adjective.

Scene layout: compact task/progress header; collapsed teacher pace settings; one large park stage with two character positions and cause-and-effect props; nearby scene/sentence controls; stable feedback and optional story strip. Mobile keeps scene/actors large and all key controls readable instead of shrinking the entire desktop canvas.

Source inventory:
- New park backdrop with edge depth and separate interactive props (balloon, picnic basket, fountain, sun/breeze/run markers).
- Two registered walking cycles and twelve emotion GIF/final states (reuse the two exact approved actor/state cycles where they match; create ten missing state sequences).
- Authored raster control/frame sheets plus SVG semantic icons and editable UI/component/state design handoff. All buttons/states map to the kit; no baked learning sentence in scenery.
- Lesson/4 activity covers from the same style; not a replacement for the interactive scene kit.
- Voice: all12 complete Higgs sentences already exist and have alignment/hash QA in assets/unit5/lesson1/audio; reuse exact clips, no new voice needed. Reuse existing licensed finite SFX/music, duck under model voice and stop for capture.
- N/A: 3D character assets, new phonemes, handwriting, new ASR provider, permanent recordings and live transcript simulation.

## Four activity flows

| Route / key | Actual task | Completion evidence |
| --- | --- | --- |
| park-explorer / u5parkexplorer | Choose/drag an actor to a scene action. Walk -> causal prop motion -> emotion GIF -> camera focus and full Higgs model. Repeat the same event with the other actor. | Six introduced role/state moments in Learn together (happy/hot/cold for both actors), twelve in Practice; exposure/participation only. Other scenes remain available for extension. |
| park-changes / u5parkchanges | Scrub a before/after comparison, identify the person who changed and choose He’s/She’s to report it. Replay stays available. | Six correct observations with the full model heard; supported turns distinguished. No clock or forced hidden-memory task. |
| park-story-fix / u5parkstoryfix | Listen to a mistaken full narration; replace the incorrect pronoun or emotion chunk, hear hypotheses and the corrected full sentence. | Six actually corrected narrations after full playback; model/hint alone cannot solve. Practice may combine two errors. |
| park-story-maker / u5parkstorymaker | Select scene actions and keep three different moments with both actors; replace/reorder if needed; replay the class's mini-story. Optional speech is a separate practice layer. | Three valid story moments and real full-story narration; speaking recognition counted separately and never inferred from listening. |

State flow: boot/asset retry -> orient -> select/drag -> travel/prop event -> emotion -> full voice/glow -> ready/observation/repair -> next or final replay. Each asynchronous callback has owner/epoch cancellation. No sound overlaps or completion on failed model media. Wrong attempts show warm, nearby feedback without altering the depicted truth to make a rejected answer appear correct.

## Verification and checkpoints

- [x] Scope, existing clip catalogue (all12 complete models), shell/progress and approved character references inspected.
- [x] Design tokens/component SVG and four storyboards completed and self-reviewed.
- [x] All source/derived assets registered with exact prompts/hashes, alpha, anchors and contact timings.
- [x] Four actual playable activities integrated, including accessible comparison/drag alternatives and optional real speech adapter.
- [x] Native browser gameplay, model audio/currentTime glow, wrong/hint/unclear/service failure, cancellation/retry/replay, progress/learner separation, five widths and reduced motion checked.
- [x] Motion captures/contact frames inspected; source asset audit and relevant Lesson1 regressions pass.
- [x] Scoped commit/push, Pages workflow, served hashes and public native route/play checks complete.

Technical validation, generated-model ASR checks, teacher preference and child learning outcomes are separate. Do not label observation/listening as independent speaking, reading, memory mastery or measured educational effectiveness.

## Local implementation checkpoint — 2026-12-01

All four stable routes are playable and Unit5 Lesson2 is unlocked. Lessons3–6 remain planned. New shared controller/CSS and 187 registered source/derived files: 14 six-pose GIFs (12 emotion acts, 2 walks), same-anchor final stills, park, six props plus physical pinwheel rotor/support, six UI surfaces, semantic icons, six covers and three finite scene SFX. Ben happy and Mia hungry reuse the approved original frames. Mia happy settles hands near the chest after waving to avoid an idle hand covering the other face on narrow screens; exact source frame order is recorded.

Actual design review fixes: opaque actor presentation while controls are locked; Before/After names remain visible; no initial selected-answer marker; repair names the person being described so two true sentences cannot be confused; mobile actor spacing/size; plain Outfit learning words; correct spinner rotates blades around a stationary support. Authored pose/GIF sources remain intact. Penpot/OpenToonz were not installed/executed; self-contained editable design.svg and tokens are delivered.

Motion/audio cues: authored walk frame contacts at0/360ms use quiet existing sampled tap; prop event starts after arrival. Balloon lift/release uses bounded cloth foley; breeze rotates the separate rotor while support stays fixed; fountain has a finite stream and licensed water excerpt. Full emotion acting precedes the Higgs model; finite SFX are cancelled before voice. Camera760ms in/580ms out shares the background/actor/prop world. All twelve existing whole Higgs models and their acoustic alignments are unchanged. Audio.ended gates progress; waiting/stalled clears glow until actual playing resumes.

Evidence: evidence/runtime-report.json (four full gameplay flows, actual native GIF changes/word glow, six observed/emotion repairs, three unique story frames,20 viewport/activity combinations, reduced motion, owned-media cleanup); edges/edge-report.json (asset/audio error retry, resize/mute recovery, Practice two-chunk repair, actual recorder with four explicitly simulated service replies, capture release); asset-audit.json (14 GIFs /12 approved clip hashes /187 file hashes). touch-navigation.json covers real touch drag, keyboard comparison, class-mode next and common progress API best-score/learner isolation. Existing tests/unit5-navigation.spec.cjs passed with the new four-locked-lesson expectation, Lesson1 class/back/reload/native touch and three older-unit routes. Old Unit4/other pending work is preserved and excluded from delivery.

Technical/source checks are PASS. Local native recorder UI plus three real existing Worker requests returned INCOMPLETE (hot alone), WRONG_LOGIC (She’s hot for Ben), and CORRECT (He’s hot). Only transport audio bytes were substituted with approved Higgs clips; recognizer replies were not mocked. Public runtime is a separate pending check; this live smoke check does not establish child recognition accuracy. Educational effectiveness and child-specific ASR accuracy remain NOT_MEASURED.

Final touch review: input boxes now follow the body width while full-size artwork overflows with pointer-events:none. Transparent sprite padding can no longer steal a neighbour’s tap. Actual touch test scrolls both source and destination into view before dragging; tap/keyboard alternatives remain available.

Public cold-load review found the sentence plaque could fetch after the first spoken word. Fixed by decoding all six UI surfaces and the activity cover, and loading Outfit/Nunito before Begin becomes available. Runtime media/hash scripts now use unique release queries so previous CDN snapshots cannot be mistaken for the latest revision. First deployment 8e6658f succeeded; final cold-load revision verification follows.

Final scene geometry: all standing props share the actors’ ground line; pinwheel support length follows stage height, with the rotor pivot at its bearing. Fountain arc uses normalized spout/bowl anchors from the generated image. Snapshot props use the same grounded composition; a released balloon is shown aloft.

## Public delivery checkpoint — c5a294a

GitHub main contains the scoped implementation (8e6658f), cold-load readiness fix (c56018e) and grounded prop/stream anchors (c5a294a). Existing concurrent Unit4 source/query changes remain local and were excluded from the commits. Pages run46563168655 completed successfully for exact c5a294abe36681bc82c17127f35f4484154a021e.

- public-files.json:100 served runtime/voice files match exact committed bytes, including the index, unit data, controller/CSS/config, actual GIFs/stills, UI/props/covers/SFX and twelve unchanged complete models.
- evidence-public/runtime-report.json:PASS, all four activities completed via real controls/native Audio.ended; actual GIF frames and currentTime glow;20 activity/viewport layouts across320/390/768/1024/1366; no missing new assets/page exceptions; wrong/hints, editing/replay, reduced motion and owned URL/audio/motion cleanup.
- edges-public/edge-report.json:PASS on the final public revision, including missing media/renderer retry, view/mute recovery, two-chunk Practice repair, real recorder boundaries with four clearly simulated service outcomes and released tracks.
- touch-public/touch-navigation.json:PASS, native touch drag, keyboard comparison, class-mode Next, common best-score and learner isolation.
- live-public/live-report.json:three actual existing Worker responses via native recorder UI:INCOMPLETE for hot alone, WRONG_LOGIC for She’s hot describing Ben, CORRECT for He’s hot. Approved Higgs bytes replaced fake microphone data at transport; responses were real. This smoke check was performed on the first public implementation; the final patches changed asset readiness and scene geometry, not the speech handler/evaluator/Worker. Source hashes and final public recorder edge tests are separate evidence.

First-word plaque was visually rechecked on the public cold-load revision after the preload fix. Standing props and the separate spinning rotor were visually inspected against the actor ground line. Native videos remain local test output; selected public captures and JSON reports are committed. No current activity in the agreed four-part scope is pending. Lessons3–6 are intentionally still planned.

Technical delivery PASS. Child learning effects, independent retention and child-specific recognition accuracy remain NOT_MEASURED; recognition is not a pronunciation score. Penpot/OpenToonz execution is not claimed. Asset prompts/native sources and editable SVG are present in the repository.
