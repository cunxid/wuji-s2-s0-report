# What happened to your last search (pass 5 of `t27_paperweight`)

Your search: 34 candidates in 30.6 s; two bundles chosen (up to three are rehearsed: with fewer, a miss of the model has no second candidate behind it). In the order you gave them:

| bundle | the grasp and the options | I | F (P_hold, set-down, u) | I x F |
|---|---|---|---|---|
| 1 | the hand as recorded on `cyl60_local_mocap`, turned -120 deg about the vertical, the wrist -20 mm along its approach, let-go form sink | 0.514 | - (-, -, -) untested | 0.514 |
| 2 | the hand as recorded on `penta60h7_local_mocap`, turned -120 deg about the vertical, the wrist -20 mm along its approach, let-go form sink | 0.317 | - (-, -, -) untested | 0.317 |
- note: S0 capability is unvalidated: deterministic C/I screen only; actual rehearsal is required.
- note: bundle 1 makes the turn in the hand between ['K3', 'K4'] in 3 cycle(s); plan.json says ['K3', 'K4'], 2: the executor runs the bundle's.
- note: S0 capability is unvalidated: deterministic C/I screen only; actual rehearsal is required.
- note: bundle 2 makes the turn in the hand between ['K3', 'K4'] in 3 cycle(s); plan.json says ['K3', 'K4'], 2: the executor runs the bundle's.

