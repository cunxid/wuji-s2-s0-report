# What happened to your last search (pass 7 of `t21_calendar_cube`)

Your search: 24 candidates in 46.0 s; ONE bundle chosen (up to three are rehearsed: with fewer, a miss of the model has no second candidate behind it). In the order you gave it:

| bundle | the grasp and the options | I | F (P_hold, set-down, u) | I x F |
|---|---|---|---|---|
| 1 | the hand as recorded on `cyl50_yuanke`, turned -135 deg about the vertical, the wrist -20 mm along its approach, let-go form sink | 0.285 | - (-, -, -) untested | 0.285 |
- note: S0 capability is unvalidated: deterministic C/I screen only; actual rehearsal is required.

## The let-go (the harness's, not yours, for a set-down)
Before anything was rehearsed the harness rewrote the let-go of your set-down bundles as the deep sink (the thing's reference sinks 40 mm with the wrist still, the wrist then leaves as it did): that is the let-go S0 was measured to open the hand on. F and I were asked again of the rows as they are executed:
- bundle 1: let-go rewritten; F - as searched, - as executed; I 0.285 as searched, 0.285 as executed.

## Clearance (C): would the arm's planner take these rows in the task's scene? Asked before anything was simulated
- bundle 1: clear (the planner takes its rows; the smallest margin 1.82 mm).

## The rehearsal on the real S0 (flat ground, 5 runs a bundle): predicted against measured
- bundle 1 (let-go rewritten): predicted F - (P_hold -, set-down -, flagged untested); MEASURED: tracked to the end 2 of 5, held to the let-go 2 of 5.
  - first lost at rows 561 (earliest) to 562 (median) of the flat-ground copy; by phase: carry x3; 3 of them before the let-go; cause: rotation.
  - THE TURN IN THE HAND you declared: delivered in 5 of 5 runs (each run turned -87.4, -87.4, -86.7, -87.5, -87.9 of -90.0 deg about the declared axis; the hold at the turn's end: 5 of 5 runs; attitude off the reference there: 6.4, 6.3, 6.6, 7.5, 6.4 deg); full-window contact: 5/5 continuous at sampled ticks; longest gaps (rows): [0, 0, 0, 0, 0]; relative to palm: each run turned -87.4, -87.4, -86.7, -87.5, -87.9 of -90.0 deg (share 0.97, 0.97, 0.96, 0.97, 0.98); final relative attitude error 6.4, 6.3, 6.6, 7.5, 6.4 deg.
    - in the corrected copy: delivered in 5 of 5 runs (each run turned -87.9, -87.4, -87.5, -86.8, -86.8 of -90.0 deg about the declared axis; the hold at the turn's end: 5 of 5 runs; attitude off the reference there: 7.6, 6.7, 5.5, 6.9, 5.9 deg); full-window contact: 5/5 continuous at sampled ticks; longest gaps (rows): [0, 0, 0, 0, 0]; relative to palm: each run turned -87.9, -87.4, -87.5, -86.8, -86.8 of -90.0 deg (share 0.98, 0.97, 0.97, 0.96, 0.96); final relative attitude error 7.6, 6.7, 5.5, 6.9, 5.9 deg.
  - THE SUPPORT UNDER THE THING: the grasp stays above the support: while the thing was picked up no holding finger was more than 2 mm under it in 5 of 5 runs (holding, a median 0.0 mm at the deepest; any hand part, holding or not, a median 0.0 mm).
  - THE SET-DOWN: it ended a median 1.3 mm from the place (your tolerance: 4.0 mm): inside at the end in 2 of 5 runs, inside all the way from the release row in 0 of 5 (the farthest it was from the place after the release row: a median 4.7 mm); the runs' end points spread 1.1 mm.
  - the harness moved this bundle's set-down by (+1.2, -0.2) mm against that miss and measured again: tracked 2 of 5, held 2; it ended a median 7.6 mm from the place (your tolerance: 4.0 mm): inside at the end in 1 of 5 runs, inside all the way from the release row in 0 of 5 (the farthest it was from the place after the release row: a median 10.0 mm).

## What was executed in the task's scene
The harness chose bundle 1 (set-down corrected). The rule: One candidate a bundle: its corrected copy (the second rehearsal is what is scored), unless that copy was dropped for clearance, was not rehearsed, or tracked worse than before the correction: then the uncorrected bundle. Eligible: held to the let-go by S0 in at least one rehearsal run. HOLDING-HAND SUPPORT ADMISSION: the existing > 2 mm / at-least-half pickup flag refuses; missing or incomplete expected-copy evidence is unknown and not admitted. This is evidence about the infinite rehearsal ground plane, not finite-scene infeasibility. Object/support and object/fixture contact remains permitted. Then the best MEASURED: most runs that kept the thing inside the plan's tolerance from the release row on; ties by I x F, then I, then the smaller end error.
It RAN (no trial switch: the planner took the bundle's rows as they are; 8 planner calls).
WHERE THE THING REALLY WAS (the simulation's own pose of it, row by row):
- the arm: commanded within 0.4909 mm of the bundle's wrist rows, measured within 2.01 mm (median 0.08).
- S0 LOST the thing at row 585 (carry; 10.6 s after the grasp): more than 50 mm or 45 deg from its row. Its middle was then at (-0.274, -0.021, 0.924).
- while held it was a median 2.95 mm (at most 39.07 mm, 71.82 deg) from the trajectory's own row.
- nearest to K2: its middle passed 2 mm from it (-0 x, -1 y, +2 z mm) at row 82 (carry).
- nearest to K3: its middle passed 1 mm from it (+0 x, +1 y, +1 z mm) at row 214 (carry).
- nearest to K4: its middle passed 13 mm from it (-9 x, +1 y, -9 z mm) at row 600 (carry).
- nearest to K5: its middle passed 37 mm from it (+13 x, +34 y, -9 z mm) at row 601 (carry).
- nearest to K6: its middle passed 36 mm from it (+4 x, +35 y, -7 z mm) at row 606 (carry).
- at the release row (row 610: where the trajectory lets go; the fingers leave later, below) its middle was at (-0.284, -0.024, 0.926): (+4, +36, -7) mm from where the trajectory has it there.
- the last finger left the thing at row 718, 107 rows (2.1 s) after the release row: the wrist had begun to leave 49 rows earlier (58 rows after the release row), so fingers were still on it while the wrist was already leaving.
- AFTER THE RELEASE ROW THE THING ROSE AGAIN: 19 mm before final finger separation (rows 670 to 717, 2.1 s after the release row). The cause is not established.
- IT WAS LET GO IN THE AIR: DROPPED 18 mm, NOT SET DOWN. When the last finger left it (row 718) its lowest point was 18 mm above where it then came to rest; it went 59 mm sideways meanwhile.
- AT THE END of the whole run its own middle lay at (-0.261, 0.012, 0.911): 77 mm beside your last keypoint (+28 x, +72 y) and -23 mm in height; the tolerance your plan names is 4 mm; the set-down of this bundle had been moved by (+1.2, -0.2) mm by the correction.
- it ended turned 178 degrees from how it stood at the start.
- ticks: 3697 of the session's 6000.
- THE TURN IN THE HAND you declared, in the scene: turn in the hand: world turn -86 of -90 deg about the declared axis (share 0.96), held at its end; attitude 6 deg off the reference there; relative to palm -86 of -90 deg; final relative attitude error 6 deg; full-window contact continuous at sampled ticks; the measured wrist moved 0.0 mm in the world while the fingers turned it.
- PHYSICS FLAG (it does not change whether the pass counts; a real scene would not allow it): A HOLDING FINGER WAS INSIDE A FIXED THING: NOT SOLID. While it pressed the carried thing, a hand part was up to 13.3 mm inside a fixed thing (more than 2 mm for 30 ticks, 0.60 s): the little finger (link 3) 13.3 mm in `calendar_tray`. Of any part, holding or not: the index finger (link 3) (`right_finger2_link3`) was up to 27.2 mm inside `calendar_header` (deepest at tick 2473; deeper than 1 mm for 202 ticks, 4.04 s); also inside: the little finger (link 2) 26.5 mm in `calendar_header`, the middle finger (link 3) 24.8 mm in `calendar_header`, the ring finger (link 3) 22.7 mm in `calendar_header`, the tip of the index finger 21.0 mm in `calendar_header`, the tip of the middle finger 20.5 mm in `calendar_header`. The simulator lets the hand through fixed things (S0_CONTACT=table); a solid thing would have stopped it.
WHAT THE CALLS AFTER THE TRANSPORT DID (a push, a press; the executor's own record and the session's):
- THE PUSH (call 2 of your plan): at (-0.277, -0.043, 0.933), along (-0.57, -0.82, 0.00).
- the look before it saw the face -37.6 mm along your line from P1: the call was aimed there.
- the wrist the executor took for it (not yours to set): pitched 60 deg down (the level wrist was refused: at 60 deg the fingertips point down and your line runs BETWEEN two of them, so a face narrower than about 25 mm passes between: expect a graze, not a push), turned -90 deg about the vertical; 9 planner attempts.
- IT RAN: 1192 rows in 3 strokes; the arm within 0.99 mm of its rows.
- the hand touched `cube` for 8 ticks (0.2 s), at most 20.2 N (the ring finger's link 3).
- `cube` (what the hand pressed) moved 16.7 mm, turned 94 degrees over the call; it was pushed 6.4 mm down at the deepest.
- by the look after it the pushed face lay -18.5 mm from the end you gave: NOT at the end (within 10 mm counts).

The judge's word: **FAIL**.

## What the run did to the scene
The simulation's own record of the run without the trial switches, the settled start against the end: no other loose thing and no part on a joint besides the robot and the carried thing. A thing counts as moved from 1 mm or 1 degree on; a force is the peak of a recorded contact.
- There is nothing else in this scene that can move: no other loose thing, no part on a joint.
- THE CARRIED THING (`cube`, thing 5) TOUCHED, besides the hand and what it lay on at the start (`table`, up to 44.0 N, and again at the end):
  - `calendar_tray` (thing 1 of the look; fixed): up to 34.9 N, the peak at 8.6 s after the bundle's last row (a push / press call); in touch from row 586 (carry) to 28.5 s after the bundle's last row (the hand going home), for 20.3 s.
- THE HAND AND THE ARM touched nothing but the carried thing.


## What to change (one clear change; `S2_SEARCH.md` has the table of reasons)
- Where the hold itself was lost: the grasp recording and the wrist's distance (`grasp_offset.along_m`, a little nearer than recorded) move the hold most.
- It ran and was judged FAIL: correct by the measured numbers above (where it ended against your last keypoint and your tolerance; when the fingers left it). If it ended inside your tolerance and still failed, the place or the tolerance in your plan is not what the job needs: look at the after picture. What else moved in the scene, what did not, and what the carried thing touched: "What the run did to the scene", above.
- THE THING WAS DROPPED 18 mm, NOT SET DOWN. What makes it a set-down is the thing's own underside on the support when the trajectory lets go:
  - the thing rose 19 mm again before final finger separation. Review the release motion and contacts; this rise alone does not identify its cause.
- Keep what worked. Do not send the same bundle again.

The head camera's picture after the run is beside this file: `after_2_head_rgb.jpg`, `after_3_head_rgb.jpg`, `after_4_head_rgb.jpg`, `after_head_rgb.jpg` (look at it: it shows where things ended).

## The passes so far
- pass 1: no bundle: S2's search found no executable candidate among 120 (I = 0 for 110, C = 0 for 10)
- pass 2: judged FAIL (the run without the trial switches)
- pass 3: judged FAIL (the run without the trial switches)
- pass 4: judged PASS (the run without the trial switches)
- pass 5: judged PASS (the run without the trial switches)
- pass 6: not executed: the declared turn in the hand was not delivered in the rehearsal
- pass 7: this one
