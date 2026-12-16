import math

LOADER_RECIPE = "/home/jimmy/workspace/wuji-rl-gmt/data/recipes_local/hoi_pack_v1/c019.recipe.json"
LOADER_CLIP = "local_mocap/capture0925_tools/hammerL_local_mocap/session_002__pick_hammerL__20260925T140702Z__f0-2476"
LOADER_MESH_SHA256 = "d85039c20e581ce83c097ddf3a082526cca06e37c56b92994469ce52c9d9bd26"
LOADER_OBJECT_CLASS = "hammerL_local_mocap"

HAMMER_ID = 99
TIN_ID = 101
LID_ID = 103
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


def checked(action, name):
    assert action.ok, name + " failed"
    assert action.verification is not None and action.verification.passed is True, name + " completion unverified"
    if action.execution is not None and action.execution.final_observation is not None:
        return action.execution.final_observation
    return get_observation()


def retained(observation, expected_position, expected_rotation):
    p, q = relative_object(observation)
    assert norm(sub(p, expected_position)) <= 0.025, "Hammer translated within the grasp"
    assert qerror_deg(q, expected_rotation) <= 12.0, "Hammer rotated unexpectedly within the grasp"
    held = estimate_in_hand(observation, arm="right")
    assert held.ok and held.estimate is not None, "Held-tool observation unavailable"


def rim_target(observation, part_id):
    tin = geometry(observation, TIN_ID)["pose"]
    lid = geometry(observation, LID_ID)
    assert norm(sub(lid["pose"][:2] + [0.0], tin[:2] + [0.0])) <= 0.015, "Lid shifted off the tin"
    for part in lid["parts"]:
        if part["id"] == part_id:
            assert part["kind"] == "sphere", "Frozen rim feature changed"
            return part["pose"][:2] + [part["pose"][2] + part["size"][0]]
    assert False, "Frozen rim feature is not observed"


observation = get_observation()
assert observation.tick == 0, "Prepare the entire chain before task motion"
assert not LOADER_RECIPE.startswith("__"), "Mesh-matched loader manifest is not bound"
assert len(LOADER_MESH_SHA256) == 64, "Mesh digest is not bound"
objects = locate_objects(observation)
hammer = None
for obj in objects:
    if obj.segment_id == HAMMER_ID:
        hammer = obj
assert hammer is not None, "Hammer is not currently observed"
hammer_pose = geometry(observation, HAMMER_ID)["pose"]
assert norm(sub(hammer_pose[:3], INITIAL_HAMMER[:3])) <= 0.005, "Initial hammer pose differs from the frozen scene"
assert qerror_deg(hammer_pose[3:], INITIAL_HAMMER[3:]) <= 3.0, "Initial hammer orientation differs from the frozen scene"
for side_name, part_id, side_yaw in SIDE_PARTS:
    rim_target(observation, part_id)

# The future grasp relation is conditional; execution must measure and accept it.
grip_world = add(hammer_pose[:3], rotate(hammer_pose[3:], GRIP_BODY))
nominal_palm = palm_down_pose(add(grip_world, [0.0, 0.0, 0.01455 + 0.035]), yaw_rad=math.pi / 2.0)
nominal_pose = xyzq(nominal_palm)
relative_position = rotate(qinv(nominal_pose[3:]), sub(hammer_pose[:3], nominal_pose[:3]))
relative_rotation = qmul(qinv(nominal_pose[3:]), hammer_pose[3:])
working_object_rotation = [math.sqrt(0.5), -math.sqrt(0.5), 0.0, 0.0]
align_rotation = qmul(working_object_rotation, qinv(hammer_pose[3:]))
staging_position = add(grip_world, [0.0, 0.0, 0.25])
staging_rotation = qmul(align_rotation, nominal_pose[3:])
staging_pose = Pose(position=staging_position, quaternion_wxyz=staging_rotation, frame="world")
expected_object_position = add(staging_position, rotate(staging_rotation, relative_position))
expected_object_rotation = qmul(staging_rotation, relative_rotation)
grip_in_palm = add(relative_position, rotate(relative_rotation, GRIP_BODY))

entry_ik = solve_ik(observation, staging_pose, arm="right", hand=HandCommand("close", squeeze=1.0, ramp_ticks=0))
assert entry_ik.ok and entry_ik.joint_positions is not None, "The single expected S0 entry is unreachable"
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
prepared = prepare_inhand_interval(
    observation, reference, hammer,
    expected_arm_joints=entry_ik.joint_positions,
    interval_id="t03_hammer_relative_turn_first_choice",
    recipe_path=LOADER_RECIPE, clip_id=LOADER_CLIP,
    mesh_sha256=LOADER_MESH_SHA256, object_class=LOADER_OBJECT_CLASS,
    position_tolerance_m=0.02, rotation_tolerance_deg=15.0, joint_tolerance_rad=0.15,
    speed_limit_m_s=0.1, spin_limit_rad_s=1.0, transition_ticks=10, history_ticks=8
)
assert prepared.ok, "S0 reference preparation failed before task motion"
interval_id = prepared.diagnostics["interval_id"]
expected_exit_position = palm_keys[-1][:3]
expected_exit_rotation = palm_keys[-1][3:]
expected_exit_object_rotation = object_keys[-1][3:]
expected_exit_relative_rotation = qmul(qinv(expected_exit_rotation), expected_exit_object_rotation)
expected_exit_relative_position = rotate(qinv(expected_exit_rotation), sub(object_keys[-1][:3], expected_exit_position))
expected_face_palm = add(expected_exit_relative_position, rotate(expected_exit_relative_rotation, FACE_BODY))
side_rotations = []
for side_name, part_id, side_yaw in SIDE_PARTS:
    desired_object_rotation = qmul(qyaw(side_yaw), working_object_rotation)
    side_rotation = qmul(desired_object_rotation, qinv(expected_exit_relative_rotation))
    side_rotations.append(side_rotation)
    nominal_contact_palm = sub(rim_target(observation, part_id), rotate(side_rotation, expected_face_palm))
    for point in [expected_exit_position, add(nominal_contact_palm, [0.0, 0.0, 0.07]), nominal_contact_palm]:
        checked_ik = solve_ik(observation, Pose(position=point, quaternion_wxyz=side_rotation, frame="world"), arm="right", hand=HandCommand("close", squeeze=1.0, ramp_ticks=0))
        assert checked_ik.ok, "The frozen ordinary " + side_name + " pose is unreachable"

