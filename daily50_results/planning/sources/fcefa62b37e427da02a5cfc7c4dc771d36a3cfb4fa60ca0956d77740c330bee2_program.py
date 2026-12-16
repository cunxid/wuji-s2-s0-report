import math

DOWN = {'instruction': 'Maintain the tub in the fingers. While carrying it toward the bowl, turn it 180 degrees relative to the palm about palm +Y until its perforated mouth points down. Lower the centered mouth through the observed hood opening, retain the tub, and hold this feeding pose briefly.', 'times_s': [0.0, 0.6, 4.6, 10.6, 13.6, 15.2], 'palm_poses': [[-0.45300080108515195, -0.4000003669220218, 1.1949990796151155, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.45300080108515195, -0.4000003669220218, 1.1949990796151155, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.42300000000000526, -0.3000000000000024, 1.2800005658429618, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.3830000000000052, -0.12000000000000238, 1.2400005658429618, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.3830000000000052, -0.12000000000000238, 1.140000565842962, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.3830000000000052, -0.12000000000000238, 1.140000565842962, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0]], 'thing_poses': [[-0.370000485924658, -0.4000002226106381, 1.1212085137765102, 0.8433911373747139, -1.7267882411791156e-06, -1.2448951471319764e-05, 0.5373000923504743], [-0.370000485924658, -0.4000002226106381, 1.1212085137765102, 0.8433911373747139, -1.7267882411791156e-06, -1.2448951471319764e-05, 0.5373000923504743], [-0.35194233273417025, -0.2999998556886187, 1.2131047270651887, 0.7304043747688893, 0.2686485507327533, 0.42168478757913225, 0.46531639282535625], [-0.3068952729348112, -0.1199998556886187, 1.19194233273417, 0.21829771358698874, 0.5189915887431409, 0.8146500592278153, 0.13906516478500464], [-0.3000003151604887, -0.1199998556886187, 1.0937899999956435, 1.2448951471371407e-05, 0.5373000923504743, 0.8433911373747139, 1.7267882412120159e-06], [-0.3000003151604887, -0.1199998556886187, 1.0937899999956435, 1.2448951471371407e-05, 0.5373000923504743, 0.8433911373747139, 1.7267882412120159e-06]], 'finger_reference': [[1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8]]}
UP = {'instruction': 'Keep the tub retained. Withdraw its mouth vertically from the hood opening, then carry it back while reversing the in-finger turn. Finish upright above the original support in the same wrist and object pose used after pickup, without release.', 'times_s': [0.0, 0.6, 3.6, 9.6, 13.6, 15.2], 'palm_poses': [[-0.3830000000000052, -0.12000000000000238, 1.140000565842962, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.3830000000000052, -0.12000000000000238, 1.140000565842962, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.3830000000000052, -0.12000000000000238, 1.2400005658429618, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.42300000000000526, -0.3000000000000024, 1.2800005658429618, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.45300080108515195, -0.4000003669220218, 1.1949990796151155, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.45300080108515195, -0.4000003669220218, 1.1949990796151155, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0]], 'thing_poses': [[-0.3000003151604887, -0.1199998556886187, 1.0937899999956435, 1.2448951471371407e-05, 0.5373000923504743, 0.8433911373747139, 1.7267882412120159e-06], [-0.3000003151604887, -0.1199998556886187, 1.0937899999956435, 1.2448951471371407e-05, 0.5373000923504743, 0.8433911373747139, 1.7267882412120159e-06], [-0.3068952729348112, -0.1199998556886187, 1.19194233273417, 0.21829771358698874, 0.5189915887431409, 0.8146500592278153, 0.13906516478500464], [-0.35194233273417025, -0.2999998556886187, 1.2131047270651887, 0.7304043747688893, 0.2686485507327533, 0.42168478757913225, 0.46531639282535625], [-0.370000485924658, -0.4000002226106381, 1.1212085137765102, 0.8433911373747139, -1.7267882411791156e-06, -1.2448951471319764e-05, 0.5373000923504743], [-0.370000485924658, -0.4000002226106381, 1.1212085137765102, 0.8433911373747139, -1.7267882411791156e-06, -1.2448951471319764e-05, 0.5373000923504743]], 'finger_reference': [[1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8]]}
ARM_ENTRY = [-0.1651834959661245, 0.22253690897875844, -0.41056070909084363, -2.2365711973399724, -0.09854635399881827, 0.45930873738687733, -0.5229621604903282]
BINDING = {'recipe_path': '/home/jimmy/workspace/wuji-rl-gmt/data/recipes_local/hoi_pack_v1/c053.recipe.json', 'clip_id': 'local_mocap/capture_20261009_set2/cylD45H70_local_mocap/cylD45H70__20261009T140352Z__f0-2585', 'mesh_sha256': '0aea230ef3743b193836c630911d6ba53be1dafd60bb82c57fbd288c13bffff1', 'object_class': 'cylD45H70_local_mocap'}


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def object_pose(observation, object_id):
    geometry = observation.scene_geometry
    require(geometry is not None and geometry.get("source") == "simulator_ground_truth", "Current simulator geometry unavailable")
    for item in geometry["objects"]:
        if item["id"] == object_id:
            return item["pose"]
    raise RuntimeError("Required object pose unavailable")


