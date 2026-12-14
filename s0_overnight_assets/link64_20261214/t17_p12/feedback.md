# What happened to your last search (pass 12 of `t17_shape_sorter`)

Your search: 51 candidates in 43.8 s; three bundles chosen. In the order you gave them:

| bundle | the grasp and the options | I | F (P_hold, set-down, u) | I x F |
|---|---|---|---|---|
| 1 | the hand as recorded on `penta60_yuanke`, turned 180 deg about the vertical, the wrist -10 mm along its approach, let-go form sink | 0.747 | - (-, -, -) untested | 0.747 |
| 2 | the hand as recorded on `cyl50_yuanke`, turned -150 deg about the vertical, the wrist -20 mm along its approach, let-go form sink | 0.628 | - (-, -, -) untested | 0.628 |
| 3 | the hand as recorded on `cyl50_local_mocap`, turned -150 deg about the vertical, the wrist -20 mm along its approach, let-go form sink | 0.261 | - (-, -, -) untested | 0.261 |
- note: S0 capability is unvalidated: deterministic C/I screen only; actual rehearsal is required.
- note: S0 capability is unvalidated: deterministic C/I screen only; actual rehearsal is required.
- note: S0 capability is unvalidated: deterministic C/I screen only; actual rehearsal is required.

## The let-go (the harness's, not yours, for a set-down)
Before anything was rehearsed the harness rewrote the let-go of your set-down bundles as the deep sink (the thing's reference sinks 40 mm with the wrist still, the wrist then leaves as it did): that is the let-go S0 was measured to open the hand on. F and I were asked again of the rows as they are executed:
- bundle 1: KEPT AS YOU WROTE IT (a let-go above an opening: its form and height are S2's own); F - as searched, - as executed; I 0.747 as searched, 0.747 as executed.
- bundle 2: KEPT AS YOU WROTE IT (a let-go above an opening: its form and height are S2's own); F - as searched, - as executed; I 0.628 as searched, 0.628 as executed.
- bundle 3: KEPT AS YOU WROTE IT (a let-go above an opening: its form and height are S2's own); F - as searched, - as executed; I 0.261 as searched, 0.261 as executed.

## Clearance (C): would the arm's planner take these rows in the task's scene? Asked before anything was simulated
- bundle 1: clear (the planner takes its rows; the smallest margin 2.09 mm).
- bundle 2: clear (the planner takes its rows; the smallest margin 1.98 mm).
- bundle 3: clear (the planner takes its rows; the smallest margin 2.13 mm).

## The rehearsal on the real S0 (flat ground, 5 runs a bundle): predicted against measured
- bundle 1 (as searched): predicted F - (P_hold -, set-down -, flagged untested); MEASURED: tracked to the end 2 of 5, held to the let-go 5 of 5.
  - first lost at rows 741 (earliest) to 742 (median) of the flat-ground copy; by phase: let-go x3; 0 of them before the let-go; cause: position, rotation.
  - a let-go above an opening: on flat ground nothing is under the thing, so only the hold is counted here.
  - THE TURN IN THE HAND you declared: delivered in 5 of 5 runs (each run turned -65.5, -62.7, -65.1, -63.0, -69.0 of -60.0 deg about the declared axis; the hold at the turn's end: 5 of 5 runs; attitude off the reference there: 5.0, 5.1, 5.0, 5.0, 5.0 deg); full-window contact: 5/5 continuous at sampled ticks; longest gaps (rows): [0, 0, 0, 0, 0]; relative to palm: each run turned -65.5, -62.7, -65.1, -63.0, -69.0 of -60.0 deg (share 1.09, 1.05, 1.08, 1.05, 1.15); final relative attitude error 5.0, 5.1, 5.0, 4.9, 5.0 deg.
  - THE SUPPORT UNDER THE THING: the grasp stays above the support: while the thing was picked up no holding finger was more than 2 mm under it in 5 of 5 runs (holding, a median 1.2 mm at the deepest; any hand part, holding or not, a median 1.2 mm).
- bundle 2 (as searched): predicted F - (P_hold -, set-down -, flagged untested); MEASURED: tracked to the end 2 of 5, held to the let-go 5 of 5.
  - first lost at rows 734 (earliest) to 736 (median) of the flat-ground copy; by phase: let-go x3; 0 of them before the let-go; cause: position.
  - a let-go above an opening: on flat ground nothing is under the thing, so only the hold is counted here.
  - THE TURN IN THE HAND you declared: delivered in 5 of 5 runs (each run turned -60.6, -60.4, -59.9, -60.4, -60.3 of -60.0 deg about the declared axis; the hold at the turn's end: 5 of 5 runs; attitude off the reference there: 1.7, 1.7, 1.9, 1.8, 1.6 deg); full-window contact: 5/5 continuous at sampled ticks; longest gaps (rows): [0, 0, 0, 0, 0]; relative to palm: each run turned -60.6, -60.4, -59.9, -60.4, -60.3 of -60.0 deg (share 1.01, 1.01, 1.0, 1.01, 1.01); final relative attitude error 1.7, 1.7, 1.8, 1.8, 1.6 deg.
  - THE SUPPORT UNDER THE THING: THE GRASP NEEDS THE HAND THROUGH THE SUPPORT: while the thing was picked up, a holding finger was more than 2 mm under the support in 5 of 5 runs (a median 2.2 mm at the deepest, at most 2.3 mm, for a median 6.0 rows; the tip of the ring finger).
- bundle 3 (as searched): predicted F - (P_hold -, set-down -, flagged untested); MEASURED: tracked to the end 0 of 5, held to the let-go 1 of 5.
  - first lost at rows 376 (earliest) to 379 (median) of the flat-ground copy; by phase: let-go x1, carry x4; 4 of them before the let-go; cause: position, position+rotation, rotation.
  - a let-go above an opening: on flat ground nothing is under the thing, so only the hold is counted here.
  - THE TURN IN THE HAND you declared: delivered in 0 of 5 runs (each run turned -47.3, 0.0, 0.0, 0.0, 0.0 of -60.0 deg about the declared axis; the hold at the turn's end: 1 of 5 runs; attitude off the reference there: 11.4, 90.6, 103.0, 33.3, 91.9 deg): NOT DELIVERED, so this bundle was not eligible; full-window contact: 1/5 continuous at sampled ticks; longest gaps (rows): [0, 301, 301, 301, 301]; relative to palm: each run turned -47.3, -0.0, -0.0, 0.0, -0.0 of -60.0 deg (share 0.79, 0.0, 0.0, -0.0, 0.0); final relative attitude error 11.4, 90.7, 103.1, 33.3, 91.9 deg.
  - THE SUPPORT UNDER THE THING: the grasp stays above the support: while the thing was picked up no holding finger was more than 2 mm under it in 5 of 5 runs (holding, a median 0.0 mm at the deepest; any hand part, holding or not, a median 0.0 mm).

## What was executed in the task's scene
The harness chose bundle 1 (as searched). The rule: One candidate a bundle (its corrected copy unless that was dropped, not rehearsed, or tracked worse). Eligible: held to the let-go in at least one rehearsal run. HOLDING-HAND SUPPORT ADMISSION: the existing > 2 mm / at-least-half pickup flag refuses; missing or incomplete expected-copy evidence is unknown and not admitted. This is evidence about the infinite rehearsal ground plane, not finite-scene infeasibility. Object/support and object/fixture contact remains permitted. Then the best MEASURED: most counted runs (tracked to the reference's end; for a let-go above an opening: held to the let-go; for a plan whose job is an action of the carried thing (place.set_down false): held through the last action row, and such a bundle is eligible by that count); then most runs held to the let-go; ties by I x F (for an action job: the search's own order, C x I x P_hold), then I.
It RAN (no trial switch: the planner took the bundle's rows as they are; 1 planner call).
WHERE THE THING REALLY WAS (the simulation's own pose of it, row by row):
- the arm: commanded within 0.4985 mm of the bundle's wrist rows, measured within 0.96 mm (median 0.19).
- S0 HELD the thing from the grasp to the let-go (never more than 50 mm or 45 deg from its row); it rose 207.1 mm (the trajectory asks 206.3).
- while held it was a median 6.3 mm (at most 12.67 mm, 17.42 deg) from the trajectory's own row.
- nearest to K2: its middle passed 6 mm from it (+5 x, -3 y, +2 z mm) at row 530 (carry).
- nearest to K3: its middle passed 3 mm from it (+3 x, -1 y, -2 z mm) at row 548 (carry).
- nearest to K4: its middle passed 15 mm from it (-2 x, -13 y, -6 z mm) at row 603 (carry).
- nearest to K5: its middle passed 17 mm from it (-3 x, -16 y, -1 z mm) at row 620 (carry).
- nearest to K6: its middle passed 16 mm from it (-3 x, -16 y, +4 z mm) at row 660 (carry).
- at the release row (row 660: where the trajectory lets go; the fingers leave later, below) its middle was at (-0.324, -0.307, 1.021): (+4, -5, -2) mm from where the trajectory has it there.
- the last finger left the thing at row 747, 86 rows (1.7 s) after the release row: the wrist was still standing still then (it begins to leave 170 rows after the release row), so the hand let go before the wrist left.
- AT THE END of the whole run its own middle lay at (0.479, -0.071, 0.033): 830 mm beside your last keypoint (+800 x, +220 y) and -984 mm in height; the tolerance your plan names is 2 mm.
- it ended turned 95 degrees from how it stood at the start.
- ticks: 1231 of the session's 3000.
- THE TURN IN THE HAND you declared, in the scene: turn in the hand: world turn -66 of -60 deg about the declared axis (share 1.10), held at its end; attitude 5 deg off the reference there; relative to palm -66 of -60 deg; final relative attitude error 5 deg; full-window contact continuous at sampled ticks; the measured wrist moved 0.1 mm in the world while the fingers turned it.
- PHYSICS FLAG (it does not change whether the pass counts; a real scene would not allow it): A HOLDING FINGER WAS INSIDE A FIXED THING: NOT SOLID. While it pressed the carried thing, a hand part was up to 5.8 mm inside a fixed thing (more than 2 mm for 4 ticks, 0.08 s): the tip of the ring finger 5.8 mm in `table`, the tip of the middle finger 2.3 mm in `table`. By phase, the deepest while holding: contact 5.8 mm. Of any part, holding or not: the tip of the ring finger (`right_finger4_link4`) was up to 5.9 mm inside `table` (deepest at tick 268, bundle row 99, contact; deeper than 1 mm for 10 ticks, 0.20 s); also inside: the tip of the index finger 2.8 mm in `sorter`, the tip of the middle finger 2.3 mm in `table`. The simulator lets the hand through fixed things (S0_CONTACT=table); a solid thing would have stopped it.

The judge's word: **FAIL**.

## What the run did to the scene
The simulation's own record of the run without the trial switches, the settled start against the end: 1 other loose thing and no part on a joint besides the robot and the carried thing. A thing counts as moved from 1 mm or 1 degree on; a force is the peak of a recorded contact.
- NOTHING ELSE IN THE SCENE MOVED more than 1 mm or 1 degree: not the 1 other loose thing.
- DID NOT MOVE: `cube_block` (thing 8 of the look) (loose).
- THE CARRIED THING (`block`, thing 6) TOUCHED, besides the hand and what it lay on at the start (`table`, up to 49.9 N):
  - `kit_room` (fixed): up to 1093.3 N, the peak at row 757 (let-go); in touch from row 757 (let-go) to 2.1 s after the bundle's last row (the hand going home), for 5.4 s; it was still on it when the record ends.
  - `world` (fixed): up to 624.0 N, the peak at row 757 (let-go); in touch rows 757 to 759 (let-go), for 3 ticks of 0.02 s.
  - `sorter` (thing 0 of the look; fixed): up to 242.5 N, the peak at row 749 (let-go); in touch rows 702 to 750 (let-go), for 0.7 s.
- THE HAND AND THE ARM touched nothing but the carried thing.


## What to change (one clear change; `S2_SEARCH.md` has the table of reasons)
- THE DECLARED TURN IN THE HAND was not delivered (in the rehearsal: bundle 3). What moves it: ANOTHER RECORDING (they differ much in which axis of the thing they can turn it about: send three bundles of different recordings and let the rehearsal measure them); the other sign of the turn when the job allows it (a quarter turn one way is three the other way only for a thing that looks the same); fewer degrees a cycle (`cycles`); the turn made where the carry is high and free. Keep the declaration: the wrist is not to make this turn.
- Where the hold was kept and the end was not (held more often than tracked), the let-go lost it. For a set-down the let-go is the harness's (it rewrites it): what is yours is the grasp and where the place is. For a let-go above an opening: `gap`, `release_form`.
- Where the hold itself was lost: the grasp recording and the wrist's distance (`grasp_offset.along_m`, a little nearer than recorded) move the hold most.
- It ran and was judged FAIL: correct by the measured numbers above (where it ended against your last keypoint and your tolerance; when the fingers left it). If it ended inside your tolerance and still failed, the place or the tolerance in your plan is not what the job needs: look at the after picture. What else moved in the scene, what did not, and what the carried thing touched: "What the run did to the scene", above.
- THE HAND HAD TO GO UNDER THE SUPPORT TO TAKE THE THING WITH THIS GRASP: in the scene the tip of the ring finger was 5.8 mm inside `table` while it pressed the thing, as the thing was picked up. The simulator lets the hand through fixed things; a real table would have stopped those fingers, so this pass does NOT stand on a solid support. Choose a recording whose fingers close on the thing from its SIDES, above the support (`ctx.grasps`, the turn of the grasp); raise the wrist at the grasp (`raise_m` + `settle`); or take the thing where it overhangs its support.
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
- pass 10: judged FAIL (the run without the trial switches)
- pass 11: not executed: the declared turn in the hand was not delivered in the rehearsal
- pass 12: this one
