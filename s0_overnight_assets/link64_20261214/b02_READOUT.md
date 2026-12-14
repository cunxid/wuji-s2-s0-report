# B02 bounded diagnostic results

Both fresh nominal jobs exited 0, with no rejected items or contact-buffer overflow. All results remain excluded from F import. Native success is the sticky whole-reference 50 mm / 45° criterion, not a placement or turn-delivery certificate.

Release: **3/12 passed**. All 12 stayed within native criteria through declared release; all nine losses occurred during release/withdrawal. Every cube variant failed. The bulb positive-yaw 1 s dwell and both the unchanged/re-dwelled tip-back probes passed, but every bulb ended with `at_rest_end=false`. The unchanged bulb tip-back repeat passed after its pilot failed, so the observed dwell comparison cannot establish a reproducible improvement. Longer dwell and slower withdrawal do not yet define a supported-release skill.

Held-turn: **9/9 passed** the native threshold. The following angles use measured object-in-measured-palm orientation, signed around the requested axis. The first angle is anchored at the last pre-motion pad row; the second is from the recorded reset state. Full quaternion residual remains separate from the signed axis projection.

| Object / reference | Signed final turn from pre-motion / reset (°) | Requested turn (°) | Final full relative rotation error (°) |
|---|---:|---:|---:|
| l64_b02_cube42_measured_hold | -3.61 / -3.71 | 0.00 | 3.93 |
| l64_b02_cube42_measured_turn_plus30 | 21.36 / 21.29 | 30.00 | 8.91 |
| l64_b02_cube42_measured_turn_minus30 | -24.65 / -24.83 | -30.00 | 6.70 |
| l64_b02_hammerL_measured_hold | -6.28 / -8.18 | -0.00 | 9.86 |
| l64_b02_hammerL_measured_turn_plus30 | 40.19 / 38.51 | 30.00 | 9.21 |
| l64_b02_hammerL_measured_turn_minus30 | -13.86 / -15.56 | -30.00 | 15.28 |
| l64_b02_screw_measured_hold | 15.90 / 13.58 | 0.00 | 26.62 |
| l64_b02_screw_measured_turn_plus30 | 36.90 / 33.48 | 30.00 | 17.60 |
| l64_b02_screw_measured_turn_minus30 | -15.73 / -15.81 | -30.00 | 23.84 |

Any-finger contact was present on every scored row in all nine initialized controls, including settling, motion and final hold. Maximum measured palm position error was 0.622 mm and rotation error 0.032°. Thus these signed turns are object-relative motion, with appreciable hold drift and uneven following; contact continuity alone does not show a stable or precise grasp. The signed finger-contact sensor distance reached −4.820 mm; this is a sensor measurement at found contacts, not a bound on all scene penetration.

The 30° commands are below the native 45° failure limit. Positive/negative directions are asymmetric, and the screwdriver static control drifts +15.90° from the pre-motion anchor. Preserve the paired controls and continuous series; do not translate 9/9 native passes into 9 successful turns. Initialization uses a measured pose and quantized recorded finger joints with zero velocities, omitting acquisition and controller history. No continuous acquisition-to-turn, load, scene, robustness or task-success claim is made.

Detailed evidence: `release_readout.json`, `held_turn_readout.json`, `release_series/`, `held_turn_series/`, logs, preflights and exact exit receipts. Nine native release failures were appended to the shared failure ledger in the same turn. The native slot was explicitly released after both jobs. B04, final qualification and sphere were not launched.
