import math

def checked(result, label, verified=False):
    if not result.ok:
        raise RuntimeError(label + ': ' + str(result.error))
    if verified and (result.verification is None or result.verification.passed is not True):
        raise RuntimeError(label + ': observed completion is not established')
    return result

def object_pose(obs, object_id):
    for item in obs.scene_geometry['objects']:
        if item['id'] == object_id:
            return item['pose']
    raise RuntimeError('current public geometry unavailable for ' + str(object_id))

def part(obs, part_id):
    for item in obs.scene_geometry['objects']:
        for shape in item['parts']:
            if shape['id'] == part_id:
                return shape
    raise RuntimeError('current public part unavailable for ' + str(part_id))

def qmul(a, b):
    w, x, y, z = a
    v, i, j, k = b
    return [w * v - x * i - y * j - z * k, w * i + x * v + y * k - z * j, w * j - x * k + y * v + z * i, w * k + x * j - y * i + z * v]

def rotate(q, v):
    return qmul(qmul(q, [0, v[0], v[1], v[2]]), [q[0], -q[1], -q[2], -q[3]])[1:]

def distance(a, b):
    return math.sqrt(sum(((a[i] - b[i]) ** 2 for i in range(3))))

def retained(obs):
    result = estimate_in_hand(obs, arm='right')
    if not result.ok or result.estimate is None or result.diagnostics.get('held') != 'yes':
        raise RuntimeError('retained capture is missing or unknown')
    palm = obs.robot_state.palm_poses['right']
    obj = object_pose(obs, 93)
    q = palm.quaternion_wxyz
    return rotate([q[0], -q[1], -q[2], -q[3]], [obj[i] - palm.position[i] for i in range(3)])

def stable_retained(obs, baseline):
    if distance(retained(obs), baseline) > 0.025:
        raise RuntimeError('key drifted relative to palm')

def pose(row):
    return Pose(position=row[:3], quaternion_wxyz=row[3:], frame='world')

def key_bottom(obs):
    shape = part(obs, 293)
    q = shape['pose'][3:]
    axis = rotate(q, [0, 0, 1])
    return shape['pose'][2] - 0.035 * abs(axis[2]) - 0.025 * math.sqrt(max(0.0, 1.0 - axis[2] * axis[2]))
obs = get_observation()
key_local = localize_object(obs, '#93')
valve_local = localize_object(obs, '#83')
table_local = localize_object(obs, '#71')
if not key_local.ok or not valve_local.ok or (not table_local.ok):
    raise RuntimeError('required current public geometry is unavailable')
