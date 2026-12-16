import math

LOADER_RECIPE = "/home/jimmy/workspace/wuji-rl-gmt/data/recipes_local/hoi_pack_v1/c019.recipe.json"
LOADER_CLIP = "local_mocap/capture0925_tools/hammerL_local_mocap/session_002__pick_hammerL__20260925T140702Z__f0-2476"
LOADER_MESH_SHA256 = "d85039c20e581ce83c097ddf3a082526cca06e37c56b92994469ce52c9d9bd26"
LOADER_OBJECT_CLASS = "hammerL_local_mocap"

HAMMER_ID = 99
TIN_ID = 101
LID_ID = 103
SUPPORT_ID = 97
INITIAL_HAMMER_CENTER = [-0.42489935419665936, -0.4219468507191013, 0.9494872399445347]
INITIAL_SUPPORT = [-0.405, -0.3085, 0.9125, 1.0, 0.0, 0.0, 0.0]
STAGING_OFFSET = [0.12, 0.10, 0.20]
STAGING_YAW_DEG = -45.0
CANDIDATE_ID = "lower_inward_yaw_minus45"
GRIP_BODY = [0.0, 0.0, 0.07]
FACE_BODY = [0.0005095507129323825, 0.053294286306506004, 0.19177781770444163]
INITIAL_HAMMER = [-0.40500045087986886, -0.49999998110492994, 0.9494258804832582, 0.5000008512618144, -0.4999926646592455, -0.4999979683245049, -0.5000085156232583]
SIDE_PARTS = [("east", 308, 90.0), ("west", 320, -90.0), ("south", 326, 0.0), ("north", 314, 180.0)]


def add(a, b):
    return [a[i] + b[i] for i in range(3)]


def sub(a, b):
    return [a[i] - b[i] for i in range(3)]


def norm(a):
    return math.sqrt(sum(x * x for x in a))


def qmul(a, b):
    w, x, y, z = a
    v, i, j, k = b
    return [w*v-x*i-y*j-z*k, w*i+x*v+y*k-z*j, w*j-x*k+y*v+z*i, w*k+x*j-y*i+z*v]


def qinv(q):
    return [q[0], -q[1], -q[2], -q[3]]


def rotate(q, p):
    return qmul(qmul(q, [0.0] + list(p)), qinv(q))[1:]


def qyaw(degrees):
    a = math.radians(degrees) / 2.0
    return [math.cos(a), 0.0, 0.0, math.sin(a)]


def qerror_deg(a, b):
    dot = abs(sum(a[i] * b[i] for i in range(4)))
    return math.degrees(2.0 * math.acos(min(1.0, max(0.0, dot))))


def xyzq(pose):
    return list(pose.position) + list(pose.quaternion_wxyz)


def geometry(observation, object_id):
    assert observation.scene_geometry is not None, "Current public geometry unavailable"
    assert observation.scene_geometry.get("source") == "simulator_ground_truth", "Unexpected perception provenance"
    for item in observation.scene_geometry["objects"]:
        if item["id"] == object_id:
            return item
    assert False, "Required object absent from current public geometry"


def relative_object(observation):
    wrist = xyzq(observation.robot_state.palm_poses["right"])
    obj = geometry(observation, HAMMER_ID)["pose"]
    return rotate(qinv(wrist[3:]), sub(obj[:3], wrist[:3])), qmul(qinv(wrist[3:]), obj[3:])


def api_failure(outcome, name):
    if outcome.error is not None:
        return name + " [" + str(outcome.error.code.value) + "]: " + str(outcome.error.message)
    return name + " [no_api_error]: " + str(outcome.diagnostics)


def checked(action, name):
    assert action.ok, api_failure(action, name)
    assert action.verification is not None and action.verification.passed is True, api_failure(action, name + " completion unverified")
    if action.execution is not None and action.execution.final_observation is not None:
        return action.execution.final_observation
    return get_observation()


def retained(observation, expected_position, expected_rotation):
    p, q = relative_object(observation)
    assert norm(sub(p, expected_position)) <= 0.025, "Hammer translated within the grasp"
    assert qerror_deg(q, expected_rotation) <= 12.0, "Hammer rotated unexpectedly within the grasp"
    held = estimate_in_hand(observation, arm="right")
    assert held.ok, api_failure(held, "Held-tool observation")
    assert held.estimate is not None, api_failure(held, "Held-tool estimate missing")


