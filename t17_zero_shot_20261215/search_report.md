# t17_shape_sorter — first attempt: abstention

No executable first choice remains. `chosen.json` was written as an empty selection through `ctx.write_chosen([], OUT)`. Two C/IK-admitted references were saved, then rejected during the mandatory dense release-goal review. No native execution, rehearsal, policy, simulator, hidden probe, or candidate rescore occurred. Their bundles remain as evidence only; neither is a fallback selection.

## Complete requested effect and current geometry

The current instruction is: “Turn the triangle block in your fingers to align its profile, then post it fully through the matching hole.” The plan includes acquisition, free-air in-hand alignment, carry to the matching upward opening, and release for a complete drop inside. An isolated turn would not satisfy it.

Selected loose body #1 is `block`, bound by the current catalog and STL, with mesh extents 51.9616 × 45.0000 × 42.4000 mm. The measured mesh middle is (-0.391497801, -0.451248942, 0.911193793) m. Its local triangular vertices have planar coordinates (-0.0259808,-0.015), (0.0259808,-0.015), (0,0.030), at z=±0.0212 m. The body starts at approximately +60° yaw.

There is no shaft. Preserve the triangular prism normal near world +z while rotating the triangular profile -60° about local +z, through the triangle centroid (0,0,0), with a still wrist. The final local +y profile direction is world +y. The explicit geometric contract validates this normal-axis line, pivot, and face direction; it does not claim a handle-centerline recipe or physical turn delivery.

The matching triangular opening was associated visually with exact current sorter contact body #14. Its fixed mesh parts expose hashes and conservative transformed AABBs, not aperture vertices. The operator supplied neutral field semantics for the already-sealed `look.json.body_geometry`; no source/run paths were followed. Current image/grid and lid-part geometry support nominal release-middle xy=(-0.3225,-0.2925) m, lid top approximately z=0.990 m, and observed interior-floor top z=0.898 m (box geom246). Image-estimated aperture size is roughly 62 × 52 mm with about 3 mm geometric uncertainty, recorded separately from the 2 mm intended release-region allowance. This does not certify an aperture fit. `geometry_notes.json` retains the image-plane fit and manually selected pixels; the conservative lid bounds constrain the nominal target independently.

The final nominal keypoint is release middle (-0.3225,-0.2925,1.036) m, with `through:true`, downstream `support_z:0.898`, and an unchanged `tolerance_mm:2`. The normal set-down-at-rest sentence does not apply to the through-mode last keypoint, per neutral schema clarification. Initial samples 1–2 used the rim plane 0.990 as support before that clarification and both failed arm reach. Samples 3–12 use the observed interior floor. This was an offline schema correction, with all prior samples/time retained.

## Experience and provenance

Pinned memory digest: `c0ca04514992800ceb9ecac9ed86b9e1867498eaa4097bdbb9996efeb087794c`.

- Face-direction query ID: `b35cb38be4d26c58caad93eea3d06f69d1ad96295cc32c57eb245c8d66062e23`.
- Acquisition query ID: `1d913020a4cfa1b2c8fc3ab41db5d449bb84b3d8d16d41f4c3255bbcdec77869`.
- Returned strategy IDs: `acquire_before_reorientation` and `preserve_reference_context`, revision 1.
- Both responses report collision identity verified, visual difference, insufficient execution evidence, and no compatible recipe. Recipe IDs and source-outcome evidence IDs are absent; no recipe was applied or invented.
- The face query correctly omitted a shaft declaration. No axial experience strategy was obtained by relabeling the prism as a handle.
- The library's `experience_used.json` retains the pinned digest and identical query IDs. The final API-only selection review repeated those identical queries in a second context solely to preserve the public memory log when writing abstention; it generated/scored zero additional candidates.

Only the named public briefs, current LOOK, current STL geometry, documented public tn outputs/signatures, own candidate/reference artifacts, and neutral operator schema clarifications were used. No forbidden judged, historical, private, task-source, original-scene, old-attempt, or implementation material was read. No contamination occurred.

## Bounds, tested coverage, and adaptation

Declared bounds: all usable returned constructor grasps at 60° yaw enumeration; independent acquisition along/side offsets ±20 mm; raise 0–30 mm; settle true or false/frozen; intermediate carry-height delta -20 to +60 mm; xy placement delta ±1 mm each within the 2 mm region; total -60° turn in 1–3 cycles of 1–4 s, strokes or continuous with still wrist; carry speed 0.10–0.20 m/s; fixed carrier heading 0°.

Tested coverage: 12 complete candidates in five closed-log batches (2, 4, 3, 2, 1), one persistent Context/search process, `workers=1`, `TN_MAX_WORKERS=1`, no child workers. Five constructor recordings and several acquisition yaws were covered. All used the nominal path, 0 along/side offsets, 0 placement offsets, 0 carry-height delta, 0.15 m/s carry, and one -60°/2 s stroke cycle. Raise was independently varied at 0, 20, and 30 mm, with both return-to-recording and persistent-raise variants. No bound experience prefix existed.

Initial arm failures prompted constructor/relative-pose changes rather than edits to the placement goal. Table-clearance failures prompted acquisition raises. The 20 mm raise with settle=true removed the initial approach refusal but returned the flange into the table during contact; the final bounded sample kept that same raise with settle=false and passed C/IK. Finger/tool overlap and table contact were kept distinct. Untested offset, timing, yaw, and path combinations remain coverage limits; this search does not establish physical infeasibility.

