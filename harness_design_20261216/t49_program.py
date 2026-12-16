import math

INTERVAL_ID = 't49_orange_inspect_360_schema2_v1'
INSTRUCTION = 'Keep the orange held between the fingers, turn it through one complete forward revolution relative to the palm to inspect its skin all around, and finish in a stable retained grasp. Keep the wrist steady and avoid external contact.'
TIMES_S = [0.0, 1.0, 4.0, 7.0, 10.0, 13.0, 14.0]
PALM_KEYS = [[-0.4711900821750462, -0.35889838689260545, 1.1789845017719323, 0.6830127018922193, 0.1830127018922195, 0.6830127018922193, -0.1830127018922195], [-0.4711900821750462, -0.35889838689260545, 1.1789845017719323, 0.6830127018922193, 0.1830127018922195, 0.6830127018922193, -0.1830127018922195], [-0.4711900821750462, -0.35889838689260545, 1.1789845017719323, 0.6830127018922193, 0.1830127018922195, 0.6830127018922193, -0.1830127018922195], [-0.4711900821750462, -0.35889838689260545, 1.1789845017719323, 0.6830127018922193, 0.1830127018922195, 0.6830127018922193, -0.1830127018922195], [-0.4711900821750462, -0.35889838689260545, 1.1789845017719323, 0.6830127018922193, 0.1830127018922195, 0.6830127018922193, -0.1830127018922195], [-0.4711900821750462, -0.35889838689260545, 1.1789845017719323, 0.6830127018922193, 0.1830127018922195, 0.6830127018922193, -0.1830127018922195], [-0.4711900821750462, -0.35889838689260545, 1.1789845017719323, 0.6830127018922193, 0.1830127018922195, 0.6830127018922193, -0.1830127018922195]]
OBJECT_KEYS = [[-0.4, -0.4, 1.1089979032794355, 0.7481627835679742, 0.5259738360822698, 0.4044798796488178, 0.0], [-0.4, -0.4, 1.1089979032794355, 0.7481627835679742, 0.5259738360822698, 0.4044798796488178, 0.0], [-0.4, -0.4, 1.1089979032794355, 0.09537881549159213, 0.6364351550666337, 0.7441647318236634, -0.179086646237361], [-0.4, -0.4, 1.1089979032794355, -0.6132767691366836, 0.37408139178398747, 0.6479279767359442, -0.2532667639487886], [-0.4, -0.4, 1.1089979032794355, -0.9626831398930435, -0.10740417737431535, 0.17214380031726811, -0.17908664623736104], [-0.4, -0.4, 1.1089979032794355, -0.7481627835679742, -0.5259738360822698, -0.40447987964881776, -3.1016233180029227e-17], [-0.4, -0.4, 1.1089979032794355, -0.7481627835679742, -0.5259738360822698, -0.40447987964881776, -3.1016233180029227e-17]]
FINGER_KEYS = [[1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8]]
EXPECTED_ARM_JOINTS = [1.0881883793916927, 1.1312803149544517, -1.3992699272215134, -2.3570183449836137, -1.3319756286530182, 0.6881212503052341, 0.3842168953577079]
EXPECTED_PALM_POSE = [-0.4711900821750462, -0.35889838689260545, 1.1789845017719323, 0.6830127018922193, 0.1830127018922195, 0.6830127018922193, -0.1830127018922195]
INITIAL_OBJECT_POSE = [-0.4, -0.4, 0.9289979032794354, 0.7481627835679742, 0.5259738360822698, 0.4044798796488178, 0.0]
EXPECTED_OBJECT_CENTER = [-0.4, -0.4, 1.1089979032794355]
CARRY_PALM_POSE = [-0.3411900821750462, -0.15889838689260544, 1.1789845017719323, 0.6830127018922193, 0.1830127018922195, 0.6830127018922193, -0.1830127018922195]
CARRY_OBJECT_CENTER = [-0.27, -0.2, 1.1089979032794355]
INITIAL_SUPPORT_TOP_Z = 0.8940000001899899
TRAY_DISC_POSE = [-0.27, -0.2, 1.0399999600949947, 0.6123724043973457, 0.35355344480377104, -0.6123724043973466, 0.35355344480377104]
TRAY_DISC_SIZE = [0.0020000000949949087, 0.06899999827146548, 0.06899999827146548]
RECIPE_PATH = '/home/jimmy/workspace/wuji-rl-gmt/data/recipes_local/hoi_pack_v1/c216.recipe.json'
CLIP_ID = 'local_mocap/wuji_manus__batch09_20260917_pick_rotate_3.04h/sphere70_local_mocap/session_001__pick_sphere70__20260917T120649Z__f0-2434'
MESH_SHA256 = '35f11cb2183503b1b87576e8f50ddac142d76a35e03b1144c12265dfe0502d8d'
OBJECT_CLASS = 'sphere70_local_mocap'
REFERENCE_ARRAY_HASHES = {'palm_poses': 'cc2de49de68c5ab5ebda5685f872501fa75066302fb53cc2592aec7a03c5bffd', 'thing_poses': '8eb7e4f6fb6d2756e5b765b06892d24f970c0eebf3de86baaf7cf3d29d80cf9b', 'finger_reference': '8adff58ee689d912a2236c046f933368f8080c5ffff9131d2e18da5ba6eb03a9'}

