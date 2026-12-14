# Independent public audit: segmented carry

Verdict: the first carry leg failed its loaded-grasp gate. No carry or placement skill is certified.

I did not author or run this probe. I checked the saved public camera arrays, robot proprioception, call log and explicitly named `time` / `policy_drove` record arrays. The 13 recorded r16 runtime sources, driver, profile, scene and robot-model hashes match their frozen bindings. The five S0 counters are zero at both endpoints, the engine is absent/unbound, and all 344 recorded policy-drive flags are zero. The record's 20 ms spacing and the 213 + 49 + 50 + 1 + 31 tick accounting agree.

After the one-tick target refresh, the first leg ran from tick 313 to 344. The saved palm poses independently give world-X progress **9.928854 mm** toward the requested 10 mm waypoint, with **0.088223 mm** endpoint error. That is within the unchanged **20 mm** pose tolerance; the tolerance exceeds the leg length and does not itself establish 10 mm progress. The measured progress is reported separately.

Pure functions extracted from the immutable r16 geometry/perception and grip code reproduce the saved endpoints. At tick 313 there are 285 fresh unsupported points, five gripping fingers and loaded grip. At tick 344 there are **zero fresh unsupported object points**, **363 support-connected hand-volume points**, two gripping fingers and `grip_loaded=false`. Depth grouping uses the saved public support-plane fit (0.890350948 m); I did not refit that plane. Hand targets match exactly at the leg endpoints.

Keep the two public classifications separate: `move_to_pose` returned `ok=false`, `verified=false`, `grasp_slip`, `held=no` and `dropped_during_move_to_pose=true`. The separate same-tick `estimate_in_hand` returned no estimate, `perception_failed`, `held=unknown` and `held_belief=not_holding`. The latter does not independently locate a dropped object.

The recorded calls stop after this first leg and its observation. There was no later target renewal, second/third carry leg, descent, set-down or release. `verified_skills` is empty. The original closure remains observation-only; the later endpoint evidence does not reclassify it as a general grasp success.

Skipped: native/model execution, new rendering, continuous object reconstruction and support-plane refitting; no hidden record channels, judged/task-private fields, or live edits.
Risk: these endpoint observations do not establish when or why retention failed, a full 30 mm carry, placement, task success, or general skill capability. Historical capability/source prose was excluded.
