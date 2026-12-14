# What happened to your last search (pass 11 of `t17_shape_sorter`)

Your search: 44 candidates in 25.6 s; two bundles chosen (up to three are rehearsed: with fewer, a miss of the model has no second candidate behind it). In the order you gave them:

| bundle | the grasp and the options | I | F (P_hold, set-down, u) | I x F |
|---|---|---|---|---|
| 1 | the hand as recorded on `penta60_yuanke`, turned 180 deg about the vertical, the wrist -10 mm along its approach, let-go form sink | 0.438 | - (-, -, -) untested | 0.438 |
| 2 | the hand as recorded on `cyl50_yuanke`, turned -150 deg about the vertical, the wrist -10 mm along its approach, let-go form sink | 0.396 | - (-, -, -) untested | 0.396 |
- note: S0 capability is unvalidated: deterministic C/I screen only; actual rehearsal is required.
- note: S0 capability is unvalidated: deterministic C/I screen only; actual rehearsal is required.

## The let-go (the harness's, not yours, for a set-down)
Before anything was rehearsed the harness rewrote the let-go of your set-down bundles as the deep sink (the thing's reference sinks 40 mm with the wrist still, the wrist then leaves as it did): that is the let-go S0 was measured to open the hand on. F and I were asked again of the rows as they are executed:
- bundle 1: KEPT AS YOU WROTE IT (a let-go above an opening: its form and height are S2's own); F - as searched, - as executed; I 0.438 as searched, 0.438 as executed.
- bundle 2: KEPT AS YOU WROTE IT (a let-go above an opening: its form and height are S2's own); F - as searched, - as executed; I 0.396 as searched, 0.396 as executed.

## Clearance (C): would the arm's planner take these rows in the task's scene? Asked before anything was simulated
- bundle 1: clear (the planner takes its rows; the smallest margin 15.0 mm).
- bundle 2: clear (the planner takes its rows; the smallest margin 15.0 mm).

## The rehearsal on the real S0 (flat ground, 5 runs a bundle): predicted against measured
- bundle 1 (as searched): predicted F - (P_hold -, set-down -, flagged untested); MEASURED: tracked to the end 0 of 5, held to the let-go 0 of 5.
  - first lost at rows 116 (earliest) to 116 (median) of the flat-ground copy; by phase: contact x5; 5 of them before the let-go; cause: rotation.
  - a let-go above an opening: on flat ground nothing is under the thing, so only the hold is counted here.
  - THE TURN IN THE HAND you declared: delivered in 0 of 5 runs (each run turned 0.0, 0.0, 0.0, 0.0, 0.0 of -60.0 deg about the declared axis; the hold at the turn's end: 0 of 5 runs; attitude off the reference there: 95.4, 96.9, 93.2, 94.6, 99.6 deg): NOT DELIVERED, so this bundle was not eligible; full-window contact: 0/5 continuous at sampled ticks; longest gaps (rows): [201, 201, 201, 201, 201]; relative to palm: each run turned 0.0, 0.0, -0.0, 0.0, 0.0 of -60.0 deg (share -0.0, -0.0, 0.0, -0.0, -0.0); final relative attitude error 95.5, 96.9, 93.2, 94.6, 99.6 deg.
  - THE SUPPORT UNDER THE THING: support admission is UNKNOWN: full finite pickup pose, joint, contact and loss-state evidence is missing.
- bundle 2 (as searched): predicted F - (P_hold -, set-down -, flagged untested); MEASURED: tracked to the end 0 of 5, held to the let-go 0 of 5.
  - first lost at rows 109 (earliest) to 552 (median) of the flat-ground copy; by phase: carry x4, contact x1; 5 of them before the let-go; cause: position, position+rotation, rotation.
  - a let-go above an opening: on flat ground nothing is under the thing, so only the hold is counted here.
  - THE TURN IN THE HAND you declared: delivered in 3 of 5 runs (each run turned -77.2, -65.8, -66.0, -66.3, 0.0 of -60.0 deg about the declared axis; the hold at the turn's end: 3 of 5 runs; attitude off the reference there: 102.4, 4.0, 4.1, 4.1, 140.4 deg); full-window contact: 3/5 continuous at sampled ticks; longest gaps (rows): [183, 0, 0, 0, 201]; relative to palm: each run turned -77.2, -65.8, -66.0, -66.3, 0.0 of -60.0 deg (share 1.29, 1.1, 1.1, 1.1, -0.0); final relative attitude error 102.4, 4.0, 4.1, 4.1, 140.4 deg.
  - THE SUPPORT UNDER THE THING: support admission is UNKNOWN: full finite pickup pose, joint, contact and loss-state evidence is missing.

NOTHING WAS EXECUTED: no bundle delivered the declared turn with the required hold in its rehearsal, so no scene session was spent. If tracking was lost before the turn window, this does not test rotation from a maintained grasp; inspect the first-loss rows above. These observations do not establish what motions S0 was trained on.

## What to change (one clear change; `S2_SEARCH.md` has the table of reasons)
- THE DECLARED TURN IN THE HAND was not delivered (in the rehearsal: bundle 1). What moves it: ANOTHER RECORDING (they differ much in which axis of the thing they can turn it about: send three bundles of different recordings and let the rehearsal measure them); the other sign of the turn when the job allows it (a quarter turn one way is three the other way only for a thing that looks the same); fewer degrees a cycle (`cycles`); the turn made where the carry is high and free. Keep the declaration: the wrist is not to make this turn.
- Where the hold itself was lost: the grasp recording and the wrist's distance (`grasp_offset.along_m`, a little nearer than recorded) move the hold most.
- Keep what worked. Do not send the same bundles again.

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
