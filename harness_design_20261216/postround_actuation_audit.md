# Ordinary actuation audit, 2026-12-16

No new general implementation defect or capture cure is established. The remaining shared failure is an unsupported capture/containment assumption in a fixed surface-facing cup → close → firm strategy. The prior ordinary_capture_audit.md and t35_audit.md already cover mapping, gap and geometry limitations; this follow-up adds one narrowly measured command-continuity limitation.

## New finding: abduction preload is deliberately released by ordinary firm

`handson_bridge/skill_server.py:378–383` and `s2/dexharness/cap/adapters/rig.py:660–668` preserve prior flexion targets, but initialize other targets from the command-start measurement. Thus every ordinary `firm` resets the five abduction targets to measured angles. This is documented in `contracts.py:1861` and explicitly expected by `test_hand_firm_preload.py:37–46`; it is not a hidden joint-order error.

At t37 corridor repair tick 202, thumb CMC abduction changes from −0.600000 to −0.348937 rad (the command-start measurement). V25's XML assigns this actuator kp=2.198821 N·m/rad. At that same state the proportional contribution changes from −0.552043 N·m to approximately zero. Flexion targets do not decrease. This identifies a discontinuity, not proof that changing it would retain the knife: target contact and self-contact coexist, and the record does not isolate a counterfactual.

The t43 side repair refutes this as a common cause: its last target-root/right-hand contact is tick 160, while firm begins at 204. Thumb proportional preload before that transition is only −0.028998 N·m. Its target is already gone before firm. T43 first-choice has essentially no thumb abduction preload to lose (+0.002313 N·m).

All three records end with right-hand self-contact, zero S0-driven rows, and public evidence of failed retention. Positive stall/force estimates are compatible with self-contact; they cannot certify object opposition. `_finger_effort` explicitly documents this limitation (`skill_server.py:1122–1133`). Existing completion gates correctly refuse or leave capture unknown; do not weaken them.

## Controller and model checks

The host resolves finger qpos and actuators by the same named order as contracts; V25 geometry transfer checks axes/signs, copies joint limits/servo parameters, and the host clips applied targets. No new mapping, sign, range or handoff defect was found. Ordinary lift/rest leave the existing firm command active. Explicit `hold` preserves previous targets; ordinary scripted `hold` renews firm, so it shares the same abduction reset. S0 exit freezes current targets and clears bound state, but no S0 interval was reached here.

The three launches pin the exact current host, rig and API source. Contracts also matched at initial inspection; its later SHA changed during separately authorized interface-text extraction, with no hand behavior change. Both hashes are retained in measurements.json. All actual records hash-match their public receipts.

## Smallest proposal and offline regression

No runtime patch is recommended from these tasks. If a later, separate controller decision requires ordinary firm to preserve *all* prior preload, the minimal change is one assignment in each backend's non-policy firm branch: retain `prev[~FLEXION]` for abduction while keeping the existing flexion max rule. Scope includes both backends, HandCommand documentation and the current measured-abduction test; no new modes, posture table, geometry change or task parameter is needed. This would deliberately change the documented contract and may sustain unwanted self-contact, so it is not a qualified grasp fix and was not applied.

A meaningful offline regression for that decision should use a blocked thumb with previous target −0.6 and measured −0.35, plus both signs of other abduction preload; assert the kp(target−measurement) contribution is preserved across close→firm and repeated firm/hold. Test host and rig, ramp interpolation, unchanged policy-driven behavior, actuator clipping and open release. Keep the existing failed-capture test that rejects loaded fingers with an empty visible hand.

Validation performed: existing no-scene/no-physics `test_hand_firm_preload.py` passes all 21 cases. The readonly record audit asserts every transition's flexion nondecrease and measured-abduction reset, verifies hashes, and records exact values in measurements.json. This validates present semantics only.

No source was edited by this audit; no task reopened, native job launched, probe collected or media rendered. Only the explicitly listed public physical NPZ channels were loaded; no meta, m_*, hook_*, task.json, task_snapshot, evaluation, outcomes or judge content was read. Behavior after a hypothetical abduction change remains untested.
