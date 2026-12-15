Abstention: no geometrically admissible transport was found in the bounded offline search. `ctx.write_chosen([], OUT)` produced the retained empty `chosen.json`; no bundles or executable first choice were produced. This is a development attempt and cannot replace a first-attempt result.

The public instruction is: “Put the milk carton into the microwave and close the door. Tip it through the low opening, then stand it upright on the turntable before closing the door.” The current carton mesh is 54 × 54 × 70 mm, with own +z identified as upright by the labelled appearance. Its long direction starts approximately world -y and must change to +z. This is a rigid wrist/object reorientation, with no in-hand turn, physical handle shaft, axial working face or independent pivot. The initial material midpoint is (-0.2600004, -0.4280009, 1.0169981) m.

The low lip occupies x=-0.090..-0.070 m, y=-0.360..-0.080 m and starts at z=1.056 m. The internal floor reaches z=0.980 m. The currently extended turntable is centered near (-0.195,-0.220), top z=0.994 m, with x bounds -0.304..-0.086 m. The door hinge is at (-0.105,-0.070,0.940), axis -z, currently 95.1 degrees open; its joint is coupled to the tray slide. The pad is a separate +x slide, whose x=-0.400 surface is publicly visible. A visible linkage is only a hypothesis about its function: no exposed causal relation proves that touching it closes the door.

The nominal candidate lifts the horizontal carton, uses an explicit carried-object straight out-and-back `actions.press` reference through the low opening, returns to the exposed support, stands upright and sets down at (-0.195,-0.220,1.029), then requests one terminal guarded touch. The carried stroke declares no contact exemption. Its return is explicit and is not presented as leaving the carton inside the cavity. The final carton being inside depends on subsequent tray/door motion, which remains unknown. Upright clearance through the low lip during such later motion is also unresolved. This goal-composition limitation is retained rather than treating initial C/I as proof of the task.

Pinned experience digest: `dcb64172f02715916333f0b6b54b07b698cca52ddf04530e46553f166791d7ff`. Direction-change query `61f529475f3fdb85f983b75d1f2f70047626587979ea1a245a3a7b1f83f7da9d` and acquisition query `c97c70d1b2ae7285b16b1616e80fbd3d36d0fccb72345f5a371eb85bcbd04f0a` both returned no compatible recipe and `execution_evidence: insufficient`. Strategy IDs were `acquire_before_reorientation` revision 1 and `preserve_reference_context` revision 1. There are no recipe IDs or source outcome IDs to cite or apply. The physical collision identity was verified with a visual difference; this supplies no scene success evidence. The library's `experience_used.json` is retained unchanged. F stayed null for all 15 candidates; no success probability was fabricated.

The search used one persistent `tn.open(LOOK)` context and one in-process scoring worker, with six separately closed `tn.Log` batches of 2, 4, 4, 3, 1 and 1 candidates. Initial failures were reviewed before follow-up. The first failure was insertion reach; the second was wrist-flange/turntable interference. Later changes compared raised acquisition, an along offset, other grasp families, upright headings and independent side offsets. Grasp-offset and raise edits did not repair the sampled flange collision. A +90-degree upright heading improved g07.p+180 arm feasibility, but the carried carton still lacked clearance to the turntable. Raising only permitted high carry waypoints improved this margin but did not admit the fixed low passage. A negative side shift instead produced finger/turntable overlap.

Declared bounds in `plan.json`: all public usable grasps; acquisition along -30..20 mm, side -30..30 mm, raise 0..30 mm; high-waypoint height delta -10..40 mm; upright heading -180..180 degrees; final xy offsets each -10..10 mm within the 20 mm placement tolerance; carry speed 0.06..0.16 m/s; grasp time scale 1.0..2.2. Tested: eight distinct public grasp IDs, headings -90/0/+90 degrees, high-waypoint deltas 0/+40 mm, raise 0/+30 mm, along 0/-30 mm, side -30/0/+30 mm. Placement stayed centered, speed 0.10 m/s, scale 1.0. Untested grasp/heading/offset combinations, alternative opening paths and timing remain coverage limits. The unchanged opening stroke itself was not relaxed to make a score pass.

