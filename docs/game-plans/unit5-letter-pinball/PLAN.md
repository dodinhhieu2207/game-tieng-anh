# Letter Play Park — Unit5 Lesson5
Status:130fe8e gameplay published; original vocabulary artwork upgrade in progress after user correction. Stack approved by user "vay lam di" after Planck.js + Canvas2D proposal.
## Curriculum evidence
Printed42 / PDF43 verified visually in local supplied classbook. SHA2565b378bb56e7f3ff53341627e3fa4e06218ff1b546a0bb0ae18b79723c9e78100. Targets Nn nose/neck; Oo orange/octopus. Book image vocabulary crops, not generated substitutes. Local evidence only; whole PDF will not be published.
## Design
One large toy mechanism as main surface. Coral#EE6A48, navy#153F60, turquoise#37B9B2, ivory#FFF4D8, golden#FFC34D. Nunito UI, Baloo2 titles; glyph shape distinct from decorative lettering. Calm shell, no stacked admin panels. Learning action inside the scene, progress as a lit collection strip.
Present: choose letter; hear name and each word; four pictures, native speech glow; no mastery claims. Pinball: hear word -> choose letter lane -> release plunger -> physical route -> actual arrival -> feedback -> manually Next. Wrong route returns ball, no star. Early supported picture cue vs later listening only, uppercase/lowercase variation; curriculum old M optional later. Switch: listen -> picture/letter choices on rail -> tap matching target, no time pressure.
## Tool roles
Planck1.5.1 MIT local runtime: true dynamic ball/collision/hinged spinner, route gates. Canvas2D renders raster kit; HTML overlay accessible glyphs/controls, no framework replacement. Built-in imagegen creates actual background and full-pose sheets. Pillow only slices/exports generated sources and supplied book crops, never invents replacement art. Local approved HiggsV3/Belinda generates whole takes and aligned words; phoneme clips require separate review, ASR does not certify IPA. Existing shared emotes/SFX retained. Skills read: frontend-design, interaction-design, imagegen. Rive/PlayCanvas reference research only; not integrated.
## Planned routes
unit5/lesson5: meet-no / u5nomeet; letter-pinball / u5nopinball; letter-switch / u5noswitch. No old keys changed.
## Checkpoints
- [x] Curriculum visually verified, stack recorded.
- [x] Three original scenes, mechanical/UI atlases, six native robot poses and900ms GIF, glyph PNGs, book crops, six original foley and playable catalogue.
- [x] Twelve native Higgs/Belinda whole takes; ASR and acoustic word alignment PASS. First-sound practice explicitly uses full nose/orange words; isolated phonemes are not claimed/borrowed.
- [x] Native browser full pinball route/return and present played; first movement inspected before later polish. Curved rails replaced sharp corners that trapped the first trial ball.
- [x] Three modes / five widths. Native8round pinball, wrong reverse travel, muted supported play, pointer pull/touch tap/fullscreen, media failure recovery, reduced motion and cleanup PASS. Keyboard uses native labelled buttons; full keyboard-only sequence not yet independently measured.
- [x] Latest130fe8e public:73 production files exact; full native replay and edge checks PASS after final listening/immutable-result guards.

## Implementation observations
- Planck dynamic ball has collision fixtures, hinged six-spoke spinner and revolute motor/limited flipper. A bounded guide force keeps the chosen channel reliable; launch power changes initial velocity, never answer correctness. Rails use sampled Catmull-Rom curves and continuous offsets. Native metrics recorded nonzero contacts, arrival and actual spinner/flipper rotation.9second stuck-ball recovery is neutral, no award. Wrong selection travels back through the same physical route, then reopens listening.
- Early4rounds show book picture; later4 default to independent listening and lowercase targets. Show picture or any wrong try marks the result assisted; mute explicitly uses picture support. No timing score, no AI pronunciation grading.
- Native pull originally triggered browser image dragging; fixed with draggable=false and pointerdown preventDefault. Removed a stale synthetic-click suppression flag that swallowed a later launch after mute. A paused/hidden/left scene cancels voice, physics/rAF, sounds, callbacks and capture.
- Actual browser review found collection lamps updated only on Next; lamps now update on actual accepted arrival. Bell vibration and paired SFX occur on the result, without duplicate shared emote tone.
- Layout review removed a sentence/sound-control overlap at320px; present has a dedicated taller mobile composition. Separate generated carriage UI replaces CSS-only picture boxes in Switch.
- Native reports: native/result.json and native/edges.json.12audio clips automated transcript/alignment PASS; not independent human phonetic certification or child learning efficacy. Whole source book remains local; no full PDF or full-page crop staged.