def rim_target(observation, part_id):
    tin = geometry(observation, TIN_ID)["pose"]
    lid = geometry(observation, LID_ID)
    assert norm([lid["pose"][i] - tin[i] for i in range(2)]) <= 0.015, "Lid shifted off the tin"
    for part in lid["parts"]:
        if part["id"] == part_id:
            assert part["kind"] == "sphere", "Frozen rim feature changed"
            return [part["pose"][0], part["pose"][1], part["pose"][2] + part["size"][0]]
    assert False, "Frozen rim feature is not observed"


def lid_measurement(observation):
    lid = geometry(observation, LID_ID)
    tin = geometry(observation, TIN_ID)
    heights = [p["pose"][2] for p in lid["parts"] if p["kind"] == "sphere"]
    assert len(heights) >= 4, "Lid-rim flatness is not observed"
    normal = rotate(lid["pose"][3:], [0.0, 0.0, 1.0])
    tilt = math.degrees(math.acos(min(1.0, max(-1.0, normal[2]))))
    span = max(heights) - min(heights)
    offset = norm([lid["pose"][i] - tin["pose"][i] for i in range(2)])
    return {"lid_tilt_deg": tilt, "rim_height_span_m": span,
            "lid_tin_center_offset_m": offset,
            "observed_flat_and_centered": tilt <= 2.0 and span <= 0.004 and offset <= 0.01}


def support_ready(observation):
    support = geometry(observation, SUPPORT_ID)
    assert norm(sub(support["pose"][:3], INITIAL_SUPPORT[:3])) <= 0.005, "Support rack moved"
    assert qerror_deg(support["pose"][3:], INITIAL_SUPPORT[3:]) <= 3.0, "Support rack rotated"
    tops = []
    for part in support["parts"]:
        if part["id"] in [263, 265]:
            assert part["kind"] == "box", "Frozen support block changed"
            assert qerror_deg(part["pose"][3:], [1.0, 0.0, 0.0, 0.0]) <= 3.0, "Support is not level"
            tops.append(part["pose"][2] + part["size"][2])
    assert len(tops) == 2 and max(tops) - min(tops) <= 0.003, "Two level supports are not observed"
    return min(tops)


def quaternion_between(a, b, fraction):
    dot = sum(a[i] * b[i] for i in range(4))
    end = list(b) if dot >= 0.0 else [-x for x in b]
    dot = min(1.0, abs(dot))
    if dot > 0.999999:
        q = [(1.0 - fraction) * a[i] + fraction * end[i] for i in range(4)]
    else:
        angle = math.acos(dot)
        left = math.sin((1.0 - fraction) * angle) / math.sin(angle)
        right = math.sin(fraction * angle) / math.sin(angle)
        q = [left * a[i] + right * end[i] for i in range(4)]
    length = norm(q)
    return [x / length for x in q]


def frozen_path(start, end, label, start_tolerance_m):
    steps = max(1, math.ceil(qerror_deg(start[3:], end[3:]) / 20.0))
    poses = [Pose(position=start[:3], quaternion_wxyz=start[3:], frame="world")]
    for step in range(1, steps + 1):
        fraction = step / steps
        p = [start[i] + fraction * (end[i] - start[i]) for i in range(3)]
        q = quaternion_between(start[3:], end[3:], fraction)
        assert qerror_deg(poses[-1].quaternion_wxyz, q) <= 20.000001
        poses.append(Pose(position=p, quaternion_wxyz=q, frame="world"))
    return {"label": label, "start": start, "poses": poses, "start_tolerance_m": start_tolerance_m}


def run_path(observation, path):
    actual = xyzq(observation.robot_state.palm_poses["right"])
    assert norm(sub(actual[:3], path["start"][:3])) <= path["start_tolerance_m"], "Ordinary path starts outside frozen position gate"
    assert qerror_deg(actual[3:], path["start"][3:]) <= 15.0, "Ordinary path starts outside frozen attitude gate"
    for target in path["poses"]:
        actual = observation.robot_state.palm_poses["right"]
        assert qerror_deg(actual.quaternion_wxyz, target.quaternion_wxyz) <= 30.0, "Ordinary loaded turn exceeds public 30-degree cap"
        observation = checked(move_to_pose(observation, target, arm="right", tolerance_m=0.01), path["label"])
        actual = observation.robot_state.palm_poses["right"]
        assert norm(sub(actual.position, target.position)) <= 0.02, "Frozen waypoint position not measured"
        assert qerror_deg(actual.quaternion_wxyz, target.quaternion_wxyz) <= 10.0, "Frozen waypoint attitude not measured"
    return observation


