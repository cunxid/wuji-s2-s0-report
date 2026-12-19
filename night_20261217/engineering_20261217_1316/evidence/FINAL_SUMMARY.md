# Overnight task development — 2026-12-17

The 50 task budgets are closed. There are **no newly completed full tasks** in this campaign. The existing owner acceptances for T01–T03 remain intact. This is bounded development evidence, not a zero-shot benchmark score.

Inspection board: <http://localhost:8640/night_20261217/index.html>. Each task keeps the full frozen skill chain, planned keypoints/3D motion, actual motion when available, and first/latest/best distinctions. A planned illustration is not a physical rollout.

| Evidence | Result |
|---|---:|
| Tasks with recorded native motion | 25 / 50 |
| Unique motion episodes | 36: 29 task-development + 7 diagnostics |
| Additional recorded sessions with fewer than two pose rows | 2 |
| Closed native launch with no retained record | 1 |
| Tasks with acquisition or accepted retained-grasp evidence | 8: 5 S0 + 3 ordinary |
| Newly completed full tasks | 0 |

These counts come from [the public aggregate](report/aggregate_public_final.json). Of the 36 motion episodes, 24 first stopped in ordinary grasping or S0 acquisition. A stop in those stages identifies where to investigate; it does not establish the root cause.

## Results worth retaining

- **T17:** best run lifted the block about 108 mm and recorded about 53.9° palm-relative rotation with retention, then stopped on cumulative travel before insertion. The later timing revision was worse; the best video is retained separately.
- **T50:** an authored reference lifted the ball about 120 mm and recorded about 162.9° palm-relative rotation with retention, then stopped on cumulative travel before bowling. This is partial physical evidence, not a wrist-model win or a completed task.
- **T46:** the hybrid acquisition and learned suffix reached a retained, settled interval exit. Its broad small-angle turn gate does not establish the task's requested reorientation or threaded work.
- **T24:** acquired and retained the shaker, then stopped on cumulative travel. The dispensing action was not reached.
- **T25:** stopped on target contact before the frozen contact phase; feeding was not reached.

The travel diagnoses found no counter reset or double counting. No limit was widened to turn a stopped episode into a success. Future reports expose measured travel by phase so the frozen-reference budget and actual accumulated movement can be compared directly.

## Model decision

Keep **wrist Transformer epoch60**, SHA256 `4e620fa4ff2571a94333804210a4b7a8ed95d0d4a81e0667db7cafb0367f6c07`, with the existing **S0 model39999** and matching covered-hand runtime. The wrist model receives the initial native wrist pose as a boundary condition; it does not select a grasp pose from the object alone.

Two separate five-epoch terminal-hold candidates were trained and evaluated offline. Both remained at **0/30 predicted stationary wrist endings**; the velocity-loss candidate worsened angular drift. Neither was promoted or tested in native task execution. This predicted-wrist metric is distinct from the earlier native object's terminal-rest metric. [Candidate evidence](../../gap/bps_wrist_transformer_20261217/hold_candidate_20261217/final_summary.json).

GPU frame regression passed **120/120** transformed predictions over 30 preserved development goals. This checks XY translation/yaw consistency, not physical tracking or correctness of the initial grasp. Separate unit checks cover native-wrist/palm conversion, including immutable session calibration arrays. [Frame results](operator_analysis/model_frame_regression_v1/result.json).

The [reference row-origin audit](operator_analysis/model_attribution_final/README.md) separates model selection from execution: 29 episodes selected a model-assisted plan, but 9 episodes across 8 scenes executed model-derived future wrist rows. The controller can see future context before reaching those rows, so these counts are not causal attribution or model-success counts.

## Learning and next change

The final shared source boundary is installed with **334 passing focused checks**. Frozen executions now call the existing nonfatal learning intake after finalization. Direct ordinary execution results retain their actual step counts and operation names; operation attribution uses the existing frozen chain with its recorded SHA. Per-phase S0 travel is exposed without changing stop limits, and immutable wrist/palm calibration inputs work without caller-side copies. [Installation and source hashes](runtime/boundary_20261217_1310/installed.json).

Ordinary skill proposals, S0 construction advice and F measurements remain separate. Unreached turns and task effects stay unknown. F remains unqualified for the selected acquisition/held-entry domains; no new F samples are admitted to training by this campaign.

Thirteen preserved episodes produced 12 independently reviewed S0 advisories, 14 separate ordinary proposals and 18 unadmitted F rows. The 12 advisories are now in two immutable packs: object mode `12317e9a` has 11 total lessons; full mode `c4cb1ae4` has six. All 12 new lessons passed exact-scope retrieval and incompatible-mesh checks. The recommended entry is [CURRENT_TRAIN_STEP.md](../../atlas/experience/CURRENT_TRAIN_STEP.md); future attempts explicitly select and pin their matching manifest. Old frozen attempts keep their original packs. [Promotion receipt](experience_control/final_campaign_promotion/receipt.json).

The original intake is preserved. A normalized derivative uses the same trace/phase identity as automatic intake, preventing duplicate aliases. T46's native small-angle metric remains in evidence while its meaningful-turn label stays unknown. None of the 14 ordinary proposals is admitted as a validated reusable skill, and none of the 18 F rows is admitted to training.

The immediate next development target is a reliable **current-geometry acquisition and measured handoff**. Preserve the complete future reference when testing acquisition; assess the wrist model only after recording which model-derived rows and entry conditions were actually reached. Training loss or a loose turn gate cannot substitute for a usable grasp and task effect.

The reserved final task groups underwent development repairs and shared runtime changes. They are not untouched holdouts, and this campaign establishes no independent generalization rate.

## Limits

The limits were 20 minutes per task and under eight minutes per pass, including owned-process cleanup. T25's final documentation exceeded its pass deadline by 143.925 seconds because the operator initially messaged an idle agent without activating it; native cleanup was within the pass limit. The overrun remains recorded.

The local board passed 50 tests, with 4,502 HTTP resources, 51,539 selected reference rows and 36 native video hashes verified at the final task snapshot. Browser visual inspection was unavailable. No hardware test, commit or push was performed.