def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def distance(a, b):
    return math.sqrt(sum((float(a[i]) - float(b[i])) ** 2 for i in range(3)))


def quaternion_angle(a, b):
    dot = abs(sum(float(a[i]) * float(b[i]) for i in range(4)))
    return math.degrees(2.0 * math.acos(min(1.0, max(0.0, dot))))


def rotate(q, v):
    w, x, y, z = [float(value) for value in q]
    vx, vy, vz = [float(value) for value in v]
    return [(1 - 2*y*y - 2*z*z)*vx + (2*x*y - 2*z*w)*vy + (2*x*z + 2*y*w)*vz,
            (2*x*y + 2*z*w)*vx + (1 - 2*x*x - 2*z*z)*vy + (2*y*z - 2*x*w)*vz,
            (2*x*z - 2*y*w)*vx + (2*y*z + 2*x*w)*vy + (1 - 2*x*x - 2*y*y)*vz]


def geometry_object(observation, object_id):
    geometry = observation.scene_geometry
    require(geometry is not None and geometry.get('source') == 'simulator_ground_truth', 'Current GT geometry is unavailable')
    require(geometry.get('tick') == observation.tick, 'Geometry and observation ticks differ')
    for obj in geometry.get('objects', ()):
        if obj.get('id') == object_id:
            return obj
    raise RuntimeError('Required current object geometry is missing')


def geometry_part(observation, object_id, part_id):
    for part in geometry_object(observation, object_id).get('parts', ()):
        if part.get('id') == part_id:
            return part
    raise RuntimeError('Required current part is missing')


def localized(observation, object_id):
    for obj in locate_objects(observation):
        if obj.segment_id == object_id:
            return obj
    raise RuntimeError('Required observed object is missing')


def object_pose(observation):
    pose = geometry_object(observation, 88).get('pose')
    require(pose is not None and len(pose) == 7 and all(math.isfinite(float(v)) for v in pose), 'Invalid orange pose')
    return [float(v) for v in pose]


def checked(result, label):
    print({'stage': label, 'ok': result.ok, 'error': result.error})
    require(result.ok and result.error is None, label + ' refused or failed')
    if result.execution is not None:
        require(result.execution.ok and result.execution.error is None, label + ' execution failed')


def relative_center(observation):
    orange = object_pose(observation)
    palm = observation.robot_state.palm_poses['right']
    q = palm.quaternion_wxyz
    return rotate([q[0], -q[1], -q[2], -q[3]], [orange[i] - float(palm.position[i]) for i in range(3)])


def held_gate(observation, expected_center):
    orange = object_pose(observation)
    require(distance(orange[:3], expected_center) <= 0.02, 'Orange is outside the frozen stage position gate')
    hand = estimate_in_hand(observation, arm='right')
    require(hand.ok and hand.error is None and hand.estimate is not None, 'Held-object estimate is unknown')
    require(hand.estimate.confidence > 0.0, 'Held-object confidence is absent')
    require(distance(hand.estimate.box_center_palm, relative_center(observation)) <= 0.04, 'Held envelope does not match orange')
    forces = observation.robot_state.fingertip_force_n
    require(forces is not None and 'right' in forces, 'Finger load evidence is unavailable')
    require(sum(1 for value in forces['right'] if math.isfinite(float(value)) and float(value) > 0.02) >= 2, 'Retained finger load is unobserved')


