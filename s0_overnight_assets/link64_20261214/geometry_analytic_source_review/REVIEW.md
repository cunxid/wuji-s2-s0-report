# Native distance failure: source-supported boundary and regression

The six historical failures are **native ellipsoid–sphere signed-distance/witness failures**, not observed errors in the exported rigid transform, ellipsoid sizes, or compiled mesh points. All six fail the unchanged 2 µm analytic gate; the maximum remains 0.00029090909090907953 m. The original and reconstructed native values and witnesses are identical in each failing case. The observer performs no distance calculation.

The numerical defect is narrowed to a broken affine-weight invariant in the native query path. The exact internal branch is **not proved** by the retained evidence. Do not state that an observer fix or a validated native fix exists.

## Existing evidence, not rerun

`historical_analytic_summary.json` projects the sealed complete 1,578-comparison report. All six rows name `fixed_ellipsoid`; there are no mesh analytic rows in that counter. Four fail at zero requested gap (direction indices 1, 7, 18, 19); two fail at 1 mm (24, 25). The 1,890-query export/reconstruction parity gate is distinct, including the 312 mesh queries. A sampled native-parity pass is not an analytic mesh-distance certificate.

The older native ellipsoid-only diagnostic is already complete, with both original 100 iterations / 1e-10 CCD tolerance and predeclared stricter 1000 / 1e-12 settings. Both have exactly the same 156 sample outputs, six failures and maximum; native parity error is zero and probe-center error is zero. The binary was MuJoCo 3.8.0, SHA256 `310954fe9571d4a61a407b2345ab0142c2664549857e9a7a4eab37f4e93be27c`, with native CCD enabled. Tightening the convergence controls did not cure these saved cases. Neither setting nor any acceptance threshold is changed here.

The already-run independent standard-library support check covered all 156 directions/gaps. For ellipsoid radii a and unit normal n, p=a²n/||an|| lies on the surface with normal n. The center is p+(r+gap)n, with r=12 mm and r+gap positive for all six tested gaps. Convex projection gives the intended nearest point and signed sphere gap. Its saved maximum analytic error is about 1.1e-16 m. A radius/diameter error, normal-construction error, second mesh scale, margin inflation, or 2 µm frame error is unsupported by these receipts.

The sealed witness analysis is more diagnostic than distance alone. Every failing sphere witness lies off the 12 mm sphere; the worst is 37.890271371107016 mm from its center. Undoing only the native sphere-radius witness shift gives s*center rather than center (scale-relation residual below 4.9e-14 m). The worst scale is 0.9757575757575739. These results were already computed and sealed; this review did not recompute them or replace any distance.

## Source trace and remaining uncertainty

Pinned primary source is MuJoCo 3.8.0 commit `34d69ad4cb1a21846b8297e2bc5e68a4938276c1` in the earlier diagnostic's sealed `mujoco_sources` folder.

- `engine_collision_driver.c:46` sends sphere/ellipsoid to the convex path. `engine_support.c:520-545,573-577` dispatches to native CCD with zero margins when enabled; the saved diagnostic confirms that flag.
- `engine_collision_convex.c:181` implements point support by copying the sphere center. `engine_collision_gjk.c:2232-2277` temporarily shrinks the sphere to that point, runs GJK, restores support and subtracts the radius for an exterior center.
- `engine_collision_gjk.c:298-306` reconstructs witness points by a linear combination of support vertices. Since every sphere-point support is the same center, a valid convex combination must reproduce that center exactly up to floating-point roundoff. The saved scaled-center signature therefore identifies a partition-of-unity failure in this path, conditional on the pinned source matching the recorded binary.
- `S2D`, lines 658-747, computes expanded minors and cofactors independently, then divides each cofactor by `M_max`. In exact arithmetic their sum equals `M_max`; cancellation can break that identity numerically. This is a concrete unnormalized branch consistent with the observed scale error. S3D instead sums its own cofactors for its denominator; S1D uses a line projection. S2D may also be reached through S3D's face fallback.

No simplex, lambda values, subdistance branch, or GJK termination reason was saved. Thus “S2D caused all six” is a hypothesis, not a trace-proven root cause. The defect could involve an earlier degenerate projection or another weight-producing path. More iterations/tighter convergence already failed historically and do not resolve this ambiguity.

## Smallest justified action: preserve the regression; no observer change

No producer repair is supported by these six failures. An upstream numerical change also is not justified as a proven repair without the missing internal trace. Normalizing same-sign S2D cofactors by their own sum would enforce one affine invariant, but would not repair inaccurate cofactor ratios, prove simplex optimality, or address degenerate branches. An untested scratch candidate was withdrawn before this seal at root's direction. **This sealed packet contains no proposed upstream patch.** No local MuJoCo package, library, live source, immutable release, observer, threshold or qualification result changed.

`REQUIRED_TESTS.md` records the smallest existing regression and the optional evidence needed only if a future native-distance repair is pursued. Reuse the existing diagnostic and full authored fixture. No task motion, scene, policy or new regression framework is needed. No native investigation or upstream fix is a prerequisite for the separately selected public settled-pose route.

## Pose provenance versus geometry accuracy

The fixed observer's producer bytes match between `diag_l64pg2` and mb2 (`282bfc12bda57abeb9e850671f022dd763f9be6beab57af57643bc8c5c59bcd3`). `project()` copies already-compiled `geom_pos/quat/size`, recorder-data `geom_xpos/xmat`, and compiled mesh vertices; no native distance API is called. Existing authored convention/frame and reconstruction checks are evidence for that bounded projection, independent of these six native distance failures.

It is nevertheless **not a replacement for gt_look's domain**. The observer deliberately excludes free-joint/mocap/articulated ancestors and visual-only geoms; it exports separate fixed collision geoms and vertex sets, without the loose body's visual triangle topology or object-number association. Generic `loop/gt_look.py:69-95` selects loose free-joint bodies and prefers drawn mesh parts, combines their triangles in body coordinates, and `:103-110` creates another direct MuJoCo scene and steps 0.5 s. Those are different domains and state provenance.

A truthful current-runtime loose visual mesh/pose needs same-session public body/mesh fields with body/geom/mesh identity, compiled-frame convention and sealed runtime/state association. It must preserve the normal numbered-object association instead of assigning numbers manually. It must not reuse the fixed observer's invariance claim for bodies allowed to move, or copy its hull vertices as a visual triangle mesh. Root has selected reuse of the existing public `xpos_settled`/`xquat_settled` route with strict start==settled mapping. This avoids requiring a new geometry exporter; that mapping and source association must be checked by its own packet, not inferred from these distance results. This review did not inspect or change those task/session arrays.

The native distance defect does not logically invalidate a faithfully captured rigid pose. Conversely, valid pose provenance does not establish support containment, collision distance, C, physical grasp/tracking success or a deadline. No activation or promotion follows. All six historical analytic failures remain failures.

## Work performed

Read only generic source, authored synthetic public evidence and sealed review receipts. New /tmp text and narrow public summaries were written. The untested scratch C candidate was removed before sealing. No task/private scene, judge/rule, raw task record, checkpoint or record metadata was opened. No Python/import/NumPy, test, native run, compiler, model request, release build or live/frozen edit was performed. Root retains the native reservation. Per root's latest report, bound b1 stopped at pre-adapter admission and b2 stopped after bind before its first execute; no observed bound pair exists. Bound qualification remains absent.
