# t16_block_tower — first attempt: abstention

The full public instruction is: “Put the block on top of the tower inside the cubby. Roll it into a side pinch so you can lower it beneath the upper shelf, then release it.” No replacement placement, omitted roll, alternate object or alternate backend was selected.

The required loose block is the same-run public `ground_truth.loose_bodies` entry `block`, with mesh `gt/block.stl`, center approximately (-0.390000, -0.400000, 0.976199) m and 42.4 mm cube extents. Its observed local x axis is world x; the nominal demand uses a 90-degree relative roll about that cube face-normal axis through the mesh origin. The local +y face initially points world +z and would point world -y after this roll with unchanged carry attitude. A cube has no shaft. Side-pinch acquisition and retention are not established by these reference directions.

The support is public loose-body geometry `tower_mid`, centered at (-0.280000, -0.270000, 0.953597) m. Its top is 0.974796532 m; nominal placed block center is (-0.280000, -0.270000, 0.995996531) m. The recorded nominal 2 mm center target is deliberately narrow on the equal-size support; it is not a measured stability or accuracy bound. Full-footprint containment has zero nominal size margin. The roof obscures the tower in the camera. The nominal plan retains acquisition, free-air in-hand roll, entry under the shelf, descent and release. Its interior waypoints are unscored demand geometry, not an admitted clearance claim.

## Observation/interface stop

All current public numbered objects 0–11 were queried through `ctx.thing`. None returns the required block mesh. Object 8 is the box/composite mask and has `mesh=null`; object 0 is the larger composite mask and has `mesh=null`. Object 7 is visibly the cubby and returns `tower_mid` only via an explicitly marked proximity association; that is not the required carried block and was not substituted. The marked/RGB/depth images, grid, joints and all three public GT STL meshes were inspected. The meshes and their bounds are recorded in `geometry_receipts.json`.

The operator supplied a neutral interface clarification: there is no documented standalone loose-body selector that creates an exact numbered carried-world exclusion. Invented segments, nearest-number substitution, alternate worlds or weakened association are unsupported. This is a specific observation/interface limitation, not proof that the physical goal is impossible. Further grasp/path/timing samples cannot repair the absent identity through the available contract. Sources remained frozen.

## Experience

Pinned memory digest: `4519f52df7bb5bfeb319a9c57053a1ad89bff3625b004a373295d9ac50bb986b`.

Before constructing any candidates, the documented dictionary form of `ctx.experience` was queried with the explicit public block mesh for face-direction change and for acquisition. Query IDs:

- `a88961b3159f2c3992075e5a2f2224b16a07e01d1485d041c44d96b645a58e0a` (face direction).
- `f41d2605c5648f080e27fe6ab4f9bba24877f22ddfa6a45f05ae6b4e386d4f52` (acquire).

Both returned no recipes, `mesh_binding=null`, insufficient execution evidence and `scene_execution_validated=false`. They cite `acquire_before_reorientation` and `preserve_reference_context` as conditional strategies, not task-specific plans or qualified success evidence. The face-direction query correctly leaves shaft direction null; the operator confirmed the handle-only axial retrieval branch cannot be relabelled for a cube. Support-condition matching also remained incomplete because the block rests on a raised box top, not the documented horizontal-table example. The lookup reports unresolved scene/canonical collision correspondence. No recipe was applied. Library-written `experience_used.json` retains the exact query and memory provenance.

## Coverage, timing and selection

One persistent `tn.open(LOOK)` process was used. Startup, public API preparation, mesh/grid preparation, both memory lookups and library finish were timed at 1.869210 active seconds. An additional conservative 1.000000 seconds is charged for external file/image/setup/report work; total charged active time is 2.869210 seconds of the 60-second cap. No resource refusal occurred. The canonical wall budget began 2026-12-15 10:12:02.699617 UTC and ends 10:22:02.699617 UTC; completion precedes that deadline.

Candidate count: **0 of 64**. No candidate was built or scored, so there are no rejected motion samples, selected bundles, arm margins or held-wrist diagnostics. The empty `candidates.jsonl` was created through `tn.Log`; `ctx.write_chosen([])` wrote the empty selection and experience log. No output candidate, bundle, chosen or experience record was hand-edited.

Nominal bounds cover only the intended task: grasp unspecified until exact identity exists; outside-cubby carry height 1.04–1.10 m; entrance under the upper shelf; center placement within 2 mm; a relative cube quarter-roll. None of those parameter combinations was tested. `with_grasp`, scoring and any simulator/native execution were not invoked because the missing carried identity blocks their valid use. C, I, F and E are all unknown. Acquisition, actual side pinch, retained roll delivery, collision clearance, set-down and stable exit are unmeasured. No wrist path/excursion/rate exists to inspect.

Stopping reason: unsupported exact carried-object association in the approved observation/API, confirmed by neutral operator clarification. The complete public demand is retained in `plan.json` with `NO_PLAN`; there is no admitted executable plan. No task metadata, judge/private data, historical cards, other attempts or implementation source was inspected.