def support_geometry(observation):
    disc = geometry_part(observation, 84, 398)
    require(disc.get('body_id') == 87 and disc.get('collision_enabled') is True, 'Tray support identity changed')
    size = disc.get('size')
    require(size is not None and all(abs(float(size[i]) - TRAY_DISC_SIZE[i]) <= 0.000002 for i in range(3)), 'Tray support dimensions changed')
    pose = disc.get('pose')
    require(pose is not None and len(pose) == 7, 'Tray pose is unknown')
    require(distance(pose[:3], TRAY_DISC_POSE[:3]) <= 0.015, 'Tray escaped frozen support region')
    normal = rotate(pose[3:], [1.0, 0.0, 0.0])
    require(normal[2] >= 0.995, 'Tray is no longer nearly horizontal')
    plane = [float(pose[i]) + float(size[0])*normal[i] for i in range(3)]
    center = object_pose(observation)[:3]
    delta = [center[i] - plane[i] for i in range(3)]
    height = sum(delta[i]*normal[i] for i in range(3))
    radial = math.sqrt(sum((delta[i] - height*normal[i])**2 for i in range(3)))
    gap = height - 0.035
    require(radial <= 0.024, 'Orange is not inside the tray support margin')
    require(-0.003 <= gap <= 0.004, 'Orange-to-tray support gap is unresolved')
    return {'gap_m': gap, 'radial_m': radial, 'object_position': center, 'tray_pose': [float(v) for v in pose]}


observation = get_observation()
require(observation.tick == 0, 'The frozen program requires an untouched tick-zero scene')
orange_initial = object_pose(observation)
require(distance(orange_initial[:3], INITIAL_OBJECT_POSE[:3]) <= 0.002, 'Orange initial position changed')
require(quaternion_angle(orange_initial[3:], INITIAL_OBJECT_POSE[3:]) <= 1.0, 'Orange initial orientation changed')
sphere = geometry_part(observation, 88, 401)
require(sphere.get('kind') == 'sphere' and sphere.get('body_id') == 88 and sphere.get('collision_enabled') is True, 'Exact native orange collision sphere is unavailable')
require(abs(float(sphere['size'][0]) - 0.035) <= 0.00000001, 'Orange sphere radius changed')
visual = geometry_part(observation, 88, 400)
require(visual.get('source_sha256') == MESH_SHA256 and visual.get('collision_enabled') is False, 'Orange visual mesh identity changed')
orange = localized(observation, 88)
scale = localized(observation, 84)
reference = paired_keypoints(INSTRUCTION, TIMES_S, PALM_KEYS, OBJECT_KEYS, FINGER_KEYS, object_frame='world', mode='object')
prepared = prepare_inhand_interval(observation, reference, orange, expected_arm_joints=EXPECTED_ARM_JOINTS, interval_id=INTERVAL_ID, recipe_path=RECIPE_PATH, clip_id=CLIP_ID, mesh_sha256=MESH_SHA256, object_class=OBJECT_CLASS, position_tolerance_m=0.02, rotation_tolerance_deg=15.0, joint_tolerance_rad=0.15, speed_limit_m_s=0.1, spin_limit_rad_s=1.0, transition_ticks=10, history_ticks=8, guard_threshold=0.3)
print({'stage': 'prepare', 'ok': prepared.ok, 'error': prepared.error, 'diagnostics': prepared.diagnostics, 'frozen_reference_arrays_sha256': REFERENCE_ARRAY_HASHES})
require(prepared.ok and prepared.error is None, 'Frozen S0 interval preparation refused; no motion allowed')

result = grasp_scripted(observation, orange, arm='right', approach=(0.0, 0.0, -1.0), preshape='cup', closure='close', squeeze=1.0, close_ticks=40, lift_m=0.18, palm_yaw_deg=None, palm_gap_m=0.035)
checked(result, 'ordinary_grasp_lift')
before_hold = get_observation()
held_gate(before_hold, EXPECTED_OBJECT_CENTER)
require(object_pose(before_hold)[2] - 0.035 >= INITIAL_SUPPORT_TOP_Z + 0.04, 'Orange did not separate from pickup support')
checked(hold(before_hold, duration_s=0.5, arm='right'), 'ordinary_entry_hold')
entry = get_observation()
held_gate(entry, EXPECTED_OBJECT_CENTER)
require(distance(relative_center(before_hold), relative_center(entry)) <= 0.008, 'Object-to-palm position did not settle')
elapsed = float(entry.timestamp_s) - float(before_hold.timestamp_s)
require(elapsed > 0.0, 'Entry stability observation has no elapsed time')
require(distance(object_pose(before_hold)[:3], object_pose(entry)[:3])/elapsed <= 0.1, 'Orange entry translation is too fast')
require(math.radians(quaternion_angle(object_pose(before_hold)[3:], object_pose(entry)[3:]))/elapsed <= 1.0, 'Orange entry rotation is too fast')
palm = entry.robot_state.palm_poses['right']
require(distance(palm.position, EXPECTED_PALM_POSE[:3]) <= 0.02 and quaternion_angle(palm.quaternion_wxyz, EXPECTED_PALM_POSE[3:]) <= 15.0, 'Wrist missed the conditional entry gate')
require(quaternion_angle(object_pose(entry)[3:], INITIAL_OBJECT_POSE[3:]) <= 15.0, 'Orange missed the conditional entry orientation gate')
require(all(abs(float(entry.robot_state.arm_joint_positions['right'][i]) - EXPECTED_ARM_JOINTS[i]) <= 0.15 for i in range(7)), 'Arm missed the frozen entry joint gate')
require(entry.tick + 800 < 3000, 'Insufficient budget for the frozen S0 interval')

