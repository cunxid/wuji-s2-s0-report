# B05 continuous acquired turns — fresh r16 measurements

All 15 references ran once from ground start under runtime identity
`92910591758e7a057a7143a354772c87b0f0893e6c2c66a691338f9db38fd6cb`.
Native result: **12/15 passes**, no rejected references or buffer overflow;
16.49 s total, including 8.61 s rollout. The native slot has been released.
All items remain excluded from F import.

Every reference reached its intended pre-turn anchor before any sticky native
failure. All anchors and all 150 rows of the motion plus final hold were observed.
Finger-object contact was present on every observed stopped-carry and pre-turn-hold
row. These facts establish nominal tracking/contact evidence, not a secure-grasp
or task claim. Pre-turn relative orientation errors varied from 2.05 to 25.56 degrees.

Signed object-in-measured-palm rotation at the actual final hold endpoint is below.
Angles are measured from the last pre-motion pad row; the reference targets are
0, +30, -30, +30 and -30 degrees. An asterisk marks sticky native failure.

| Object | Hold drift | Still +30 | Still -30 | Ratchet +30 | Ratchet -30 |
|---|---:|---:|---:|---:|---:|
| Cube | +4.19 | +18.26 | +112.44* | +20.91 | -30.12 |
| Actual hammer | -4.35 | +32.26 | -19.51 | +42.56 | -33.16 |
| Screw | +14.83* | +45.68* | -10.87 | +23.60 | -22.36 |

The cube still-minus-30 case first crossed the rotation threshold at row 243,
during commanded motion. Contact covered 65/150 motion-plus-hold rows, followed
by an 85-row observed contact gap. Its final relative translation/orientation
errors were 126.82 mm / 142.12 degrees. The positive signed endpoint is a failure
measurement after loss, not an achieved positive-turn skill.

The screw hold and still-plus-30 cases first crossed the rotation threshold in
the final hold, at rows 378 and 408. Full relative orientation errors at the final
endpoint were 49.34 and 52.17 degrees. Both retained detected contact throughout;
contact did not prevent drift. Screw still-minus-30 passed the native criterion
but delivered only -10.87 degrees at the final endpoint, with 41.93 degrees of full
relative orientation error. Axial signed turn alone does not describe the complete
orientation error.

All six ratchet cases passed natively, with varied delivered angle and final
relative orientation error of 2.85–19.09 degrees. Hammer still-plus-30 ended at
+32.26 degrees with 2.65 degrees full relative orientation error, while its
ratchet-plus-30 overshot to +42.56 degrees. These are single nominal observations;
the initial measured grasps differ, and the controller sees future reference rows.
The paired counts do not isolate a causal benefit of ratcheting.

Fourteen references retained detected contact on every motion-plus-hold row;
only cube still-minus-30 lost it. Signed sensor distances, contact gaps, wrist
tracking, pre-turn acquisition phases, motion-end values and full observed time
series are retained in `public_readout.json` and `public_series/`. Maximum measured
wrist error across the complete records was 1.513 mm / 0.864 degrees.

`PUBLIC_READOUT.md` contains all 15 native outcomes, actual motion-end and final-hold
angles, final relative errors and contact fractions. The reader never substitutes
a last finite or recovered pose for a missing intended anchor; synthetic checks
enforce unknown output for that case. No anchor was missing in this batch.

All three tracking failures were appended to `S0_TRACKING_FAILURES.md` in this turn.
The reader's initial self-check also caught a list-versus-ndarray axis input defect
before reading native files; it was corrected, rechecked and recorded separately
as a readout implementation defect. No native outcome or reference was changed.

B06 matrices and their exact-balance coverage gates remain unchanged. No B06
generation, training, calibration, qualification, sphere run or rendering occurred.