## The let-go (the harness's, not yours, for a set-down)
Before anything was rehearsed the harness rewrote the let-go of your set-down bundles as the deep sink (the thing's reference sinks 40 mm with the wrist still, the wrist then leaves as it did): that is the let-go S0 was measured to open the hand on. F and I were asked again of the rows as they are executed:
- bundle 1: let-go rewritten; F - as searched, - as executed; I 0.514 as searched, 0.514 as executed.
- bundle 2: let-go rewritten; F - as searched, - as executed; I 0.317 as searched, 0.317 as executed.

## Clearance (C): would the arm's planner take these rows in the task's scene? Asked before anything was simulated
- bundle 1: clear (the planner takes its rows; the smallest margin 4.7 mm).
- bundle 2: clear (the planner takes its rows; the smallest margin 2.43 mm).

## The rehearsal on the real S0 (flat ground, 5 runs a bundle): predicted against measured
- bundle 1 (let-go rewritten): predicted F - (P_hold -, set-down -, flagged untested); MEASURED: tracked to the end 5 of 5, held to the let-go 5 of 5.
  - THE TURN IN THE HAND you declared: delivered in 5 of 5 runs (each run turned 85.1, 88.2, 88.3, 85.1, 87.2 of 90.0 deg about the declared axis; the hold at the turn's end: 5 of 5 runs; attitude off the reference there: 3.7, 2.9, 2.9, 3.0, 6.0 deg); full-window contact: 5/5 continuous at sampled ticks; longest gaps (rows): [0, 0, 0, 0, 0]; relative to palm: each run turned 85.1, 88.2, 88.3, 85.1, 87.2 of 90.0 deg (share 0.95, 0.98, 0.98, 0.95, 0.97); final relative attitude error 3.7, 2.9, 2.9, 3.0, 6.0 deg.
    - in the corrected copy: delivered in 5 of 5 runs (each run turned 88.2, 83.3, 88.6, 89.2, 88.1 of 90.0 deg about the declared axis; the hold at the turn's end: 5 of 5 runs; attitude off the reference there: 2.9, 3.6, 2.9, 2.9, 3.0 deg); full-window contact: 5/5 continuous at sampled ticks; longest gaps (rows): [0, 0, 0, 0, 0]; relative to palm: each run turned 88.2, 83.3, 88.6, 89.2, 88.1 of 90.0 deg (share 0.98, 0.93, 0.98, 0.99, 0.98); final relative attitude error 2.9, 3.6, 3.0, 2.9, 3.0 deg.
  - THE SUPPORT UNDER THE THING: the grasp stays above the support: while the thing was picked up no holding finger was more than 2 mm under it in 5 of 5 runs (holding, a median 0.0 mm at the deepest; any hand part, holding or not, a median 0.0 mm).
  - THE SET-DOWN: it ended a median 8.2 mm from the place (your tolerance: 15.0 mm): inside at the end in 5 of 5 runs, inside all the way from the release row in 4 of 5 (the farthest it was from the place after the release row: a median 13.3 mm); the runs' end points spread 5.8 mm.
  - the harness moved this bundle's set-down by (+5.5, +6.0) mm against that miss and measured again: tracked 5 of 5, held 5; it ended a median 4.4 mm from the place (your tolerance: 15.0 mm): inside at the end in 5 of 5 runs, inside all the way from the release row in 5 of 5 (the farthest it was from the place after the release row: a median 10.5 mm).
- bundle 2 (let-go rewritten): predicted F - (P_hold -, set-down -, flagged untested); MEASURED: tracked to the end 5 of 5, held to the let-go 5 of 5.
  - THE TURN IN THE HAND you declared: delivered in 5 of 5 runs (each run turned 93.2, 92.5, 94.1, 92.3, 93.0 of 90.0 deg about the declared axis; the hold at the turn's end: 5 of 5 runs; attitude off the reference there: 5.7, 8.2, 5.2, 4.4, 4.7 deg); full-window contact: 5/5 continuous at sampled ticks; longest gaps (rows): [0, 0, 0, 0, 0]; relative to palm: each run turned 93.2, 92.5, 94.1, 92.3, 93.0 of 90.0 deg (share 1.04, 1.03, 1.05, 1.03, 1.03); final relative attitude error 5.7, 8.2, 5.2, 4.4, 4.7 deg.
    - in the corrected copy: delivered in 5 of 5 runs (each run turned 91.7, 90.2, 93.5, 91.0, 91.1 of 90.0 deg about the declared axis; the hold at the turn's end: 5 of 5 runs; attitude off the reference there: 4.9, 6.5, 5.1, 4.9, 4.6 deg); full-window contact: 5/5 continuous at sampled ticks; longest gaps (rows): [0, 0, 0, 0, 0]; relative to palm: each run turned 91.7, 90.2, 93.5, 91.0, 91.1 of 90.0 deg (share 1.02, 1.0, 1.04, 1.01, 1.01); final relative attitude error 4.9, 6.5, 5.1, 4.9, 4.6 deg.
  - THE SUPPORT UNDER THE THING: THE GRASP NEEDS THE HAND THROUGH THE SUPPORT: while the thing was picked up, a holding finger was more than 2 mm under the support in 5 of 5 runs (a median 2.6 mm at the deepest, at most 3.6 mm, for a median 26.0 rows; the tip of the thumb, the tip of the little finger).
  - THE SET-DOWN: it ended a median 4.1 mm from the place (your tolerance: 15.0 mm): inside at the end in 5 of 5 runs, inside all the way from the release row in 5 of 5 (the farthest it was from the place after the release row: a median 6.0 mm); the runs' end points spread 1.0 mm.
  - the harness moved this bundle's set-down by (+3.1, +2.8) mm against that miss and measured again: tracked 5 of 5, held 5; it ended a median 0.6 mm from the place (your tolerance: 15.0 mm): inside at the end in 5 of 5 runs, inside all the way from the release row in 5 of 5 (the farthest it was from the place after the release row: a median 3.2 mm).

## What was executed in the task's scene
The harness chose bundle 1 (set-down corrected). The rule: One candidate a bundle: its corrected copy (the second rehearsal is what is scored), unless that copy was dropped for clearance, was not rehearsed, or tracked worse than before the correction: then the uncorrected bundle. Eligible: held to the let-go by S0 in at least one rehearsal run. HOLDING-HAND SUPPORT ADMISSION: the existing > 2 mm / at-least-half pickup flag refuses; missing or incomplete expected-copy evidence is unknown and not admitted. This is evidence about the infinite rehearsal ground plane, not finite-scene infeasibility. Object/support and object/fixture contact remains permitted. Then the best MEASURED: most runs that kept the thing inside the plan's tolerance from the release row on; ties by I x F, then I, then the smaller end error.
It RAN (no trial switch: the planner took the bundle's rows as they are; 1 planner call).
WHERE THE THING REALLY WAS (the simulation's own pose of it, row by row):
- the arm: commanded within 0.4874 mm of the bundle's wrist rows, measured within 2.12 mm (median 0.25).
- S0 LOST the thing at row 171 (contact; 0.0 s after the grasp): more than 50 mm or 45 deg from its row. Its middle was then at (-0.368, -0.350, 0.924).
- while held it was a median 163.7 mm (at most 199.26 mm, 171.13 deg) from the trajectory's own row.
- nearest to K2: its middle passed 167 mm from it (+8 x, +44 y, -161 z mm) at row 178 (contact).
- nearest to K3: its middle passed 168 mm from it (+2 x, -47 y, -161 z mm) at row 178 (contact).
- nearest to K4: its middle passed 213 mm from it (-18 x, -137 y, -162 z mm) at row 182 (lift).
- nearest to K5: its middle passed 138 mm from it (-20 x, -136 y, -5 z mm) at row 183 (lift).
- at the release row (row 808: where the trajectory lets go; the fingers leave later, below) its middle was at (-0.386, -0.344, 0.917): (-40, -135, -10) mm from where the trajectory has it there.
- NOTE ON THE BUNDLE ITSELF: at the release row its rows have your thing's own middle (-1 x, -5 y, -0 z) mm from your last keypoint (the harness's set-down correction not counted in). (the recorded object's middle lies 15.2 mm from your thing's own, which does not explain all of it); so the bundle has the thing's underside -0 mm from the support's height (`place.support_z`) when it lets go.
- the last finger left the thing at row 181, 628 rows (12.6 s) before the release row.
- it was SET DOWN, not dropped: when the last finger left it (row 181) its lowest point was 0.9 mm from where it rested.
- AT THE END of the whole run its own middle lay at (-0.386, -0.344, 0.917): 139 mm beside your last keypoint (-36 x, -134 y) and -10 mm in height; the tolerance your plan names is 15 mm (90 x 15 mm along x and y); the set-down of this bundle had been moved by (+5.5, +6.0) mm by the correction.
- it ended turned 156 degrees from how it stood at the start.
- ticks: 1522 of the session's 3000.
- THE TURN IN THE HAND you declared, in the scene: turn in the hand: world turn 0 of 90 deg about the declared axis (share 0.00), NOT held at its end; attitude 166 deg off the reference there; relative to palm 0 of 90 deg; final relative attitude error 166 deg; full-window contact not established: NOT DELIVERED; the measured wrist moved 0.1 mm in the world while the fingers turned it.
- PHYSICS FLAG (it does not change whether the pass counts; a real scene would not allow it): THE HAND WENT THROUGH A FIXED THING, BUT NOT WHILE HOLDING: SOLID by this measure. the tip of the middle finger (`right_finger3_link4`) was up to 2.2 mm inside `table` (deepest at tick 419, bundle row 143, contact; deeper than 1 mm for 7 ticks, 0.14 s); also inside: the tip of the ring finger 1.9 mm in `table`. No part pressed the carried thing while it was more than 2 mm inside (the deepest while holding: 0.0 mm). The simulator lets the hand through fixed things (S0_CONTACT=table); a solid thing would have stopped it.

The judge's word: **FAIL**.

## What the run did to the scene
The simulation's own record of the run without the trial switches, the settled start against the end: no other loose thing and 8 parts on a joint besides the robot and the carried thing. A thing counts as moved from 1 mm or 1 degree on; a force is the peak of a recorded contact.
- MOVED: 8 of the 8 `poster_curl*_hinge` (parts on a joint, thing 5 of the look; each can go from 0.0 to 171.9 deg): they stood at 7.5 deg and ended at 7.5 deg (a change of +0.0); the first moved at row 794 (carry), the last at row 798 (carry). Touched by: the hand, up to 1.2 N (the tip of the ring finger 1.2 N), rows 793 to 904 (carry to let-go), for 0.5 s.
- THE CARRIED THING (`paperweight`, thing 6) TOUCHED NOTHING but the hand and what it lay on at the start (`table`, up to 34.5 N, and again at the end).
- THE HAND ITSELF TOUCHED (not through the carried thing):
  - `poster_curl*_hinge` (a group of parts on a joint): the tip of the ring finger up to 1.2 N; in touch rows 793 to 904 (carry to let-go), for 0.5 s.


## What to change (one clear change; `S2_SEARCH.md` has the table of reasons)
- THE DECLARED TURN IN THE HAND was not delivered (in the scene). What moves it: ANOTHER RECORDING (they differ much in which axis of the thing they can turn it about: send three bundles of different recordings and let the rehearsal measure them); the other sign of the turn when the job allows it (a quarter turn one way is three the other way only for a thing that looks the same); fewer degrees a cycle (`cycles`); the turn made where the carry is high and free. Keep the declaration: the wrist is not to make this turn.
- It ran and was judged FAIL: correct by the measured numbers above (where it ended against your last keypoint and your tolerance; when the fingers left it). If it ended inside your tolerance and still failed, the place or the tolerance in your plan is not what the job needs: look at the after picture. What else moved in the scene, what did not, and what the carried thing touched: "What the run did to the scene", above.
- Keep what worked. Do not send the same bundles again.

The head camera's picture after the run is beside this file: `after_head_rgb.jpg` (look at it: it shows where things ended).

## The passes so far
- pass 1: judged PASS (the run without the trial switches)
- pass 2: judged PASS (the run without the trial switches)
- pass 3: no plan: S2 says the job cannot be done with a searched transport (NO_PLAN: motion turn_in_hand: the required upright set-down changes the mesh support height from 22.0 to 35.0 mm (13.0 mm), beyond the current 2 mm height-preservation limit; all six candidates were r)
- pass 4: judged FAIL (the run without the trial switches)
- pass 5: this one
