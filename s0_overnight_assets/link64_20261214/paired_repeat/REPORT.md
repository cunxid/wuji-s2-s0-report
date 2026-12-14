The 480° paired-profile ceiling was inherited from the retired checkpoint's default static free-air range. It is not a quaternion, densification, fixed-axis, ratchet or axial-feed representation limit. The shared builder already accumulates signed scalar angle across cycles and uses it for feed. This staged change admits repeated explicit paired references, with no new physical-capability claim.

Review scope: six install files, all below `s2/outputs/harness_round/s0skill/tracknet`:

- `motion/scene_turn.py`: explicit `wrist: still|ratchet` declarations may repeat the unchanged 20–120°/2 s stroke. A separate 10,000-row turn-window construction budget permits 99 cycles including pads; this follows the existing working-point helper's resource budget, not a task or physical limit. Default static 1–4 cycles and exact `experimental_free_turn` profiles are unchanged. Phase-keyframe export adds signed `unwrapped_reference_deg` for object, wrist and object relative to wrist, accumulated from the saved dense poses about the correctly transformed axis.
- `motion/test_paired_turn.py`: repeated-turn, feed, frame, continuity, densification, endpoint-alias and parser/resource-bound regressions. Its existing bundle fixture now supplies synthetic source/mesh files for the newly installed provenance capture and asserts the captured hashes.
- `runner/S2_PLAN.md`, `search/S2_SEARCH.md`, `motion/README.md`, `motion/cards.py`: distinguish the default historical range from explicit paired repetition and the separate construction budget. Historical numerical evidence is retained and labelled.

No motion_gen arithmetic, offline densifier, search logic, policy/runtime, physics/release, F model, benchmark limits or execution gate changes are included. Geometry, reach, support, complete expected-world-pose validation, world and palm-relative delivery, contact continuity, same-run rehearsal requirements and tick-budget reporting remain in place. Old completed passes, including the existing NO_PLAN, remain unchanged; any use is only by a fresh future planner after root review/installation.

Caller and limit inventory (line numbers of the captured live base):

| Source | Relevant contract |
|---|---|
| `motion/scene_turn.py:59`, `:115` | Historical 1–4 cycle range was checked before paired parsing; the only scene 480° ceiling. |
| `motion/motion_gen.py:410`, `:426`, `:501`, `:530` | Unwrapped scalar cycle sequence; positive integer cycles; ratchet returns each cycle; signed feed uses cumulative angle. Builder unchanged. |
| `gen/offline_build.py:721` | Densifies adjacent saved object/palm poses with sign-correct normalized quaternion interpolation. It does not reconstruct a whole turn from its endpoints. |
| `motion/working_point_reference.py:21`, `:100` | Separate reference-only helper already has a 10,000-row construction resource bound; no scene admission/execution. Unchanged. |
| `loop/wrist_check.py:119`, `:155` | Delegates the declaration to the single scene parser; reports paired nominal-carrier semantics. No independent angle ceiling. |
| `search/tn.py:1457`, `:1758`, `:1767` | Both forms use the same builder; complete object/wrist world poses are checked; both worlds export paired phase-keyframes. |
| `search/tn.py:1840`, `:2410`, `:2462` | Pose arrays and canonical paired mechanics enter the fingerprint; saved bundle retains total degrees, cycles, paired fields and both keyframe exports. |
| `runner/steps.py:303`, `runner/audit.py:370` | Reproduction and execution linkage compare complete paired_keyframes as well as degrees/cycles/axis/paired fields. Additive angle fields therefore stay sealed without another declaration/interface. |
| `motion/measure.py:144`, `motion/scene_turn.py:489`, `:579` | Existing world and palm-relative accumulated-turn measurements sum short per-row increments; endpoint equality cannot substitute for complete turn history. |
| `search/tn.py:1850`, `:2213` | Existing total-reference tick-budget report and too-long reason remain unchanged. |
| `motion/test_long_turn.py:12`, `runner/tests/test_turn_in_hand.py:125` | Existing default/static experimental parser limits retained. Only synthetic portions were executed; no historical fixture payload was read. |
| `motion/HANDOFF.md:52` | Explicitly dated December 3/r14 historical scene contract; preserved as history. |

Validation is CPU-only, synthetic and source-allowlisted. An import guard rejects native/policy modules and unallowlisted repository reads; a synthetic atlas provider avoids recorded atlas/task payload. Final results: 25 existing composition/static-turn/landing tests passed in 8.830 s; 37 paired/relative/contact tests plus 8 subtests passed in 4.85 s. Tests cover ±720°, ±1080°, ±1440°, both wrist modes, both feed signs, off-center pivot, nonidentity recorded-object-to-mesh X, noncommuting global frame, palm offset, all cycle boundaries, dense interpolation, signed object/wrist/relative keyframe angles, later action and landing protection, missing complete revolution despite matching endpoint, malformed cycle inputs and the 99/100-cycle resource boundary. They are reference/gate tests, not simulation evidence.

A separate comparison rebuilt 76 previously accepted profiles against the captured source: static/still/ratchet × cycles 1–4 × 20/90/120° per cycle × both signs, plus the four exact historical experimental profiles. Every complete generator and as-saved reference array had identical dtype, shape and bytes. Static records were identical. Explicit paired metadata intentionally gains the unwrapped fields and updates its declared range/resource description. The old keyframe poses/times remain identical. `compatibility.json` contains per-array hashes.

The initial scratch runner lacked the source-helper import path; it was corrected before final tests. The first new later-action assertion was overly strict about existing quaternion normalization (maximum 2.22e-16 difference), so the test now uses the existing 1e-15 composition tolerance and separately requires the landing's protected bytes to be identical. The source-read guard also rejected an unallowlisted source-only provenance helper and a pytest shared-temp cleanup path; the helper was explicitly inspected/allowlisted, and the runner now uses a fresh owned temp directory and scratch working directory. The save fixture was updated to the current source-hash contract rather than weakening provenance checks. Initial logs are retained. No native attempt or physical failure occurred.

Boundary disclosure: this is backend engineering, prompted by a coordinator-reported representation refusal. No task plan, task.json, rule/judge/evaluation/task_snapshot, run record or private channel was opened. No task-specific plan or hint was produced. Native/render/model compilation and live source/report writes were not performed. This context is not suitable as a blind planner's context.

Remaining unmeasured: actual acquisition, repeated-turn delivery, millimetre axial feed/engagement, contact under load and task success. The stock 50 mm tracking-loss bound cannot qualify small feed; measured object/wrist poses must be compared with as-run references. No F capability, qualification or promotion follows from this patch. No new controller, finger authoring, arbitrary independent keypoints, continuous scene turn, or environment-contact permission is added.

Run from the staging directory with one CPU thread and GPU hidden:

```sh
cd /tmp/link64-paired-repeat-20261214
PYTHONDONTWRITEBYTECODE=1 PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 CUDA_VISIBLE_DEVICES='' OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 /home/jimmy/workspace/wuji-rl-gmt/.pixi/envs/default/bin/python run_review_tests.py
PYTHONDONTWRITEBYTECODE=1 PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 CUDA_VISIBLE_DEVICES='' OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 /home/jimmy/workspace/wuji-rl-gmt/.pixi/envs/default/bin/python check_compatibility.py
```

Root owns lock/reservation, installation and the decision to launch a fresh planner. This stage is reviewable source only; no installation or native request was made.
