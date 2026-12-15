# Existing-scene scripted-touch component qualification proposal

The installed route can use the unchanged `t01_hammer_nail` scene under the distinct label `touch_component_20261215_a`. No benchmark task, scene, task metadata, reset, or rule needs creating or editing. This is a component-development measurement, not a t01 solution attempt or replacement for its owner-accepted result. **Nothing below has been executed. No request, plan, fixture, or observation has been created.** Root must schedule the fresh capture after the active t15 session has closed.

## Existing route and solved guard

`runner/zero_shot.py begin TASK LABEL --kind development` already supports this directly. Its `begin` writes `runner/attempts/TASK/pLABEL/run/attempt.json`, sets `counted=false` and `numbered_audit=false`, and writes `runner/first_attempts/TASK.json` only for `kind=first_attempt`. Reusing a development label refuses; no resume or overwrite is needed.

The existing wrapper opt-in is `scripts/run_task.sh TASK --development LABEL --baseline-no-memory`. Its solved guard at lines 27–30 applies only to `KIND=first_attempt`. Use the component route's direct `zero_shot` subcommands below: the task-planning wrapper would additionally invoke an agent and task-state/history machinery unnecessary for this fixed component measurement. `step_start`, `step_check`, and direct execution retain the same source seals and common lock/spent/result behavior. No new solved-guard bypass or environment switch is proposed.

The frozen daily50 loader at `cap/run.py:_load_daily50_folder` returns `start_in_hand=()` and preserves the existing scene settings. That is not a guarantee that t01's measured fingers are physically open. The fresh public snapshot must pass the existing initial-state checks **and every available hand's commanded posture must equal the current scripted `open` posture**. If it does not, record refusal; do not send a setup/open/home command or change the startup. Retain measured joints exactly. The executing branch independently checks startup, world/state identity, and the fresh API's unbound/no-held-belief state.

## Precommitted geometry selection protocol

Fix this protocol before the fresh capture and hash this report. Derive exactly one request from that capture; do not inspect a task prompt, object label, task result, previous LOOK/plan, or RGB to choose it. Do not run IK or a planner until the request is written and hashed.

1. Decode the qualified opt-in capture using installed `frozen_touch.release_modules()` and `load_snapshot()`. Use the existing frozen `geometry.depth_points_world(observation, camera_names=('head',), drop_robot=True)`; this is the same public depth geometry consumed by point-Pose touch. Require right-arm state and normal open commands as above.
2. Take finite observed points whose height is within **2 mm** of the captured unexcluded world's `table_z`, with x/y at least **20 mm** inside the captured workspace and z inside its bounds. This selects a generic observed table-plane point, not a task object or mechanism.
3. From this fixed candidate set, remove any point whose horizontal distance to any observed point more than **5 mm above `table_z`** is less than **100 mm**. This is a conservative geometry-only clearance filter. Do not alter its thresholds after seeing the capture.
4. Choose the remaining point with minimum squared horizontal distance to the captured initial right-palm position. Break ties by ascending x, then y, then z. Retain that observed point's full floating-point coordinates; do not project it onto an ideal plane or adjust its height. An empty candidate set is a terminal qualification refusal, not permission to choose a different scene, arm, target, or threshold.
5. Fix the request to `arm='right'`, `target.frame='world'`, target quaternion `[1,0,0,0]`, direction `[0,0,-1]`, `travel_m=0.001`, `retreat_m=0.05`, `guard=0.05`. The installed route itself fixes posture to `point`; the target Pose orientation is not used by `_target_point`. These are a single shallow generic table-touch request, not tuned coordinates or a task-action program.
6. Write the exact request once, its SHA256, and a short selection receipt containing this protocol SHA256, source seals, candidate count, selected point, and request SHA256. Seal those before the one `build_bundle` call. A planner refusal or a later exact-comparison/native refusal ends the measurement. No target hunting, request revision, recompilation, alternative bundle, retry, or post-result native feedback is allowed within this label.

