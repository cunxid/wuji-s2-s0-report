# What happened to your last search (pass 7 of `t27_paperweight`)

Your search: 29 candidates in 40.4 s; three bundles chosen. In the order you gave them:

| bundle | the grasp and the options | I | F (P_hold, set-down, u) | I x F |
|---|---|---|---|---|
| 1 | the hand as recorded on `cyl60_noitom`, turned 90 deg about the vertical, the wrist -20 mm along its approach, let-go form sink | 0.745 | - (-, -, -) untested | 0.745 |
| 2 | the hand as recorded on `cyl60_local_mocap`, turned -120 deg about the vertical, the wrist -10 mm along its approach, let-go form sink | 0.417 | - (-, -, -) untested | 0.417 |
| 3 | the hand as recorded on `penta60h7_local_mocap`, turned -105 deg about the vertical, the wrist -10 mm along its approach, let-go form sink | 0.384 | - (-, -, -) untested | 0.384 |
- note: S0 capability is unvalidated: deterministic C/I screen only; actual rehearsal is required.
- note: S0 capability is unvalidated: deterministic C/I screen only; actual rehearsal is required.
- note: S0 capability is unvalidated: deterministic C/I screen only; actual rehearsal is required.

## The let-go (the harness's, not yours, for a set-down)
Before anything was rehearsed the harness rewrote the let-go of your set-down bundles as the deep sink (the thing's reference sinks 40 mm with the wrist still, the wrist then leaves as it did): that is the let-go S0 was measured to open the hand on. F and I were asked again of the rows as they are executed:
- bundle 1: let-go rewritten; F - as searched, - as executed; I 0.745 as searched, 0.745 as executed.
- bundle 2: let-go rewritten; F - as searched, - as executed; I 0.417 as searched, 0.417 as executed.
- bundle 3: let-go rewritten; F - as searched, - as executed; I 0.384 as searched, 0.384 as executed.

## Clearance (C): would the arm's planner take these rows in the task's scene? Asked before anything was simulated
- bundle 1: clear (the planner takes its rows; the smallest margin 0.51 mm).
- bundle 2: clear (the planner takes its rows; the smallest margin 10.73 mm).
- bundle 3: clear (the planner takes its rows; the smallest margin 15.0 mm).

## The rehearsal on the real S0 (flat ground, 5 runs a bundle): predicted against measured
- bundle 1 (let-go rewritten): predicted F - (P_hold -, set-down -, flagged untested); MEASURED: tracked to the end 3 of 5, held to the let-go 4 of 5.
  - first lost at rows 351 (earliest) to 675 (median) of the flat-ground copy; by phase: let-go x1, carry x1; 1 of them before the let-go; cause: position, rotation.
  - THE TURN IN THE HAND you declared: delivered in 3 of 5 runs (each run turned 107.7, 112.8, 101.6, 102.4, 109.8 of 90.0 deg about the declared axis; the hold at the turn's end: 5 of 5 runs; attitude off the reference there: 10.1, 9.5, 9.2, 11.1, 9.3 deg); full-window contact: 5/5 continuous at sampled ticks; longest gaps (rows): [0, 0, 0, 0, 0]; relative to palm: each run turned 107.7, 112.8, 101.6, 102.4, 109.8 of 90.0 deg (share 1.2, 1.25, 1.13, 1.14, 1.22); final relative attitude error 10.1, 9.6, 9.2, 11.2, 9.3 deg.
    - in the corrected copy: delivered in 5 of 5 runs (each run turned 97.5, 106.7, 105.4, 107.9, 105.7 of 90.0 deg about the declared axis; the hold at the turn's end: 5 of 5 runs; attitude off the reference there: 8.8, 9.5, 8.0, 10.2, 9.8 deg); full-window contact: 5/5 continuous at sampled ticks; longest gaps (rows): [0, 0, 0, 0, 0]; relative to palm: each run turned 97.5, 106.7, 105.4, 107.9, 105.7 of 90.0 deg (share 1.08, 1.19, 1.17, 1.2, 1.17); final relative attitude error 8.8, 9.5, 8.0, 10.2, 9.8 deg.
  - THE SUPPORT UNDER THE THING: THE GRASP NEEDS THE HAND THROUGH THE SUPPORT: while the thing was picked up, a holding finger was more than 2 mm under the support in 5 of 5 runs (a median 8.4 mm at the deepest, at most 8.8 mm, for a median 46.0 rows; the tip of the little finger).
  - THE SET-DOWN: it ended a median 11.1 mm from the place (your tolerance: 15.0 mm): inside at the end in 3 of 5 runs, inside all the way from the release row in 2 of 5 (the farthest it was from the place after the release row: a median 14.9 mm); the runs' end points spread 12.3 mm.
  - the harness moved this bundle's set-down by (+2.0, +7.7) mm against that miss and measured again: tracked 3 of 5, held 4; it ended a median 3.6 mm from the place (your tolerance: 15.0 mm): inside at the end in 3 of 5 runs, inside all the way from the release row in 3 of 5 (the farthest it was from the place after the release row: a median 7.6 mm).
- bundle 2 (let-go rewritten): predicted F - (P_hold -, set-down -, flagged untested); MEASURED: tracked to the end 5 of 5, held to the let-go 5 of 5.
  - THE TURN IN THE HAND you declared: delivered in 5 of 5 runs (each run turned 85.0, 91.6, 88.0, 91.8, 90.3 of 90.0 deg about the declared axis; the hold at the turn's end: 5 of 5 runs; attitude off the reference there: 2.5, 3.2, 3.6, 4.2, 3.4 deg); full-window contact: 5/5 continuous at sampled ticks; longest gaps (rows): [0, 0, 0, 0, 0]; relative to palm: each run turned 85.0, 91.6, 87.9, 91.8, 90.3 of 90.0 deg (share 0.94, 1.02, 0.98, 1.02, 1.0); final relative attitude error 2.5, 3.2, 3.6, 4.2, 3.5 deg.
    - in the corrected copy: delivered in 5 of 5 runs (each run turned 86.0, 90.8, 91.1, 83.4, 90.7 of 90.0 deg about the declared axis; the hold at the turn's end: 5 of 5 runs; attitude off the reference there: 5.4, 3.2, 4.5, 2.8, 3.1 deg); full-window contact: 5/5 continuous at sampled ticks; longest gaps (rows): [0, 0, 0, 0, 0]; relative to palm: each run turned 86.0, 90.8, 91.1, 83.4, 90.7 of 90.0 deg (share 0.96, 1.01, 1.01, 0.93, 1.01); final relative attitude error 5.4, 3.3, 4.5, 2.8, 3.1 deg.
  - THE SUPPORT UNDER THE THING: the grasp stays above the support: while the thing was picked up no holding finger was more than 2 mm under it in 5 of 5 runs (holding, a median 0.0 mm at the deepest; any hand part, holding or not, a median 0.0 mm).
  - THE SET-DOWN: it ended a median 6.5 mm from the place (your tolerance: 15.0 mm): inside at the end in 5 of 5 runs, inside all the way from the release row in 5 of 5 (the farthest it was from the place after the release row: a median 10.7 mm); the runs' end points spread 3.5 mm.
  - the harness moved this bundle's set-down by (+3.8, +5.2) mm against that miss and measured again: tracked 5 of 5, held 5; it ended a median 2.0 mm from the place (your tolerance: 15.0 mm): inside at the end in 5 of 5 runs, inside all the way from the release row in 5 of 5 (the farthest it was from the place after the release row: a median 6.7 mm).
- bundle 3 (let-go rewritten): predicted F - (P_hold -, set-down -, flagged untested); MEASURED: tracked to the end 5 of 5, held to the let-go 5 of 5.
  - THE TURN IN THE HAND you declared: delivered in 5 of 5 runs (each run turned 90.3, 92.0, 90.6, 92.2, 93.6 of 90.0 deg about the declared axis; the hold at the turn's end: 5 of 5 runs; attitude off the reference there: 6.3, 6.4, 6.6, 6.2, 7.0 deg); full-window contact: 5/5 continuous at sampled ticks; longest gaps (rows): [0, 0, 0, 0, 0]; relative to palm: each run turned 90.3, 92.0, 90.6, 92.2, 93.6 of 90.0 deg (share 1.0, 1.02, 1.01, 1.02, 1.04); final relative attitude error 6.3, 6.4, 6.6, 6.2, 7.0 deg.
    - in the corrected copy: delivered in 5 of 5 runs (each run turned 90.2, 97.5, 99.5, 92.0, 93.4 of 90.0 deg about the declared axis; the hold at the turn's end: 5 of 5 runs; attitude off the reference there: 6.2, 6.7, 6.4, 6.9, 5.7 deg); full-window contact: 5/5 continuous at sampled ticks; longest gaps (rows): [0, 0, 0, 0, 0]; relative to palm: each run turned 90.2, 97.5, 99.5, 92.0, 93.4 of 90.0 deg (share 1.0, 1.08, 1.11, 1.02, 1.04); final relative attitude error 6.3, 6.7, 6.4, 7.0, 5.8 deg.
  - THE SUPPORT UNDER THE THING: THE GRASP NEEDS THE HAND THROUGH THE SUPPORT: while the thing was picked up, a holding finger was more than 2 mm under the support in 5 of 5 runs (a median 7.9 mm at the deepest, at most 7.9 mm, for a median 50.0 rows; the tip of the little finger).
  - THE SET-DOWN: it ended a median 6.0 mm from the place (your tolerance: 15.0 mm): inside at the end in 5 of 5 runs, inside all the way from the release row in 5 of 5 (the farthest it was from the place after the release row: a median 6.5 mm); the runs' end points spread 0.8 mm.
  - the harness moved this bundle's set-down by (+2.8, +5.2) mm against that miss and measured again: tracked 5 of 5, held 5; it ended a median 0.3 mm from the place (your tolerance: 15.0 mm): inside at the end in 5 of 5 runs, inside all the way from the release row in 5 of 5 (the farthest it was from the place after the release row: a median 5.0 mm).

## What was executed in the task's scene
The harness chose bundle 2 (set-down corrected). The rule: One candidate a bundle: its corrected copy (the second rehearsal is what is scored), unless that copy was dropped for clearance, was not rehearsed, or tracked worse than before the correction: then the uncorrected bundle. Eligible: held to the let-go by S0 in at least one rehearsal run. HOLDING-HAND SUPPORT ADMISSION: the existing > 2 mm / at-least-half pickup flag refuses; missing or incomplete expected-copy evidence is unknown and not admitted. This is evidence about the infinite rehearsal ground plane, not finite-scene infeasibility. Object/support and object/fixture contact remains permitted. Then the best MEASURED: most runs that kept the thing inside the plan's tolerance from the release row on; ties by I x F, then I, then the smaller end error.
It RAN (no trial switch: the planner took the bundle's rows as they are; 1 planner call).
WHERE THE THING REALLY WAS (the simulation's own pose of it, row by row):
- the arm: commanded within 0.496 mm of the bundle's wrist rows, measured within 1.79 mm (median 0.12).
- S0 LOST the thing at row 235 (contact; 0.0 s after the grasp): more than 50 mm or 45 deg from its row. Its middle was then at (-0.329, -0.332, 0.921).
- while held it was a median 152.19 mm (at most 191.29 mm, 161.75 deg) from the trajectory's own row.
- nearest to K2: its middle passed 170 mm from it (+32 x, +65 y, -154 z mm) at row 235 (contact).
- nearest to K3: its middle passed 158 mm from it (+26 x, -27 y, -154 z mm) at row 235 (contact).
- nearest to K4: its middle passed 196 mm from it (+11 x, -118 y, -157 z mm) at row 240 (contact).
- nearest to K5: its middle passed 119 mm from it (+11 x, -118 y, -9 z mm) at row 239 (contact).
- at the release row (row 865: where the trajectory lets go; the fingers leave later, below) its middle was at (-0.337, -0.329, 0.917): (+11, -119, -10) mm from where the trajectory has it there.
- NOTE ON THE BUNDLE ITSELF: at the release row its rows have your thing's own middle (-1 x, -5 y, -0 z) mm from your last keypoint (the harness's set-down correction not counted in). (the recorded object's middle lies 15.2 mm from your thing's own, which does not explain all of it); so the bundle has the thing's underside -0 mm from the support's height (`place.support_z`) when it lets go.
- the last finger left the thing at row 229, 637 rows (12.7 s) before the release row.
- it was SET DOWN, not dropped: when the last finger left it (row 229) its lowest point was 1.4 mm from where it rested.
- IT CAME TO REST (row 250, 0.4 s after the last finger) with its own middle at (-0.337, -0.329, 0.917): 119 mm beside your last keypoint (+13 x, -119 y) and -10 mm in height; the tolerance your plan names is 15 mm (90 x 15 mm along x and y); the set-down of this bundle had been moved by (+3.8, +5.2) mm by the correction.
- it ended turned 169 degrees from how it stood at the start.
- ticks: 1543 of the session's 3000.
- THE TURN IN THE HAND you declared, in the scene: turn in the hand: world turn -0 of 90 deg about the declared axis (share -0.00), NOT held at its end; attitude 157 deg off the reference there; relative to palm -0 of 90 deg; final relative attitude error 157 deg; full-window contact not established: NOT DELIVERED; the measured wrist moved 0.1 mm in the world while the fingers turned it.

The judge's word: **FAIL**.

## What the run did to the scene
The simulation's own record of the run without the trial switches, the settled start against the end: no other loose thing and 8 parts on a joint besides the robot and the carried thing. A thing counts as moved from 1 mm or 1 degree on; a force is the peak of a recorded contact.
- MOVED: 8 of the 8 `poster_curl*_hinge` (parts on a joint, thing 5 of the look; each can go from 0.0 to 171.9 deg): they stood at 7.5 deg and ended at -58.1 to 244.3 deg (a change of -65.6 to +236.8); the first moved at row 856 (carry), the last at row 861 (carry). Touched by: the hand, up to 1193.5 N (the tip of the index finger 1193.5 N, the index finger (link 3) 674.2 N, the tip of the middle finger 14.2 N), rows 859 to 917 (carry to let-go), for 1.2 s.
- THE CARRIED THING (`paperweight`, thing 6) TOUCHED NOTHING but the hand and what it lay on at the start (`table`, up to 35.5 N, and again at the end).
- THE HAND ITSELF TOUCHED (not through the carried thing):
  - `poster_curl*_hinge` (a group of parts on a joint): the tip of the index finger up to 1193.5 N, the index finger (link 3) up to 674.2 N, the tip of the middle finger up to 14.2 N, the middle finger (link 3) up to 10.0 N; in touch rows 859 to 917 (carry to let-go), for 1.2 s.


## What to change (one clear change; `S2_SEARCH.md` has the table of reasons)
- THE DECLARED TURN IN THE HAND was not delivered (in the scene). What moves it: ANOTHER RECORDING (they differ much in which axis of the thing they can turn it about: send three bundles of different recordings and let the rehearsal measure them); the other sign of the turn when the job allows it (a quarter turn one way is three the other way only for a thing that looks the same); fewer degrees a cycle (`cycles`); the turn made where the carry is high and free. Keep the declaration: the wrist is not to make this turn.
- Where the hold was kept and the end was not (held more often than tracked), the let-go lost it. For a set-down the let-go is the harness's (it rewrites it): what is yours is the grasp and where the place is. For a let-go above an opening: `gap`, `release_form`.
- Where the hold itself was lost: the grasp recording and the wrist's distance (`grasp_offset.along_m`, a little nearer than recorded) move the hold most.
- It ran and was judged FAIL: correct by the measured numbers above (where it ended against your last keypoint and your tolerance; when the fingers left it). If it ended inside your tolerance and still failed, the place or the tolerance in your plan is not what the job needs: look at the after picture. What else moved in the scene, what did not, and what the carried thing touched: "What the run did to the scene", above.
- Keep what worked. Do not send the same bundles again.

The head camera's picture after the run is beside this file: `after_head_rgb.jpg` (look at it: it shows where things ended).

## The passes so far
- pass 1: judged PASS (the run without the trial switches)
- pass 2: judged PASS (the run without the trial switches)
- pass 3: no plan: S2 says the job cannot be done with a searched transport (NO_PLAN: motion turn_in_hand: the required upright set-down changes the mesh support height from 22.0 to 35.0 mm (13.0 mm), beyond the current 2 mm height-preservation limit; all six candidates were r)
- pass 4: judged FAIL (the run without the trial switches)
- pass 5: judged FAIL (the run without the trial switches)
- pass 6: not executed: the declared turn in the hand was not delivered in the rehearsal
- pass 7: this one
