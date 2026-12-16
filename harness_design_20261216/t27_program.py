import math

INSTRUCTION = 'Keep the paperweight captured between the fingers; roll its long axis upright relative to the palm while carrying it halfway toward the poster, then settle with its flat base pointing down.'
TIMES = [0, 1, 2.5, 4, 5.5, 7, 8]
PALM_KEYPOINTS = [[-0.42551965329559194, -0.3591831172017918, 1.1235767410198307, 0.6830127018922193, 0.1830127018922195, 0.6830127018922193, -0.1830127018922195], [-0.42551965329559194, -0.3591831172017918, 1.1235767410198307, 0.6830127018922193, 0.1830127018922195, 0.6830127018922193, -0.1830127018922195], [-0.4242033493524684, -0.3345897395978848, 1.1235767410198307, 0.6830127018922193, 0.1830127018922195, 0.6830127018922193, -0.1830127018922195], [-0.4228870454093449, -0.30999636199397784, 1.1235767410198307, 0.6830127018922193, 0.1830127018922195, 0.6830127018922193, -0.1830127018922195], [-0.4215707414662214, -0.28540298439007084, 1.1235767410198307, 0.6830127018922193, 0.1830127018922195, 0.6830127018922193, -0.1830127018922195], [-0.4202544375230979, -0.26080960678616383, 1.1235767410198307, 0.6830127018922193, 0.1830127018922195, 0.6830127018922193, -0.1830127018922195], [-0.4202544375230979, -0.26080960678616383, 1.1235767410198307, 0.6830127018922193, 0.1830127018922195, 0.6830127018922193, -0.1830127018922195]]
OBJECT_KEYPOINTS = [[-0.36796893125495445, -0.4083586666371838, 1.053500620035506, 0.581507442485003, -0.7080081627605397, -0.023259787725703543, -0.400040645527364], [-0.36796893125495445, -0.4083586666371838, 1.053500620035506, 0.581507442485003, -0.7080081627605397, -0.023259787725703543, -0.400040645527364], [-0.3660941816116571, -0.38289354424298316, 1.0482080494825785, 0.6844016994281353, -0.5564023639207484, -0.018279169020334295, -0.47082544028886986], [-0.3631672179896183, -0.3557858950033677, 1.043717245859868, 0.7608733694069635, -0.38331562799368124, -0.012592849359694805, -0.5234331525687947], [-0.3594343696423777, -0.3274202437582694, 1.0407150186272847, 0.8079701228875169, -0.1954302869142559, -0.006420359577600426, -0.555832764831865], [-0.3552652153127347, -0.2983735102396129, 1.0396605190275394, 0.8238737030396097, -5.828670879282072e-16, 0.0, -0.5667734304285971], [-0.3552652153127347, -0.2983735102396129, 1.0396605190275394, 0.8238737030396097, -5.828670879282072e-16, 0.0, -0.5667734304285971]]
EXPECTED_ENTRY_JOINTS = [1.244934194051141, 1.1554344841103263, -1.5221720746786598, -2.092589791213758, -1.2955131506982032, 0.6772573118748237, 0.2210324421524071]
EXPECTED_CLOSE_POSTURE = [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8]
INTERVAL_ID = 't27_paperweight_upright_v1'
DENSE_REFERENCE_SHA256 = 'e60fdec7b195922a1d7124cfd6cd793aef416d3b14df3d32d207f5b9bb2aac84'


def object_by_id(observation, segment_id):
    matches = [obj for obj in locate_objects(observation) if obj.segment_id == segment_id]
    assert len(matches) == 1, 'required current object geometry is unavailable'
    return matches[0]


def geometry_by_id(observation, segment_id):
    geometry = observation.scene_geometry
    assert geometry is not None and geometry.get('source') == 'simulator_ground_truth', 'current GT geometry required'
    matches = [obj for obj in geometry['objects'] if obj['id'] == segment_id]
    assert len(matches) == 1, 'required current body geometry is unavailable'
    return matches[0]


def rotation_z_row(pose):
    w, x, y, z = pose[3:]
    return [2 * (x*z - w*y), 2 * (y*z + w*x), 1 - 2 * (x*x + y*y)]