def rotate(q, v):
    w, x, y, z = q
    return [(1-2*y*y-2*z*z)*v[0]+(2*x*y-2*w*z)*v[1]+(2*x*z+2*w*y)*v[2],
            (2*x*y+2*w*z)*v[0]+(1-2*x*x-2*z*z)*v[1]+(2*y*z-2*w*x)*v[2],
            (2*x*z-2*w*y)*v[0]+(2*y*z+2*w*x)*v[1]+(1-2*x*x-2*y*y)*v[2]]


def tub_state(observation):
    pose = object_pose(observation, 82)
    axis = rotate(pose[3:7], [0.0, 0.0, 1.0])
    center_offset = rotate(pose[3:7], [0.0, 0.0, 0.01379])
    mouth_offset = rotate(pose[3:7], [0.0, 0.0, 0.04879])
    center = [pose[i] + center_offset[i] for i in range(3)]
    mouth = [pose[i] + mouth_offset[i] for i in range(3)]
    half_x = 0.02251 * math.sqrt(max(0.0, 1.0-axis[0]*axis[0])) + 0.035*abs(axis[0])
    half_y = 0.02251 * math.sqrt(max(0.0, 1.0-axis[1]*axis[1])) + 0.035*abs(axis[1])
    bottom = center[2] - 0.035*abs(axis[2]) - 0.02251*math.sqrt(max(0.0, 1.0-axis[2]*axis[2]))
    return {"pose": [value for value in pose], "axis": axis, "center": center, "mouth": mouth,
            "bottom_z": bottom, "half_x": half_x, "half_y": half_y}


def report_skill(name, result):
    print({"stage": name, "ok": result.ok, "verification": result.verification,
           "diagnostics": result.diagnostics, "error": result.error})
    require(result.ok, name + " failed; dependent calls stopped")


def require_turn(name, result):
    report_skill(name, result)
    measured = result.diagnostics.get("s0_interval", {}).get("measured", {})
    require(measured.get("turn_success") == True and measured.get("retained") == True,
            name + " lacks measured turn and retention completion")
    print({"stage": name, "s0_measured": measured, "F": None, "F_status": "unknown_held_entry_unvalidated"})


observation0 = get_observation()
require(observation0.tick == 0, "This frozen first program requires tick zero preparation")
localization = localize_object(observation0, "#82")
require(localization.ok and localization.estimate is not None, "Tub localization unavailable")
tub = localization.estimate
support_localization = localize_object(observation0, "#81")
require(support_localization.ok and support_localization.estimate is not None, "Original support localization unavailable")
support = support_localization.estimate
initial_tub = tub_state(observation0)
protected_ids = [74, 75, 76, 77, 79, 80, 81, 325]
protected_start = {object_id: [value for value in object_pose(observation0, object_id)] for object_id in protected_ids}

