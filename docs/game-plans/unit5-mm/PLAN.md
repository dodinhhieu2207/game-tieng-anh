# Unit 5 Lesson 3 — Mm Mango Adventure

Status: original gameplay released; same-voice M name/sound repair in verification, 2026-12-03. User approved the four-part proposal. Stack delegated/selected: existing vendored Phaser3 scene/sprite/tween/input, HTML learning text/semantic controls, registered original GIF/atlas poses; no new engine import. Frontend publication remains existing GitHub origin/main/Pages. Approved roles preserved.

## Games and state flow

| route / progress key | Own world | Main interaction | Completion evidence |
|---|---|---|---|
| meet-mm / u5mmmeet | warm orchard cottage | tap M/m, man and mango; hear token + full model | three introductions actually heard; exposure only |
| surprise-windows / u5mmsurprise | teal/coral treehouse windows | identify M or m, open/reveal, pause, show word, say/hear | six reveals/letter choices; teacher say confirmation separate |
| mr-mix-up / u5mmmix | blue/gold inspection cart | open parcel, hear grounded question, Yes/No | six balanced meaningful decisions + whole model; mistakes assisted |
| picnic-helpers / u5mmpicnic | peach/green picnic garden | inspect/select/answer to deliver fruit or toy | six balanced decisions + causal receiving/use/feeling action |

Scope order: complete Meet Mm and Surprise Windows as playable vertical slice, then integrate Mix-Up/Picnic. No drag-only progression. Class speaking first: children speak before teacher confirms; microphone, if integrated, must use the real shared adapter and supported exact vocabulary; never fake AI for unsupported new nouns.

## Art / motion contract

Palette: ink#173f65, mango#ffbd36, leaf#4fa57b, aqua#73d4d8, coral#ef9271, parchment#fff8df. Nunito UI / Baloo2 titles / Outfit learning glyphs. Four bright edge-detailed scenes with quiet central60% and empty uppercaption area. Viewport-relative layout keeps actors large on portrait screens. Fullbody man warmshirt/tealoveralls identity; matching native wave/walk/receive-mango pose sheets; exact contact points and constant foot anchor. Separate tactile UI skin per world, blank surfaces for native text. Letter M/m badges plus exact outline SVG words. Own source prompts, alpha and hashes retained.

Motion beats: input response immediate; deliberate door opening/reveal; settle before question; wait for learner; confirmation at action point; actual audio ended; keep next under teacher control. Camera follows relevant action gently, reduced motion has matching still. GIF proof and Phaser atlas come from the same registered native poses. SFX uses existing licensed finite CC0 clips mapped to authored contact frames, duck/stop around Higgs.

## Repo and skill roles

- Phaser3: actual runtime scene, sprite animation, camera/input and tween motion. Existing native media adapter preserves voice/capture ownership.
- frontend-design and interaction-design: compact HUD, first-time supports, contextual controls, progressive hints and response/error states.
- imagegen: actual raster backgrounds/pose/UI/letter/cover sources. Native export scripts: crop/register/encode GIF + atlases and exact-font word SVGs.
- design-critique: actual browser scene/pose/contact/gesture review before widening. Penpot/OpenToonz/Rive/Theatre/Rex/Pixi/GSAP/Howler/Hexi remain the documented toolkit; only actual used roles may be claimed. See ../../GAME_DESIGN_TOOLKIT.md.

## Bounded speaking extension design

Existing synchronous Worker endpoint, unchanged18s inference/20s client/8s recording/90-per-minute limiter. Expected per-class load remains existing deployment; this adds finite vocabulary, no service migration/capacity change. Add mm-word, mm-name and mm-yes-no over exactly man/mango/pencil/notebook/robot/plane. Validated picture/question define truth; initial ASR context contains all six words, never the correct answer. No database or persistent audio/transcript/child identifiers. Existing CORS origin allowlist, MIME/size bounds and rate limiter remain authorization/security boundaries. Invalid type/target returns existing400 codes; inference/timeout remains502/504; UNCLEAR never earns score or counts as pronunciation failure. Retried stateless inference cannot double progress because client owner/epoch and per-round completion gate remain authoritative. Recording/late callbacks are cancelled on leave/mute/hidden. Operator diagnostics remain existing status/error codes and native Worker metrics, no new child logging. Test deterministic noun/full-sentence/polarity cases, request validation/uncertainty and legacy suite; live service tests use finite approved audio and are not child accuracy tests.

- [x] User approval/delegated approach, lesson targets, routes and preserved scope recorded.
- [x] Four native art kits, registered original motion + matching GIF/atlas/still, editable learning-word assets and catalogue.
- [x] Higgs words/questions/full answers and exact transcript/alignment/hash QA; isolated sound reviewed separately.
- [x] Native full flows, no score from listening alone, equal correct No feedback, progressive help, cancel/mute/reduced motion.
- [x] Mouse/touch/keyboard, five widths, readable nonoverlapping scene/text, own lifecycle and common progress/learner boundaries.
- [x] Scoped commit/push, public integrity and actual public scene/media checks. Report learning/human phonetic limits truthfully.


