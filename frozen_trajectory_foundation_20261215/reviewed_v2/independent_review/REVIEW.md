# Independent targeted review: foundation_v2

Verdict: **acceptable as a source-only fixed-row admission foundation within the stated private host boundary**. No blocker remains in the targeted v1-to-v2 revision or the exercised adjacent boundaries. This does not approve installation, authenticate a producer, establish native collision fidelity, or make a practical following-stage capability available.

The reviewed stage is `/tmp/frozen_trajectory_admission_20261215/foundation_v2`. Manifest SHA256: `730bf0af9699e356169e5a17031864a5ae0e7eac5b18fd1b1270a11fc5b94762`. Revision patch SHA256: `b4e22f756f4cad8fd7e5391331bcf8e35ffcdfda099ce163231614f19ec17637`. The manifest and all 21 listed file hashes matched; `input_hashes.json` records them. Candidate contracts and planner bytes match the previously reviewed v1 exactly. Only API production code changed relative to v1.

## V1 findings resolved

1. **Receipt mutation and full-start/atlas divergence:** admission now reconstructs an independent receipt and retains its expected digest and the issued trajectory digest in `_AdmittedMotion`. The execution guard rehashes the snapshot, verifies both issued digest and complete trajectory equality, and gives the atlas the issued trajectory. Repeating the original current-hand-command change followed by caller-receipt mutation does not clear the full-start refusal. Repeating caller palm-row mutation leaves the accepted issued rows intact and sends the exact issued object to the atlas. Targeted author regressions also independently reran and refuse internal snapshot corruption and issued start-field mutation omitted by ordinary `trajectory_digest`.

2. **Active-skill bypass:** admitted membership is checked at the shared executor boundary regardless of `own`. The guard explicitly refuses an active skill. Both the original changed-state/context case and the unchanged-state variant refuse before atlas/execute dispatch. Ordinary `_envelope_own` is restored to r16.

3. **Late unknown budget:** fixed execution requires a valid current `TaskContext` with enough ticks and propagates provider failure. Error, `None`, wrong type and insufficient-budget cases refuse before dispatch. The independent original late-provider-error action now returns the provider error. This restriction applies only to admitted plans; the baseline's permissive ordinary behavior on budget-provider failure is unchanged, not silently treated as fixed-plan authorization.

## Ordinary behavior and retention

The non-admitted executor AST is exactly r16 after removing the single fixed-plan branch; `_envelope_own` is exactly r16. Targeted baseline/candidate dispatch checks cover own and skill execution with valid and failed budget providers. These retain the same dispatch behavior. Existing planner/contracts parity evidence remains applicable because their candidate bytes are unchanged; the full 26-test suite was not rerun during this bounded review. Its sealed v2 result reports 26 passing tests, separately from the targeted checks rerun here.

The unconditional v1 payload-copy cost is removed. Outside `_capture_frozen_motion`, `_motion_inputs` is `None`, and ordinary program/check_plan paths return before snapshot copying or planner-settings lookup. The regression rerun confirms zero snapshot-copier calls and no retained frozen payloads in that path. The explicit private capture scope bounds retention to production `PLAN_MEMORY=8`, rejects nesting/active-skill entry and clears its input records on normal or exceptional exit. Independent checks confirm export must occur inside the scope and the exported payload remains independent after cleanup and mutation of the old capture record. This is source/allocation-flow evidence, not a measured native speedup. Copies and full digest/contract checks remain in requested capture/admission/execution, where they preserve the reviewed integrity guarantees.

## Independent adjacent checks

`independent_checks.py` repeats the four original v1 actions through the actual AST-extracted v2 executor. It also checks seven cases for each supported producer origin, for 14 adjacent execution cases: lost recording, invalid retained record, changed expected digest, changed issued digest, changed session context, current-atlas refusal, and exact-budget acceptance followed by one-use refusal. Failure cases do not reach dispatch. Successful exact-budget cases reach only an intercepted sentinel; no adapter method is invoked. Checked-origin execution retains the producer segments and accepted envelope values at the atlas call.

The independent script also verifies capture boundary/cleanup/alias behavior and ordinary AST equivalence. `independent_results.json` records every result. `regression_results.json` records the separately rerun targeted author regressions, including the original actions and additional binding/budget variants. Every reported adapter-call count is zero.

## Remaining authority and integration limits

The foundation remains a private, non-bridge mechanism. Digest equality is integrity, not producer authorization. A future checked loader must independently authenticate the trusted producer and source/model/runtime closure, supply the expected digest, and preserve the explicit capture/export/admission flow. The current frozen-touch source transport does not call this foundation; this review does not infer that it can do so unchanged.

Practical multi-stage use still requires a separately frozen stage sequence, exact boundary state/world, binding and release semantics, and whole-plan budget accounting. Exact tick/time/sensor equality can refuse an uncertain physically reached handoff; it does not establish one. No handoff tolerance, command adjustment, relocation or replanning is authorized by this verdict. Native collision/model fidelity and exhaustive output parity remain untested here.

This review relies on the existing host trust boundary: arbitrary direct mutation/deletion of private issuance/admission dictionaries by host code is not a supported caller operation. The retained admission records have no eviction path. Tested record-value corruption and loss of ordinary recording context fail closed; this review does not claim a capability security boundary against an attacker with arbitrary Python access to the API internals.

## Reproduction and provenance

Commands ran from the repository root with both bytecode safeguards asserted before other imports:

```
PYTHONDONTWRITEBYTECODE=1 FROZEN_ADMISSION_TEST_OUTPUT=/tmp/frozen_admission_independent_review_v2_20261215 .pixi/envs/default/bin/python -B /tmp/frozen_trajectory_admission_20261215/foundation_v2/regression_checks.py
PYTHONDONTWRITEBYTECODE=1 FROZEN_ADMISSION_TEST_OUTPUT=/tmp/frozen_admission_independent_review_v2_20261215 .pixi/envs/default/bin/python -B /tmp/frozen_admission_independent_review_v2_20261215/independent_checks.py
```

Imports are limited to staged pure contracts/errors, NumPy and standard library; API/planner methods are AST-extracted with synthetic providers. All execution probes intercept dispatch before any adapter call. Generic STAGE/manifest/revision/test source was read; no task/private/judged/history/native payload was read. The v1 review/evidence and both sealed stages were not modified. Root was informed of the bounded acceptance and owns any later installation decision. `review_artifact_hashes.json` seals this report and evidence after the stage hashes are rechecked.

Skipped: the broader 26-test rerun, native/model/scene execution, benchmarks, release build/install and live edits. Remaining risk: authenticated loading and a physically valid stage handoff still require separate implementation and review.