reference_down = paired_keypoints(DOWN["instruction"], DOWN["times_s"], DOWN["palm_poses"], DOWN["thing_poses"], DOWN["finger_reference"], object_frame="world", mode="object")
reference_up = paired_keypoints(UP["instruction"], UP["times_s"], UP["palm_poses"], UP["thing_poses"], UP["finger_reference"], object_frame="world", mode="object")
plan_down = prepare_inhand_interval(observation0, reference_down, tub, expected_arm_joints=ARM_ENTRY,
                                  interval_id="t25_feed_down", recipe_path=BINDING["recipe_path"], clip_id=BINDING["clip_id"],
                                  mesh_sha256=BINDING["mesh_sha256"], object_class=BINDING["object_class"])
print({"stage": "prepare_down", "ok": plan_down.ok, "diagnostics": plan_down.diagnostics, "error": plan_down.error})
require(plan_down.ok and plan_down.trajectory is not None, "First S0 interval unsupported; zero motion")
arm_return_entry = plan_down.trajectory.joint_positions[-1]
require(len(arm_return_entry) == 7 and all(math.isfinite(value) for value in arm_return_entry), "First interval terminal arm row invalid")
plan_up = prepare_inhand_interval(observation0, reference_up, tub, expected_arm_joints=arm_return_entry,
                                interval_id="t25_return_upright", recipe_path=BINDING["recipe_path"], clip_id=BINDING["clip_id"],
                                mesh_sha256=BINDING["mesh_sha256"], object_class=BINDING["object_class"])
print({"stage": "prepare_up", "ok": plan_up.ok, "diagnostics": plan_up.diagnostics, "error": plan_up.error})
require(plan_up.ok and plan_up.trajectory is not None, "Return S0 interval unsupported; zero motion")
print({"stage": "frozen_chain_ready", "ordinary_F": None, "ordinary_F_scope": "not_applicable",
       "s0_F": None, "s0_F_scope": "unknown_held_entry_unvalidated", "reference_rows": 1522,
       "expected_grasp_ticks": 359, "rehearsal": False})

result = grasp_scripted(observation0, tub, approach=[0.0, 0.0, -1.0], palm_yaw_deg=0.0,
                        palm_gap_m=0.025, preshape="cup", closure="close", squeeze=1.0, close_ticks=50, lift_m=0.14)
report_skill("ordinary_pickup", result)
require(result.verification is not None and result.verification.details.get("held") == "yes",
        "Pickup does not verify capture; no S0 outcome label")
observation = get_observation()
pickup_state = tub_state(observation)
print({"stage": "pickup_observed", "tub": pickup_state})
require(pickup_state["bottom_z"] > 1.00, "Tub support separation not observed")

result = execute_inhand_interval(observation, interval_id="t25_feed_down")
require_turn("s0_mouth_down", result)
observation = get_observation()
feeding_state = tub_state(observation)
mouth = feeding_state["mouth"]
axis = feeding_state["axis"]
radius_x = 0.02251 * math.sqrt(max(0.0, 1.0-axis[0]*axis[0]))
radius_y = 0.02251 * math.sqrt(max(0.0, 1.0-axis[1]*axis[1]))
clearance_x = min(mouth[0] + 0.33, -0.27 - mouth[0]) - radius_x
clearance_y = min(mouth[1] + 0.152, -0.088 - mouth[1]) - radius_y
mouth_through_opening = axis[2] < -math.cos(math.radians(10.0)) and clearance_x >= 0.002 and clearance_y >= 0.002 and 1.035 <= mouth[2] <= 1.053
print({"stage": "feeding_pose_observed", "tub": feeding_state, "mouth_through_opening": mouth_through_opening,
       "mouth_clearance_x_m": clearance_x, "mouth_clearance_y_m": clearance_y,
       "food_transfer": "unknown_without_independent_visible_transfer", "commanded_dwell_s": 1.6})