Existing-route regression: tests/shared-emotes.cjs PASS after adding the new runtime/routes (Number Match, Unit2 Egg Count, Unit4 textbook Story, shared speech-neutral protocol, five widths and original emote catalogue). No old gameplay source changed.

## Public core verification —11853c0
GitHub Pages run48453005113 completed success.70 production files byte-match. Public full native gameplay PASS: eight pinball launches plus wrong reverse travel, eight Switch matches/final, all4present words, actual sentence glow,5widths, reduced motion, SPA disposal. Edge PASS: touch tap, pointer pull, fullscreen, mute/assisted resume, actual failed-media recovery, native keyboard Enter/Space, all catalogue image decodes. No new microphone/Cloudflare requests or AI pronunciation claims.

## Cover polish checkpoint
Public menu review found the first Meet/Switch thumbnails too empty. Exported2:1 cover-v2.webp with actual letter/book/object assets in each; cache-safe new paths. Runtime code is byte-identical to11853c0 after substituting /cover.webp with /cover-v2.webp; no learning/physics behavior changed in this polish. Latest cover/public asset verification pending.

Listening integrity checkpoint: hide the printed answer during quiz listening (presentation and accepted-answer replay retain native word glow). Hear again after a resolved answer now replays without reopening the launch/choice gate, preventing repeated awards for the same round. This was found in final source review and gets native replay regression before final publication.

Accepted-round integrity: immutable per-round launch/pick guards and resume restore prevent duplicate credit. Native tests now explicitly replay Hear again after a correct round and mute/resume an accepted round; count remains1 and launch stays disabled. Later listening captions show Listen… until the answer is accepted. Native final guards/replay/5width checks PASS; latest public verification pending.

## Final public checkpoint —130fe8e
GitHub Pages run48454376421 completed success. public/files.json:73 production files byte-match. public/result.json: all8pinball rounds plus reverse wrong route, all8Switch matches/final,4present words, sentence currentTime glow,5viewport widths, reduced motion and SPA cleanup PASS. Hear-again regression keeps the accepted round resolved and its result count unchanged. Later quiz listening hides the printed answer. public/edges.json: touch, pointer pull, fullscreen, accepted-round pause/resume, muted supported play, failed media recovery, native keyboard Enter/Space and catalogue decode PASS. No page errors or missing resources in full gameplay replay.
The user browser has the latest lesson menu and native asset catalogue open. Complete6pose GIF, images/book crops, generated UI/mechanism sources and all12whole Higgs takes retained. First sounds are modelled in full words nose/orange; no isolated phoneme approval or child-learning efficacy claim. Previous pending statements above describe earlier checkpoints, superseded by this final public check.
Unrelated Unit4 bench source edits and its two worktree cache tags were preserved unstaged. Old units, existing progress and voice/evaluator providers were not rewritten.

## Original vocabulary artwork correction —2026-12-10
User asks why no original vocabulary asset kit was made. Current direction supersedes the earlier book-crop decision: create new nose/neck portraits of one original consistent girl, whole orange fruit and complete eight-armed octopus, matching the tactile arcade kit. Book remains verified curriculum reference only. Preserve previous crops/history, approved Higgs audio, mechanics, progress and engines. New vocab-v2 paths and cover-v3 paths prevent stale images; replace vocabulary in all three activities, covers and catalogue. Inspect pointing locations, anatomy, eight arms, alpha/edges and small-display legibility before publishing.

Original-art local checkpoint: four original transparent sprites exported and visually reviewed (same girl, fingertip at nose and bare neck; whole orange; eight connected octopus arms). All three runtime activities, latest cover-v3 and catalogue use vocab-v2. Current native gameplay replay PASS across 8 pinball rounds, wrong return, 8 Switch rounds, all four presentation words and five widths (320/390/768/1024/1366). Touch/pull/fullscreen/keyboard/media-failure and accepted-round integrity edge checks PASS. Asset integrity PASS:87 catalogued files,4 original sprites,12 unchanged whole Higgs recordings. Public deployment verification pending.
