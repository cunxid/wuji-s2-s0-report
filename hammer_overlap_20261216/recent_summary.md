# Current direction · 2026-12-16

The goal is to help S2 generate a successful first plan and use S0 where it adds
in-hand capability. Task evaluation has no rehearsal or hidden candidate rollout.

- **Ordinary skills first.** Reach, grasp, carry, wrist rotation, contact work and
  release use reusable ordinary manipulation code.
- **S0 for in-hand reorientation.** This means changing the object-to-palm
  orientation during a maintained grasp. Wrist translation and coordinated wrist
  rotation may belong to that same interval; a stationary wrist is not required.
- **F belongs to the S0 interval.** Ordinary skills have no F score. The existing
  whole-reference predictor is trained and retained for legacy use; its results
  do not validate prediction from an already-held entry state.
- **Experience improves generation.** Keep compact, conditional skill logic,
  entry conditions, contact strategies and measured failure modes. Ground new
  parameters in the current scene instead of replaying an old pickup or copying
  task coordinates. Preserve each first result; later development is separate.
- **One procedure and library.** `s2/PROCEDURE.md` is the current entry point;
  `s2/dexharness/cap/skills/library.json` defines the compact contracts. The new
  CLI exposes ordinary skills; full-S0 execution is explicitly legacy.
- **Remaining implementation.** Continuous ordinary → S0 → ordinary handoff,
  held-entry F validation, and unified hybrid first-attempt accounting are still
  pending. Software routing does not establish physical task success.

The current owner-authorized experiment compares a hammer handle-axis roll
followed by translation with the same roll performed during translation. It uses
the existing S0 bench, the actual hammer mesh and the full original pickup, with
matched rotation and translation speed profiles. It does not test the new
controller handoff or restart the closed all-object collection campaign.

Protocol, results and videos: `../gap/hammer_overlap_20261216/` and the inspection
page `hammer_overlap_20261216/`. The report is shown locally first; GitHub Pages
publication runs in the background.

Result: all 12 acquired; the nominal overlapping motion tracked successfully.
The retained-turn/clearance check passed in 4/6 overlapping and 3/6 sequential
cases. Initial states matched, but acquired states diverged slightly. This
demonstrates feasibility for one configuration, not a reliability advantage.