observation = get_observation()
assert observation.tick == 0, "Prepare the entire chain before task motion"
assert len(LOADER_MESH_SHA256) == 64, "Mesh digest is not bound"
objects = locate_objects(observation)
hammer = None
support = None
for obj in objects:
    if obj.segment_id == HAMMER_ID:
        hammer = obj
    if obj.segment_id == SUPPORT_ID:
        support = obj
assert hammer is not None and support is not None, "Hammer and support rack must be observed"
hammer_pose = geometry(observation, HAMMER_ID)["pose"]
assert norm(sub(hammer_pose[:3], INITIAL_HAMMER[:3])) <= 0.005, "Initial hammer pose differs from the frozen scene"
assert qerror_deg(hammer_pose[3:], INITIAL_HAMMER[3:]) <= 3.0, "Initial hammer orientation differs from the frozen scene"
support_top = support_ready(observation)
initial_effect = lid_measurement(observation)
for side_name, part_id, side_yaw in SIDE_PARTS:
    rim_target(observation, part_id)

# Expected pickup is conditional; no held state is asserted before measurement.
grip_world = add(hammer_pose[:3], rotate(hammer_pose[3:], GRIP_BODY))
nominal_palm = palm_down_pose(add(grip_world, [0.0, 0.0, 0.01455 + 0.035]), yaw_rad=math.pi / 2.0)
nominal_pose = xyzq(nominal_palm)
relative_position = rotate(qinv(nominal_pose[3:]), sub(hammer_pose[:3], nominal_pose[:3]))
relative_rotation = qmul(qinv(nominal_pose[3:]), hammer_pose[3:])
working_object_rotation = [math.sqrt(0.5), -math.sqrt(0.5), 0.0, 0.0]
align_rotation = qmul(working_object_rotation, qinv(hammer_pose[3:]))
staging_position = add(grip_world, STAGING_OFFSET)
staging_rotation = qmul(qyaw(STAGING_YAW_DEG), qmul(align_rotation, nominal_pose[3:]))
staging_pose = Pose(position=staging_position, quaternion_wxyz=staging_rotation, frame="world")
expected_object_position = add(staging_position, rotate(staging_rotation, relative_position))
expected_object_rotation = qmul(staging_rotation, relative_rotation)
grip_in_palm = add(relative_position, rotate(relative_rotation, GRIP_BODY))

finger_intent = scripted_hand_posture("close")
assert finger_intent is not None and len(finger_intent) == 20, "Declared close posture unavailable"
times = [0.0, 0.4, 1.4, 2.4, 3.4, 3.8]
fractions = [0.0, 0.0, 1.0/3.0, 2.0/3.0, 1.0, 1.0]
palm_keys = []
object_keys = []
for fraction in fractions:
    palm_position = add(staging_position, [0.0, 0.0, 0.02 * fraction])
    palm_rotation = qmul(qyaw(-15.0 * fraction), staging_rotation)
    object_rotation = qmul(qyaw(45.0 * fraction), expected_object_rotation)
    grip_position = add(palm_position, rotate(palm_rotation, grip_in_palm))
    object_position = sub(grip_position, rotate(object_rotation, GRIP_BODY))
    palm_keys.append(palm_position + palm_rotation)
    object_keys.append(object_position + object_rotation)
    assert norm(sub(add(object_position, rotate(object_rotation, GRIP_BODY)), grip_position)) < 1e-8
reference = paired_keypoints(
    "Maintain the hammer handle grasp. Raise the wrist two centimeters and yaw it minus fifteen degrees while turning the hammer plus forty-five degrees about the world vertical through the held handle. Keep the striking face downward, retain the same handle contact region, and settle for ordinary tapping.",
    times, palm_keys, object_keys, [list(finger_intent) for t in times], object_frame="world", mode="object"
)
expected_exit_position = palm_keys[-1][:3]
expected_exit_rotation = palm_keys[-1][3:]
expected_exit_relative_rotation = qmul(qinv(expected_exit_rotation), object_keys[-1][3:])
expected_exit_relative_position = rotate(qinv(expected_exit_rotation), sub(object_keys[-1][:3], expected_exit_position))
expected_face_palm = add(expected_exit_relative_position, rotate(expected_exit_relative_rotation, FACE_BODY))

