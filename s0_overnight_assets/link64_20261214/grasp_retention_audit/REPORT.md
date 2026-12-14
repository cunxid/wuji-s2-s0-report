# Generic scripted grasp retention audit — 2026-12-14

The final public RGB-D supports failed final retention of the visible cube, rather than a purely hidden-hand explanation. It does not establish when separation occurred or revise the original grasp API verdict. The best next step is to audit the current covered hand’s closure geometry, not repeat viewpoint recovery or increase squeeze.

## What the public evidence establishes

`r16_grasp_lift_observe_pa04_01` remains 479 ticks: the original grasp ended at310, then the diagnostic lift ended at479. Original grasp `verified=null`, final held `unknown`, no hold/set-down, all five S0 counters zero and no policy-driven ticks. The final public image shows the cube separated from the raised hand. Fixed colour masking plus the frozen public geometry helper measures its visible surface from z0.890330 to0.933620m, against the public perception support z0.890351m. That is consistent with the cube resting on the support. This is image/depth evidence, not privileged body state or an automated identity certificate.

At tick310 the mask finds223 orange pixels in three occluded patches, z0.916899–0.963470m; the API found263 fresh in-hand points. These observations establish interaction and partial visible geometry. Because the underside and old location are hidden, they cannot establish stable suspension, distinguish a tipped/supported cube from a held one, or locate the instant of separation. At479 the API sees57.6% of the hand volume, but zero fresh points inside it;780 points merely near the palm do not mean held-object points.

The final `unknown` is the documented conservative branch: fresh hand points are absent but grip load persists. Forces on thumb/ring/little remain above1N, and four fingers stall. `grip_load` cannot distinguish target contact from fingers pressing one another or the hand flange. The evidence does not prove which contacts generated these forces. Perception returns the carried prior with zero points before its support-connected classification, so the final failure is not a demonstrated support/held classifier bug.

## The implemented pickup mechanism

The qualifier supplies only `lift_m=0.04`; all other grasp arguments are public defaults: right hand, top-down approach, `cup` preshape, `close` closure, squeeze1,40-tick closure ramp, automatic yaw,35mm palm gap. The actual selected yaw was−30°, with zero flange shift and13.579mm **heuristic** flange clearance. The sequence is free pregrasp80mm away; guarded linear approach;40+25 ticks closing/stall wait;20 ticks firm;40mm linear lift at the scripted capability limits;50 ticks rest. The approach reported no guard stop. All310 rows executed.

`firm` snapshots the measured finger posture once and commands flexion beyond it by0.10rad for thumb and0.15rad for other fingers at squeeze1. With S0 unbound it does not adapt those targets to later object motion. A persistent load is not evidence of a secure opposing grasp.

The hand’s scripted placement constants are still `HandGeometry` measurements from bare rig SHA d1368cc1…: flange reach38.6mm, cup reach142mm, close reach67mm, minimum centre75mm. No `hand_geometry` override is supplied by the session construction. This differs from the current covered collision surfaces, but it is **not** another planner collision-model mismatch: r16’s planner checks the actual covered geometry. These constants choose a pose and are not an empirically updated covered-hand retention model. The old sampled flange clearance is also a placement heuristic, not the current collision result.

Replaying only the frozen pure helpers with the recorded public target and chosen yaw places the target’s facing surface at palm coordinates (35,0,81.031)mm. Its43.713mm measured height puts the far face78.713mm from the palm plane,11.713mm beyond the *legacy* close-posture reach. The grasp therefore relies on object motion into the closing hand, not simply closing around a fully enclosed object. Source documentation already describes fingers pulling free objects toward the palm/flange and records slipping on round objects. That history is not validation or a proved cause for this covered-hand cube run. Current covered reach, opposing contacts and actual joint posture at the phase boundaries were not measured here.

The later150mm diagnostic lift used the supported free-path fallback (`planned_as=free`,169 ticks), with no touch escape. Its endpoint was accurate, but it need not have followed a vertical Cartesian line. Consequently a transient grasp could have been lost during that motion. We cannot blame the original310-tick endpoint alone.

## Smallest discriminating public-API experiment (proposal only)

Use one fresh generic episode with the same covered runtime, initial target, default35mm gap, automatic yaw, cup→close postures, squeeze1 and40 close ticks. Change only the boundary at which the first observation is saved:

```python
closed = api.grasp_scripted(observation, target, lift_m=0.0)
closed_observation = api.get_observation()
# Save public head RGB-D plus robot_state.palm_poses[right],
# hand_joint_positions[right], hand_joint_commands[right], fingertip_force_n[right].
# Also estimate_in_hand(closed_observation); keep all original verdicts.
# Only if closed.ok, no explicit held:no, and grip_loaded is True:
raised = api.lift(closed_observation, height_m=0.04)
raised_observation = api.get_observation()
# Save the same public evidence; estimate_in_hand on exactly this observation.
# Stop here, regardless of the answer. No hold, set-down, or visibility recovery.
```