The geometric filtering is one precommitted request derivation, not a series of planner candidates. The unchanged real API may internally consider its normal press orientations within its single check. The installed route performs one offline compile, then one fresh live check and at most one execute call. Live refusal must never be followed by an alternate check/target.

## Exact future command and path proposal

Run only when root schedules the component work and no conflicting shared-source edits are pending. The capture and execution are two separate normal sessions. Both use the existing chain lock; the existing execution command acquires that lock itself. Do not wrap `zero_shot execute` in another same-lock `flock`.

```bash
set -euo pipefail
cd /home/jimmy/workspace/wuji-rl-gmt
export PYTHONDONTWRITEBYTECODE=1
export TOUCH_T="$PWD/s2/outputs/harness_round/s0skill/tracknet"
export TOUCH_TASK=t01_hammer_nail
export TOUCH_LABEL=touch_component_20261215_a
export TOUCH_ROOT=/tmp/scripted_touch_component_20261215_a
export TOUCH_LOOK="$TOUCH_ROOT/look"
export TOUCH_PASS="$TOUCH_T/runner/attempts/$TOUCH_TASK/p$TOUCH_LABEL"
export TOUCH_PROTOCOL=/tmp/scripted_touch_qualification_route_20261215/REPORT.md
export RUN_BUNDLE_RELEASE=r16_link64_coverplan
export S0_NO_REHEARSAL=1 RUN_BUNDLE_NO_TRIAL=1 S0_EXEC_VIDEO=1 GT_SLOTS=1
export TN_EXPERIENCE_DISABLED=1
unset TN_EXPERIENCE_MANIFEST PUBLIC_FEEDBACK_DIR RUNNER_LOOK_DIR RUNNER_PASSES_ROOT
test ! -e "$TOUCH_ROOT"
test ! -e "$TOUCH_PASS"
mkdir "$TOUCH_ROOT"
sha256sum "$TOUCH_PROTOCOL" > "$TOUCH_ROOT/protocol.sha256"

export LOOK_R14_OUT="$TOUCH_LOOK"
export TRACKNET_SCRIPTED_TOUCH=1 TRACKNET_PUBLIC_WORLD_SOURCE=1
flock "$TOUCH_T/runner/.chain.lock" python3 -B "$TOUCH_T/runner/look_r14.py" "$TOUCH_TASK" 9301 --points-stride 32 > "$TOUCH_ROOT/capture.stdout" 2>&1
unset TRACKNET_SCRIPTED_TOUCH TRACKNET_PUBLIC_WORLD_SOURCE
flock "$TOUCH_T/runner/.chain.lock" pixi run python -B "$TOUCH_T/runner/runtime_look.py" "$TOUCH_LOOK" > "$TOUCH_ROOT/runtime_look.stdout" 2>&1
python3 -B "$PWD/s2/harness/release.py" pyrun r16_link64_coverplan -- -B "$TOUCH_T/runner/profile_source.py" "$TOUCH_LOOK" --same-session > "$TOUCH_ROOT/source.stdout" 2>&1

export RUNNER_LOOK_DIR="$TOUCH_LOOK"
pixi run python -B "$TOUCH_T/runner/zero_shot.py" begin "$TOUCH_TASK" "$TOUCH_LABEL" --kind development
date '+%F %T' > "$TOUCH_PASS/s2_started.txt"
```

The existing source admission requires `runtime_look` and its same-capture initial-pose/geometry seals even though this request selector uses only depth and public robot state. Do not fabricate those receipts or replace the producer hashes. `runtime_look` does existing model/kinematic extraction without stepping; it is proposed future work, not something performed in this review. Existing nested capture launchers inherit `PYTHONDONTWRITEBYTECODE=1`; all commands here explicitly invoke their top-level Python with `-B`.

The following is the proposed one-time request derivation, **not an already-created fixture or selector implementation**. All geometry comes from the just-captured snapshot. It uses the already-installed SciPy dependency, without adding a library or reusable abstraction:

