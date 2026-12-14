# B05 continuous acquired-turn public readout

Native full-reference passes: 12/15. Pre-turn losses: 0. Missing intended anchors: 0.

| Reference | Native pass | First sticky loss | Signed turn at motion / final hold / target (deg) | Final relative orientation error (deg) | Motion+hold contact |
|---|---:|---|---|---:|---:|
| l64_b05_cube42_hold | True | none | -0.49 / 4.19 / 0.00 | 5.62 | 1.00 |
| l64_b05_cube42_still_plus30 | True | none | 21.36 / 18.26 / 30.00 | 10.34 | 1.00 |
| l64_b05_cube42_still_minus30 | False | 243:commanded_motion | 112.44 / 112.44 / -30.00 | 142.12 | 0.43 |
| l64_b05_cube42_ratchet_plus30 | True | none | 22.82 / 20.91 / 30.00 | 10.22 | 1.00 |
| l64_b05_cube42_ratchet_minus30 | True | none | -32.00 / -30.12 / -30.00 | 2.85 | 1.00 |
| l64_b05_hammerL_hold | True | none | -4.69 / -4.35 / 0.00 | 10.00 | 1.00 |
| l64_b05_hammerL_still_plus30 | True | none | 30.43 / 32.26 / 30.00 | 2.65 | 1.00 |
| l64_b05_hammerL_still_minus30 | True | none | -21.59 / -19.51 / -30.00 | 8.78 | 1.00 |
| l64_b05_hammerL_ratchet_plus30 | True | none | 38.05 / 42.56 / 30.00 | 10.88 | 1.00 |
| l64_b05_hammerL_ratchet_minus30 | True | none | -31.32 / -33.16 / -30.00 | 5.81 | 1.00 |
| l64_b05_screw_hold | False | 378:post_motion_hold | 11.33 / 14.83 / 0.00 | 49.34 | 1.00 |
| l64_b05_screw_still_plus30 | False | 408:post_motion_hold | 26.32 / 45.68 / 30.00 | 52.17 | 1.00 |
| l64_b05_screw_still_minus30 | True | none | -18.39 / -10.87 / -30.00 | 41.93 | 1.00 |
| l64_b05_screw_ratchet_plus30 | True | none | 27.96 / 23.60 / 30.00 | 19.09 | 1.00 |
| l64_b05_screw_ratchet_minus30 | True | none | -23.12 / -22.36 / -30.00 | 14.91 | 1.00 |

Continuous ground-start acquisition; no held-state reset or controller restart at the turn.

Native whole-reference sticky50mm/45degree success is separate from delivered palm-relative turn; later recovery never erases native failure.

All intended pre-motion anchors are used exactly. An absent anchor leaves signed turn unknown; no last-finite or recovered-pose fallback.

Full-window series retain acquisition, motion and terminal hold, including rows after sticky failure. Unobserved contact rows are unknown and break observed-gap runs.

Signed contact distances are reported only at found contacts; contact presence is not stable-grasp, load or task evidence.

Hold rows report static drift. Thirty-degree targets may pass native45degree limits with poor delivery. All15 are excluded F diagnostics; no qualification claim.
