Independent public-reference review: T17 first attempt

Both saved candidates miss the declared 2 mm lateral release allowance. This is a reference-conformance finding, not a physical task verdict. The public result projection is state=not_executed, native_executions=0, judged_word=null; chosen.json contains no selected candidate.

The unchanged release-middle target is [-0.3225, -0.2925, 1.036] m. through=true means release above an upward opening. The separately declared 0.898 m support is a nominal downstream floor, not a rim or an at-rest last keypoint. LOOK contact object 14 joins exactly to sorter and box geom 246; its actual top is 0.898 m and its bounds are [[-0.36500000000000005, -0.333, 0.89], [-0.198, -0.16799999999999998, 0.898]] m.

The material middle is the exact LOOK own-frame point [2.0816681711721685e-17, 0.007499999414729086, 0.0] m, checked against actual block.stl bounds. It is transformed by each saved thing pose (xyz + wxyz). No NPZ array named middle was read. The STL extents are [51.96160078048706, 44.99999899417162, 42.399998754262924] mm.

All rows are zero based. release_row is the onset of phase 6 (release_reverse), and the reference interaction flag stays true afterward. “Last pre-release” is release_row-1; “last interaction” and “first free” are separately reported. None of these nominal flags establishes physical holding/contact.

| Candidate/frame | Role | Row | Actual material middle xyz (m) | Error xyz (mm) | XY error (mm) | Lowest z (m) | Lowest minus support (mm) |
|---|---|---:|---|---|---:|---:|---:|
| bundle_1/scene | last_pre_release_row | 557 | -0.318168, -0.284836, 1.041319 | +4.332, +7.664, +5.319 | 8.804 | 1.020118 | +122.118 |
| bundle_1/scene | release_onset | 558 | -0.318188, -0.284871, 1.040520 | +4.312, +7.629, +4.520 | 8.763 | 1.019319 | +121.319 |
| bundle_1/scene | last_interaction_true | 579 | -0.318728, -0.285826, 1.023756 | +3.772, +6.674, -12.244 | 7.667 | 1.002555 | +104.555 |
| bundle_1/scene | first_interaction_false_after_hold | 580 | -0.318758, -0.285879, 1.022958 | +3.742, +6.621, -13.042 | 7.605 | 1.001758 | +103.758 |
| bundle_1/scene | final | 877 | -0.322500, -0.292500, 0.904202 | +0.000, -0.000, -131.798 | 0.000 | 0.883000 | -15.000 |
| bundle_1/bench | last_pre_release_row | 558 | 0.187008, 0.030947, 0.143853 | +8.522, +0.078, +5.853 | 8.522 | 0.122653 | +122.653 |
| bundle_1/bench | release_onset | 559 | 0.186971, 0.030947, 0.143054 | +8.484, +0.078, +5.054 | 8.485 | 0.121854 | +121.854 |
| bundle_1/bench | last_interaction_true | 580 | 0.185943, 0.030937, 0.126286 | +7.457, +0.068, -11.714 | 7.457 | 0.105085 | +105.085 |
| bundle_1/bench | first_interaction_false_after_hold | 581 | 0.185885, 0.030937, 0.125488 | +7.398, +0.068, -12.512 | 7.399 | 0.104288 | +104.288 |
| bundle_1/bench | final | 879 | 0.178486, 0.030869, 0.006306 | +0.000, +0.000, -131.694 | 0.000 | -0.014896 | -14.896 |
| bundle_2/scene | last_pre_release_row | 463 | -0.318163, -0.284828, 1.041501 | +4.337, +7.672, +5.501 | 8.813 | 1.020301 | +122.301 |
| bundle_2/scene | release_onset | 464 | -0.318183, -0.284863, 1.040702 | +4.317, +7.637, +4.702 | 8.772 | 1.019502 | +121.502 |
| bundle_2/scene | last_interaction_true | 469 | -0.318292, -0.285055, 1.036709 | +4.208, +7.445, +0.709 | 8.552 | 1.015508 | +117.508 |
| bundle_2/scene | first_interaction_false_after_hold | 470 | -0.318315, -0.285096, 1.035910 | +4.185, +7.404, -0.090 | 8.505 | 1.014709 | +116.709 |
| bundle_2/scene | final | 783 | -0.322500, -0.292500, 0.904202 | +0.000, -0.000, -131.798 | 0.000 | 0.883000 | -15.000 |
| bundle_2/bench | last_pre_release_row | 465 | -0.066702, -0.177409, 0.143463 | -4.184, -7.403, +5.463 | 8.503 | 0.122263 | +122.263 |
| bundle_2/bench | release_onset | 466 | -0.066683, -0.177376, 0.142664 | -4.165, -7.370, +4.664 | 8.465 | 0.121464 | +121.464 |
| bundle_2/bench | last_interaction_true | 471 | -0.066581, -0.177195, 0.138670 | -4.063, -7.189, +0.670 | 8.258 | 0.117469 | +117.469 |
| bundle_2/bench | first_interaction_false_after_hold | 472 | -0.066559, -0.177156, 0.137871 | -4.041, -7.150, -0.129 | 8.213 | 0.116670 | +116.670 |
| bundle_2/bench | final | 785 | -0.062518, -0.170006, 0.006324 | +0.000, +0.000, -131.676 | 0.000 | -0.014877 | -14.877 |