```bash
if ! pixi run python -B - <<'PY' > "$TOUCH_ROOT/selection.stdout" 2>&1
import os, sys
assert sys.dont_write_bytecode and os.environ.get('PYTHONDONTWRITEBYTECODE') == '1'
from pathlib import Path
import hashlib, json
import numpy as np
from scipy.spatial import cKDTree
sys.path.insert(0, str(Path(os.environ['TOUCH_T']) / 'runner'))
import frozen_touch as F
A, C, artifacts, identity = F.release_modules()
from s2.dexharness.cap import geometry as G
snapshot, source = F.load_snapshot(os.environ['TOUCH_LOOK'], artifacts.load_call_output, C)
info, observation, world = (snapshot[k] for k in ('info', 'observation', 'world'))
F.require_initial(info, observation, C, A)
state = observation.robot_state
if 'right' not in state.sides or any(not np.array_equal(q, C.scripted_hand_posture('open'))
                                    for q in state.hand_joint_commands.values()):
    raise ValueError('component requires the normal captured open-command startup')
points = G.depth_points_world(observation, camera_names=('head',), drop_robot=True)
points = points[np.isfinite(points).all(axis=1)]
eligible = ((np.abs(points[:, 2] - world.table_z) <= 0.002)
            & (points[:, :2] >= info.workspace_lower[:2] + 0.02).all(axis=1)
            & (points[:, :2] <= info.workspace_upper[:2] - 0.02).all(axis=1)
            & (points[:, 2] >= info.workspace_lower[2])
            & (points[:, 2] <= info.workspace_upper[2]))
table = points[eligible]
raised = points[points[:, 2] > world.table_z + 0.005]
if len(raised) and len(table):
    distance, _ = cKDTree(raised[:, :2]).query(table[:, :2], k=1)
    table = table[distance >= 0.1]
if not len(table):
    raise ValueError('fixed generic table-point selector has no eligible point')
distance2 = ((table[:, :2] - state.palm_poses['right'].position[:2]) ** 2).sum(axis=1)
index = np.lexsort((table[:, 2], table[:, 1], table[:, 0], distance2))[0]
point = table[index].tolist()
request = {'target': {'position': point, 'quaternion_wxyz': [1, 0, 0, 0], 'frame': 'world'},
           'direction': [0, 0, -1], 'travel_m': 0.001, 'retreat_m': 0.05, 'guard': 0.05, 'arm': 'right'}
p = Path(os.environ['TOUCH_PASS'])
payload = (json.dumps(request, indent=2, allow_nan=False) + '\n').encode()
with (p / 'request.json').open('xb') as stream:
    stream.write(payload)
receipt = {'component_only': True, 'protocol_sha256': F._sha(Path(os.environ['TOUCH_PROTOCOL'])),
           'source': source, 'release_identity': identity,
           'observation_digest': A.observation_digest(observation), 'world_digest': world.digest,
           'initial_hand_commands': {side: q.tolist() for side, q in state.hand_joint_commands.items()},
           'eligible_points': len(table), 'selected_point': point,
           'request_sha256': hashlib.sha256(payload).hexdigest()}
with (p / 'search_report.md').open('x') as stream:
    stream.write(json.dumps(receipt, indent=2, allow_nan=False) + '\n')
PY
then
  printf '%s\n' 'Component qualification refused by its fixed public-geometry/startup selector; see preserved selection.stdout.' > "$TOUCH_PASS/NO_PLAN"
  date '+%F %T' > "$TOUCH_PASS/s2_finished.txt"
  pixi run python -B "$TOUCH_T/runner/zero_shot.py" freeze "$TOUCH_TASK" "$TOUCH_LABEL"
  exit 1
fi
sha256sum -c "$TOUCH_ROOT/protocol.sha256"
sha256sum "$TOUCH_PASS/request.json" > "$TOUCH_ROOT/request.sha256"
chmod a-w "$TOUCH_PASS/request.json"
```