result = execute_inhand_interval(entry, interval_id=INTERVAL_ID)
checked(result, 'selected_s0_turn')
measured = result.diagnostics.get('s0_interval', {}).get('measured', {})
print({'stage': 'selected_s0_measurements', 'measured': measured, 'F': None, 'F_scope': 'unknown_held_entry_unvalidated'})
require(measured.get('turn_success') is True and measured.get('retained') is True, 'Retained complete-turn evidence is missing')
require(measured.get('relative_turn_deg') is not None and 330.0 <= float(measured['relative_turn_deg']) <= 390.0, 'Measured signed turn did not complete one revolution')
require(measured.get('commanded_relative_deg') is not None and abs(float(measured['commanded_relative_deg']) - 360.0) <= 1.0, 'S0 command identity changed')
require(measured.get('path_error_deg') is not None and float(measured['path_error_deg']) <= 15.0, 'Measured S0 turn path exceeded the frozen tolerance')
observation = get_observation()
held_gate(observation, EXPECTED_OBJECT_CENTER)

result = move_to_pose(observation, Pose(CARRY_PALM_POSE[:3], CARRY_PALM_POSE[3:], frame='world'), arm='right', tolerance_m=0.015)
checked(result, 'ordinary_carry')
observation = get_observation()
held_gate(observation, CARRY_OBJECT_CENTER)
scale = localized(observation, 84)
result = set_down(observation, Pose([-0.27, -0.2, 1.0419999601899896], [1.0, 0.0, 0.0, 0.0], frame='world'), arm='right', approach_height_m=0.03, release=False, onto=scale, press_m=0.0, guard_threshold=0.3, aim='object')
checked(result, 'ordinary_set_down')
print({'stage': 'set_down_guard_evidence', 'verification': result.verification, 'diagnostics': result.diagnostics, 'direct_object_support_contact': 'not_exposed'})
before_support_hold = get_observation()
support_a = support_geometry(before_support_hold)
checked(hold(before_support_hold, duration_s=0.4, arm='right'), 'ordinary_support_hold')
observation = get_observation()
support_b = support_geometry(observation)
require(distance(support_a['object_position'], support_b['object_position']) <= 0.003, 'Orange did not settle on the observed support')
print({'stage': 'pre_release_support', 'basis': 'current exact surface geometry and bounded stability; geometric support inference, not direct contact measurement', 'first': support_a, 'second': support_b})

result = release_in_place(observation, arm='right', open_ticks=50, back_m=0.03, rise_m=0.1, look=True)
checked(result, 'ordinary_release')
before_final_hold = get_observation()
final_a = support_geometry(before_final_hold)
require(distance(before_final_hold.robot_state.palm_poses['right'].position, final_a['object_position']) >= 0.12, 'Hand did not clear the orange')
checked(hold(before_final_hold, duration_s=1.0, arm='right'), 'ordinary_observation_hold')
final_observation = get_observation()
final_b = support_geometry(final_observation)
require(distance(final_a['object_position'], final_b['object_position']) <= 0.005, 'Released orange did not remain stable on the tray')
require(distance(final_observation.robot_state.palm_poses['right'].position, final_b['object_position']) >= 0.12, 'Hand clearance is unobserved')
require(final_observation.tick <= 3000, 'Task tick budget exceeded')
print({'status': 'completed_observed_sequence', 'orange_id': 88, 'scale_id': 84, 'relative_turn_deg': measured['relative_turn_deg'], 'supported_geometry': final_b, 'mass_reading': None, 'task_judge_result': 'not_read', 'final_tick': final_observation.tick})