nominal_lift = add(nominal_pose[:3], [0.0, 0.0, 0.12]) + nominal_pose[3:]
pickup_path = frozen_path(nominal_lift, xyzq(staging_pose), "ordinary S0 staging", 0.03)
side_paths = []
contact_poses = []
previous = palm_keys[-1]
for side_name, part_id, side_yaw in SIDE_PARTS:
    desired_object_rotation = qmul(qyaw(side_yaw), working_object_rotation)
    side_rotation = qmul(desired_object_rotation, qinv(expected_exit_relative_rotation))
    endpoint = expected_exit_position + side_rotation
    side_paths.append(frozen_path(previous, endpoint, "ordinary " + side_name + " staging", 0.35))
    previous = endpoint
    contact = sub(rim_target(observation, part_id), rotate(side_rotation, expected_face_palm))
    for point in [add(contact, [0.0, 0.0, 0.07]), contact]:
        contact_poses.append(Pose(position=point, quaternion_wxyz=side_rotation, frame="world"))

return_rotation = qmul(INITIAL_HAMMER[3:], qinv(expected_exit_relative_rotation))
return_hover_object = add(INITIAL_HAMMER[:3], [0.0, 0.0, 0.12])
return_hover_palm = sub(return_hover_object, rotate(return_rotation, expected_exit_relative_position))
return_rest_palm = sub(INITIAL_HAMMER[:3], rotate(return_rotation, expected_exit_relative_position))
return_rest_pose = Pose(position=return_rest_palm, quaternion_wxyz=return_rotation, frame="world")
return_rotation_path = frozen_path(previous, expected_exit_position + return_rotation, "ordinary supported-return orientation", 0.35)
return_carry_path = frozen_path(expected_exit_position + return_rotation, return_hover_palm + return_rotation, "ordinary support-rack carry", 0.03)
ordinary_paths = [pickup_path] + side_paths + [return_rotation_path, return_carry_path]

entry_ik = solve_ik(observation, staging_pose, arm="right", hand="close")
assert entry_ik.ok, api_failure(entry_ik, "Repaired S0 entry IK")
assert entry_ik.joint_positions is not None and len(entry_ik.joint_positions) > 0, api_failure(entry_ik, "S0 entry IK returned no ranked solutions")
assert len(entry_ik.joint_positions[0]) == 7, "S0 entry IK row must contain seven joints"
for path in ordinary_paths:
    for target in path["poses"]:
        checked_ik = solve_ik(observation, target, arm="right", hand="close")
        assert checked_ik.ok, api_failure(checked_ik, path["label"] + " pre-motion IK")
for target in contact_poses:
    checked_ik = solve_ik(observation, target, arm="right", hand="close")
    assert checked_ik.ok, api_failure(checked_ik, "Ordinary rim contact pre-motion IK")
return_ik = solve_ik(observation, return_rest_pose, arm="right", hand="close")
assert return_ik.ok, api_failure(return_ik, "Ordinary supported-rest pre-motion IK")

prepared = prepare_inhand_interval(
    observation, reference, hammer, expected_arm_joints=entry_ik.joint_positions[0],
    interval_id="t03_hammer_entry_repair_lower_inward_minus45",
    recipe_path=LOADER_RECIPE, clip_id=LOADER_CLIP,
    mesh_sha256=LOADER_MESH_SHA256, object_class=LOADER_OBJECT_CLASS,
    position_tolerance_m=0.02, rotation_tolerance_deg=15.0, joint_tolerance_rad=0.15,
    speed_limit_m_s=0.1, spin_limit_rad_s=1.0, transition_ticks=10, history_ticks=8
)
assert prepared.ok, api_failure(prepared, "S0 reference preparation before task motion")
interval_id = prepared.diagnostics["interval_id"]
selection_receipt = {
    "candidate_id": CANDIDATE_ID, "declared_candidates": 1, "selected_tick": observation.tick,
    "entry_pose": xyzq(staging_pose), "entry_joint_row": 0,
    "entry_arm_joints": list(entry_ik.joint_positions[0]),
    "ordinary_waypoints_ik_checked": sum(len(path["poses"]) for path in ordinary_paths),
    "rim_contact_poses_ik_checked": len(contact_poses),
    "supported_rest_pose_ik_checked": True,
    "prepared_interval": prepared.diagnostics, "rehearsal": False
}
print(selection_receipt)
result = {"status": "prepared_before_motion", "selection_receipt": selection_receipt}

observation = checked(grasp_scripted(
    observation, Pose(position=grip_world, quaternion_wxyz=hammer_pose[3:], frame="world"),
    arm="right", approach=(0.0, 0.0, -1.0), preshape="cup", closure="close",
    squeeze=1.0, close_ticks=40, lift_m=0.12, size_m=(0.044, 0.060, 0.0291),
    palm_yaw_deg=90.0, palm_gap_m=0.035, held_object=hammer
), "ordinary hammer grasp and lift")
observation = run_path(observation, pickup_path)
observation = checked(hold(observation, duration_s=0.4, arm="right"), "ordinary entry settle")
retained(observation, relative_position, relative_rotation)
measured_entry_position, measured_entry_rotation = relative_object(observation)
observation = checked(execute_inhand_interval(observation, interval_id=interval_id), "S0 hammer relative turn")
retained(observation, expected_exit_relative_position, expected_exit_relative_rotation)
measured_exit_position, measured_exit_rotation = relative_object(observation)
turn = qmul(measured_exit_rotation, qinv(measured_entry_rotation))
if turn[0] < 0.0:
    turn = [-v for v in turn]
