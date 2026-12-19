# Frozen once; public planning refusal must never become a motion retry.
obs = get_observation()
objects = locate_objects(obs)
key = next(o for o in objects if o.segment_id == 93)
target = Pose(position=[-0.3300016420871134, -0.44000003914321817, 0.9075083633345342], quaternion_wxyz=[1,0,0,0], frame="world")
preview = plan_grasp_scripted(obs, target, held_object=key, approach=[0, 0, -1], preshape='cup', closure='close', squeeze=1.0, close_ticks=60, lift_m=0.15, size_m=[0.035, 0.2, 0.035], palm_yaw_deg=0.0, palm_gap_m=0.035, finger_offset_m=0.085)
if not preview.ok:
    result = {"status": "stopped_before_motion", "stage": "acquisition", "reason": "frozen_grasp_plan_refused", "error": preview.error, "diagnostics": preview.diagnostics, "native_motion_ticks": 0, "s0_prepared": False, "s0_executed": False, "retry": False}
else:
    result = {"status": "stopped_before_motion", "stage": "composition", "reason": "future_S0_paired_reference_unavailable_before_motion", "native_motion_ticks": 0, "s0_prepared": False, "s0_executed": False, "retry": False}
print(result)