def placement_measurement(observation):
    weight = geometry_by_id(observation, 77)
    collision = [part for part in weight['parts'] if part['id'] == 209][0]
    pose = collision['pose']
    rz = rotation_z_row(pose)
    bottom = min(float(pose[2]) + sum(rz[j] * float(v[j]) for j in range(3)) for v in collision['vertices'])
    poster = object_by_id(observation, 78)
    nearby = [float(p[2]) for p in poster.points if (float(p[0])-float(pose[0]))**2 + (float(p[1])-float(pose[1]))**2 <= 0.031**2]
    assert len(nearby) >= 3, 'support proximity is unknown'
    top = max(nearby)
    boxes = [p for p in geometry_by_id(observation, 78)['parts'] if p['id'] in [213,216,219,222,225,228,231,234]]
    assert len(boxes) == 8, 'poster curl geometry is incomplete'
    peak = max(float(p['pose'][2]) + sum(abs(rotation_z_row(p['pose'])[j]) * float(p['size'][j]) for j in range(3)) for p in boxes)
    result = {'upright_axis_z': float(rz[2]), 'center_xy': [float(pose[0]),float(pose[1])], 'base_bottom_z': bottom, 'nearby_poster_top_z': top, 'support_gap_m': bottom-top, 'poster_curl_peak_z': peak}
    print('placement_geometry', result)
    return result


def supported_placement(measurement):
    xy = measurement['center_xy']
    return measurement['upright_axis_z'] >= math.cos(math.radians(10)) and math.hypot(xy[0]+0.35,xy[1]+0.20) <= 0.02 and -0.010 <= measurement['support_gap_m'] <= 0.005


def motion_ok(result):
    print(result.skill, result.ok, result.error, result.verification, result.diagnostics)
    assert result.ok and result.error is None, 'ordinary/S0 skill refused or failed; no retry'
    assert result.execution is not None and result.execution.ok, 'execution completion is unknown'


observation = get_observation()
assert observation.tick == 0, 'all references and checks must precede task motion'
paperweight = object_by_id(observation, 77)
poster_initial = geometry_by_id(observation, 78)
initial_boxes = [p for p in poster_initial['parts'] if p['id'] in [213,216,219,222,225,228,231,234]]
assert len(initial_boxes) == 8
initial_curl_peak_z = max(float(p['pose'][2]) + sum(abs(rotation_z_row(p['pose'])[j]) * float(p['size'][j]) for j in range(3)) for p in initial_boxes)
initial_weight = geometry_by_id(observation, 77)
expected_initial = [-0.36796893125495445,-0.40835866663718384,0.913500620035506,0.581507442485003,-0.7080081627605397,-0.023259787725703543,-0.400040645527364]
assert max(abs(float(initial_weight['pose'][j])-expected_initial[j]) for j in range(7)) < 0.0001, 'initial geometry differs from the sealed input'

exit_pose = Pose(PALM_KEYPOINTS[-1][:3], PALM_KEYPOINTS[-1][3:], frame='world')
exit_ik = solve_ik(observation, exit_pose, arm='right', hand='close')
print('selected_exit_ik', exit_ik)
assert exit_ik.ok and exit_ik.joint_positions is not None, 'selected exit IK refused; no new candidate'
exit_joint_row = None
for row in exit_ik.joint_positions:
    if len(row) == 7 and all(math.isfinite(float(value)) for value in row):
        exit_joint_row = [float(value) for value in row]
        break
assert exit_joint_row is not None, 'no finite ranked seven-joint IK row'
print('selected_first_finite_exit_joint_row', exit_joint_row)