observation = checked(grasp_scripted(
    observation, Pose(position=grip_world, quaternion_wxyz=hammer_pose[3:], frame="world"),
    arm="right", approach=(0.0, 0.0, -1.0), preshape="cup", closure="close",
    squeeze=1.0, close_ticks=40, lift_m=0.12, size_m=(0.044, 0.060, 0.0291),
    palm_yaw_deg=90.0, palm_gap_m=0.035, held_object=hammer
), "ordinary hammer grasp and lift")
observation = checked(move_to_pose(observation, staging_pose, arm="right", tolerance_m=0.01), "ordinary S0 staging")
observation = checked(hold(observation, duration_s=0.4, arm="right"), "ordinary entry settle")
measured_entry_position, measured_entry_rotation = relative_object(observation)
observation = checked(execute_inhand_interval(observation, interval_id=interval_id), "S0 hammer relative turn")
measured_exit_position, measured_exit_rotation = relative_object(observation)
turn = qmul(measured_exit_rotation, qinv(measured_entry_rotation))
if turn[0] < 0.0:
    turn = [-v for v in turn]
turn_axis_palm = rotate(qinv(staging_rotation), [0.0, 0.0, 1.0])
signed_turn_deg = math.degrees(2.0 * math.atan2(sum(turn[i+1] * turn_axis_palm[i] for i in range(3)), turn[0]))
assert 40.0 <= signed_turn_deg <= 80.0, "Required signed palm-relative turn was not observed"

completed_sides = []
for index in range(len(SIDE_PARTS)):
    side_name, part_id, side_yaw = SIDE_PARTS[index]
    side_pose = Pose(position=expected_exit_position, quaternion_wxyz=side_rotations[index], frame="world")
    observation = checked(move_to_pose(observation, side_pose, arm="right", tolerance_m=0.01), "ordinary " + side_name + " staging")
    retained(observation, measured_exit_position, measured_exit_rotation)
    actual_hammer = geometry(observation, HAMMER_ID)["pose"]
    face_normal = rotate(actual_hammer[3:], [0.0, 1.0, 0.0])
    assert -face_normal[2] >= math.cos(math.radians(12.0)), "Working face is not aligned downward"
    current_palm = xyzq(observation.robot_state.palm_poses["right"])
    face_world = add(actual_hammer[:3], rotate(actual_hammer[3:], FACE_BODY))
    face_palm = rotate(qinv(current_palm[3:]), sub(face_world, current_palm[:3]))
    target = rim_target(observation, part_id)
    observation = checked(strike(
        observation, Pose(position=target, quaternion_wxyz=[1.0, 0.0, 0.0, 0.0], frame="world"),
        strikes=2, arm="right", speed_m_s=0.30,
        tool_point_palm=face_palm, direction=(0.0, 0.0, -1.0)
    ), "ordinary " + side_name + " rim taps")
    retained(observation, measured_exit_position, measured_exit_rotation)
    completed_sides.append(side_name)

observation = checked(retreat(observation, arm="right", distance_m=0.12), "ordinary clear withdrawal")
observation = checked(hold(observation, duration_s=0.4, arm="right"), "ordinary final settle")
retained(observation, measured_exit_position, measured_exit_rotation)
final_lid = geometry(observation, LID_ID)
final_tin = geometry(observation, TIN_ID)
rim_heights = [p["pose"][2] for p in final_lid["parts"] if p["kind"] == "sphere"]
assert len(rim_heights) >= 4, "Lid-rim flatness is not observed"
normal = rotate(final_lid["pose"][3:], [0.0, 0.0, 1.0])
tilt_deg = math.degrees(math.acos(min(1.0, max(-1.0, normal[2]))))
rim_span = max(rim_heights) - min(rim_heights)
center_offset = norm(sub(final_lid["pose"][:2] + [0.0], final_tin["pose"][:2] + [0.0]))
result = {
    "development_label": "t03_first_choice_hybrid_20261216",
    "source": "simulator_ground_truth", "rehearsal": False,
    "completed_sides": completed_sides, "planned_taps_per_side": 2,
    "observed_relative_turn_deg": signed_turn_deg,
    "lid_tilt_deg": tilt_deg, "rim_height_span_m": rim_span,
    "lid_tin_center_offset_m": center_offset,
    "observed_flat_and_centered": tilt_deg <= 2.0 and rim_span <= 0.004 and center_offset <= 0.01,
    "S0_interval_F": None, "S0_F_scope": "unknown_held_entry_unvalidated",
    "ordinary_F": None, "ordinary_F_scope": "not_applicable",
    "experience_status": "admitted_guidance_pack_93f89c5c_has_no_reviewed_held_entry_skill_lessons",
    "learned_held_entry_guidance_used": False,
    "prepared_interval": prepared.diagnostics, "final_tick": observation.tick
}
