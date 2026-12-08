# Hands-on reference review — 2026-12-08

Scope: user questioned both Lesson3 quality and whether any specific Academoo interaction had actually been studied. This review plays one accessible game through the visible browser, then compares the current Picnic Helpers flow. It does not claim the approach has already been implemented, that all Academoo games have been reviewed, or that classroom learning effectiveness was measured. No Academoo code, artwork or audio was copied.

Method: design-critique skill; visible UI/accessibility state and screenshots through CUA. Anonymous/public question set, no account creation or subscription change. Sound quality/timing was not independently audited in this visual interaction review.

## Actual reference played

- Reference: [Academoo Veggie Factory settings](https://www.academoo.com/play/car-factory?setId=1b3a77fa-8c61-421e-8124-a2ff597d3bce).
- Live route: https://www.academoo.com/play/car-factory/play?setId=1b3a77fa-8c61-421e-8124-a2ff597d3bce .
- Public question set: Match Capital and Lowercase Letters. Defaults used; no paid features tested.
- Question1: match capital A. Deliberately chose f. Mistake counter became1, f dimmed/disabled; after transient feedback a/o/h reopened, question stayed. No veggie interaction was unlocked by that mistake.
- Chose a: correct feedback highlighted the answer, question panel left, ten vegetable choices became available with a tap-or-drag instruction.
- Chose broccoli by tapping: broccoli left the inventory, the car visibly opened its mouth with an anticipatory expression, food moved toward it, car travelled out/returned as a distinct broccoli-themed vehicle. A teacher-controlled Continue action appeared afterwards.
- Continued to Question2, capital B; chose b. Chose corn on the next unlocked turn. Car again reacted and returned as a different corn-themed vehicle. Broccoli/corn were both absent from the remaining eight-item inventory.
- Only these two reward turns were completed. The ten-item ending was not played and must not be described as observed.

Observed interaction loop: learning decision → localized feedback → learner chooses a concrete object → anticipatory character response → object-specific transformation → retained inventory change → teacher-controlled next question. The child has an extra decision after answering; the reward differs with that decision.

## Current Lesson3 directly compared

Browser route: Unit5/Lesson3/meet-mm, then activity menu → picnic-helpers. Meet Mm is a presentation/exposure screen and should not be judged as if it needs an arcade reward after every tap.

Picnic observed round: robot visible, caption “He’s sad”, question “Is this a robot?”. Wrong No kept both answer buttons visually unchanged and showed retry text below the scene. Correct Yes initiated a largely automatic cart/delivery/reaction sequence, followed by Next round and optional speaking. This is a legitimate recognition exercise, but the learner controls less of the physical outcome than in the reference game.

Concrete quality findings:

| Priority | Observation and implication | Required improvement |
|---|---|---|
| P0 | Boy visibly smiling while the scene labels him sad, including after the question and retry wait. This contradicts the emotion language and makes the before/after change hard to understand. | Use the existing correct sad pose/state before asking, then a visibly different happy response after delivery. |
| P1 | Target toy is comparatively small inside a large persistent garden. Academoo switches to a very large question/answer presentation, then returns to its play scene. | Separate question focus from action focus; enlarge the target picture/letter during listening and decisions. |
| P1 | Correct Yes starts an automatic delivery. The current outcome has little learner-controlled variation. | Give the learner a short, meaningful on-scene decision/action after recognition; the outcome must visibly depend on it and stay connected to the taught words. |
| P1 | After delivery, the toy is hard to see inside the basket; the cleared cart and empty-looking basket weaken evidence of a retained result. | Keep delivered objects visibly collected and place them at explicit front/back anchors; make completion readable from the scene. |
| P2 | Wrong-answer feedback mostly appears as text below the scene; the selected answer itself looks unchanged. | Localize gentle feedback on the actual choice/object and guide retry without counting an automatic correction as independent success. Do not blindly import distractor elimination into every learning task. |
| P2 | Much of the reward and scene layout repeats between rounds. | Author a small number of meaningfully different outcome variants, with full poses, matching stills and contact-aligned SFX, rather than just changing the label or adding particles. |

Sad-pose source diagnosis, checked read-only: World.actor defaults to frame0; picnic roundStart creates the role-sad sprite without overriding that default or playing its sequence. The existing ben-sad/frame-06.png clearly shows the intended sad expression. The problem is the selected initial pose, not a need to regenerate the approved character art. Confirm the same state mapping for Mia when fixing it.

## What to apply and retain

Retain Meet Mm as a clear introduction, approved Higgs/reference consistency, word light, full models and the actual Yes/No grammar task. For Picnic, prioritize the emotion mismatch and visibility of learning targets, then the learner-choice/outcome loop and visible accumulation. A right answer may be No and must still receive equal positive feedback.

The reference platform can attach any question set to its vegetable reward. This lesson should keep its own reward choices and language connected to Mm/man/mango and the familiar review nouns, so the reward does not replace the learning task. Preserve first-time support, teacher pacing, touch/keyboard alternatives, reduced motion and owned audio cleanup.

Use the already-approved Phaser + HTML stack if this existing game is upgraded; do not reopen the stack selection or import another engine just to claim inspiration. New motion should use the approved full-pose GIF/atlas convention, with visible causal contact. Actual transformed outcomes need assets/states for their distinct results; backgrounds alone cannot provide that variation.

Status: hands-on reference/comparison completed; findings recorded. No runtime redesign or semantic pose fix is implemented in this review turn. Technical release PASS from earlier reports does not certify this experience against the user's interaction standard.


Follow-up: after this review, the user asked whether the repair was done. The bounded Picnic interaction repair is now implemented and publicly verified at runtime commit dede92f. See PLAN.md / Picnic repair public gate and the public interaction regression report. The earlier no-implementation status above describes the review checkpoint, not the final repair state.
