# Current harness: reusable skills + S0 reorientation

2026-12-16. **Goal: improve S2's first generated plan and first execution.**
Ordinary skills handle routine manipulation; S0 handles object rotation relative
to the palm during a maintained grasp, including coordinated wrist motion.

**Observe → retrieve experience → compose skills and keypoints → densify and
check → freeze → execute once → record and improve future experience.**

## What does what

| Component | Responsibility |
| --- | --- |
| **S2 agent** | Understand the task, select skills, and generate scene-grounded targets and timed wrist/object keypoints. |
| **Reusable skills** | Parameterized logic with entry conditions, contact strategy and observable completion. Ordinary skills cover grasp, carry, fixed-grasp wrist rotation, contact work and release. |
| **Generator / densifier** | Expand keypoints into paired wrist/object references, preserving timing, axes, pivots and entry/future context. |
| **C and I checks** | Check collisions/clearance and arm reachability on the generated motion. These checks do not certify task success. |
| **S0 controller** | Execute the in-hand interval with coordinated wrist motion and settling. One paired reference controls it; ordinary skills must not issue competing wrist commands. |
| **F predictor** | Predict feasibility of the S0 interval from measured entry state, object geometry and paired references. Ordinary skills have no F score. Held-entry F remains unvalidated. |
| **Runner** | Execute the frozen program, check stage conditions, and preserve actual motion, timing, videos and outcomes. |
| **Compact experience** | Supply conditional construction rules and measured failure cases before generation. Improve subsequent plans and shared skills. |

## Keypoints can change position and orientation together

The planning contract is a timed **wrist pose + object pose**, with skill/contact
intent. Both position and orientation can change between keypoints. Densify them
together; do not force translation and in-hand rotation into separate stages.

Route by **object-to-palm rotation**, not by world rotation or an action word:

- Relative orientation stays fixed: ordinary skills can translate and rotate
  the held object together with the wrist.
- Relative orientation changes while grasp is retained: use S0, allowing the
  wrist to translate and rotate during the same interval.

Example: after pickup, move the hammer 20 cm while rolling it 90° around its
handle within the grasp. Two endpoint keypoints can describe this interval.
The [hammer comparison](reports/dashboard/hammer_overlap_20261216/index.html)
demonstrated feasibility in one configuration, not universal reliability.
This is the agreed generation contract; legacy generators still need an
implementation audit.

## What we keep

Keep motion planning, IK, ordinary skills, paired trajectory generation, frozen
S0 and its documented physics, geometry checks, experience and recorded evidence.
The five action labels **strike, press, shake, turn, lever** remain intent and
generation vocabulary. The existing `turn` rotates wrist and object together;
it does not itself request in-hand rotation.

Keep legacy full-reference S0 code and trained F for their original domain;
cropping old F inputs does not validate held-entry prediction. No target-task
rehearsal or hidden rollout selects the first answer. Preserve first results;
label subsequent development separately. Tracking, requested physical effect
and task completion remain distinct measurements.

## Current implementation boundary

Ordinary routing and a 17-skill library exist. Continuous **ordinary → S0 →
ordinary handoff**, held-entry F validation and unified hybrid first-attempt
accounting remain unfinished. Ordinary skills still need physical validation
in the current setup. Mixed plans requiring the handoff report it as unsupported.

Use [PROCEDURE.md](PROCEDURE.md) for calls and execution rules,
the [skill library](dexharness/cap/skills/library.json) for contracts,
the [predictor contract](outputs/harness_round/s0skill/tracknet/model/CURRENT_S0_CONTRACT.md)
for F's status, and the [development plan](outputs/harness_round/s0skill/tracknet/docs/ZERO_SHOT_EXECUTION_PLAN.md)
for remaining work. [s0/README.md](../s0/README.md) identifies S0 and its setup.
This documentation update changes no controller or benchmark and restarts no collection.
