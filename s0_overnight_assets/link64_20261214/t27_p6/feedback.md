# What happened to your last search (pass 6 of `t27_paperweight`)

Your search: 42 candidates in 36.8 s; three bundles chosen. In the order you gave them:

| bundle | the grasp and the options | I | F (P_hold, set-down, u) | I x F |
|---|---|---|---|---|
| 1 | the hand as recorded on `cyl60_noitom`, turned 90 deg about the vertical, the wrist -5 mm along its approach, let-go form sink | 0.743 | - (-, -, -) untested | 0.743 |
| 2 | the hand as recorded on `penta60h7_local_mocap`, turned -105 deg about the vertical, the wrist -5 mm along its approach, let-go form sink | 0.400 | - (-, -, -) untested | 0.400 |
| 3 | the hand as recorded on `cyl60_local_mocap`, turned -105 deg about the vertical, the wrist +0 mm along its approach, let-go form sink | 0.222 | - (-, -, -) untested | 0.222 |
- note: S0 capability is unvalidated: deterministic C/I screen only; actual rehearsal is required.
- note: S0 capability is unvalidated: deterministic C/I screen only; actual rehearsal is required.
- note: S0 capability is unvalidated: deterministic C/I screen only; actual rehearsal is required.

## The let-go (the harness's, not yours, for a set-down)
Before anything was rehearsed the harness rewrote the let-go of your set-down bundles as the deep sink (the thing's reference sinks 40 mm with the wrist still, the wrist then leaves as it did): that is the let-go S0 was measured to open the hand on. F and I were asked again of the rows as they are executed:
- bundle 1: let-go rewritten; F - as searched, - as executed; I 0.743 as searched, 0.743 as executed.
- bundle 2: let-go rewritten; F - as searched, - as executed; I 0.400 as searched, 0.400 as executed.
- bundle 3: let-go rewritten; F - as searched, - as executed; I 0.222 as searched, 0.222 as executed.

## Clearance (C): would the arm's planner take these rows in the task's scene? Asked before anything was simulated
- bundle 1: clear (the planner takes its rows; the smallest margin 7.7 mm).
- bundle 2: clear (the planner takes its rows; the smallest margin 15.0 mm).
- bundle 3: clear (the planner takes its rows; the smallest margin 15.0 mm).

## The rehearsal on the real S0 (flat ground, 5 runs a bundle): predicted against measured
- bundle 1 (let-go rewritten): predicted F - (P_hold -, set-down -, flagged untested); MEASURED: tracked to the end 0 of 5, held to the let-go 0 of 5.
  - first lost at rows 291 (earliest) to 300 (median) of the flat-ground copy; by phase: lift x1, carry x4; 5 of them before the let-go; cause: position, rotation.
  - THE TURN IN THE HAND you declared: delivered in 0 of 5 runs (each run turned 0.0, -102.6, 0.0, -130.7, 0.0 of 90.0 deg about the declared axis; the hold at the turn's end: 0 of 5 runs; attitude off the reference there: 102.0, 177.1, 90.2, 92.1, 90.7 deg): NOT DELIVERED, so this bundle was not eligible; full-window contact: 0/5 continuous at sampled ticks; longest gaps (rows): [401, 308, 401, 193, 401]; relative to palm: each run turned 0.0, -102.6, 0.0, -130.7, 0.0 of 90.0 deg (share 0.0, -1.14, 0.0, -1.45, 0.0); final relative attitude error 102.0, 177.1, 90.2, 92.1, 90.7 deg.
  - THE SUPPORT UNDER THE THING: support admission is UNKNOWN: full finite pickup pose, joint, contact and loss-state evidence is missing.
  - THE SET-DOWN: no run kept the thing to the let-go, so there is no set-down to measure (your tolerance: 15.0 mm).
- bundle 2 (let-go rewritten): predicted F - (P_hold -, set-down -, flagged untested); MEASURED: tracked to the end 0 of 5, held to the let-go 0 of 5.
  - first lost at rows 411 (earliest) to 411 (median) of the flat-ground copy; by phase: carry x5; 5 of them before the let-go; cause: position.
  - THE TURN IN THE HAND you declared: delivered in 0 of 5 runs (each run turned 0.0, 0.0, 0.0, 0.0, 0.0 of 90.0 deg about the declared axis; the hold at the turn's end: 0 of 5 runs; attitude off the reference there: 92.5, 92.5, 92.5, 92.5, 92.5 deg): NOT DELIVERED, so this bundle was not eligible; full-window contact: 0/5 continuous at sampled ticks; longest gaps (rows): [401, 401, 401, 401, 401]; relative to palm: each run turned 0.0, 0.0, 0.0, 0.0, 0.0 of 90.0 deg (share 0.0, 0.0, 0.0, 0.0, 0.0); final relative attitude error 92.5, 92.5, 92.5, 92.5, 92.5 deg.
  - THE SUPPORT UNDER THE THING: the grasp stays above the support: while the thing was picked up no holding finger was more than 2 mm under it in 5 of 5 runs (holding, a median 0.0 mm at the deepest; any hand part, holding or not, a median 0.0 mm).
  - THE SET-DOWN: no run kept the thing to the let-go, so there is no set-down to measure (your tolerance: 15.0 mm).
- bundle 3 (let-go rewritten): predicted F - (P_hold -, set-down -, flagged untested); MEASURED: tracked to the end 0 of 5, held to the let-go 0 of 5.
  - first lost at rows 262 (earliest) to 262 (median) of the flat-ground copy; by phase: lift x5; 5 of them before the let-go; cause: position.
  - THE TURN IN THE HAND you declared: delivered in 0 of 5 runs (each run turned 0.0, 0.0, 0.0, 0.0, 0.0 of 90.0 deg about the declared axis; the hold at the turn's end: 0 of 5 runs; attitude off the reference there: 88.4, 88.4, 88.4, 88.4, 88.4 deg): NOT DELIVERED, so this bundle was not eligible; full-window contact: 0/5 continuous at sampled ticks; longest gaps (rows): [401, 401, 401, 401, 401]; relative to palm: each run turned 0.0, 0.0, 0.0, 0.0, 0.0 of 90.0 deg (share 0.0, 0.0, 0.0, 0.0, 0.0); final relative attitude error 88.4, 88.4, 88.4, 88.4, 88.4 deg.
  - THE SUPPORT UNDER THE THING: support admission is UNKNOWN: full finite pickup pose, joint, contact and loss-state evidence is missing.
  - THE SET-DOWN: no run kept the thing to the let-go, so there is no set-down to measure (your tolerance: 15.0 mm).

NOTHING WAS EXECUTED: no bundle delivered the declared turn with the required hold in its rehearsal, so no scene session was spent. If tracking was lost before the turn window, this does not test rotation from a maintained grasp; inspect the first-loss rows above. These observations do not establish what motions S0 was trained on.

## What to change (one clear change; `S2_SEARCH.md` has the table of reasons)
- THE DECLARED TURN IN THE HAND was not delivered (in the rehearsal: bundles 1, 2, 3). What moves it: ANOTHER RECORDING (they differ much in which axis of the thing they can turn it about: send three bundles of different recordings and let the rehearsal measure them); the other sign of the turn when the job allows it (a quarter turn one way is three the other way only for a thing that looks the same); fewer degrees a cycle (`cycles`); the turn made where the carry is high and free. Keep the declaration: the wrist is not to make this turn.
- Where the hold itself was lost: the grasp recording and the wrist's distance (`grasp_offset.along_m`, a little nearer than recorded) move the hold most.
- Keep what worked. Do not send the same bundles again.

## The passes so far
- pass 1: judged PASS (the run without the trial switches)
- pass 2: judged PASS (the run without the trial switches)
- pass 3: no plan: S2 says the job cannot be done with a searched transport (NO_PLAN: motion turn_in_hand: the required upright set-down changes the mesh support height from 22.0 to 35.0 mm (13.0 mm), beyond the current 2 mm height-preservation limit; all six candidates were r)
- pass 4: judged FAIL (the run without the trial switches)
- pass 5: judged FAIL (the run without the trial switches)
- pass 6: not executed: the declared turn in the hand was not delivered in the rehearsal
