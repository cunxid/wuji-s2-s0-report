# S2 tracking campaign closeout — 2026-12-19

Stopped at the owner's request. All 193 recorded terminal assignments are collected: 186 completed, 7 failed, zero running or queued. Completed means returned, not that every proposal passed review. The host limit allowed three CLI workers plus the operator. GPU fitting and generation used all four GPUs concurrently through the shared allocator; native work retained its two-worker maximum. No automatic goal is active.

The best locked comparison achieved **131/150 (87.33%)** candidate successes against **99/150 (66%)** paired constructor controls: **+21.33 percentage points**, or 32 extra successes. Candidate repetitions were 45/50, 43/50 and 43/50. Two independent measurement implementations agreed on all 300 outcomes and first-failure rows. The empirical 90% target required 135/150; four successes are missing.

Latest development screening achieved **90/100** using MLP7592 over 291 candidates, versus 84/100 for the same model over 97 candidates. Its paired constructor control passed 66/100. This six-method screen is not independent90% validation. Of the+6 versus97, changed choices contributed+2 and unchanged choices+4; execution variability matters.

## How the planner improved

Fresh paired wrist/object trajectories are constructed from current public geometry and the requested object path. Useful approach/contact-frame/motion alternatives were expanded while preserving the object target and terminal hold.

Prior S0 successes and failures train compact ranking models. Features describe object dimensions, relative object/palm position and orientation, gravity and long-axis directions, speed, acceleration, and approach/lift/settle/work/transition/hold context. The best locked selector averages a temporal model score with an MLP trained on 7,592 eligible observations. Scores rank candidates; they are not qualified success probabilities.

All choices are frozen before S0 motion. Actual complete-rollout tracking is measured, both passes and failures are appended, and separately versioned models are fitted for subsequent tests. No historical successful wrist trajectory is replayed into a fresh planner. S0 checkpoint/runtime and success thresholds remain fixed.

The paired result supports the complete generation-and-selection pipeline on this known panel. It does not isolate the causal effect of additional experience volume; some model/data updates regressed.

## Experience format

1. Append-only JSONL evidence ledger: geometry/reference/runtime identity and hashes, execution provenance, tracking labels, errors, failure row/phase, eligibility, and explicit unknown/defect records. There are 22,952 ledger rows; not all are eligible training examples.
2. Training representation:12,092 eligible observations,8,740 passes and3,352 failures,1,765 content/runtime/geometry groups,746 features,24 phase targets. Repeated copies remain identifiable.
3. Planner interface: immutable model weights, feature/runtime schema, policy guidance and a public scoring API. Fresh planners supply current geometry and new candidate references, not operator history or old pose recordings.

Latest 12,092-observation binary/phase models were fitted and independently reviewed for software/numerical correctness. They have no new physical success score. The 87.33% result belongs to the earlier frozen ensemble.

## Limits and saved unfinished work

Success requires all 750 noninitial object-pose rows across 15seconds to stay within 50mm position and 45degrees orientation error and reach the reference end. These are 50 known cases from 42 assets with common seed42; repeated executions are dependent. Tracking does not establish acquisition, retained contact, unseen-object performance or daily50 chore completion.

The fresh 291-winner locked test has 150 candidate and 150 control choices generated, checked and sealed. **No native S0 execution was launched for it before the stop request.** Its outcomes are unknown.

Optional cached-binder source is partial/unapproved. The new claim reporter has identity/timing/source-binding review defects(R1/R2/R3), and the conditional future partition helper has a root-receipt/output-binding defect(D1). Neither is admitted; no physical claims use them. Findings and partial artifacts are preserved.

Evidence (repository-relative source paths):
- Locked result: s2/outputs/harness_round/s0skill/tracknet/gap/trackability_open_20261218_0402/fresh_s2_experience_20261218_190925/review/mean2_claim_v1/report.json
- Development comparison: s2/outputs/harness_round/s0skill/tracknet/gap/trackability_open_20261218_0402/fresh_s2_experience_20261218_190925/review/multibank291_root_comparison_v1/comparison.json
- Sealed experience: s2/outputs/harness_round/s0skill/tracknet/gap/trackability_open_20261218_0402/fresh_s2_experience_20261218_190925/review/multibank291_outcomes_v2/intake_v1/intake_sealed_v1/
- Eligible dataset: s2/outputs/harness_round/s0skill/tracknet/gap/trackability_open_20261218_0402/fresh_s2_experience_20261218_190925/learning/experience12092_dataset_v1/dataset_report.json
- Public ranking API: s2/outputs/harness_round/s0skill/tracknet/gap/trackability_open_20261218_0402/fresh_s2_experience_20261218_190925/learning/mlp291_portable_api_v2/README.md
- Unexecuted test: s2/outputs/harness_round/s0skill/tracknet/gap/trackability_open_20261218_0402/fresh_s2_experience_20261218_190925/generation/locked291_sealed_v1/study_freeze.json
- Shutdown accounting: s2/outputs/harness_round/s0skill/tracknet/gap/trackability_open_20261218_0402/fresh_s2_experience_20261218_190925/reporting/closeout_20261219.json

Historical README files may describe preparation-time status; later dated reviews and this closeout distinguish completed software work from physical validation.