| Trial | Parameters | C | I | Primary refusal |
| --- | --- | --- | --- | --- |
| 1 | `{"g": "g04.p+178", "heading": 0}` | unknown | 0.0 | arm/reach — carry |
| 2 | `{"g": "g06.p+045", "heading": 0}` | 0 | 0.0252 | clear/wrist flange — carry |
| 3 | `{"g": "g06.p+045", "heading": 0, "raise": 0.03}` | 0 | 0.0352 | clear/wrist flange — carry |
| 4 | `{"along": -0.03, "g": "g04.p+178", "heading": 0, "raise": 0.03}` | unknown | 0.0 | arm/reach — carry |
| 5 | `{"g": "g05.p-148", "heading": 0}` | unknown | 0.0 | arm/reach — carry |
| 6 | `{"g": "g07.p+180", "heading": 0}` | unknown | 0.0 | arm/reach — carry |
| 7 | `{"g": "g07.p+180", "heading": -90}` | unknown | 0.0 | arm/reach — carry |
| 8 | `{"g": "g07.p+180", "heading": 90}` | 0 | 0.1317 | clear/held thing — carry |
| 9 | `{"g": "g00.p-091", "heading": 0}` | unknown | 0.0 | arm/reach — carry |
| 10 | `{"g": "g06.p+090", "heading": 0}` | unknown | 0.0 | arm/reach — carry |
| 11 | `{"g": "g07.p+180", "heading": 90, "height_delta": 0.04}` | 0 | 0.1615 | clear/held thing — carry |
| 12 | `{"g": "g07.p+180", "heading": 90, "side": -0.03}` | 0 | 0.115 | clear/finger — carry |
| 13 | `{"g": "g07.p+180", "heading": 90, "side": 0.03}` | 0 | 0.2122 | clear/held thing — carry |
| 14 | `{"g": "g07.p+135", "heading": 90, "height_delta": 0.04}` | unknown | 0.0 | arm/reach — carry |
| 15 | `{"g": "g00.p+088", "heading": 0}` | unknown | 0.0 | arm/reach — approach |

Nine candidates had I=0, so C was not asked and remains unknown. Six had I>0 but C=0; all orders/E were zero. The highest sampled I was 0.2122, with C=0. The closest reported geometric variant (g07.p+180, upright heading +90, +40 mm high waypoints) had I=0.1615 and only 2.38 mm minimum carton/turntable distance against the required 5 mm; C remained zero. Other failures included approximately 19 mm flange penetration and 33.9 mm finger penetration into public body 7. These are sampled reference refusals, not universal physical infeasibility or measured robot outcomes.

Dense held-wrist diagnostics were inspected in every brief. For g07.p+180, heading 0 had about 100.19 degrees total held rotation and a reach refusal; +90 had about 130.19 degrees path, 122.72 degrees excursion and 89.67 deg/s scene peak rate, with improved arm feasibility but a clearance refusal. The +40 mm high-path variant retained 130.19 degrees path and reduced the scene peak to 81.55 deg/s. Greater wrist rotation was not treated as a success prediction. No accepted bundle existed to inspect or freeze.

The fixed proposed terminal request, identical in the nominal plan and every scored candidate, is:

```json
{"at_world": [-0.4, -0.535, 0.9175], "direction": [1.0, 0.0, 0.0], "guard": 0.3, "retreat_m": 0.06, "skill": "scripted_touch", "travel_m": 0.06}
```

It is retained only as an unexecuted request. The hand-empty/withdrawn handoff, fresh measured-state surface/IK/collision check, fixed-point correspondence, pad effect and door closure are pending and unverified. With abstention there is no executable transport to trigger that stage. There is no target-motion detection, alternate aim, retry, legacy free-hand press/push, or native validation.

Measured active process time was 52.428 s, including 5.099 s startup and 0.379 s finishing. An additional conservative 2.000 s is charged for external artifact preparation/inspection, for 54.428 s total against 60 s. The unchanged candidate log ends at t=46.948 s. Planning wall at report creation was 356.8 s against 600 s. All 15 trials were retained; no resource refusal or overrun occurred. The script stopped after its 52-second scoring admission cutoff, reserving the remaining active budget for finalization and checks. There was one process/context, no child search worker, no agents spawned, and no simulator/S0/rehearsal execution.

Local assert checks confirmed 15 logged trials, monotonic log time, empty choices, zero ordering, null F, explicit set-down, exact six-field touch schema, explicit32 sealed collision mode and resource limits. This is an artifact consistency check, not the operator's full runner preflight. Only named public contracts, current sealed observation/appearance/mesh, documented API outputs and pinned experience were consulted; no implementation body, prior attempt, judged record or historical card was inspected.

Skipped: native execution, terminal measured-state admission, and exhaustive untested parameter coverage. Risk: this abstention establishes no successful acquisition, insertion, upright release, closure or whole-task outcome.
