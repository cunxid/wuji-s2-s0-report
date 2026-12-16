# t04 first development — frozen public-geometry program

The complete chain is frozen in `t04_program.py`. Native execution is reserved for the operator. The operator must write `execution_freeze.json` binding this manifest to the exact runtime sources before launch. No task motion, native IK, native preparation, contact physics or scoring was run by this planner.

The public goal is to pull the short nail with the hammer claw, turn the hammer in the fingers, rock it on the board, and set the hammer down. Perception provenance is `simulator_ground_truth`. There is one first-choice S0 reference and no alternative candidate or task rehearsal. The selected immutable experience pack is `93f89c5cd1af6a92a2ab290046db949c6187a88eed6cd34bfc10ee464bfc7aec`, with zero reviewed applicable held-entry lessons; none are claimed or applied.

## Selected geometry

| Role | Public selection |
| --- | --- |
| Full carried hammer | Object84, all parts251–265 |
| Handle grasp | Parts251/253; body-local point `(0,0,0.035)` m |
| Working claw | Tines254/259; split direction body X |
| Claw mouth | Body-local `(0,-0.092,0.181)` m |
| Claw seat | Body-local `(0,-0.075,0.190)` m, between tines |
| Board | Object85, support part266; top Z0.930 m |
| Nail | Shank280; head279/281/283; visual282 |
| Nail center | World XY `(-0.47,-0.19)` m |
| Original supports | Objects82/83, top Z0.940 m |

The observed shank is approximately4 mm wide; head diameter is13 mm. The head underside is at Z0.9374916 m. At the chosen24° working attitude, quaternion `[0,0,cos(12°),sin(12°)]`, the full-tool support calculation gives a6.0960 mm toe envelope above the board and a1.3956 mm nominal under-head margin. This is a geometric fit only. The program rejects changed initial target geometry or less than0.5 mm remaining nominal margin.

The local handle region has world extents `(0.0576,0.0776,0.029)` m. Fixed grasp parameters are downward approach,12° palm yaw,35 mm gap, `cup` preshape, `close` closure,60 close ticks and0.14 m lift. `held_object=hammer` retains the complete tool geometry; no handle-only substitution or attachment is used. The documented nominal grasp offset is a conditional entry assumption, verified against the actual observation later.

The full-hammer geometry-only loader SHA is `d85039c20e581ce83c097ddf3a082526cca06e37c56b92994469ce52c9d9bd26`, class `hammerL_local_mocap`, recipe `data/recipes_local/hoi_pack_v1/c019.recipe.json`, clip `local_mocap/capture0925_tools/hammerL_local_mocap/session_002__pick_hammerL__20260925T140702Z__f0-2476`. The loader supplies geometry/runtime initialization only; no clip motion is used.

## Frozen chain

1. Observe at tick zero. Check provenance, exact target IDs, initial hammer pose within2 mm/2°, nail within1 mm, board/head gap, and the original full-hammer bounds inside the declared support region.
2. Run native IK checks for the expected S0 entry and all nominal ordinary transfer endpoints before motion. These are checks of one chosen plan. Resolve the registered contact tool before motion. Reject failures.
3. Compile and prepare the single paired reference at tick zero; retain the checked reference hash receipt before motion. This future entry is conditional, not an observed grasp. No candidate regeneration or reselection is allowed.
4. Grasp the handle while carrying the full hammer geometry, lift, and require capture/support separation and retention evidence. Reject an actual wrist endpoint outside the declared20 mm/5° nominal gate.
5. Follow eight fixed short-arc ordinary staging moves, then hold0.6 s. Splitting implements the disclosed30° per-call grasp tilt cap; the selected endpoint and S0 reference are unchanged. Native checks retain full collision geometry. Nominal largest staging increment is16.31°.
6. Accept or stop the observed S0 entry. Execute `t04_claw_roll35_once` once. Require retained grasp and measured signed relative turn20–50° with off-axis swing<=15°; intended turn is+35°. F remains unknown.
7. Measure one post-S0 object-to-palm transform, bounded within20 mm/15° of the declared exit. It converts the frozen ordinary object targets to palm targets. No new S0 reference is generated. Move to the selected hover and require observed hammer alignment within3 mm/1°.
8. Call `tool_contact_path` with the first16 frozen palm targets, then the remaining10 targets only if the first call and fresh grasp/pose gates pass. Both calls use current observed surface85, speed0.02 m/s and guard0.20. Only the held tool may contact this named observed surface; robot collision checks remain. Each call turns20°; nominal travel is0.15077 m and0.06775 m. The sequence is one60 mm descent, one31 mm insertion, and one40° support-rolling sweep from+24° to−16°. There is no retry, alternate path, generated approach or automatic retreat.
9. Contact success requires `ok`, no error, `path_completed=True`, `held='yes'`, no guard stop, and measured terminal errors within the reported limits. `verification.passed=None` and unknown work effect are expected; they are never relabelled as extraction. Any overload or missing grip/arrival evidence stops the remaining chain. Fresh GT hammer pose and relative grasp are checked after each call.
10. Measure nail geometry after rocking. Record head rise and lower shank extent. Planner-chosen extraction evidence is lower shank more than1.5 mm above the observed board plus head rise>=9 mm. This is a physical geometric criterion, not judge metadata. Missing evidence remains unknown.
11. Perform the predeclared ordinary60 mm clearance lift, verify retention and expected cleared pose, and measure the nail again. This is the one declared clearance step, with no repeated pull or alternate contact attempt.
12. Check both original support poses/heights remain within3 mm/2°. Return to the unchanged original flat hammer pose140 mm above the supports using eight ordinary short-arc moves. Their start is the bounded current observed palm; their target uses the already measured rigid tool transform. Nominal largest return increment is15.30°.
13. Set down with `release=False` using the original box center and the documented `onto=Pose` support region. Its XY center is the midpoint of the two observed support origins, Z0.940 m, extent±0.15 m. It covers both actual resting contacts and the full original hammer bounds, with the tightest XY margin about6.4 mm, and excludes board85. This is the existing public region contract, not a new collision bypass. Require the skill's observed support/touch evidence and hammer-pose check before release.
14. Release once; require empty-hand/placement verification and final hammer pose near the original supported pose. Measure the nail again. Report completed only when extraction was observed after rocking or clearance and the final nail remains extracted or the entire observed shank has moved outside its original bore region. Otherwise report `effect_unconfirmed`, while retaining the successful set-down separately.

