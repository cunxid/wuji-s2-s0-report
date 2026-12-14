# Next measurable step: verify evidence completeness, not another nominal slide

The current clear_view run already answers the observation question: it provides a fresh object and a fully comparable initial/final target region. Another identical slide would add little to this diagnosis. The smallest completed follow-up is the saved-observation geometry comparison in summary.json. It measures the complete slide-plus-clear_view sequence while leaving the original slide and causal attribution unknown.

## Existing verification boundary

Frozen r16 cap/api.py:3761-3809 builds the slide's change evidence with geometry.view_change; its unchanged thresholds are60mm radius,30% comparable pixels,5mm centroid shift and10% depth/colour change. Slide's verifier at13067-13086 returns true only for target_moved, otherwise unknown. There is no exposed public call to re-run this original skill verdict against a later observation. The qualifier should not call a private API or overwrite the recorded original result.

The existing clear_view at9842 can reveal the table and reports contact escape. It does not prove which preceding motion caused a displacement. Even when escaped_from_touch=false, the occluded intermediate view here cannot isolate movement by stage. A future success definition for the complete slide+clear_view sequence could use the existing thresholds with explicit sequence provenance, but it must not silently redefine an original-slide pass. No such verdict or API change is proposed for installation now.

For lifted grasp, api.py:11636-11742 combines the original target points' place evidence with current hand evidence. _held_answer at3736 requires all three: original place seen empty, non-robot object seen in the hand, and grip load. _place_evidence at3454 uses the existing25% visible,50% seen-through and70% still-surface criteria. Missing visibility remains unknown. These facts must refer to the current post-recovery observation; do not combine pre-recovery in-hand evidence with a later empty place to assert a current hold.

Public estimate_in_hand at4006 supplies fresh in-hand/load evidence and may update session belief, but a yes result does not generally recheck this grasp's original place. Clear_view/_verify_pose/_held_check likewise checks current held evidence, not the original target-vacancy requirement. Therefore estimate_in_hand or grip_loaded alone must not unlock the qualifier's hold/set-down gate.

## Proposed one-shot grasp observation diagnostic, for separate review

Reuse the existing generic grasp command/settings, preserving its original result. Save the initial returned ObjectEstimate.point_cloud points and frame together with the existing public camera export; the exact original points are needed by geometry.place_evidence, rather than substituting a box-center approximation.

Only after an observationally unknown lifted grasp, perform one existing clear_view and one current observation/estimate_in_hand call. Keep the original grasp/hold/set-down gate unchanged: this diagnostic ends after measurement and never proceeds to loaded hold or placement. Clear_view must keep its existing planner checks and attached-object belief; do not add a contact permission or relax a margin. Its existing contact-escape path cannot be disabled via the public signature, so report escaped_from_touch/escape_* truthfully and leave any causal claim unknown.

From that same final public observation, measure the old points with the existing pure geometry.place_evidence helper and retain current estimate_in_hand source, seen_in_hand, hand visibility, grip load and current belief. Report the three constituent facts and their original thresholds. A carried/remembered estimate is not fresh in-hand evidence; a clear table is not proof of a held object. Clear_view may move the hand outside the head view, so success on table visibility can still leave hold unknown. If any part remains unknown or the motion is refused, stop and retain it. This specifically measures whether the existing view-clearing action can expose enough simultaneous evidence for grasp verification, rather than repeating nominal acquisition statistics.

The qualifier profile would need only estimate_in_hand added for this reviewed diagnostic; clear_view is already allowed. No API/frozen-release changes are needed merely to gather public evidence. A later shared public follow-up verifier, if justified, should reuse the existing place/change/hand helpers and preserve the original skill result; changes to frozen cap would require root's immutable-release/identity process. No source, profile or frozen edit has been staged or made for this proposal, and no native command is authorized yet.

The current report-only CPU work imported contracts and geometry only, with no MuJoCo/torch/bridge imports. It read only qualification.json and the public RGB/depth/robot-depth/calibration/tick exports, never record.npz, task/judge data or private channels.
