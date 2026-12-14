Independent public readout — r16_grasp_phases_hold_pa04_01

312 recorded ticks: closure 213, 40 mm lift 49, active hold 50 (1.0 s). Backend qualified with the immutable r16 covered model (21 runtime cover geometries); build/bind/inference/reference writes and policy-driven ticks all zero. Root collected exit 0; native.log reports error:null.

The six exported PNG/NPZ files at ticks 0, 213 and 262 are byte-identical to r16_grasp_phases_pa04_01. Initial target points and both public phase-boundary records are exactly equal. Stage differences are only plan IDs and wall durations; whole reports are not byte-identical.

At the same tick-312 observation, the hold returns ok=true/verified=true, held=yes, and the independent public estimate contains 282 fresh depth points, no support-connected points, 60.8% hand-volume visibility, and five loaded fingers. The lowest seen point is 25.551394 mm above the observed support (z=0.890350948 m). The estimate is depth sourced, partial=false, confidence=0.94; its fitted box uses a prior confirmed/grown by depth and the underside is hidden. Original-place visibility is only 2.8302%.

hold actively renews firm targets at the existing squeeze=1. Maximum commanded joint change is 0.124511787 rad; measured change is 0.146098368 rad. Palm translation is 0.000418750 mm. The lowest observed point is 7.842064 mm lower than at lift completion; changing surfaces/fit mean this is not a complete slip measurement.

This supports fresh observed retention at the endpoint after one second of active hold. It does not certify uninterrupted contact, durable retention, passive atomic settling, transport or set-down. The original closure stays unknown, verified_skills stays empty, and no task-pass claim or further motion is made. The saved RGB partially shows the object near the fingers; quantitative support separation comes from public depth evidence.

Source and archive hashes, exact same-observation values and comparison scope are in independent_readout.json, independent_prefix_comparison.json and independent_manifest.json. Existing installation/check receipts were not changed.
