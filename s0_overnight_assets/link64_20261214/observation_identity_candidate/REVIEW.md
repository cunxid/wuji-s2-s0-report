# Current LOOK provenance candidate — source-only, not yet validated

This packet stages a small explicit32 admission path. It is not installed. No app imports, NumPy execution, real arrays, model compilation, physics, or tests were run during preparation. Historical LOOK/profile and diagnostic capture reading remains possible. New search/C/execution requires a current qualified LOOK and, for C/committed execution, one exact sealed public dry world.

## Defect addressed

The original saved LOOK mesh pose comes from `loop/gt_look.py` compiling the source scene and independently settling for 0.5 seconds. It is not a pose from the captured camera session. Missing perception metadata also defaults to the historical16 profile, with no current-runtime validation. Source-based runtime compatibility is not proof that an old pose remains current.

A further concrete mismatch is the original no-motion LOOK launch's implicit AKP default 700 versus normal executor AKP 3350. The new explicit32 LOOK path uses the same shared normal launch receipt (`NORMAL_SIM_ENV`) and checks the existing public hello values. It does not change the original default16 launch or historical diagnostic capture behavior.

## What is staged

- `observation_identity.py`: selected release verification and pinned initial-view mapping; actual source/hand physics identity without checkpoint/profile labels; normal launch check; explicit scene/asset source closure and current LOOK validation.
- `initial_pose.py`: reads only `body_names,qpos_settled,qpos_start,xpos_settled,xquat_settled,xpos_start,xquat_start`, literally by key. It does not enumerate the archive. It requires initial view/robot/camera tick/time zero, exact start=settled, same capture/normal-close/run/record, and the current identity. It records float32 pose precision and no absolute simulator timestamp. qpos is not serialized; reserved state/helper body names are not projected.
- `runtime_look.py`: reuses `gt_look.loose_meshes`, library association, and the existing 40 mm numbered-object association. It obtains local meshes from source-model kinematics only and world poses from the same-run initial public snapshots. It never settles, reanchors, measures standing, or steps physics. Its body-local mesh and producer outputs are hashed.
- `scene_joints.measure` has an optional in-memory initial snapshot path. It checks body-name order/nq, copies the approved initial qpos, and requires exact float32 public-body pose parity. Existing state/robot filtering remains. New joints label source-model constraint defaults separately; runtime activation is unknown. The original command's historical behavior remains.
- Existing `look_r14`, capture-v2 wrapper, `perception_config`, `profile_source`, search, C, precheck, runner selection and executor consume/propagate the exact receipts. The executor writes `public_source_run.json` containing only public run-folder/provenance facts, so the migration needs no raw result/outcome reader.
- `remake_look.sh` gains one early current path selected by its already-existing `LOOK_R14_OUT` environment variable. It requires a new folder, preserves old LOOKs/caches, captures explicit32, then writes current meshes/pose/joints. The internal `TRACKNET_CURRENT_LOOK=1` distinguishes this path from historical diagnostic captures; it is not a user option matrix.

## Source conventions and limitations

Frozen `cosim.py` saves `_REC_QPOS_SETTLED` before the `if not SKILL` preposition branch; SKILL bypasses it. It computes start/settled kinematic pose snapshots as float32 before handing over to the server. Server tick begins at zero; camera observation copies state into a scratch data instance without stepping. Ordinary record row zero is poststep and is never used here. Normal close may append held ticks; the adapter preserves the initial snapshots and records close ticks rather than requiring zero close ticks.

The seven-key approval covers qpos equality and the existing public-joint projection. It does not authorize record metadata, additional arrays, private fields, task/rule/judge data, or any archive enumeration. No such files/channels were read for this packet.

`scene_source` is a narrow MJCF source closure for explicit includes plus mesh/texture file assets and normal compiler directories. Unsupported file-bearing constructs, conflicting asset directories, or strippath are refused. This is a source receipt, not a statement that a source model was the runtime physical model. The current pinned hand replacement changes hand geoms/servos, not scene free-body local frames. The current joint projection additionally checks exact public-body pose parity. A future failure of either mapping is a blocker, not permission to add tolerances or alignment.

The public hello reports arm servo/gain, engine, timestep/substeps and S0 stepping. It deliberately omits contact mode. `S0_CONTACT=table` is therefore a checked, source-bound normal launch declaration, not an independently observed contact receipt. Checkpoint identity remains relevant to S0 tracking cohorts but is excluded from observation geometry identity.

This patch does not certify standing stability, analytic-C collision fidelity, current constraint activation, or initial drift in a later execution session. It does not repair the separately observed analytic/native geometry discrepancies, make a task plan, or prove any task feasible. One source manifest supports one carried thing as before; a different carried thing remains C unknown unless it has its own qualified source.

## Integration and validation gate

`base/` records exact input bytes; `candidate/` is a repo-relative overlay. Three inputs are the already-reviewed public-perception-capture-v2 packet rather than live code. Apply/reconcile that prerequisite before `candidate.patch`; do not overwrite other agents' edits. `SOURCE_RECEIPTS.json` identifies each source and prerequisite. `SEAL.json` hashes this packet's reviewable deliverables.

The 13 staged synthetic tests use NumPy only on tiny fabricated arrays and mocks. They open no real record/task, compile no model and start no session. They cover timestamp/run/precision/start-settled refusal, exact key access without archive enumeration, legacy read vs admission, launch mismatch, source mutation/unsupported closure, and sealed world receipt mismatch. They have not run.

After root reserves the lightweight CPU slot:

```bash
PYTHONDONTWRITEBYTECODE=1 pixi run python -m unittest discover -s /tmp/current-look-provenance-fix-20261214/tests -p 'test_current_observation.py' -v
```

Also run the existing capture-v2 synthetic suite against the integrated candidate: unchanged old diagnostic capture, whole-opener cleanup and original exception preservation, real frozen Serializer/contracts/Numbered, compact guards and symlink refusal. Run relevant existing perception/profile-source selection tests with legacy active-admission expectations updated to unknown. Root must review the packet diff and actual runtime source receipts before any current remake.

The first reserved normal no-motion observation must demonstrate: exact seven-key projection succeeds; runtime public hello matches normal launch; no-motion initial tick/timestamps are zero; normal close succeeds; source closure stays identical; generated mesh/body identities are unique; public joints pass exact float32 parity; and all source/LOOK/mesh/joint receipts validate. Do not silently relax any failure. Then run the existing generic dry-world probe, seal a public source, and check that a new standard RUNNER_LOOK_DIR pass accepts the source while old/default/changed LOOK/world inputs are refused before execution. The source-path exercise and actual S0 task attempt are separate evidence.

See `WORKFLOW.md` for the exact migration commands and bounded handoff for t26 then t28.