closing_posture = scripted_hand_posture('close')
assert closing_posture is not None and len(closing_posture) == 20
assert max(abs(float(closing_posture[j])-EXPECTED_CLOSE_POSTURE[j]) for j in range(20)) < 1e-9, 'closing posture changed after reference freeze'
reference = paired_keypoints(INSTRUCTION, TIMES, PALM_KEYPOINTS, OBJECT_KEYPOINTS, [EXPECTED_CLOSE_POSTURE for keypoint in TIMES], object_frame='world', mode='object')
assert len(reference.palm_poses) == 401 and len(reference.thing_poses) == 401
prepared = prepare_inhand_interval(observation, reference, paperweight, expected_arm_joints=EXPECTED_ENTRY_JOINTS, interval_id=INTERVAL_ID, recipe_path='/home/jimmy/workspace/wuji-rl-gmt/data/recipes_local/hoi_pack_v1/c063.recipe.json', clip_id='local_mocap/capture_20261009_set2/penta60h7_local_mocap/penta60h7__20261009T140636Z__f0-2585', mesh_sha256='90a154da773bbf5ffed4bc533dc08723bd03e6b1e72a6c88ab02789d1088dbc4', object_class='penta60h7_local_mocap', position_tolerance_m=0.02, rotation_tolerance_deg=15.0, joint_tolerance_rad=0.15, speed_limit_m_s=0.10, spin_limit_rad_s=1.0, transition_ticks=10, history_ticks=8, guard_threshold=0.30)
print('frozen_interval_prepare', prepared)
assert prepared.ok and prepared.trajectory is not None, 'complete selected interval must be admitted before motion'
assert get_observation().tick == 0
print('frozen_choice', INTERVAL_ID, DENSE_REFERENCE_SHA256, 'S0_F=unknown', 'ordinary_F=null')

pickup = grasp_scripted(observation, paperweight, arm='right', approach=[0,0,-1], preshape='cup', closure='close', squeeze=1.0, close_ticks=60, lift_m=0.14, palm_yaw_deg=None, palm_gap_m=0.040)
motion_ok(pickup)
assert pickup.verification is not None and pickup.verification.passed is True, 'capture verification unavailable'
observation = get_observation()
held = estimate_in_hand(observation, arm='right')
print('ordinary_entry_envelope', held)
assert held.ok and held.estimate is not None and held.estimate.point_count > 0, 'measured grasp envelope unavailable'

turn = execute_inhand_interval(observation, interval_id=INTERVAL_ID)
motion_ok(turn)
measured = turn.diagnostics.get('s0_interval', {}).get('measured', {})
print('s0_interval_measurement', measured)
assert measured.get('turn_success') is True and measured.get('retained') is True, 'selected in-hand turn or retained grasp is unverified'
observation = get_observation()
weight_after_turn = geometry_by_id(observation, 77)
assert rotation_z_row(weight_after_turn['pose'])[2] >= math.cos(math.radians(10)), 'paperweight is not observed upright'

poster = object_by_id(observation, 78)
placement = set_down(observation, Pose([-0.35,-0.20,0.89],[1,0,0,0],frame='world'), arm='right', approach_height_m=0.05, release=False, onto=poster, press_m=0.025, guard_threshold=0.30, aim='object')
motion_ok(placement)
observation = get_observation()
before_release = placement_measurement(observation)
assert placement.verification is not None and placement.verification.details.get('contacts_felt') is True, 'guard reaction absent; support remains unverified'
assert supported_placement(before_release), 'upright placement/support proximity failed; keep current commands'
# Guard reaction plus geometry permits release; it does not certify a contact force or poster effect.
release = release_in_place(observation, arm='right', open_ticks=50, back_m=0.03, rise_m=0.10, look=True)
motion_ok(release)
observation = get_observation()
after_release = placement_measurement(observation)
settling = hold(observation, duration_s=2.0, arm='right')
motion_ok(settling)
final_observation = get_observation()
final = placement_measurement(final_observation)
position_drift = math.hypot(final['center_xy'][0]-after_release['center_xy'][0], final['center_xy'][1]-after_release['center_xy'][1])
curl_change = final['poster_curl_peak_z']-after_release['poster_curl_peak_z']
curl_reduction = initial_curl_peak_z-final['poster_curl_peak_z']
visible_effect = supported_placement(final) and position_drift <= 0.01 and abs(curl_change) <= 0.003 and curl_reduction >= 0.005
print('task_effect_observation', {'upright_supported_geometry': supported_placement(final), 'weight_drift_m_over_2s': position_drift, 'curl_change_m_over_2s': curl_change, 'curl_reduction_from_initial_m': curl_reduction, 'visible_effect_observed': visible_effect, 'scope': 'current geometry and 2-second stability; no judge or force-contact claim', 'final_tick': final_observation.tick})
assert visible_effect, 'requested visible effect remains incomplete or unknown; no retry'
