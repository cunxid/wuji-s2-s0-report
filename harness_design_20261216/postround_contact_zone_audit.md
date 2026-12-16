# Operator contact-zone audit — 2026-12-16

Conclusion: the three public refusals follow the existing spatial-permission contract. No dropped `size_m` input or collision-provider defect was found. The fixed sweep differs from source-mesh hand bounds, but that alone does not prove that contact permission should expand. Keep current contact regions and the 5 mm clearance unchanged; retain this as operator learning and an unimplemented compiler-policy proposal.

## Public evidence and source trace

- `api.py:7656,7741` routes execution and preview through `_grasp_scripted_parts`; there is one geometry builder.
- `api.py:7818–7858` reads a Pose region's world-axis `size_m`, creates its padded contact slab, and separately retains `held_object` geometry for carrying. `api.py:7918–7930` unions that slab with a palm-frame sweep whose transverse interval is fixed at ±70 mm (`api.py:479`).
- For top-down/yaw-zero geometry the final Y half-span is `max(region_y_span/2 + 30 mm, 70 mm)`. Both 60 mm and 80 mm region spans therefore produce 70 mm. Pure fake-compiler checks for 40/60/80/100 mm spans returned 70/70/70/80 mm; no motion occurred.
- `providers/planner.py:1367–1372,1409` forwards the box, permits only fingers, and keeps the target enabled for these segments. `providers/collision.py:434–486,864,892` tests the MuJoCo contact midpoint against this spatial region. Outside it, the usual clearance still applies.
- First and variant2 have midpoint Y 4.260273 mm outside the same upper bound; clearance is 4.821688 mm against 5 mm. Variant4 has midpoint Y 4.237451 mm outside, with clearance 4.915213 mm. Those are expected refusals. Increasing palm gap changed Z, not the transverse sweep bound.
- Current `api.py`, planner and collision source hashes exactly match the public previews' pinned hashes. Only requests, preview results and runtime pins were read. Full numerical evidence is in `public_preview_evidence.json`.

## Geometry evidence, separate from permission policy

Existing `covered_hand_calibration/measure.py` and `test_hand_geometry_profile.py` were reused. XML/STL FK places the cupped thumb at local +Y 72.314140 mm bare / 72.313055 mm covered; the extrema are inside the existing forward/knuckle slab. Open reaches +111.616 mm. Thus the informal compiler comment about covering the closing-finger sweep is broader than what the fixed ±70 mm box actually encloses. It is not an authoritative requirement to exempt every finger vertex.

`sweep_source_check.py` measures all six requested preshape→closure paths. It bounds the continuous linear joint-angle interpolation by 513 FK samples plus a per-link derivative bound: each ancestor's angular change times a conservative ancestor-to-vertex radius. The maximum between-sample pad is 0.292 mm. Bounds use all collision mesh vertices before slab clipping, so they also contain their convex hulls and hull/slab intersections. Full XYZ bounds and source hashes are in `sweep_bounds.json`.

| Requested path | Bare continuous Y bounds, mm | Covered continuous Y bounds, mm |
|---|---:|---:|
| cup→cup | −55.911, 72.314 | −55.818, 72.313 |
| cup→close | −56.032, 72.464 | −55.938, 72.463 |
| open→cup | −67.866, 111.724 | −67.813, 111.724 |
| open→close | −67.986, 111.873 | −67.933, 111.873 |
| splay→cup | −56.068, 113.253 | −55.974, 113.252 |
| splay→close | −49.419, 104.939 | −52.715, 104.938 |

Covered identity is exactly `958b0a62f80feef72cd92d23dc86ab1e95ce99e82aa54c9d54b5d8960f26683d`. Existing profile checks reject unknown identity, incomplete covers/offsets, or unverified model equivalence. Left fallback is the existing mirrored bare-hand contract; no separate left XML recalibration was performed.

## Unimplemented bounded compiler-policy proposal

Only if the operator explicitly adopts a policy of permitting the requested forward preshape→closure sweep: put per-path, per-profile transverse bounds in the existing `HandGeometry` calibration, select the verified covered right profile or bare/left mirror, and use those bounds in the shared builder. Preserve the existing target-box union and forward/depth/knuckle cutoffs. To permit positive-distance contacts of that sweep, its transverse bounds need `CONTACT_MARGIN_M / 2` for the provider's midpoint convention; this changes permission, not the clearance threshold. No universal maximum across unrelated preshapes and no task coordinates are needed.

Potential reach: `HandGeometry`, `_grasp_scripted_parts`, the existing calibration script/receipt and `test_hand_geometry_profile.py`, a generic compiler-policy regression, and neutral grasp documentation. Both preview and execution inherit the shared change. No signature, registry, export or provider modification is necessary for this proposal. It is not implemented or admitted.

Scope limits: the pregrasp is free motion and has no contact-zone exemption. The calibration covers commanded approach preshape and closure interpolation, not measured physical tracking or `firm`, whose targets depend on observations. Spatial boxes do not isolate object identity. An unrelated obstacle in any newly allowed strip would also become exempt. Rotated AABBs can enlarge empty permitted volume. The proposal cannot promise capture, safety in clutter, or acceptance of the old task preview.

## Checks and disposition

- Existing focused suite: 41 passed (`test_grasp_preview.py`, `test_planner_contact_diagnostics.py`, `test_hand_geometry_profile.py`, and the existing scripted-zone compiler test).
- `test_contact_sweep_regression.py` is explicitly a proposed-policy experiment, not an established correctness regression: 24 current-compiler cases fail the new enclosure policy; 24 measured-proposal cases pass. Four additional checks pass for rigid classes, outside-region contacts, self collision, unchanged X/Z bounds in the axis-aligned fixture, and the explicit new admission of an unrelated obstacle in the added strip. The last behavior is a risk demonstration, not a desired safety claim.
- No repository source or Git state changed. No native model compilation, task execution, GPU work, task reopening, or probe collection. No judged-side files, task.json, evaluation/task_snapshot content, records or private channels were read. Scratch files only are under this directory.

Recommendation: record the expected max-union/midpoint behavior and the unqualified sweep-policy proposal in operator learning. Do not change current behavior from these task outcomes.