## Implemented release behaviour

- Curriculum source: Family and Friends Starter classbook, first edition p38 Lesson Three, Mm/man/mango, confirmed from the original scan https://fliphtml5.com/ianft/fovj/family-and-friends-starter-class-book-1/ . Existing Unit2 vocabulary checked: pencil/notebook, not the initially proposed pen/bag. Existing Unit3 robot/plane and Unit4 mum are explicitly review. Only Unit5 Lesson3 is newly available; Lessons4–6 stay locked and Letter Land stays A–L.
- Runtime: actual existing vendored Phaser3.90.0 with Canvas renderer, scene/background/sprite input, authored frame animation, Arcade gravity/contact in Meet Mm, camera focus and wheel/flight tweens. Native HTML text/buttons provide semantic keyboard/touch equivalents. No new engine/editor is claimed. Native generated backgrounds are different for all four games, with own surfaces/covers. Sources, prompts, export code and exact font word SVGs are retained.
- Nine matching GIF/atlas motions: five new sequences (wave, walk, mango receive/eat, shutters, parcel) and four unchanged approved Ben/Mia sad/happy sequences. Fixed 400×560 man anchor(200,536), approved child anchor(200,508). Eat contact metadata points to native frame f2 fruit center(214,272), size86×74; runtime flight uses those coordinates. Cart wheel centers are the actual prop axle mounts, not arbitrary floor dots. Children receive their toy in a nearby basket; empty hands are not presented as holding it.
- Meet: native Higgs letter-name audio plus a distinct same-reference Higgs /m/ take, then words/full models. Exposures counted only after native ended; presentation completion is listening participation, not an assessment of remembering/reading. Gravity fruit contact has a bounded sound cue. Canvas main-picture inputs have semantic button alternatives.
- Surprise: six reveals, first man/mango supported in Learn together; later no answer audio/word until requested or after the teacher confirms the speaking turn. New independent turns show only “What is it?”; Mum uses the sharp approved existing portrait and original “This is my mum” recording. Closed stage contains only the portal sprite, preventing early-picture leaks. Teacher confirmation is separate from AI, and no microphone result is fabricated for Mum.
- Mix-Up: six nouns, exactly3 Yes and3 No, shuffled; both receive the same positive reaction. Original new parcel motion opens then a separate foreground lip keeps the item inside the box. Whole answer ended, and correction model ended for No, precede storing the result. Wrong choice stays retry; hearing the model is not a correct decision.
- Picnic: six missions, three positive and three negative candidate questions. A correct No is acknowledged, then the actual required object must be selected before delivery. Wrong item stays in the rack. Registered mango flight meets the native holding pose; child toys go into the basket before the happy poses. Happy-ending voice failure offers retry before completion. Final outcome still requires six real deliveries.
- Higgs:33 finite actual recordings with exact automatic transcript/acoustic alignment/hash QA; approved Belinda/original pitch. Caption words follow audio.currentTime, not proportional timers. Correction: the initial external /m/ reference violated the all-Higgs rule. It is retired into the audit archive; current name and sound are both generated with the same Higgs/Belinda reference as the lexical clips. Neither automatic transcript QA nor source identification is an independent human phonetic review.
- Texture/font loading has a visible retry state. Voice loads on action and actual errors cannot award exposure/results. No silent substitution for unavailable audio. Source SFX: existing bounded Kenney CC0 samples; event cues await owned playback, no decorative sounds during recording. Optional existing music ducks under voice and stops on recording/mute/hidden/leave.
- Lifecycle review fixed a zero-width observer event during offscreen capture and ignored sub-layout rounding; real orientation/size changes pause and replay only unfinished rounds. Interrupted walking never calls a destroyed animation. Epoch ownership prevents interrupted phoneme/word callbacks from restoring an old phase. Reduced motion uses matched stills and native audio gates.

## Evidence and limits

Asset audit:212 hashes, exact native frame/atlas equality, all9 GIF timings match metadata, true-alpha props/letters and all33 automatic voice transcript/alignment checks. Shared backend regression:828 Mm cases,419 old toy cases,648 feelings cases, family yes/no and capture adapter tests pass with mocked inference (contract evidence, not child speech evidence).

Existing Worker deployed in place as ba18c3cb-3d20-428d-93e6-967f85150f0d; no hosting migration. Five finite Higgs probes exercised real inference: man word, full mango model, Yes/No correct, opposite polarity rejected. Native microphone UI was also checked against the real endpoint with three approved Higgs fixtures substituted for fake-device bytes: unsupported single-word answer did not score, reversed full answer did not score, correct full answer was recognized. Reports retain only public finite fixture results; no child recording/transcript is saved. UI recognition is transcript/grammar matching, not phoneme grading. Child accuracy, classroom effectiveness, independent phonetic review and lasting learning outcomes remain NOT_MEASURED.