The two contact calls are one continuous planned work sequence split solely for the16-pose API limit. No grip reset, attachment, teleport, ideal-grasp initialization or hidden retry is permitted. All failed or unknown required motion/grasp evidence stops dependent motion. If the contact path completes with retained grip but nail effect is unconfirmed, the already planned set-down is cleanup, not recovery.

## S0 reference

Instruction: “Roll the hammer +35 degrees about its handle in the fingers. Keep the thumb opposing index and middle, with ring and little supporting. Advance2 cm while the wrist rotates10 degrees, keep the head clear, then settle.”

World-frame paired keys are at0.0,0.6,1.8,3.2,4.6,5.2 s:0.6 s entry settling,4 s coupled translation/rotation and0.6 s exit settling. The reference specifies all20 finger joints at every key with the public `close` posture. In object mode this is explicit intent for reference construction; measured entry/history govern the held fingers. It does not certify contact or full-mode pressing.

Canonical keypoint SHA: `2917441e3d579d6512d839dff356dd97fccdfd31f9f50a6bf7312b6e8617d5f1`. The real pure helper produces261 samples at50 Hz. Keys, full ordinary contact geometry and densified array hashes remain unchanged from the first selected geometry draft. The native checked-reference hash is supplied by preparation before motion. Ordinary F is null/not applicable; held-entry S0 F is null/unknown.

## Validation and provenance

Syntax and real public pure-helper checks passed. All public numeric geometry leaves were represented as live NumPy ndarrays. Transform round-trip error is below3e-16 m; densified grip-point drift is below0.075 mm. The exact two contact calls meet travel, per-call turn and pose-count limits. Nominal full-tool transfer geometry stays above Z1.0378 m during staging and Z0.9901 m during return; these are offline shape checks, not collision/IK certification.

Eight explicitly synthetic typed-call/control-flow scenarios passed: successful measured effect, unconfirmed effect with set-down, IK rejection, preparation rejection, entry rejection, contact overload, unknown retained grip, and failed support verification. They establish ordering, stopping and handling of live numeric values only. All native IK, preparation, S0 and ordinary results in this suite were labelled stubs. No native feasibility or task success is inferred.

Only allowed public rules/contracts, current library, the fresh public snapshot and the neutral loader identity were read. No implementation bodies, task JSON/rules, judge channels, old task histories or acquisition trajectories were inspected. An initial directory listing exposed only forbidden path names under `host/task_snapshot`; no contents were opened.

The planner's final program/library/reference hashes are frozen in `frozen_manifest.final.json`. Runtime source pinning and sandbox static validation belong to the operator's separate `execution_freeze.json`. No further planner edits are permitted after this freeze.

Skipped: native IK, preparation, motion and scoring. Risk: millimetre-scale claw engagement and the ordinary/S0 handoff remain physically unvalidated.
