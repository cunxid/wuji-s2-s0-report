# Executor/search body-identity review

Verdict: no remaining blocker found in the four assigned staged files at the exact hashes in REVIEWED.json. This is source-only approval of the identity/execution wiring, not native qualification or approval of unreviewed integration files. All review artifacts are under this directory; no live/staged author files were edited.

## Found and corrected during review

The initial host-side selector did not establish which body the native policy would track. The pinned `Server._bind_target` selects the closest free body to its anchor unless TRACK_JOINT is explicitly set. `DexApi._bind_grasp` passes only the grasp to `adapter.bind_reference`; the host ObjectEstimate/body_ref does not cross that native selection boundary. A synthetic execution of the actual extracted native method reproduced a closer foreign-body selection and showed that the existing TRACK_JOINT branch chooses the intended joint instead.

Root corrected the integration; producer revision 2 adds the exact public free_joint mapping, seals it into compiled geometry identity, and rejects private/malformed names. The reviewed executor now derives tracked_joint from the frozen source body catalog, passes it to install_provider_config before adapter auto-start, and checks the fresh catalog's same mapping before bind. No frozen native code, physics or policy changed.

I also identified the missing SessionInfo/planning_workspace comparison in the adjacent provider factory. Root added exact lower/upper comparisons. This adjacent change was inspected as a direct caller; the separate scope review owns its complete lifecycle/cleanup review.

## Checked

- `search/observation.body_mesh` requires the same body_ref, local public number, body, file, asset and original observed pose as the sealed catalog. Arbitrary explicit meshes and ambiguous entries fail. Ordinary mode returns without this new body-mode constraint.
- `Context._things` skips both proximity mesh associations only in body mode. `_pre` and save validate explicit/inferred mesh ownership. Save writes body_ref, source snapshot/compiled identity and the envelope receipt computed from the actual saved object rows.
- `zero_shot.frozen_inputs` seals the bundle and public LOOK; the existing complete pass-file enumeration includes bundle.json. New producer/launcher/provider source hashes are added to protocol_tools. Thus the saved selector and source catalog cannot change after freeze without detection.
- The executor rejects mixed calls/ratchet/nonbundle routes in body mode. Before session/provider construction it checks the bundle's frozen catalog identity, mesh asset/file/body and normalized source pose, and recomputes the exact object-sweep receipt.
- Fresh execution takes the current provider snapshot, requires matching compiled geometry/free-joint mapping, compares the original observed body pose at the existing public float32 precision, recomputes sweep containment, and selects exactly one located descriptor by body_ref. A closer foreign object is not selected. The original PointCloud instance reaches `_build_world`, `bind_gate`, `_bind_grasp` and the transport skill; no reconstructed proxy cloud is substituted in this route.
- SAM/depth retries, nearest mesh recovery, mask-part preference and whole/part replacement are bypassed only in body mode. Other mode branches retain their prior behavior.
- Post-result observation filters to the same exact body before reporting geometry relative to start/landing. Missing or duplicate target identity produces an explicit exception result. The result text disclaims retained contact and task success. The legacy held/landed fields remain geometric heuristics, not retention measurements.
- The current `perception_config` direct caller supplies the frozen joint name through the existing TRACK_JOINT option, rejects independent ambient override, and matches the snapshot robot hash and planning workspace to SessionInfo. The native source selects that explicit joint without nearest-body fallback.

## Focused checks

Nine tests passed in `tests.log`. Tests extract actual AST functions/blocks from the reviewed files and execute them with synthetic public geometry/objects and temporary synthetic JSON only. They cover mesh/number/pose rejection, opt-out proximity behavior, save receipt vs actual rows, fresh descriptor identity and model/pose/joint/duplicate/distance failures, mixed/ratchet restriction, frozen payload/source-tool inclusion, exact post-result identity, and the actual native method's explicit-joint selection. The current producer is imported only as a pure helper; its own 18-test suite was not repeated.

Command:
`env PYTHONDONTWRITEBYTECODE=1 /home/jimmy/workspace/wuji-rl-gmt/.pixi/envs/default/bin/python -B /tmp/public_body_executor_review_20261215/test_executor_body.py -v`

No complete executor, model, native server, scene, renderer, policy, IK, candidate, task metadata, judged/private channel, history or attempt data was imported/read/run. Native code was parsed as source and only one extracted pure selector was executed on stand-in arrays. No bytecode cache was created.

## Remaining scope

This review does not replace the producer/provider, source-world/precheck, capture/launch cleanup or complete root integration reviews. Source score-time sweep admission is owned by the consumer author; save and fresh-executor sweep admission are covered here. Robot reach assumes declared finite slide intervals; complete tool/object rotational and interpolated envelopes use the new pure helper. Actual native timing, closure and physical execution parity remain unqualified until a separately authorized labelled generic component run. No task solution or native capability is claimed.
