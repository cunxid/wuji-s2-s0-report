# Ordinary capture root review — 2026-12-16

The supported shared bottleneck is ordinary acquisition: the fixed cup→close→firm sequence substantially changes the object-to-palm transform during closure and does not establish sustained capture in either run. The pepper-mill example rules out a shared arm-tracking explanation. Neither run supports a systematic target-beyond-fingertip-workspace defect. **No behavioral parameter or frame correction is justified by this evidence.** Opposing loaded contacts and force closure remain unproved; geometric proximity is not contact-force evidence.

This is operator/source engineering for future tasks. It does not reopen either task, change runtime files, or supply historical task hints to planners.

| Allowed measured quantity | t34 rolling pin, run `20261216T085405Z-9d27ac84` | t45 pepper mill, run `20261216T090155Z-ee12da51` |
| --- | ---: | ---: |
| Commanded lift | 100 mm | 200 mm |
| Maximum recorded object-root rise | 18.667 mm | 2.991 mm |
| Maximum / mean palm translation error | 15.908 / 4.638 mm | 2.102 / 0.515 mm |
| Arm-torque guard stop | None | None |
| Approach-end tick | 122 | 124 |
| Close-end tick | 197 | 199 |
| Selected physical region's palm-Z, approach→close end | 86.3→60.2 mm | 83.1→43.0 mm |
| Selected physical region's palm-X, approach→close end | 59.1→65.0 mm | 57.9→59.2 mm |
| Final public ordinary evidence | `held=no`, 0 in-hand points | `held=no`, 0 in-hand points |

The tracked region is the original public `Pose` grasp-region center transformed into the object's recorded initial body frame, then carried by its measured body pose. It is **not** a newly selected grasp or a body-origin/centroid substitution. Palm Z points along the fingers. Thus closure carries this region 26.1 mm and 40.1 mm back toward the wrist before lifting. In t45 the arm error is only 1.49 mm at close end, so the 40 mm relative change is dominated by object motion/reorientation, not a badly followed arm endpoint. The region stays near the same palm-X depth while moving back along the fingers.

At t45 approach end, the physical mesh's nearest facing extent is palm-X=35.4 mm, matching the requested 35 mm gap. Its region center is palm-Z=83.1 mm, matching the shared 75 mm minimum plus the recorded 8 mm clearance shift. There is no evidence for an extra palm-origin correction. In t34, approach-end palm error is 6.28 mm and the near physical target extent is palm-X=41.4 mm; treating that measured deflection as a shared placement-sign error would be incorrect.

Offline source-mesh reconstruction shows that the targets are reached during closure. At t34 tick 147 all five finger groups have collision-mesh hull vertices within 0.03 mm of the physical target surface. At t45 tick 149, thumb/middle/ring/pinky have vertices within 0.70 mm; by tick 174 thumb/index/middle/ring have vertices within 0.02 mm. These are sampled geometric distances, **not** measured contacts, penetrations, force closure, or proof that an unsampled finger is separated. In particular, finite vertices can miss a face-interior contact. Target surface normals near those vertices are retained in `evidence.json`, but they cannot establish simultaneous loaded opposition. They do show why moving the nominal target farther into fingertip reach is not an evidence-based fix for these cases.

The current shared code has no opposition or acquired-transform qualification:

- `cap/api.py:1229` places the facing surface using flange clearance and the **cup** distal reach. Its only fit test is along the finger axis.
- `cap/api.py:7776` is shared by `grasp_scripted` (`:7656`) and its plan-only preview (`:7741`). Both cases supplied a `Pose` region plus `held_object`; their placement therefore used the stated region box, while whole-object geometry remained the held/collision estimate.
- `cap/api.py:7950` builds cup preparation, approach, a fixed 50-tick close ramp plus 25-tick wait, 20-tick firm dwell, lift, and 50-tick rest. The entire sequence executes before ordinary retention verification. It does not measure a support-free grip before lift or adapt the closure to object geometry.
- The shared close posture (`cap/contracts.py:244`, host `handson_bridge/skill_server.py:95`) curls all four nonthumb fingers using the same target angles. The arm remains at the nominal grasp pose during close/firm; target displacement is not an arm recentering command.
- Current `handson_bridge/skill_server.py:378` ordinary firm preserves previous flexion targets and adds squeeze relative to measured closure. The recorded controls preserve the close targets during the firm transition; these cases do not support a lost-preload regression there.
- The reported fingertip loads are servo-derived quasi-static estimates (`skill_server.py:1123`). The source explicitly allows load from self contact or joint limits. Positive load after the object separates is therefore consistent with `held=no`; it is not evidence of opposing target contacts.

The earlier origin/axis/order/covered-geometry audit, preshape-transition audit and S0-entry audit were read and not repeated. This review adds actual recorded transform drift and physical surface reach. The t45 result is especially discriminating: the arm executes the lift accurately while the object barely rises. t34 has additional contact-time arm deflection, so one must not generalize t34's larger error to every ordinary loss. Neither result is an S0 outcome, because S0 was never reached.

**Recommendation:** retain the existing collision and S0 gates and record this as insufficient evidence for a behavioral shared patch. The next reusable acquisition improvement must qualify the postclosure object-to-palm transform and sustained support-free retention, instead of assuming nominal surface placement plus a fixed close yields them. A gap increase/decrease, stronger squeeze, extra closure, universal pose shift, or flange reassignment is not determined by these two records. A new parameter would be guesswork. The parent owns any shared failure-log update; this agent wrote only this audit directory.

If such a future module is developed, its scope is both execution and preview through `_grasp_scripted_parts`, `HandGeometry.grasp_center`, the shared posture/host-command contract, and the existing `test_grasp_preview.py` / `test_scripted_skills.py` / host-hand tests. No exports, config, fixtures, or dependencies need changing merely to document this limitation. A meaningful regression must preserve actual finger command order and preload, verify that preview/execution use the same geometry, and establish retention with a predeclared acquired-transform envelope on task-independent development objects. It must not use these closed tasks as new trials or weaken contact gates. Existing offline geometry fixtures can protect the frame mapping; they cannot validate grasp physics.

The reproducible check is `offline_scripts/measure.py`. It loads only named pose/joint/control record arrays, public skill call/result files, current public scene geometry, and the existing XML/source-mesh calibration helper. It asserts source FK agrees with recorded finger body positions within 10 µm. It never compiles a model, steps physics, calls a collision/contact solver, reads contacts, or reads judged/hook arrays. The mill uses its exact convex collision mesh; the pin uses a 128-sided cylinder approximation of the cylinder/capsule union, with less than 0.006 mm radial facet error and 0.01 mm cylinder-radius excess. File hashes and frame measurements are in `evidence.json`. Broad filename discovery initially listed prohibited paths, but no prohibited file contents or judged values were opened.

Skipped: native execution, dynamics/contact reconstruction, new probes, source changes and test-suite runs. Risk: surface proximity and servo load cannot identify force closure, friction, support, or the exact cause of loss; a universal capture repair is still unvalidated.