turn_axis_palm = rotate(qinv(staging_rotation), [0.0, 0.0, 1.0])
signed_turn_deg = math.degrees(2.0 * math.atan2(sum(turn[i+1] * turn_axis_palm[i] for i in range(3)), turn[0]))
assert 40.0 <= signed_turn_deg <= 80.0, "Required signed palm-relative turn was not observed"

side_effects = []
for index in range(len(SIDE_PARTS)):
    side_name, part_id, side_yaw = SIDE_PARTS[index]
    observation = run_path(observation, side_paths[index])
    retained(observation, measured_exit_position, measured_exit_rotation)
    actual_hammer = geometry(observation, HAMMER_ID)["pose"]
    face_normal = rotate(actual_hammer[3:], [0.0, 1.0, 0.0])
    assert -face_normal[2] >= math.cos(math.radians(12.0)), "Working face is not aligned downward"
    current_palm = xyzq(observation.robot_state.palm_poses["right"])
    face_world = add(actual_hammer[:3], rotate(actual_hammer[3:], FACE_BODY))
    face_palm = rotate(qinv(current_palm[3:]), sub(face_world, current_palm[:3]))
    target = rim_target(observation, part_id)
    before = lid_measurement(observation)
    observation = checked(strike(
        observation, Pose(position=target, quaternion_wxyz=[1.0, 0.0, 0.0, 0.0], frame="world"),
        strikes=2, arm="right", speed_m_s=0.10,
        tool_point_palm=face_palm, direction=(0.0, 0.0, -1.0)
    ), "ordinary " + side_name + " rim taps")
    retained(observation, measured_exit_position, measured_exit_rotation)
    side_effects.append({"side": side_name, "part_id": part_id, "before": before, "after": lid_measurement(observation)})

observation = run_path(observation, return_rotation_path)
retained(observation, measured_exit_position, measured_exit_rotation)
observation = run_path(observation, return_carry_path)
retained(observation, measured_exit_position, measured_exit_rotation)
support_ready(observation)
observation = checked(set_down(
    observation, Pose(position=INITIAL_HAMMER_CENTER, quaternion_wxyz=INITIAL_HAMMER[3:], frame="world"),
    arm="right", approach_height_m=0.03, release=False, onto=support, aim="object"
), "ordinary supported hammer set-down")
returned_hammer = geometry(observation, HAMMER_ID)["pose"]
assert norm(sub(returned_hammer[:3], INITIAL_HAMMER[:3])) <= 0.02, "Hammer is not at its observed supported resting place"
assert qerror_deg(returned_hammer[3:], INITIAL_HAMMER[3:]) <= 10.0, "Hammer is not aligned with the support rack"
support_ready(observation)
observation = checked(release_in_place(observation, arm="right", open_ticks=50, back_m=0.03, rise_m=0.10, look=True), "ordinary supported release")
released_hammer = geometry(observation, HAMMER_ID)["pose"]
assert norm(sub(released_hammer[:3], INITIAL_HAMMER[:3])) <= 0.025, "Released hammer left its observed resting place"
assert qerror_deg(released_hammer[3:], INITIAL_HAMMER[3:]) <= 12.0, "Released hammer orientation is not supported"
final_effect = lid_measurement(observation)
result = {
    "development_label": "t03_entry_repair_hybrid_20261216",
    "source": "simulator_ground_truth", "rehearsal": False,
    "selection_receipt": selection_receipt, "side_effects": side_effects,
    "planned_taps_per_side": 2, "observed_relative_turn_deg": signed_turn_deg,
    "initial_effect": initial_effect, "final_effect": final_effect,
    "supported_hammer_release_observed": True,
    "S0_interval_F": None, "S0_F_scope": "unknown_held_entry_unvalidated",
    "ordinary_F": None, "ordinary_F_scope": "not_applicable",
    "experience_status": "admitted_guidance_pack_93f89c5c_has_no_reviewed_held_entry_skill_lessons",
    "learned_held_entry_guidance_used": False, "final_tick": observation.tick
}