If request derivation fails, the command records `NO_PLAN`, finishes the timing marker, and calls the normal `freeze` once to record `not_executed`; it does not attempt compilation. If capture/source admission fails before `begin`, retain that distinct capture failure and stop without creating a task attempt.

After successful derivation and the recorded request hash, exactly one compilation is proposed:

```bash
sha256sum -c "$TOUCH_ROOT/request.sha256"
if ! pixi run python -B "$TOUCH_T/runner/frozen_touch.py" "$TOUCH_LOOK" "$TOUCH_PASS/bundle_1" "$TOUCH_PASS/request.json" > "$TOUCH_ROOT/compile.stdout" 2>&1; then
  printf '%s\n' 'Component qualification refused on its single fixed generic request; see preserved compile.stdout.' > "$TOUCH_PASS/NO_PLAN"
  date '+%F %T' > "$TOUCH_PASS/s2_finished.txt"
  pixi run python -B "$TOUCH_T/runner/zero_shot.py" freeze "$TOUCH_TASK" "$TOUCH_LABEL"
  exit 1
fi
pixi run python -B - <<'PY'
import os, sys
assert sys.dont_write_bytecode and os.environ.get('PYTHONDONTWRITEBYTECODE') == '1'
from pathlib import Path
import json
sys.path.insert(0, str(Path(os.environ['TOUCH_T']) / 'runner'))
import perception_config as PC
p = Path(os.environ['TOUCH_PASS'])
chosen = {'chosen': [{'rank': 1, 'bundle': str(p / 'bundle_1')}],
          **PC.selection(os.environ['TOUCH_LOOK'], require_source=True)}
with (p / 'chosen.json').open('x') as stream:
    json.dump(chosen, stream, indent=2, allow_nan=False)
    stream.write('\n')
PY
date '+%F %T' > "$TOUCH_PASS/s2_finished.txt"
pixi run python -B "$TOUCH_T/runner/zero_shot.py" freeze "$TOUCH_TASK" "$TOUCH_LABEL"
test -f "$TOUCH_PASS/run/frozen.json"
test ! -e "$TOUCH_PASS/run/result.json"
# Root checks the frozen receipt and schedules this one native execution.
pixi run python -B "$TOUCH_T/runner/zero_shot.py" execute "$TOUCH_TASK" "$TOUCH_LABEL"
```

If this single compilation refuses, the normal `freeze` NO_PLAN branch records the refusal; preserve every partial artifact. Do not delete the attempt, recreate the same label, edit the request, or reinterpret a refusal as qualification. A future different protocol would be a separately authorized development study, not completion of this measurement.

## Evidence and limits

Keep fresh capture/source/model seals, the precompiled request hash, normal development/frozen/spent receipts, exact fresh comparison, execute count, native record/video, allowed public finalization receipt, and latency/guard diagnostics. `closed=true` is clean public finalization evidence only, not native wire acknowledgement. The runtime still invokes the standard host judge; retain its public word as a scene result, with no claim of solving t01 and no change to its prior acceptance or first-attempt record.

This point-selection policy has not been run or fitted to t01. It may find no eligible point, the normal startup may fail the open condition, the real planner may refuse, or the fresh scene may not reproduce the capture exactly. Those are valid terminal outcomes. The 1 mm descent and torque guard do not establish physical contact or force; an accepted trajectory alone is insufficient to claim successful contact. Measured finger state remains exact rather than reset. Policy-command absence is enforced by the scripted route, while actual policy-call counters and native close acknowledgement require appropriate runtime evidence.

Only named runner/runtime/API source files were read for this follow-up. No actual benchmark task metadata, rule, task history, LOOK, plan, private/evaluation data, or scene/model was opened or executed. No native operation was started. No code or fixture was installed or edited here. This is a concrete proposal for the already-installed route, not a new abstraction.