| # | Parameters | C | I | First failing/limiting stage |
|---|---|---:|---:|---|
| 1 | `{"g": "g00.p+060"}` | None | 0.0 | arm / reach / carry |
| 2 | `{"g": "g00.p+120"}` | None | 0.0 | arm / reach / approach |
| 3 | `{"g": "g00.p+000", "support_schema": "interior_floor"}` | None | 0.0 | arm / reach / approach |
| 4 | `{"g": "g00.p-060", "support_schema": "interior_floor"}` | None | 0.0 | arm / reach / approach |
| 5 | `{"g": "g00.p+180", "support_schema": "interior_floor"}` | None | 0.0 | arm / reach / approach |
| 6 | `{"g": "g02.p+180", "support_schema": "interior_floor"}` | 0 | 0.0508 | clear / binder /  |
| 7 | `{"g": "g03.p+180"}` | 1 | 0.1887 | arm / joint_speed / contact |
| 8 | `{"g": "g11.p+180"}` | 0 | 0.1066 | clear / finger / approach |
| 9 | `{"g": "g01.p+060"}` | 0 | 0.3177 | clear / wrist flange / approach |
| 10 | `{"g": "g01.p+060", "raise": 0.02, "settle": true}` | 0 | 0.3056 | clear / wrist flange / contact |
| 11 | `{"g": "g11.p+180", "raise": 0.03, "settle": true}` | 0 | 0.2464 | clear / finger / approach |
| 12 | `{"g": "g01.p+060", "raise": 0.02, "settle": false}` | 1 | 0.3211 | arm / joint_limit / leave |

## Dense reference review and final decision

The former rank 1 is candidate 12, constructor `g01.p+060`, raise=0.020 m, settle=false, trajectory SHA `c7bc3f43c15bbe10`: C=1, I=0.3211, F=null, E=null, order=C×I=0.3211. Its limiting arm diagnostic is joint4 within 0.08 rad of its limit in the leave phase at row852. Reported finger room and carry room are 20.0 mm, with flange nearest distance 46.5 mm. These are reference diagnostics.

Its generated turn runs rows241–440, with the entry check including row240. The full scene and flat-copy axis/face contracts pass; scene face-end error is about 0.00133°, retained through last-held row557. Held-wrist path is 10.4846°, excursion 7.4001°, peak rate 26.6819°/s. The object reference requests a -60° relative turn; retained contact, physical turn, acquisition, and stable release remain unknown.

At generated release row558, however, the **actual saved mesh middle** is (-0.318188090,-0.284871235,1.040519622) m. Its lateral error from the fixed nominal target is **8.763026 mm**, exceeding the declared 2 mm allowance. The generated K6 record is `met:false`, nearest full-position error 8.50 mm. The second C/IK-admitted candidate (candidate7, C=1/I=0.1887/F=null) has lateral release error 8.772435 mm, so it also fails the goal review. `selection_review.json` records both measurements. The review transforms the saved mesh-object pose by `middle_in_its_frame`, not the NPZ field named `middle`.

The first reference's release bottom is approximately1.01932 m, above the lid, but after-release xy still moves toward the target. At the final saved row its bottom is approximately0.88300 m, below the declared interior support top0.898 m. This is preserved as a generated-reference discrepancy, not a prediction of the physical fall. The reference does not simulate the drop, certify aperture clearance, or establish full posting.

The tolerance and target were not enlarged or offset to hide the mismatch. No alternative was promoted. The ordinary public API wrote abstention after review, without editing candidate logs, bundles, or experience logs by hand and without further candidate scoring. `selection_review.py` contains an assert-based check that both saved releases exceed the unchanged tolerance before clearing selection.

Stopping reason: no whole-goal-admitted choice after dense review, plus the bounded active-time reserve needed for saving/review. C/IK admission alone cannot satisfy the complete requested effect. Further parameter coverage or a generic generation fix would require separately authorized work; this first attempt is complete as an abstention.

## Time and resources

- Candidate count: **12/64**; no resource refusal occurred.
- Persistent search active time, including initial import/context/query preparation and final bundle writing: **52.350605 s**. Recorded search-process wall time was 268.899626 s; closed-log review waits are excluded from active time.
- API selection-review process, including its own startup/import/query/output: **2.874504 s**; zero candidates scored.
- Combined measured active work: **55.225109 s**. Conservatively charge a further **2.000000 s** for short external geometry, batch preparation, artifact inspection, final report/validation work; total accounted active work is **57.225109/60 s**. No overrun.
- Canonical wall start:2026-12-15T11:36:33.709426+00:00; report time:2026-12-15T11:44:06.744334+00:00; elapsed at report:453.035 s, below600 s. `s2_finished.txt` is written after this report and required-output checks.
- Before search, MemAvailable was43,710,080 KiB (above14 GiB); GPU free30,548 MiB (above4 GiB reserve). Only one search worker and one heavy process were used. No guard was bypassed.

No native physical checks were performed. Acquisition/retention, precision alignment, aperture passage, falling/contact dynamics, loaded behavior, and final settling remain unknown; F remains null throughout.