key = key_local.estimate
valve = valve_local.estimate
table = table_local.estimate
REFERENCE_TIMES = [0.0, 0.6, 2.6, 4.6, 6.6, 8.6, 10.6, 12.6, 14.6, 16.6, 18.6, 20.6, 22.6, 24.6, 25.2]
PALM_KEYS = [[-0.38784586951985384, -0.30892723328492455, 1.241932435211224, 0.5061354982112751, 0.4999623542445252, 0.4938645017886635, 0.49996235424452884], [-0.38784586951985384, -0.30892723328492455, 1.241932435211224, 0.5061354982112751, 0.4999623542445252, 0.4938645017886635, 0.49996235424452884], [-0.38784586951985384, -0.30892723328492455, 1.241932435211224, 0.5061354982112751, 0.4999623542445252, 0.4938645017886635, 0.49996235424452884], [-0.38784586951985384, -0.30892723328492455, 1.241932435211224, 0.5061354982112751, 0.4999623542445252, 0.4938645017886635, 0.49996235424452884], [-0.38784586951985384, -0.30892723328492455, 1.241932435211224, 0.5061354982112751, 0.4999623542445252, 0.4938645017886635, 0.49996235424452884], [-0.38784586951985384, -0.30892723328492455, 1.241932435211224, 0.5061354982112751, 0.4999623542445252, 0.4938645017886635, 0.49996235424452884], [-0.38784586951985384, -0.30892723328492455, 1.241932435211224, 0.5061354982112751, 0.4999623542445252, 0.4938645017886635, 0.49996235424452884], [-0.38784586951985384, -0.30892723328492455, 1.241932435211224, 0.5061354982112751, 0.4999623542445252, 0.4938645017886635, 0.49996235424452884], [-0.38784586951985384, -0.30892723328492455, 1.241932435211224, 0.5061354982112751, 0.4999623542445252, 0.4938645017886635, 0.49996235424452884], [-0.38784586951985384, -0.30892723328492455, 1.241932435211224, 0.5061354982112751, 0.4999623542445252, 0.4938645017886635, 0.49996235424452884], [-0.38784586951985384, -0.30892723328492455, 1.241932435211224, 0.5061354982112751, 0.4999623542445252, 0.4938645017886635, 0.49996235424452884], [-0.38784586951985384, -0.30892723328492455, 1.241932435211224, 0.5061354982112751, 0.4999623542445252, 0.4938645017886635, 0.49996235424452884], [-0.38784586951985384, -0.30892723328492455, 1.241932435211224, 0.5061354982112751, 0.4999623542445252, 0.4938645017886635, 0.49996235424452884], [-0.38784586951985384, -0.30892723328492455, 1.241932435211224, 0.5061354982112751, 0.4999623542445252, 0.4938645017886635, 0.49996235424452884], [-0.38784586951985384, -0.30892723328492455, 1.241932435211224, 0.5061354982112751, 0.4999623542445252, 0.4938645017886635, 0.49996235424452884]]
OBJECT_KEYS = [[-0.3, -0.24, 1.2112100119, -0.7071067811865476, 0.0, 0.0, 0.7071067811865476], [-0.3, -0.24, 1.2112100119, -0.7071067811865476, 0.0, 0.0, 0.7071067811865476], [-0.3, -0.24, 1.2112100119, -1.0, 0.0, 0.0, 1.1102230246251565e-16], [-0.3, -0.24, 1.2112100119, -0.7071067811865476, 0.0, 0.0, -0.7071067811865476], [-0.3, -0.24, 1.2112100119, -1.1102230246251565e-16, 0.0, 0.0, -1.0], [-0.3, -0.24, 1.2112100119, 0.7071067811865475, 0.0, 0.0, -0.7071067811865477], [-0.3, -0.24, 1.2112100119, 1.0, 0.0, -0.0, -1.1102230246251565e-16], [-0.3, -0.24, 1.2112100119, 0.7071067811865477, 0.0, -0.0, 0.7071067811865475], [-0.3, -0.24, 1.2112100119, 2.220446049250313e-16, 0.0, 0.0, 1.0], [-0.3, -0.24, 1.2112100119, -0.7071067811865474, 0.0, 0.0, 0.7071067811865478], [-0.3, -0.24, 1.2112100119, -1.0, 0.0, 0.0, 2.220446049250313e-16], [-0.3, -0.24, 1.2112100119, -0.7071067811865478, 0.0, 0.0, -0.7071067811865474], [-0.3, -0.24, 1.2112100119, -1.2212453270876722e-15, 0.0, 0.0, -1.0], [-0.3, -0.24, 1.2112100119, 0.7071067811865474, 0.0, 0.0, -0.7071067811865478], [-0.3, -0.24, 1.2112100119, 0.7071067811865474, 0.0, 0.0, -0.7071067811865478]]
FINGER_KEYS = [[1.0, -0.6, 1.0, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8]]
reference = paired_keypoints('Keep the key retained and its lower axial end seated on the valve cap. Turn the key counter-clockwise viewed from above through three complete turns about world +Z relative to a steady palm. Keep the supporting fingers off the valve, then settle without releasing.', REFERENCE_TIMES, PALM_KEYS, OBJECT_KEYS, FINGER_KEYS, object_frame='world', mode='object')
prepared = prepare_inhand_interval(obs, reference, key, expected_arm_joints=[0.19302369917682294, -0.15038396611728277, -0.5725969424596727, -2.2489719258937706, 1.3371132413628788, -0.3209366681283418, -0.8709571157518715], interval_id='valve_three_turns', recipe_path='/home/jimmy/workspace/wuji-rl-gmt/data/recipes_local/hoi_pack_v1/c045.recipe.json', clip_id='local_mocap/capture_20261009_set2/cyl50h7_local_mocap/cyl50h7__20261009T140230Z__f0-2585', mesh_sha256='30de5af49134786de50b350a86c88be1ab602b043fa418863dca6ba38fe87005', object_class='cyl50h7_local_mocap', position_tolerance_m=0.02, rotation_tolerance_deg=15.0, joint_tolerance_rad=0.3, speed_limit_m_s=0.1, spin_limit_rad_s=1.0, transition_ticks=10, history_ticks=8, surface=valve, surface_part_ids=[248], guard_threshold=0.3)
checked(prepared, 'freeze selected contact interval')
grasp_target = Pose(position=[-0.34160990511318096, -0.4082124008066669, 0.9150080021797649], quaternion_wxyz=[1.0, 0.0, 0.0, 0.0], frame='world')
picked = grasp_scripted(obs, grasp_target, arm='right', approach=[0.0, 0.0, -1.0], preshape='cup', closure='close', squeeze=1.0, close_ticks=50, lift_m=0.13, size_m=[0.026, 0.034, 0.05], palm_yaw_deg=0.0, palm_gap_m=0.045, held_object=key)
checked(picked, 'ordinary pickup', verified=True)
obs = get_observation()
if key_bottom(obs) < 0.97:
    raise RuntimeError('support separation is not established')
