# Independent source-only review

Verdict: PASS within the stated source-only scope. I found no new blocking defect in the sealed candidate. Root owns installation. This is not a native-runtime correctness, physical success, numerical parity, or overall speed verdict.

The reviewed candidate manifest is `/tmp/offline_prerequisite_efficiency_20261215/manifest.json`, SHA-256 `46abd84f7827dc85c61f52479b6288b205d8f335781b72763d0c1c1ad317fb15`. Its install scope is exactly `refuse/precheck.py`, `runner/tests/test_body_profile_source.py`, and `runner/tests/test_precheck_prerequisites.py`. The only changed production function is `_core`; that was checked independently by AST comparison. I verified every listed candidate, baseline, supplied evidence artifact, unchanged support copy, and generic live dependency against its declared hash. I did not modify the stage or any live file.

The search branch preserves receipt validation, scene-digest comparison, loaded-contact reference validation, and the scorer's explicit-call-over-option selection before its new early answer. Existing profile/source loading, scene/body selection, ownership checks, and body sweep remain upstream. Only look or binder `R == 0` skips `CS.score_rows`. It carries the source receipt and actual refusal; planner/tick/ladder/commit results and unmeasured geometry remain unknown. The existing finally block resets the points zone. Positive, unknown, and exceptional preliminary binder results retain planner dispatch and a fresh post-planner binder answer. Nonsearch uses its original sequence.

Independent checks were written in `independent_check.py`; the supplied seven-test driver was inspected but not rerun. Run command:

```sh
PYTHONDONTWRITEBYTECODE=1 /home/jimmy/workspace/wuji-rl-gmt/.pixi/envs/default/bin/python -B /tmp/precheck_efficiency_review_20261215/independent_check.py
```

Results are in `results.json`:

- 32 source, identity, seal, digest, contact, scene, and sweep failure cases. Receipt/contact failures cannot be hidden by look refusal; binder and planner stay uncalled.
- Five contact declaration and selector cases, including explicit `score_kw.call` precedence, `None` fallback, and passing the distinct `contact_thing` reference rather than the ordinary thing rows.
- Six transitions covering a one-shot binder exception, unknown before planning, post-planner refusal, post-planner failure, and planner exception. Final diagnostics come from the post-planner binder when that path runs.
- Four early-refusal cases covering unknown/disabled look and confirming zero scorer dispatches, absent secondary geometry, and unknown skipped steps.
- 51 exact baseline-output comparisons across search/nonsearch, ordinary/body source modes, positive/unknown prerequisites, and positive/zero/unknown planner results. Nonsearch event order is also equal.
- Actual `binder_rows` and `binder_step` ASTs run with small Python array shims and an evaluator that deliberately overwrites its palm, finger, and frame arguments. Caller arrays remain unchanged. Every `_core` synthetic case also checks unchanged caller inputs and zone cleanup.

The synthetic checks use actual `_core`, `_transport_call`, `_rows`, `first_keypoint`, and `validate_receipt` function ASTs, with synthetic dependencies and an in-memory source receipt. The mutation check also uses the actual binder-row functions. They import no NumPy, planner, simulator, Torch, Warp, or live harness modules and block subprocess execution. The array shims check ownership/copy behavior only; they are not a numerical or native allocator test.

Two boundaries must remain explicit:

1. A definitive binder refusal can now return `C=0` where the original full path would return `C=None` because its planner was unknown. I exercised that difference. It follows the new prerequisite-refusal policy; universal baseline-output parity is not claimed.
2. Existing final look precedence can already return look `C=0` after scene construction or a body sweep fails. I reproduced both cases equally in baseline and candidate. This inherited behavior is separate from the new receipt/contact early-return gate, and the patch should not be described as repairing it.

There is an additional preliminary binder evaluation for potential admissions and unknowns. The post-planner call preserves cache-sensitive diagnostics, but source inspection and these tests cannot establish the cost or state behavior of the selected frozen runtime. The allowed generic provider source shows argument-keyed clip caching and planner state/query resets; it is not evidence that the selected release has identical internals. Whole-workload time and current-runtime numerical behavior remain unknown. The supported efficiency result is a skipped `CS.score_rows` dispatch on a definitive prerequisite refusal, not an absence of all binder-internal IK/planning work.

I read only the stated rules, sealed review artifacts, and listed generic source dependencies; no judged/private files, task contents, attempt/history artifacts, captures, model files, or frozen-release payloads were opened. No scene, model compilation, rollout, candidate replay, native runtime import, or deployment occurred. No forbidden-data slip occurred.

Skipped: supplied-suite rerun, native/runtime parity, physical validation, and performance measurement. Risk: positive/unknown searches do extra binder work; aggregate speed and frozen-runtime cache/state behavior remain unmeasured.
