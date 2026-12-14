# What happened to your last search (pass 8 of `t21_calendar_cube`)

YOUR SEARCH CHOSE NO BUNDLE: none of its 24 candidates had an order above 0 (the arm cannot follow 4 of them, I = 0; the planner has no room for 20, C = 0; the best I x F was 0.000). Nothing was rehearsed and nothing moved.
By first reason: clear / held thing, in the set-down x7; clear / binder, in the None x6; clear / finger, in the carry x3; clear / wrist flange, in the carry x2; arm / reach, in the approach x2; arm / reach, in the contact x2; planner / self_collision, in the carry x1; planner / self_collision, in the approach x1.
WHERE REACH LIES (the search's own probe: the refused row's wrist pose moved along x, y, z of the plan's world, its attitude kept; ONE row is moved, not the path, so read it as the direction to change the keypoints or the grasp in, not as a promise):
- in the approach, 2 refused rows with the wrist NEAR the shoulder: the arm cannot fold that tight (a median 0.24 m): the smallest move that gives the row a posture: -x x1 (a median 6 cm); +y x1 (a median 6 cm); the grasp turned about the vertical: +30 deg x1, -30 deg x1.
- in the contact, 2 refused rows with the wrist NEAR the shoulder: the arm cannot fold that tight (a median 0.31 m): the smallest move that gives the row a posture: +x x2 (a median 6 cm); the grasp turned about the vertical: +30 deg x2.

## What to change
- Change WHERE, not how fast (`S2_SEARCH.md`, its last paragraph): the place inside the region the job allows, the side the hand comes from, the turn of the grasp (`ctx.grasps(n, psi_step_deg=15)`), the height and the side of the last descent, a raised wrist at the grasp (`raise_m` + `settle`).
- Read the reasons in your `candidates.jsonl` (`reason`, `clear`): they name the body, the row and the millimetres.

## The passes so far
- pass 1: no bundle: S2's search found no executable candidate among 120 (I = 0 for 110, C = 0 for 10)
- pass 2: judged FAIL (the run without the trial switches)
- pass 3: judged FAIL (the run without the trial switches)
- pass 4: judged PASS (the run without the trial switches)
- pass 5: judged PASS (the run without the trial switches)
- pass 6: not executed: the declared turn in the hand was not delivered in the rehearsal
- pass 7: judged FAIL (the run without the trial switches)
- pass 8: no bundle: S2's search found no executable candidate among 24 (I = 0 for 4, C = 0 for 20)
