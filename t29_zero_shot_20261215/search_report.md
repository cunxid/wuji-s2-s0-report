# t29_lighter_candle / first — bounded abstention

No complete admissible first choice exists through the documented interface for the requested sequence. `NO_PLAN` records the required unsupported motion, `press_in_hand`. `chosen.json` was written by `ctx.write_chosen([], OUT)`; no candidate, bundle, freeze or native execution was produced. This is an interface limitation, not evidence of geometric or physical impossibility.

## Requested effect and current geometry

The sealed instruction is: “Light the candle inside the lantern. Turn the lighter tip-down in your fingers, press its side button and bring the tip to the wick through the top opening.” All of those stages are retained in the demand record in `plan.json`; it has no purported executable calls.

Object 1 is the lighter, initially at mesh middle `[-0.380000204, -0.400000036, 0.900606215]` m. Its public STL has 12 triangles and bounds `[-0.0106066, -0.0106066, -0.125]` to `[0.0106066, 0.0106066, 0.125]` m. The finite body-local appearance views show the metal working end at own +z and the side control on the +x face. This is source appearance evidence, not an observation of hidden surfaces or actuation mechanics. The shaft centerline is own z through `[0,0,0]`. It initially points along world +y and must change direction to world -z. A nominal -90° turn about own y through the midpoint gives that change; this is a transverse reorientation, not a shaft-preserving axial roll. The side-button face then points approximately along world +y. Button travel, activation state and needed holding force are unknown.

The exact public contact bodies are candle 9 and storm_lantern 10. Contact context is available. The eight lantern collision boxes imply a centered 64 × 64 mm top aperture with roof z = 1.140–1.148 m. The thin upper cylinder of the candle is at `[-0.331905436, -0.120685064, 1.1054]` m, with top z = 1.1096 m; it is the nominal wick geometry used in the demand record. With the +z tip downward, a tip at that upper point corresponds to mesh middle z = 1.2346 m. These geometry calculations do not establish ignition range, loaded clearance, a grasp or a supported resting pose.

Read inputs: sealed `look.json` excluding hand cards, head marked/RGB/depth images, grid, joints, the listed appearance manifest and its sole PNG, and `gt/lighter.stl`. Only direct-owned public body geometry was used. No private or historical outcome files were read.

## Pinned experience

The single `tn.open` context used memory digest `fd568a3ecba125ecc32f48ac8c8f96d11b4664ea26fa17d97f9f2d8a8b04165d`. Before any construction it queried:

- `shaft_direction` with changed shaft direction: query `0d59bb1e0ae5b828a8bace4a1a5b9799e27d9745dc8d69ed04bacb9dc2457818`.
- Acquisition fallback: query `87f81a6ad3ca5be6eff964047f8a1068f5b890a0bc56cc40ba5a7f205295a0a6`.

Both used `scene_ground_start`, `horizontal_table`, `unloaded`, `object` conditions. Both returned `execution_evidence: insufficient`, `scene_execution_validated: false`, no recipes and no mesh binding. The returned reason includes unverified scene mesh correspondence: plain canonical geometry requires absent role overrides and inertial profile. Returned strategy IDs are `acquire_before_reorientation` revision 1 and `preserve_reference_context` revision 1. No recipe or evidence ID was selected or applied. `experience_used.json` is the library-generated provenance record; `public_feasibility.json` retains the public responses.

## Admission, coverage and stop

`S2_PLAN.md` explicitly identifies a finger press on a held object's button as `press_in_hand`; only the declared turn motion is executable. Other in-hand motion fields are demand declarations and cannot be relied on for completion. Scoring a transport while silently ignoring the required button press would not score this task's complete plan.

The optional terminal `scripted_touch` does not represent the requested sequence: it requires explicit set-down and an unloaded hand, permits exactly one terminal touch, and permits neither a subsequent carry to the wick nor resumption of S0. No terminal touch request was declared. The required in-hand actuation was not replaced with incidental contact, a legacy press/push backend or an unsupported second grasp.

Candidate count: **0 / 64**. No geometric candidate was constructed, scored or rejected; no relevant C/IK failure phases exist. Free geometric search bounds are empty because no complete executable call sequence is available. The stop is the explicit unsupported-motion rule, not exhaustion of a short grip list or an inference from untested geometry. A larger geometric search cannot supply the missing command.

Selected choice: none. C, I, F, E, wrist motion, acquisition, retention, turn delivery, button actuation, wick delivery, ignition and stable exit are **unknown/unmeasured**. No whole-plan or transport admission is claimed. F remained unqualified; no predictor probability or rehearsal was substituted.

## Accounting and verification

Canonical planning start: 2026-12-15 16:21:51.090450 UTC; deadline: 16:31:51.090450 UTC. Search used one process/context and no child workers. Measured script active startup, queries and finishing: **4.328127 s**. The separate initial public-observation process took **0.877900 s**. A separate **3.0 s estimated unmetered allowance** covers the other lightweight public geometry reads, artifact work and process boundary overhead; it is an estimate, not a measured timer. Charged active total: **8.206027 / 60 s**. Review wait was excluded from active computation and retained in the overall wall-clock planning duration. No other offline candidates or attempts occurred. RAM was 43,658,416 KiB available before the search, above the documented 14 GiB floor.

Checked the generated empty choice, required files, empty candidate log and pinned experience query IDs. No C/IK was run because no supported complete plan could be represented. No native session, simulator, model inference, rehearsal, probe, freeze or executor was invoked. No source, observation, memory or reservation was modified. The task remains physically unattempted.