# Complete the frozen upright return after a task-effect miss if the S0 turn retained the tub.
result = execute_inhand_interval(observation, interval_id="t25_return_upright")
require_turn("s0_upright_return", result)
observation = get_observation()
upright_state = tub_state(observation)
print({"stage": "upright_return_observed", "tub": upright_state})
require(upright_state["axis"][2] >= math.cos(math.radians(10.0)), "Tub not upright; placement stopped")

place_pose = Pose([-0.370000801085152, -0.4000003669220218, 0.96], [1.0, 0.0, 0.0, 0.0], "world")
result = set_down(observation, place_pose, onto=support, release=False, approach_height_m=0.03)
report_skill("ordinary_set_down", result)
observation = get_observation()
placed_state = tub_state(observation)
center = placed_state["center"]
supported_geometry = abs(placed_state["bottom_z"] - 0.96) <= 0.008 and center[0]-placed_state["half_x"] >= -0.398 and center[0]+placed_state["half_x"] <= -0.298 and center[1]-placed_state["half_y"] >= -0.433 and center[1]+placed_state["half_y"] <= -0.283
print({"stage": "support_before_release", "tub": placed_state, "supported_geometry": supported_geometry})
require(supported_geometry and placed_state["axis"][2] >= math.cos(math.radians(10.0)), "Supported upright placement not observed; release stopped")

result = release_in_place(observation, open_ticks=50, back_m=0.0, rise_m=0.0, look=False)
report_skill("ordinary_release", result)
observation = get_observation()
released_state = tub_state(observation)
print({"stage": "released_in_place_observed", "tub": released_state, "release_verification": result.verification})
require(abs(released_state["bottom_z"] - 0.96) <= 0.008 and released_state["axis"][2] >= math.cos(math.radians(10.0)),
        "Released tub support or upright pose not observed; withdrawal stopped")
result = retreat(observation, distance_m=0.12)
report_skill("ordinary_post_release_retreat", result)
observation = get_observation()
empty_result = estimate_in_hand(observation)
print({"stage": "final_hand_observed", "ok": empty_result.ok, "diagnostics": empty_result.diagnostics, "error": empty_result.error})
final_state = tub_state(observation)
palm_position = observation.robot_state.palm_poses["right"].position
palm_separation = math.sqrt(sum((palm_position[i]-final_state["center"][i])**2 for i in range(3)))
release_verified = empty_result.diagnostics.get("held") == "no" and palm_separation >= 0.18
protected_changes = []
for object_id in protected_ids:
    pose = object_pose(observation, object_id)
    start = protected_start[object_id]
    distance = math.sqrt(sum((pose[i]-start[i])**2 for i in range(3)))
    dot = abs(sum(pose[i]*start[i] for i in range(3, 7)))
    angle = math.degrees(2.0*math.acos(min(1.0, max(0.0, dot))))
    if distance > 0.005 or angle > 3.0:
        protected_changes.append({"id": object_id, "translation_m": distance, "rotation_deg": angle})
final_upright = final_state["axis"][2] >= math.cos(math.radians(10.0))
final_supported = abs(final_state["bottom_z"] - 0.96) <= 0.008
final_xy_error = math.sqrt(sum((final_state["center"][i]-initial_tub["center"][i])**2 for i in range(2)))
print({"stage": "final_observed_outcomes", "mouth_down_through_opening": mouth_through_opening,
       "food_transfer": "not_independently_observed", "upright": final_upright,
       "supported_at_original_place": final_supported and final_xy_error <= 0.012,
       "empty_hand_and_release_verified": release_verified, "tub": final_state,
       "original_place_xy_error_m": final_xy_error, "palm_separation_m": palm_separation, "protected_object_changes": protected_changes,
       "ordinary_F": None, "S0_F": None, "whole_task_success": "not_inferred_from_tool_ok"})
require(mouth_through_opening, "Mouth did not meet the observed opening; upright cleanup retained")
require(final_upright and final_supported and final_xy_error <= 0.012 and release_verified and not protected_changes,
        "Final upright placement, empty hand or protected-object evidence incomplete")
