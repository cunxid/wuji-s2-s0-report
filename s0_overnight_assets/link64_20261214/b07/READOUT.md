B07 is complete: all 58 declared references ran once, with 57 nominal passes and one sticky rotation failure. No input was refused; no buffer overflow occurred. The unchanged native label requires full-reference tracking within 50mm/45deg and remains failed after recovery.

| Tier | Pass | Fail |
|---|---:|---:|
| Transport |32|0|
| Core |18|0|
| Reserve |7|1|

The failure was `l64_b07_g14_ratchet_plus120` (`cyl50_yuanke`): first loss at row 299 during motion, maximum orientation error 50.827deg. It completed the reference and recovered to 6.954mm/9.256deg final tracking error; the native label remains negative.

All 26 continuation anchors and actual endpoints were observed, without fallback or pre-turn loss. Measured object-frame rise at the intended anchor was 138.14–147.41mm. The 24 non-hold turns supply 23 positive/1 negative turn-specific native labels. Combined B06+B07 turn coverage is fit 46/26 across 6 groups, stop 14/10 across 2, calibration 19/9 across 3; existing class/group floors are met. These counts do not establish turn predictiveness.

Measured signed object-in-measured-palm delivery is separate from the label. All 24 turns had the requested sign. Absolute delivery ranges below include both signs and the still/wrist-ratchet modes:

| Asset | Requested magnitude | At motion end | At reference end |
|---|---:|---:|---:|
| `cyl50_yuanke` |30°|18.8–25.4°|20.9–24.9°|
| `cyl50_yuanke` |90°|82.1–85.7°|82.9–93.3°|
| `cyl50_yuanke` |120°|116.9–126.0°|105.5–138.8°|
| `cyl30x200z50_local_mocap` |30°|29.8–32.7°|26.8–36.8°|
| `cyl30x200z50_local_mocap` |90°|89.9–93.6°|86.8–93.9°|
| `cyl30x200z50_local_mocap` |120°|118.2–124.0°|118.7–123.8°|

The two zero-turn controls drifted +1.42deg and+0.91deg by the actual endpoint. Contact was found on every observed motion+hold row for all 26 continuations, with no observed gap. Signed distances among found contacts ranged −9.1782 to−0.0115mm; negative values are penetration distances, not separation or force/load evidence. Full acquisition/motion/hold traces and actual endpoints are preserved in `public_series/`, `public_readout.json` and `acquisition_height_addendum.json`. No physical grasp/load/task capability is certified.

The explicit snapshot accounts for 314 raw references: 307 included and the 7 root-approved legacy provenance exclusions. All original 256 raw references remain byte-identical; all 3 new shards are raw-archived. Unfiltered Store+split_records checks passed. Fit 174 is 124 positive/50 negative; stopping 58 is 32/26; calibration 75 remains 52/23. The frozen 472-reference declaration SHA is `d390c516aa75b860b75db165d0090c64f0021a7c1e72cf8a16ed700d3ef54c45`; all 414 inherited identities/groups/roles and all 165 unmeasured qualification references are unchanged.

The expansion adds 57 positive and only 1 negative reference. It adds no training pre-turn acquisition failures; the nine existing calibration pre-turn losses remain a coverage gap. It supplies independent geometry and delivery measurements, but cannot by itself establish that m8 will repair m7's calibration obstruction. No thresholds, maps or existing labels changed.

M8 remains unlaunched. Its staged commands use seeds 0–4, 20,000 steps/10 minutes per member, endpoint target and mmap, with the same core/features and calibration/promotion criteria as m7. Preflight requires 20 GiB available RAM and 10 GiB free GPU, exact frozen/data/source/admission hashes, absent output and a new explicit fit reservation. All 307 development references are bound in `../b07_m8_fit_preparation/measured_dataset_binding.json`. No qualification claim or outcome read occurred.

All native/import/coverage commands exited 0. GT worker totals were 24.20s, 14.63s and 13.64s; peak measured GPU use 890 MiB. The sole reservation was released immediately after complete import/coverage. Failure ledger appended; remaining work is root review of the dataset and staged fit commands.
