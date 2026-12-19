# Model-reference row-origin audit

The campaign contains 36 motion episodes in 25 task scenes. 29 episodes in 20 scenes selected a model-assisted plan, but only 9 episodes in 8 scenes executed model-derived future wrist rows.

5 episodes in 4 scenes selected authored references; 2 episodes used ordinary-only plans. The 3 zero-motion launch folders are retained separately. These categories concern selected reference lineage, not whether a model was tried and rejected offline.

Episode categories are disjoint; scene categories can overlap because one task can have both ordinary-only and model-assisted attempts. These are row-origin counts, not causal attribution or successful-model-run counts.

All source hashes and row extents are checked in `analysis.json` and `sources.json`. No physical task-success count is inferred.

## Hybrid acquisition: authored prefix versus learned held suffix

The join belongs to both segments and preserves the supplied initial wrist. The exclusive model count starts on the next row; retimed interpolated rows count as model-derived, not raw generator knots.

| Episode | Authored/shared join | Executed rows | Exclusive model rows | Native boundary |
|---|---:|---:|---:|---|
| t17/native_v2 | 236 | 67 | 0 | invalid_or_forbidden_contact |
| t17/native_v3 | 266 | 430 | 163 | max_travel |
| t17/native_v4 | 266 | 145 | 0 | invalid_or_forbidden_contact |
| t35/native_development_v2 | 286 | 287 | 0 | acquisition_deadline_missed |
| t45/native_v2 | 440 | 0 | 0 | entry_not_established |
| t45/native_v3 | 440 | 232 | 0 | invalid_or_forbidden_contact |
| t46/native_v2 | 268 | 67 | 0 | invalid_or_forbidden_contact |
| t46/native_v3 | 268 | 320 | 51 | executed |
| t47/native_v2 | 238 | 0 | 0 | entry_refused |
| t47/native_v3 | 238 | 392 | 153 | invalid_or_forbidden_contact |
| t47/native_v4 | 238 | 365 | 126 | retention_lost_after_acquisition |

T17 v3 executes 163 exclusive suffix rows; T46 v3 executes all 51; T47 v3/v4 execute 153/126. T35 stops exactly at shared join row286 and executes no exclusively model-generated suffix row. T17 v2/v4, T45 v3 and T46 v2 stop in the authored prefix. T45 v2 and T47 v2 never establish S0 entry. These prefix/entry outcomes are not executed wrist-model failures.

T46's measured acquisition occurred at row160, before its first exclusive model row269. Its successful interval exit supports retained/settled handoff, while the reported small-angle turn tolerance (+9.49° commanded, −2.57° measured) does not establish a nontrivial in-hand turn or whole-task completion.

## All episodes that executed model-derived future rows

| Episode | Reference route | Executed rows | Exclusive model rows | Acquired / retained / turn gate |
|---|---|---:|---:|---|
| t06/native_acquisition_diagnostic_v3 | learned wrist reference | 541 | 540 | false / false / unknown |
| t07/native_acquisition_diagnostic_v3 | learned wrist reference | 86 | 85 | false / false / unknown |
| t14/native_development_v2 | learned wrist reference | 221 | 220 | unknown / true / false |
| t17/native_v3 | learned suffix | 430 | 163 | true / true / unknown |
| t21/native_partial_diagnostic_v3 | learned wrist reference | 255 | 254 | false / false / unknown |
| t23/native_acquisition_diagnostic_v2 | learned wrist reference | 87 | 86 | false / false / unknown |
| t46/native_v3 | learned suffix | 320 | 51 | true / true / true |
| t47/native_v3 | learned suffix | 392 | 153 | true / false / unknown |
| t47/native_v4 | learned suffix | 365 | 126 | true / false / unknown |

The earlier T06, T07, T14, T21 and T23 references contain model-generated wrists from the start, unlike the later hybrid prefixes. Their executed rows therefore test model-conditioned references, while causal blame remains unresolved between reference construction, contact/geometry and S0 control. T42 v4 entered only history/transition context and stopped before reference row0.

Measured model-domain behavior is limited: the four whole-reference acquisition episodes (T06/T07/T21/T23) did not acquire before their guards/deadlines. Four hybrid acquisition episodes reached learned suffix rows; their interval reports say acquired=true, with retained=true in two. T46 is the only one with native phase `executed`, within its narrow small-angle gate. The earlier held T14 interval retained the object but reported a false turn gate and an external-contract stop. None of these facts establishes a whole-task or causal model success.

T16, T24, T25 and T50 selected authored paths. T24's current-model-informed endpoint remains authored dense execution; T25's inherited `model60` label is overridden by explicit `model_output=false`. Their outcomes are not learned-wrist trajectory wins. Object poses and fingers may also be authored even when wrist rows are learned.

The full frozen future remains visible during initialization and handoff, so stopping before a suffix does not imply zero future-context influence. Prefix failures are insufficient either to blame or to exonerate the wrist model causally. This audit measures reference rows executed, not that influence; it does not infer a numeric lookahead boundary. It changes no native outcome, task budget, training label or memory pointer.

Reproduce from the repository root with:

```bash
PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 MKL_NUM_THREADS=2 .pixi/envs/default/bin/python -B -m s2.outputs.harness_round.s0skill.tracknet.runner.night_20261217_0724.operator_analysis.model_attribution_final.analyze
```