Visual review inspected the browser scenes and native authored contact poses: corrected missing CSS asset base URLs, removed opaque/low-resolution Mum thumbnail, registered box lip and wheels, and retained large portrait actors. Evidence includes actual four full flows, five widths (320/390/768/1024/1366), touch/keyboard, cancellation/audio failure/reduced motion, real speech endpoint and native gameplay video. Final gate results are in evidence/result.json, edges/result.json, speaking/result.json, live-worker.json and public release reports. A technical PASS is not classroom learning acceptance.

Local release gates PASS: four native full flows, 20 viewport/route scenes, zero page errors/missing resources; native audio-failure/retry, touch, keyboard, real resize, cancelled walk/phoneme, actual-clock word light and music duck/recovery; three real native recorder UI inferences. See the JSON reports. Public verification is the remaining release gate.

Export guard: capital-m.svg and small-m.svg use case-distinct full filenames to prevent Windows case-insensitive filename collision. Their M/m titles and different glyph paths are audited. Runtime original letter PNG/WebP pair was already distinct.

Post-delivery speaking review: the earlier No remains the scored original decision. After the correct object is delivered, the optional speaking prompt and replay explicitly ask a new question about that visible delivered object, with Yes,it is. This prevents an old negative answer from being graded against a scene that now shows the correct mango/toy. Native recorder target is the delivered object on both sides. Mr Mix-Up keeps balanced Yes/No speaking over the unchanged visible object.

The previous question/No caption is cleared when the new delivery starts; it is not left over the newly delivered object. The whole earlier answer has already ended and its original decision is preserved.


## Final public release gate — PASS

Runtime release b201235801d4590f1c98b1eb1d95ac091f723a37 successfully built/deployed by GitHub Pages run47017614581. All149 required public runtime/media files match that exact committed byte content. Final public native run passes all four complete flows (3 introductions,6 windows,6 Mix-Up decisions,6 picnic deliveries), all20 route/viewport cases, native interruption cleanup/reduced motion and zero page errors/missing runtime assets. Dedicated public six-round picnic review additionally verifies original3 No decisions stay recorded, old captions clear in transit, optional new question/replay/AI target match the delivered object. Earlier public edges and three real native recorder inferences remain applicable to their unchanged paths; current source/file equivalence is explicit in public-files.json. Existing Lesson1/2 scene/model smoke also passes.

Final reports: public/result.json, public-files.json, picnic-speaking-review-public.json, edges-public/result.json, speaking-public/result.json, live-worker.json, asset-audit.json and prior-lesson-smoke.json. native-motion-review.webm/json is a12-second visual excerpt from the final public native run (no audio track; audio gates have their separate evidence). All original assets/GIF/voice/source files, plans/tests and delivery reports are scoped to this lesson. Unrelated dirty Unit4 files and local index bench queries remain outside the commits. No outstanding implementation/release work remains in this approved scope. Child learning/recognition accuracy and independent human phonetic acceptance remain NOT_MEASURED.


## Voice consistency correction — 2026-12-03

User reported the M name /m/ sequence sounded like different readers and reminded us of the existing convention. Root cause: initial name used Higgs/Belinda but sound was an external Peter Isotalo reference. This was an implementation error against RULES.md219; phonetic source attribution did not authorize a voice-provider exception. engineering:debug used to trace both concrete URLs/provenance and repair only this pair. No stack/provider choice is re-opened.

New name seed22420 and sustained nasal seed22421 both use the exact Unit3 Belinda reference hash already used by Unit5 vocabulary, Higgs V3 cached weights, original pitch and identical loudness processing. Whole takes retained; no audio looping, pitch shifting or other speaker. Name ASR M corroborated and single-word glow uses measured native voiced extent. Nasal technical signal review found sustained low-band energy throughout the voiced take with no measured vowel-like rise; this is not independent human phonetic certification. Raw takes, source/reference hashes, analysis and registration retained in audio/voice-repair. All32 other lexical clips unchanged. External recording/license retained only under retired-external and removed from runtime and catalogue playback. Active sound has its own new filename; both metadata URLs and runtime are cache-busted. Same-reference provenance is a regression gate for both name and sound.

Voice repair local gates PASS: actual name→sound native media end sequencing, identical Higgs reference for both and bank, Sound-only replay, phoneme failure/retry with no false exposure, interrupt cancellation, five viewport widths and catalogue never loading the retired speaker. Asset/hash audit passes226 files and all32 other lexical recordings unchanged. Public voice repair verification pending. Phonics teaching reference consulted for the continuous-sound/no-added-vowel design check: https://fcrr.org/sites/g/files/upcbnu2836/files/media/projects/essentials-for-reading-success/reading-components/Phonics%20Resources.pdf . This did not authorize external voice playback or provide human phonetic approval of the new take.
