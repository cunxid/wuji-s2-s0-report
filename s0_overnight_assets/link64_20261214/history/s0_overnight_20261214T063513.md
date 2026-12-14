# Overnight S0 harness work

Updated 2026-12-14T06:35:13.941512+00:00. **Active: implementation and new measurements are underway.** The checkpoint stays frozen. Benchmark requirements stay as designed.

## What changed

The retired predictor is no longer active. Search now reports F as **unknown** and uses deterministic clearance and arm checks to order candidates for an actual S0 rehearsal. Unknown does not become a fabricated probability. Historical weights, labels and records are preserved under their original identities.

New data, training and promotion paths require matching checkpoint, source, hand geometry, stepping, command mode and measurement protocol. A model cannot become active unless all acceptance gates pass and a qualification receipt matches its actual artifacts. Fresh Link64 labels go into a separate cohort. The source-family split and final qualification protocol are still being completed before training.

## Measured no-S0 result

The native **empty_hand_02** episode ran **166 recorded control ticks (3.32 seconds)** with zero policy builds, binds, inference calls or reference writes. It used the trained covered hand (21 active cover geometries) and 4 × 5 ms stepping. This is instrumented live runtime derived from r15_link64; it is not an unchanged frozen release.

| Stage | Recorded result | Scope |
|---|---|---|
| Open hand in place | Hand open | No held object, so release/landing remains unknown |
| Hold posture | Targets held | Empty hand; no retention claim |
| Retreat 3 cm | Verified; 0.133 mm endpoint error | One nominal start posture |
| Return reach | Verified; 0.112 mm endpoint error | One return path |

This qualifies the unbound control path and those two small motions. Push, slide, press, grasp, loaded hold, carry and supported placement remain unqualified. Video rendering is next; the native flight record is already retained.

The earlier **empty_hand_01** failed before movement because the new provenance field was rejected by the public wire schema. Closing it exposed a zero-tick recorder defect. Both shared-code defects were fixed and tested; that failed attempt remains preserved.

## Fresh S0 probes

The first frozen batch has **16 ground-start acquisition references**: cube, actual hammer, screwdriver and bulb, each with four carry variants. Four initialized-grasp controls are separate diagnostics. Five sphere references are reserved for untouched qualification. Each reference has one nominal copy; duplicate copies are not counted as robustness evidence.

The first development batch is running under the scene lock; outcomes are pending in this publication. These are acquisition and rigid-carry tests. They do not yet demonstrate in-hand rotation or a task solution. The next batches depend on the measured failure phases.

## Software checks

| Check | Result | What it establishes |
|---|---|---|
| Predictor admission | 7 passed | Stale/missing F is explicit; rehearsal is required |
| Dataset identity and model qualification | 38 passed | Mixed provenance and unqualified promotion are refused |
| Existing shard compatibility | 5/5 passed | Historical read-only data remains usable |
| Scripted backend, skills and wire | 74 passed | Contract/counter/recording behavior, separate from native evidence |

## Current work queue

1. Inspect the fresh S0 acquisition batch and run separate initialized controls where informative.
2. Qualify scripted contact and grasp/placement skills, and publish actual recordings.
3. Generalize synchronized wrist/object motion; measure held reorientation and continuous transitions.
4. Train and calibrate a new F only on fresh, properly split labels; keep it inactive if qualification fails.
5. Run fresh blind planners through continuous task attempts, starting with the real hammer, and independently verify any success.

**No new F has been trained and no current-checkpoint Daily50 task pass is claimed.** The work remains active.

[Machine-readable status and native measurements](s0_overnight.json) · [Accepted implementation plan](s0_harness_plan.html) · [Latest S0 reference videos](s0_latest_tests.html) · [Task board](daily50_trials.html)