baseline = retained(obs)
checked(hold(obs, duration_s=0.4), 'settle lifted grasp')
obs = get_observation()
stable_retained(obs, baseline)
CARRY_POSES = [[-0.4166099050237252, -0.40821239351713495, 1.309999999999996, 0.7071067811865477, -5.551115123125783e-17, 0.7071067811865475, 3.642919299551295e-17], [-0.41784586951985386, -0.5089272332849245, 1.270722423311224, 0.5061354982112751, 0.4999623542445252, 0.4938645017886635, 0.49996235424452884], [-0.38784586951985384, -0.30892723328492455, 1.286932435211224, 0.5061354982112751, 0.4999623542445252, 0.4938645017886635, 0.49996235424452884]]
for target_row in CARRY_POSES:
    checked(move_to_pose(obs, pose(target_row), arm='right', tolerance_m=0.012), 'ordinary loaded carry')
    obs = get_observation()
    stable_retained(obs, baseline)
WORK_POSE = [-0.38784586951985384, -0.30892723328492455, 1.241932435211224, 0.5061354982112751, 0.4999623542445252, 0.4938645017886635, 0.49996235424452884]
HOVER_POSE = [-0.38784586951985384, -0.30892723328492455, 1.286932435211224, 0.5061354982112751, 0.4999623542445252, 0.4938645017886635, 0.49996235424452884]
checked(tool_contact_path(obs, [pose(WORK_POSE)], valve, arm='right', speed_m_s=0.025, guard_threshold=0.3), 'guarded key seating')
obs = get_observation()
stable_retained(obs, baseline)
if distance(object_pose(obs, 93)[:3], [-0.3, -0.24, 1.2112100119]) > 0.012 or abs(key_bottom(obs) - 1.1900000119) > 0.008:
    raise RuntimeError('measured key does not meet frozen valve seating gate')
checked(hold(obs, duration_s=0.4), 'settle seated key')
obs = get_observation()
turned = execute_inhand_interval(obs, interval_id='valve_three_turns')
checked(turned, 'three in-hand opening turns')
measured = turned.diagnostics.get('s0_interval', {}).get('measured', {})
if measured.get('turn_success') is not True or measured.get('retained') is not True:
    raise RuntimeError('measured in-hand turn or retention is unconfirmed')
obs = get_observation()
retained(obs)
checked(tool_contact_path(obs, [pose(HOVER_POSE)], valve, arm='right', speed_m_s=0.025, guard_threshold=0.3), 'withdraw retained key')
obs = get_observation()
RETURN_POSES = [[-0.41784586951985386, -0.5089272332849245, 1.270722423311224, 0.5061354982112751, 0.4999623542445252, 0.4938645017886635, 0.49996235424452884], [-0.4166099050237252, -0.40821239351713495, 1.309999999999996, 0.7071067811865477, -5.551115123125783e-17, 0.7071067811865475, 3.642919299551295e-17]]
for target_row in RETURN_POSES:
    retained(obs)
    checked(move_to_pose(obs, pose(target_row), arm='right', tolerance_m=0.015), 'return key')
    obs = get_observation()
checked(set_down(obs, Pose(position=[-0.329830783048788, -0.42621104555946876, 0.89], quaternion_wxyz=[1.0, 0.0, 0.0, 0.0], frame='world'), arm='right', release=False, onto=table, aim='object'), 'set key on support')
obs = get_observation()
if abs(key_bottom(obs) - 0.89) > 0.012:
    raise RuntimeError('key support before release is unconfirmed')
checked(release_in_place(obs, arm='right', open_ticks=50, back_m=0.03, rise_m=0.1, look=False), 'release key', verified=True)
obs = get_observation()
if obs.tick + 420 > 4500:
    raise RuntimeError('insufficient task budget for bounded fill observation')
checked(hold(obs, duration_s=8.0, arm='right'), 'bounded fill observation')
obs = get_observation()
water = part(obs, 286)
water_top = water['pose'][2] + water['size'][1]
print({'water_surface_z': water_top, 'visible_fill_target_z': 1.025, 'near_rim': water_top >= 1.025, 'valve_turn_count': 'requires independent unwrapped saved part248 pose track'})
if water_top < 1.025:
    raise RuntimeError('bounded visible fill target not reached')