This is a new diagnostic sequence, not an equivalent replay of atomic `grasp_scripted(lift_m=.04)`: the no-lift call builds its world with different target-exclusion handling, and standalone lift may fall back to a free path. Preserve those planning differences; a fallback/escape leaves path attribution unresolved rather than permitting another attempt.

The useful discrimination is whether visible target displacement/poor alignment already exists at the completed closure, before any lift, versus appearing only after the first40mm lift. A target still on its support after closure is expected and does not mean capture missed. The saved measured palm pose can test placement/tracking relative to the recorded target; saved measured/commanded finger joints permit a later exact-covered-geometry aperture check instead of guessing from load. If the closure endpoint already shows the target outside the closing envelope, investigate placement/closing first. If the target is geometrically bracketed at closure and is visibly left on the table after the first lift, retention is implicated. Fresh target points following the palm with clearance above support plus persistent load would support pickup; remembered points alone cannot.

One endpoint before/after lift cannot conclusively distinguish an approach push from closure ejection: `grasp_scripted` exposes no observation between those internal phases. If the view still hides the distinguishing geometry, the result remains unknown and the next action should be a source/covered-aperture audit, not another recovery motion. This bounded experiment removes the150mm free-path diagnostic-lift confound and adds the missing measured hand geometry; it is not a promised classifier success.

Only after that evidence points to placement, the first parameter change should be `palm_gap_m=0.025` with the same staged protocol, closure, squeeze and rates. This10mm closer placement is a narrow hypothesis test, not a claim that25mm will be collision-free or hold the cube; all existing covered-planner refusals remain final. A separate `closure='cup'` comparison would test closing posture, and should not be combined with the gap change. Do not change several parameters in the same trial.

## Smallest useful next step

Before another scene trial, reserve a small CPU geometry audit using the exact existing covered robot asset: measure fingertip/cover envelopes and opposing closure aperture for the current `cup`, `close`, and measured-plus-squeeze posture if public measured joints are available. Compare those against the recorded public target box and nominal palm placement. Do not load a scene, change physics, or treat the old67mm number as a current bound. The saved PNG/NPZ export lacks public palm/joint state, so it cannot recover actual intermediate contact geometry; no missing state was fabricated here.

If that audit supports one parameter diagnostic, the first useful existing control is `palm_gap_m`: reducing the gap may let the target enter the closure, but the unchanged covered planner must accept it. The legacy far-face arithmetic gives23.287mm as a hypothesis boundary, not a recommended or safe setting. `palm_yaw_deg` can select thumb/finger alignment explicitly, but−30° currently means nearest reachable orientation, not best force closure. `closure='cup'` changes wrap; `preshape='open'/'splay'` changes approach aperture; `close_ticks`20–200 changes rate only. `squeeze`0–4 changes fixed preload and may eject an object; raising it is not supported by the current evidence. `lift_m`0–0.5 can separate closure from lifting in a future diagnostic, but would define a new sequence and cannot retroactively certify this grasp. Approach direction is also public, but a side approach changes the manipulation substantially and is not the first narrow experiment.

For any future diagnostic, retain same-observation object/hand evidence and public palm/finger measurements at useful boundaries; preserve unknown and stop before hold/set-down. No threshold, contact-margin or permission change is proposed. No source patch is justified by this audit.

## Exact sources and limits

All API line numbers refer to `/home/jimmy/workspace/wuji-rl-gmt-releases/r16_link64_coverplan/s2/dexharness/cap/api.py`: defaults11382; prepare11459; grasp geometry11522; build11587; verify11634; `HandGeometry`1287–1401; `grip_load`1604; hand evidence3366–3448; heuristic clearance10133; lift fallback5587–5657. Posture numbers are in frozen `cap/contracts.py:246` and `handson_bridge/skill_server.py:90,338–375`; they agree. Fresh/carried classification is `cap/providers/perception.py:1695,1925–1988`.

`public_geometry.json` contains the exact RGB-D input hashes, fixed mask rule, per-component bounds, source hashes and pure-helper calculations. Only the exported keys depth_m, robot_depth_m, intrinsics, camera_pose and tick were read, plus public RGB and qualification JSON. No task/rule/judge, private record channel, scene state, model compilation, physics, rendering, live edit or STATUS change occurred. The light check loaded no mujoco, torch or handson_bridge module. This is an evidence/source audit, not physical validation of a new skill.
