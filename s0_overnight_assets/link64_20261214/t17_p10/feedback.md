# What happened to your last search (pass 10 of `t17_shape_sorter`)

Your search: 65 candidates in 50.0 s; three bundles chosen. In the order you gave them:

| bundle | the grasp and the options | I | F (P_hold, set-down, u) | I x F |
|---|---|---|---|---|
| 1 | the hand as recorded on `penta60_yuanke`, turned 180 deg about the vertical, the wrist -20 mm along its approach, let-go form sink | 0.443 | - (-, -, -) untested | 0.443 |
| 2 | the hand as recorded on `cyl50_yuanke`, turned -150 deg about the vertical, the wrist -20 mm along its approach, let-go form sink | 0.424 | - (-, -, -) untested | 0.424 |
| 3 | the hand as recorded on `cube_local_mocap`, turned 180 deg about the vertical, the wrist -20 mm along its approach, let-go form sink | 0.384 | - (-, -, -) untested | 0.384 |
- note: S0 capability is unvalidated: deterministic C/I screen only; actual rehearsal is required.
- note: S0 capability is unvalidated: deterministic C/I screen only; actual rehearsal is required.
- note: S0 capability is unvalidated: deterministic C/I screen only; actual rehearsal is required.

## The let-go (the harness's, not yours, for a set-down)
Before anything was rehearsed the harness rewrote the let-go of your set-down bundles as the deep sink (the thing's reference sinks 40 mm with the wrist still, the wrist then leaves as it did): that is the let-go S0 was measured to open the hand on. F and I were asked again of the rows as they are executed:
- bundle 1: KEPT AS YOU WROTE IT (a let-go above an opening: its form and height are S2's own); F - as searched, - as executed; I 0.443 as searched, 0.443 as executed.
- bundle 2: KEPT AS YOU WROTE IT (a let-go above an opening: its form and height are S2's own); F - as searched, - as executed; I 0.424 as searched, 0.424 as executed.
- bundle 3: KEPT AS YOU WROTE IT (a let-go above an opening: its form and height are S2's own); F - as searched, - as executed; I 0.384 as searched, 0.384 as executed.

## Clearance (C): would the arm's planner take these rows in the task's scene? Asked before anything was simulated
- bundle 1: taken ONLY AS A NEAR MISS (C = 1, but not clear): at the clearance asked the planner refuses these rows (held_object 4.1 mm from the scene where 5.0 are asked); it takes them with a little of the clearance waived. The smallest margin against what is asked: -2.21 mm (under zero: nearer than asked). In the scene the planner must take the same near miss; a bundle with room to spare is the safer one.
- bundle 2: clear (the planner takes its rows; the smallest margin 9.99 mm).
- bundle 3: clear (the planner takes its rows; the smallest margin 12.06 mm).

## The rehearsal on the real S0 (flat ground, 5 runs a bundle): predicted against measured
- bundle 1 (as searched): predicted F - (P_hold -, set-down -, flagged untested); MEASURED: tracked to the end 0 of 5, held to the let-go 5 of 5.
  - first lost at rows 563 (earliest) to 563 (median) of the flat-ground copy; by phase: let-go x5; 0 of them before the let-go; cause: position.
  - a let-go above an opening: on flat ground nothing is under the thing, so only the hold is counted here.
  - THE TURN IN THE HAND you declared: delivered in 4 of 5 runs (each run turned -56.9, -72.6, -60.3, -60.6, -58.3 of -60.0 deg about the declared axis; the hold at the turn's end: 5 of 5 runs; attitude off the reference there: 7.4, 6.4, 6.6, 6.6, 6.6 deg); full-window contact: 5/5 continuous at sampled ticks; longest gaps (rows): [0, 0, 0, 0, 0]; relative to palm: each run turned -56.9, -72.6, -60.3, -60.6, -58.3 of -60.0 deg (share 0.95, 1.21, 1.01, 1.01, 0.97); final relative attitude error 7.4, 6.4, 6.6, 6.5, 6.6 deg.
  - THE SUPPORT UNDER THE THING: the grasp stays above the support: while the thing was picked up no holding finger was more than 2 mm under it in 5 of 5 runs (holding, a median 0.0 mm at the deepest; any hand part, holding or not, a median 0.0 mm).
- bundle 2 (as searched): predicted F - (P_hold -, set-down -, flagged untested); MEASURED: tracked to the end 0 of 5, held to the let-go 5 of 5.
  - first lost at rows 561 (earliest) to 561 (median) of the flat-ground copy; by phase: let-go x5; 0 of them before the let-go; cause: position, position+rotation.
  - a let-go above an opening: on flat ground nothing is under the thing, so only the hold is counted here.
  - THE TURN IN THE HAND you declared: delivered in 5 of 5 runs (each run turned -61.4, -61.5, -60.9, -65.0, -64.3 of -60.0 deg about the declared axis; the hold at the turn's end: 5 of 5 runs; attitude off the reference there: 2.2, 2.2, 2.3, 3.1, 3.4 deg); full-window contact: 5/5 continuous at sampled ticks; longest gaps (rows): [0, 0, 0, 0, 0]; relative to palm: each run turned -61.4, -61.5, -60.9, -65.0, -64.3 of -60.0 deg (share 1.02, 1.03, 1.01, 1.08, 1.07); final relative attitude error 2.2, 2.2, 2.3, 3.1, 3.4 deg.
  - THE SUPPORT UNDER THE THING: the grasp stays above the support: while the thing was picked up no holding finger was more than 2 mm under it in 5 of 5 runs (holding, a median 0.0 mm at the deepest; any hand part, holding or not, a median 0.0 mm).
- bundle 3 (as searched): predicted F - (P_hold -, set-down -, flagged untested); MEASURED: tracked to the end 0 of 5, held to the let-go 0 of 5.
  - first lost at rows 80 (earliest) to 80 (median) of the flat-ground copy; by phase: carry x5; 5 of them before the let-go; cause: position.
  - a let-go above an opening: on flat ground nothing is under the thing, so only the hold is counted here.
  - THE TURN IN THE HAND you declared: delivered in 0 of 5 runs (each run turned 0.0, 0.0, 0.0, 0.0, -0.0 of -60.0 deg about the declared axis; the hold at the turn's end: 0 of 5 runs; attitude off the reference there: 58.0, 57.9, 58.2, 57.3, 57.9 deg): NOT DELIVERED, so this bundle was not eligible; full-window contact: 0/5 continuous at sampled ticks; longest gaps (rows): [201, 201, 201, 201, 201]; relative to palm: each run turned 0.0, 0.0, 0.0, -0.0, 0.0 of -60.0 deg (share -0.0, -0.0, -0.0, 0.0, -0.0); final relative attitude error 58.0, 57.9, 58.2, 57.3, 57.9 deg.
  - THE SUPPORT UNDER THE THING: the grasp stays above the support: while the thing was picked up no holding finger was more than 2 mm under it in 5 of 5 runs (holding, a median 0.0 mm at the deepest; any hand part, holding or not, a median 2.6 mm).

## What was executed in the task's scene
The harness chose bundle 1 (as searched). The rule: One candidate a bundle (its corrected copy unless that was dropped, not rehearsed, or tracked worse). Eligible: held to the let-go in at least one rehearsal run. HOLDING-HAND SUPPORT ADMISSION: the existing > 2 mm / at-least-half pickup flag refuses; missing or incomplete expected-copy evidence is unknown and not admitted. This is evidence about the infinite rehearsal ground plane, not finite-scene infeasibility. Object/support and object/fixture contact remains permitted. Then the best MEASURED: most counted runs (tracked to the reference's end; for a let-go above an opening: held to the let-go; for a plan whose job is an action of the carried thing (place.set_down false): held through the last action row, and such a bundle is eligible by that count); then most runs held to the let-go; ties by I x F (for an action job: the search's own order, C x I x P_hold), then I.
It RAN (no trial switch: the planner took the bundle's rows as they are; 2 planner calls).
WHERE THE THING REALLY WAS (the simulation's own pose of it, row by row):
- the arm: commanded within 0.4811 mm of the bundle's wrist rows, measured within 2.14 mm (median 0.2).
- S0 HELD the thing from the grasp to the let-go (never more than 50 mm or 45 deg from its row); it rose 208.5 mm (the trajectory asks 206.3).
- while held it was a median 5.06 mm (at most 8.55 mm, 11.28 deg) from the trajectory's own row.
- nearest to K2: its middle passed 6 mm from it (+2 x, -0 y, +6 z mm) at row 419 (carry).
- nearest to K3: its middle passed 3 mm from it (-0 x, -1 y, +3 z mm) at row 436 (carry).
- nearest to K4: its middle passed 11 mm from it (-3 x, -10 y, -2 z mm) at row 493 (carry).
- nearest to K5: its middle passed 15 mm from it (-5 x, -14 y, +0 z mm) at row 511 (carry).
- nearest to K6: its middle passed 18 mm from it (-4 x, -16 y, +9 z mm) at row 548 (carry).
- at the release row (row 548: where the trajectory lets go; the fingers leave later, below) its middle was at (-0.325, -0.307, 1.030): (+3, -4, +4) mm from where the trajectory has it there.
- the last finger left the thing at row 572, 23 rows (0.5 s) after the release row: the wrist had begun to leave 22 rows earlier (1 rows after the release row), so fingers were still on it while the wrist was already leaving.
- AFTER THE RELEASE ROW THE LEAVING HAND TOOK IT ALONG: with fingers still on it, it rose 104 mm again (rows 563 to 570, 0.4 s after the release row).
- AT THE END of the whole run its own middle lay at (-0.414, -0.193, 0.900): 135 mm beside your last keypoint (-93 x, +99 y) and -121 mm in height; the tolerance your plan names is 2 mm.
- it ended turned 99 degrees from how it stood at the start.
- ticks: 1096 of the session's 3000.
- THE TURN IN THE HAND you declared, in the scene: turn in the hand: world turn -58 of -60 deg about the declared axis (share 0.97), held at its end; attitude 7 deg off the reference there; relative to palm -58 of -60 deg; final relative attitude error 7 deg; full-window contact continuous at sampled ticks; the measured wrist moved 0.0 mm in the world while the fingers turned it.

The judge's word: **FAIL**.

## What the run did to the scene
The simulation's own record of the run without the trial switches, the settled start against the end: 1 other loose thing and no part on a joint besides the robot and the carried thing. A thing counts as moved from 1 mm or 1 degree on; a force is the peak of a recorded contact.
- NOTHING ELSE IN THE SCENE MOVED more than 1 mm or 1 degree: not the 1 other loose thing.
- DID NOT MOVE: `cube_block` (thing 8 of the look) (loose).
- THE CARRIED THING (`block`, thing 6) TOUCHED, besides the hand and what it lay on at the start (`table`, up to 11.7 N, and again at the end):
  - `sorter` (thing 0 of the look; fixed): up to 10.7 N, the peak at row 564 (let-go); in touch rows 561 to 582 (let-go), for 0.1 s.
- THE HAND AND THE ARM touched nothing but the carried thing.


## What to change (one clear change; `S2_SEARCH.md` has the table of reasons)
- THE DECLARED TURN IN THE HAND was not delivered (in the rehearsal: bundle 3). What moves it: ANOTHER RECORDING (they differ much in which axis of the thing they can turn it about: send three bundles of different recordings and let the rehearsal measure them); the other sign of the turn when the job allows it (a quarter turn one way is three the other way only for a thing that looks the same); fewer degrees a cycle (`cycles`); the turn made where the carry is high and free. Keep the declaration: the wrist is not to make this turn.
- Where the hold was kept and the end was not (held more often than tracked), the let-go lost it. For a set-down the let-go is the harness's (it rewrites it): what is yours is the grasp and where the place is. For a let-go above an opening: `gap`, `release_form`.
- Where the hold itself was lost: the grasp recording and the wrist's distance (`grasp_offset.along_m`, a little nearer than recorded) move the hold most.
- It ran and was judged FAIL: correct by the measured numbers above (where it ended against your last keypoint and your tolerance; when the fingers left it). If it ended inside your tolerance and still failed, the place or the tolerance in your plan is not what the job needs: look at the after picture. What else moved in the scene, what did not, and what the carried thing touched: "What the run did to the scene", above.
- Keep what worked. Do not send the same bundles again.

The head camera's picture after the run is beside this file: `after_head_rgb.jpg` (look at it: it shows where things ended).

## The passes so far
- pass 1: judged FAIL (the run without the trial switches)
- pass 2: judged FAIL (the run without the trial switches)
- pass 3: not executed: nothing survived the rehearsal
- pass 4: judged FAIL (the run without the trial switches)
- pass 5: judged FAIL (the run without the trial switches)
- pass 6: judged FAIL (the run without the trial switches)
- pass 7: judged FAIL (the run without the trial switches)
- pass 8: judged FAIL (the run without the trial switches)
- pass 9: judged FAIL (the run without the trial switches)
- pass 10: this one
