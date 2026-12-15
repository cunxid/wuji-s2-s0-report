# t06_hinge_screw — first-attempt abstention

The public instruction is: “Tighten the loose screw on the door hinge with the screwdriver. The door stands upright and the screw axis is horizontal. The screw starts 3 mm proud and advances 1 mm per full clockwise turn: drive it fully home, about three full turns, then withdraw the screwdriver.”

## Observation and physical effect

Only the pinned public LOOK, pinned memory, task interfaces, and this attempt's runtime identity were used. Object 4 is the screwdriver; object 0 contains the upright hinge assembly; object 10 is the tool rest. The marked/RGB/depth images, grid, public loose STL and joints were inspected. No judged side, historical capability cards, other attempts, native records or source-bootstrap bundle was read.

The public hinge axis is approximately `[0.5, 0.866, 0]` through `[-0.1859, -0.1505, 1.0185]` m. The observed screwdriver's local +z shaft points approximately `[0.49366, 0.86457, -0.09389]` in world coordinates. Acquisition must precede a small whole-tool change to a horizontal shaft; shaft direction then stays fixed through the clockwise turn and axial withdrawal. The public narrow shaft and blade lie at positive local z, with the handle at smaller local z. The flat blade is broad in local x and thin in local y, giving an approximate blade face normal +y. Its engagement phase within the screw slot is unresolved. The public joint records a positive turn/feed coupling of approximately 1 mm per 360 degrees and 0.01 N m resisting friction; these are geometry/kinematics, not evidence that the tool can deliver the torque.

The task requires accumulated +1080 degrees about the handle-to-tip axis, approximately +3 mm feed along the horizontal screw axis, and a subsequent withdrawal. The public anchor supplies an axis point, not a verified millimetre-level engagement pose. `plan.json` retains complete nominal acquisition, approach, loaded-turn and withdrawal demand; it is explicitly non-executable and was never passed to candidate generation. Its pivot is a public STL tip estimate. No final support or safe-release suffix is claimed to have been constructed.

## Experience lookup

Pinned manifest digest: `feb9c0f657cb37301b74e1a91f37820a9b2c1d5f000a59b6bd99144f8609ef1b`.
Final query ID: `1e990f4e926957895f174c10d5fad4733477ea3acabc992074714ae0a454aa79`. The query specifies the preserved shaft during the turn, local +z physical centerline, local +y blade face, +1080 degrees, `scene_ground_start`, `tool_rest`, `resisting_screw_thread`, and object command mode. Lookup preceded all possible candidate construction.

Returned strategy IDs are `axial_tool_roll` revision 2 and `acquire_before_reorientation` revision 1. No recipe or failure evidence IDs were returned; execution evidence is insufficient and scene execution is unvalidated. The mesh receipt is collision-identity verified with a visual difference, which does not establish loaded use. No recipe was applied because none was compatible. `experience_used.json` is the unedited library output.

An initial diagnostic lookup used a generic horizontal support and a radial +x face and also returned no recipe (query `f4c40e18ec3953ad9f5769ad89fff449c6be3c55dfed3314e8e93a7321630dad`). The final query refines those fields to the observed tool rest and blade normal; neither response was treated as current capability.

## Active interface limitation and stopping reason

`runner/S2_PLAN.md`, “What this harness cannot run yet,” lists “the thing held against something while it is turned (a thread that resists, a knob on its shaft: not measured).” The instruction for a job needing such a motion is `NO_PLAN: motion turn_in_hand`. The repeated paired pivot/feed reference mechanics are not contact permission, torque control or measured load support. The same interface says the ordinary carried-tool `turn` action returns the tool while still on the work. No public ratchet/detent is observed on this screw, so an out-and-back action does not represent retained three-turn progress. The final demand record does not claim that a generated free-air profile completes this loaded job.

The documented unsupported-contact boundary is the stopping reason. No candidate generation or native call was used to bypass it. This is not a finding that every possible robot motion is geometrically infeasible.

## Budget, coverage and result

- Candidates constructed/scored: **0 / 0**. Active scoring time: **0 seconds**. One worker configured; no worker process or simulator launched.
- Final preflight script wall time: **1.493 seconds**. The initial preflight had a local output-schema assert mistake after valid empty-chosen output; it was corrected to inspect the `chosen` field and rerun. Both preflights together used about 2.90 seconds inside the scripts and scored no candidates.
- Planning elapsed at report writing: **134.2 seconds**, within the 600-second limit. The 64-candidate and 60-active-scoring-second limits were not approached.
- Bounds/coverage: no acquisition, grasp, carry, timing or pivot alternatives were admitted for search after the unsupported-motion preflight. There is no small initial batch or failing C/IK stage to inspect. This coverage limitation is an interface stop, not an exhausted-parameter infeasibility claim.
- First choice: **none**. `chosen.json` was generated by `ctx.write_chosen([], OUT)` and has an empty `chosen` array. No bundle exists. `candidates.jsonl` is empty by `tn.Log`.
- C, I, F and E: **unknown/unscored**. Wrist excursion/rate, arm margins and dense action geometry are unavailable because no reference was built. Acquisition, retained contact, turn/torque delivery, thread feed, withdrawal, safe exit and agreement of a native outcome with the public goal remain unmeasured.

No policy rollout, scene session, rehearsal, native feedback, freeze or execution was performed. The root operator may close this unsupported-contract abstention; it has no admissible rank 1 to execute.