The flat copies are independent bench/recording frames, with support z=0. Their nominal target z is 0.138 m. Target XY is recovered using the paired initial mesh poses, not by comparing untransformed scene coordinates. Scene and bench have different row counts/release indices and slightly different samples. Their z mapping changes between initial ground and landing, so no global 3D rigid alignment is assumed.

| Candidate | Bench target xyz (m) | Bench-to-scene yaw | Scene / bench release onset | Scene / bench last interaction |
|---|---|---:|---|---|
| bundle_1 | [0.17848619692023784, 0.030869047717451723, 0.138] | 60.000000 deg | 558 / 559 | 579 / 580 |
| bundle_2 | [-0.062517845667075, -0.17000605981354555, 0.138] | -179.999999 deg | 464 / 466 | 469 / 471 |

| Candidate/frame | Object XY travel after release onset (mm) | Object XY travel after first free (mm) | Wrist XY travel after onset (mm) | First row within 2 mm XY | Closest XYZ error after turn (mm) |
|---|---:|---:|---:|---:|---:|
| bundle_1/scene | 8.763 | 7.605 | 0.000 | 659 | 8.498 |
| bundle_1/bench | 8.485 | 7.399 | 0.000 | 659 | 8.208 |
| bundle_2/scene | 8.772 | 8.505 | 0.000 | 565 | 8.503 |
| bundle_2/bench | 8.465 | 8.213 | 0.000 | 566 | 8.214 |

The final scene XY matches the target after the measured post-release lateral correction. The final scene lowest vertex is z=0.883 m, 15 mm below the stated floor top; the entire final XY footprint is inside geom 246 and the reference overlaps its full 8 mm thickness. Flat-copy final lowest points are about -14.896 and -14.877 mm below their nominal zero support. These are the saved sink-reference endpoints, not predicted landings or evidence of actual interpenetration.

The plan includes the complete intended order: acquire, turn the profile -60 degrees in the fingers about its own z through the mesh origin, carry the alignment, then release over the upward opening. Independent pose measurements give -60 degrees object rotation relative to the wrist for both candidates/frames, with zero wrist translation and rotation over the declared turn. Because the pivot is mesh origin and material middle is 7.5 mm off-axis, its material middle legitimately moves during this turn. The end working-face error is about 0.00133 degrees in the scene frame. The saved turn and delivery stages are present; release placement misses the declared allowance, and full passage/settled support cannot be established by this kinematic reference.

Exact aperture clearance is unknown. The public fixed-lid payload provides per-geom bounds and mesh vertex hashes but no fixed-lid mesh vertices. No aperture was reconstructed from bounding boxes; no target or tolerance was adjusted. Images/grid and the unused cube STL are pinned as allowed inputs, not treated as a clearance certificate.

Method: stdlib + numpy + scipy Rotation + trimesh only; no harness/runtime imports, native session, model, policy, scene execution, or native reproduction. No planner report/selection review, source implementation, task metadata, task snapshot, judge/evaluation, prior reports, or record arrays were read. Result fields were projected only to state/native_executions/judged_word. Input paths/SHA256/byte sizes are in input_sha256.json, literal permitted/loaded arrays in array_allowlist.json, and full compact numeric measurements in measurements.json. The script checks mesh-middle parity, exact support/body joins, declared targets/tolerances, release metadata parity, and unchanged input SHA pins.

Reproduce:

```bash
PYTHONDONTWRITEBYTECODE=1 /home/jimmy/workspace/wuji-rl-gmt/.pixi/envs/default/bin/python -B /tmp/t17_public_reference_review_20261215/measure.py
```

Not checked: physical grasp/contact, execution tracking, fall dynamics, or exact aperture clearance. Risk: none of these references or flags can certify physical task success.
