# What happened to your last search (pass 6 of `t21_calendar_cube`)

Your search: 19 candidates in 29.6 s; ONE bundle chosen (up to three are rehearsed: with fewer, a miss of the model has no second candidate behind it). In the order you gave it:

| bundle | the grasp and the options | I | F (P_hold, set-down, u) | I x F |
|---|---|---|---|---|
| 1 | the hand as recorded on `cyl50_yuanke`, turned -135 deg about the vertical, the wrist -10 mm along its approach, let-go form sink | 0.205 | - (-, -, -) untested | 0.205 |
- note: S0 capability is unvalidated: deterministic C/I screen only; actual rehearsal is required.

## The let-go (the harness's, not yours, for a set-down)
Before anything was rehearsed the harness rewrote the let-go of your set-down bundles as the deep sink (the thing's reference sinks 40 mm with the wrist still, the wrist then leaves as it did): that is the let-go S0 was measured to open the hand on. F and I were asked again of the rows as they are executed:
- bundle 1: let-go rewritten; F - as searched, - as executed; I 0.205 as searched, 0.205 as executed.

## Clearance (C): would the arm's planner take these rows in the task's scene? Asked before anything was simulated
- bundle 1: clear (the planner takes its rows; the smallest margin 1.21 mm).

## The rehearsal on the real S0 (flat ground, 5 runs a bundle): predicted against measured
- bundle 1 (let-go rewritten): predicted F - (P_hold -, set-down -, flagged untested); MEASURED: tracked to the end 0 of 5, held to the let-go 0 of 5.
  - first lost at rows 61 (earliest) to 73 (median) of the flat-ground copy; by phase: carry x5; 5 of them before the let-go; cause: rotation.
  - THE TURN IN THE HAND you declared: delivered in 1 of 5 runs (each run turned -11.9, 0.0, -82.6, 0.0, 0.0 of -90.0 deg about the declared axis; the hold at the turn's end: 1 of 5 runs; attitude off the reference there: 97.6, 177.9, 2.6, 102.9, 178.3 deg): NOT DELIVERED, so this bundle was not eligible; full-window contact: 1/5 continuous at sampled ticks; longest gaps (rows): [182, 201, 0, 201, 201]; relative to palm: each run turned -11.9, 0.0, -82.6, -0.0, -0.0 of -90.0 deg (share 0.13, -0.0, 0.92, 0.0, 0.0); final relative attitude error 97.6, 177.9, 2.6, 102.9, 178.3 deg.
  - THE SUPPORT UNDER THE THING: the grasp stays above the support: while the thing was picked up no holding finger was more than 2 mm under it in 5 of 5 runs (holding, a median 0.0 mm at the deepest; any hand part, holding or not, a median 0.0 mm).
  - THE SET-DOWN: no run kept the thing to the let-go, so there is no set-down to measure (your tolerance: 4.0 mm).

NOTHING WAS EXECUTED: no bundle delivered the declared turn with the required hold in its rehearsal, so no scene session was spent. If tracking was lost before the turn window, this does not test rotation from a maintained grasp; inspect the first-loss rows above. These observations do not establish what motions S0 was trained on.

## What to change (one clear change; `S2_SEARCH.md` has the table of reasons)
- THE DECLARED TURN IN THE HAND was not delivered (in the rehearsal: bundle 1). What moves it: ANOTHER RECORDING (they differ much in which axis of the thing they can turn it about: send three bundles of different recordings and let the rehearsal measure them); the other sign of the turn when the job allows it (a quarter turn one way is three the other way only for a thing that looks the same); fewer degrees a cycle (`cycles`); the turn made where the carry is high and free. Keep the declaration: the wrist is not to make this turn.
- Where the hold itself was lost: the grasp recording and the wrist's distance (`grasp_offset.along_m`, a little nearer than recorded) move the hold most.
- Keep what worked. Do not send the same bundle again.

## The passes so far
- pass 1: no bundle: S2's search found no executable candidate among 120 (I = 0 for 110, C = 0 for 10)
- pass 2: judged FAIL (the run without the trial switches)
- pass 3: judged FAIL (the run without the trial switches)
- pass 4: judged PASS (the run without the trial switches)
- pass 5: judged PASS (the run without the trial switches)
- pass 6: not executed: the declared turn in the hand was not delivered in the rehearsal
