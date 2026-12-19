import math

P = {'schema': 'frozen_hybrid_first_choice_v1', 'selected_grasp_index_1_based': 1, 'grasp_requests_path': 's2/outputs/harness_round/s0skill/tracknet/runner/owner_revisions_20261216/t03_tailward_translation/planner/grasp_requests.json', 'grasp_preview_path': 's2/outputs/harness_round/s0skill/tracknet/runner/owner_revisions_20261216/t03_tailward_translation/public/grasp_preview/preview_result1.json', 'grasp': {'target_pose': {'position': [-0.405, -0.525, 0.94943], 'quaternion_wxyz': [1, 0, 0, 0]}, 'held_object_id': 99, 'args': {'arm': 'right', 'approach': [0, 0, -1], 'preshape': 'cup', 'closure': 'close', 'squeeze': 1.0, 'close_ticks': 50, 'lift_m': 0.12, 'size_m': [0.044, 0.045, 0.029], 'palm_yaw_deg': 0, 'palm_gap_m': 0.06, 'finger_offset_m': None}}, 'palm_anchor': [-0.48000000000000004, -0.525, 1.1439300000000001, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], 'tool_initial': [-0.40500045087986886, -0.49999998110492994, 0.9494258804832582, 0.5000008512618144, -0.4999926646592455, -0.4999979683245049, -0.5000085156232583], 'tool_expected_entry': [-0.40500045087986886, -0.49999998110492994, 1.0694258804832582, 0.5000008512618144, -0.4999926646592455, -0.4999979683245049, -0.5000085156232583], 'tool_expected_exit': [-0.40500045087986886, -0.49999998110492994, 1.0694258804832582, 0.7071134045745011, -0.707100157705838, -3.750257670076529e-06, -5.419521950489337e-06], 'expected_arm_joints': [-0.22436683062686305, 0.2837366096889644, -0.4904731995785892, -1.8619053452647885, -0.13253025663145124, 0.03906006584228962, -0.692952793479565], 'side_point_own': [-0.014327, 0.052061, 0.191627], 'face_point_own': [0.000118, 0.053282, 0.19165], 'tool_body_bounds': {'min': [-0.01443101325393128, -0.09309270882818299, -0.049977822890701136], 'max': [0.014549985551176798, 0.053294286306506004, 0.20610600698570297], 'frame': 'hammer_body_local', 'source': 'all current collision mesh vertices'}, 'contact_targets': {'left': [-0.26969075924488123, -0.1433314970782506, 1.0067213245187467], 'right': [-0.2765716850748533, -0.22074593111011193, 1.0098279649660808], 'center': [-0.23499999999311572, -0.18500000000208613, 1.016939489783317]}, 'contact_parts': {'left': 317, 'right': 323, 'center': 305}, 'nominal_paths': {'left': [{'phase': 'above', 'wrist_pose': [-0.3967519465035757, -0.3599586614330169, 1.130548178980241, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], 'object_pose': [-0.3217523973834445, -0.3349586425379468, 1.056044059463499, 0.5000008512618144, -0.4999926646592455, -0.4999979683245049, -0.5000085156232583], 'functional_point_world': [-0.26969075924488123, -0.1433314970782506, 1.0417213245187467]}, {'phase': 'contact', 'wrist_pose': [-0.3967519465035757, -0.3599586614330169, 1.093548178980241, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], 'object_pose': [-0.3217523973834445, -0.3349586425379468, 1.019044059463499, 0.5000008512618144, -0.4999926646592455, -0.4999979683245049, -0.5000085156232583], 'functional_point_world': [-0.26969075924488123, -0.1433314970782506, 1.0047213245187467]}, {'phase': 'withdraw', 'wrist_pose': [-0.3967519465035757, -0.3599586614330169, 1.130548178980241, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], 'object_pose': [-0.3217523973834445, -0.3349586425379468, 1.056044059463499, 0.5000008512618144, -0.4999926646592455, -0.4999979683245049, -0.5000085156232583], 'functional_point_world': [-0.26969075924488123, -0.1433314970782506, 1.0417213245187467]}], 'right': [{'phase': 'above', 'wrist_pose': [-0.4036328723335478, -0.43737309546487824, 1.133654819427575, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], 'object_pose': [-0.3286333232134166, -0.41237307656980815, 1.059150699910833, 0.5000008512618144, -0.4999926646592455, -0.4999979683245049, -0.5000085156232583], 'functional_point_world': [-0.2765716850748533, -0.22074593111011193, 1.0448279649660808]}, {'phase': 'contact', 'wrist_pose': [-0.4036328723335478, -0.43737309546487824, 1.0966548194275751, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], 'object_pose': [-0.3286333232134166, -0.41237307656980815, 1.0221506999108332, 0.5000008512618144, -0.4999926646592455, -0.4999979683245049, -0.5000085156232583], 'functional_point_world': [-0.2765716850748533, -0.22074593111011193, 1.0078279649660808]}, {'phase': 'withdraw', 'wrist_pose': [-0.4036328723335478, -0.43737309546487824, 1.133654819427575, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], 'object_pose': [-0.3286333232134166, -0.41237307656980815, 1.059150699910833, 0.5000008512618144, -0.4999926646592455, -0.4999979683245049, -0.5000085156232583], 'functional_point_world': [-0.2765716850748533, -0.22074593111011193, 1.0448279649660808]}], 'center': [{'phase': 'above', 'wrist_pose': [-0.31011869248095747, -0.4016510167633295, 1.1797220174008822, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], 'object_pose': [-0.2351191433608263, -0.3766509978682594, 1.1052178978841403, 0.7071134045745011, -0.707100157705838, -3.750257670076529e-06, -5.419521950489337e-06], 'functional_point_world': [-0.23499999999311572, -0.18500000000208613, 1.051939489783317]}, {'phase': 'contact', 'wrist_pose': [-0.31011869248095747, -0.4016510167633295, 1.1427220174008823, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], 'object_pose': [-0.2351191433608263, -0.3766509978682594, 1.0682178978841403, 0.7071134045745011, -0.707100157705838, -3.750257670076529e-06, -5.419521950489337e-06], 'functional_point_world': [-0.23499999999311572, -0.18500000000208613, 1.014939489783317]}, {'phase': 'withdraw', 'wrist_pose': [-0.31011869248095747, -0.4016510167633295, 1.1797220174008822, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], 'object_pose': [-0.2351191433608263, -0.3766509978682594, 1.1052178978841403, 0.7071134045745011, -0.707100157705838, -3.750257670076529e-06, -5.419521950489337e-06], 'functional_point_world': [-0.23499999999311572, -0.18500000000208613, 1.051939489783317]}]}, 's0': {'mode': 'object', 'relative_angle_deg': 90, 'axis_own': [0, 0, 1], 'axis_world': [2.360574713589081e-06, 0.9999999998217326, 1.8733916629321e-05], 'palm_fixed': True, 'duration_s': 7.2, 'active_duration_s': 6, 'mean_command_deg_s': 15, 'F': None, 'F_status': 'unknown', 'surface_contact': False}, 'ordinary_F': {'value': None, 'scope': 'not_applicable'}, 'experience': {'ordinary_snapshot': 'experience/ordinary_grasp_guidance_v8.json', 'ordinary_sha256': 'e8d8261f5c90e81c3c34acf00b299f8edfa1cf5951e1f38dba598c2819e6bb1b', 's0_guidance': 'public/planner_capability_guidance.json', 's0_capability_id': 'exp_a4951461e08c52fd', 's0_use': 'Coarse still-wrist 6s/90deg mean-speed heuristic only. Current poses and keypoints come from current geometry; no trajectory replay. Held ordinary entry is unvalidated.', 'ordinary_use': 'Conditional butt-placement guidance and owner axis correction only; no preferred normal-gap band, recorded grasp or trajectory replay.'}, 'chain': ['ordinary grasp and120mm lift', 'require observed capture/support separation and stable tool-to-palm transform', 'left rim bounded tap and35mmwithdraw', 'retention check', 'right rim bounded tap and35mmwithdraw', 'retention check', 'return to palm_anchor', 'hold0.4s and actual entry gates', 'execute preselected paired S0 interval once', 'require measured retained +90deg relative turn and compatible ordinary exit', '1 to3 bounded center taps with observed geometric flatness check', '35mm held withdrawal'], 'frozen_contact_limits': {'above_m': 0.035, 'press_below_observed_target_m': 0.002, 'speed_m_s': 0.03, 'guard_threshold': 0.3, 'side_taps_each': 1, 'center_taps_max': 3, 'held_withdraw_m': 0.035, 'retention_position_tolerance_m': 0.02, 'retention_orientation_tolerance_deg': 15, 'lid_translation_tolerance_m': 0.025, 'approach_update_bound_m': 0.01}, 'geometry_rationale': 'Owner-selected translation along the current handle toward its butt. Fresh collision handle spans worldY[-.549978,-.323416]; unchanged45mm region centered at-.525 lies inside it, while a40mm shift from-.495 would overrun the butt. The accepted preview moves the palm exactly30mm in world-Y, with original X/Z, downward attitude, automatic75mm finger offset and60mm gap. Complete left/right→S0+90deg→center→held-withdraw geometry is regenerated with consistent palm translation and unchanged object target keypoints. Prescribed finger commands and dwell/reference timing remain fixed. Static acceptance does not establish enclosure or retained lift.', 'limits': ['All tool/palm poses are nominal conditional on actual capture and measured rigid retention.', 'Read-only grasp planning cannot establish encirclement, force balance or capture.', 'S0 held-entry and handoff remain unvalidated; F unknown.', 'All six work endpoints passed static IK/collision checks; all contact motions retain live collision/torque guards.'], 'execution_stages': [{'stage': 1, 'controller': 'ordinary', 'action': 'Grasp selected handle region, close, lift120mm; require capture and stable held transform.'}, {'stage': 2, 'controller': 'ordinary', 'action': 'Tap left rim part317 once and withdraw35mm; check retention.'}, {'stage': 3, 'controller': 'ordinary', 'action': 'Tap right rim part323 once and withdraw35mm; check retention.'}, {'stage': 4, 'controller': 'ordinary', 'action': 'Return to frozen palm anchor, hold0.4s and require actual entry gates.'}, {'stage': 5, 'controller': 's0', 'action': 'Execute frozen object-mode +90degree axial roll once over7.2s including settling.'}, {'stage': 6, 'controller': 'ordinary', 'action': 'Tap center1 to3times with selected round face,2mm depth,.03m/s, bounded observed updates.'}, {'stage': 7, 'controller': 'ordinary', 'action': 'Withdraw35mm with the hammer retained.'}, {'stage': 8, 'controller': 'ordinary', 'action': 'Observe retained hammer and lid geometry; report actual effect separately from tracking.'}], 'tailward_translation': {'owner_requested': True, 'axis_world': [0, -1, 0], 'region_center_world': [-0.405, -0.525, 0.94943], 'actual_palm_delta_from_first_repair_world_m': [0, -0.03, 0], 'finger_offset_requested_m': None, 'finger_offset_final_m': 0.075, 'flange_shift_m': 0.0, 'cross_shaft_X_change_reverted': True, 'palm_attitude_X_Z_and_normal_gap_unchanged': True, 'prescribed_commands_times_and_task_targets_unchanged': True, 'grasp_preview_rows': 347, 'grasp_preview_duration_s': 6.94, 'retiming_note': 'One fewer pregrasp sample; prescribed close and dwell timings unchanged.', 'physical_capture_unverified': True}, 'validation': {'grasp_preview': 'passed', 'grasp_preview_rows': 347, 'work_endpoints_tested': 6, 'work_endpoints_passed': 6, 'work_ik_result': 'public/pose_ik_final/preview_results.json', 'paired_reference_self_check': 'planner/paired_reference_check.json', 'tailward_only_invariants_passed': True, 'motion_during_planning': False, 'status': 'ready_for_operator_freeze'}, 'instruction': 'First tap only the left and right sides of the paint-lid rim, viewed from the robot. Then, while keeping hold, roll the hammer 90 degrees in either direction around the length of its handle in your fingers, keeping the handle direction roughly unchanged. Finally tap the center of the lid until it sits flat.', 'task_budget_start': '2026-12-16T19:52:12+00:00', 'task_budget_deadline': '2026-12-16T20:22:12+00:00', 'initial_observation_tick': 0, 'task_motion_ticks_at_planning': 0, 'loader': {'recipe_path': '/home/jimmy/workspace/wuji-rl-gmt/data/recipes_local/hoi_pack_v1/c019.recipe.json', 'recipe_sha256': 'b89199ddc1b762f6c259644d25b2aecd69a0054320ca39e3815a1a3d413b12be', 'clip_id': 'local_mocap/capture0925_tools/hammerL_local_mocap/session_002__pick_hammerL__20260925T140702Z__f0-2476', 'object_class': 'hammerL_local_mocap', 'mesh_sha256': 'd85039c20e581ce83c097ddf3a082526cca06e37c56b92994469ce52c9d9bd26', 'source_to_body_pose': [0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0], 'geometry_identity': 'complete compound visual surface in the observed free-body frame', 'loader_only': 'The existing recipe and clip initialize the pinned runtime; all motion references must be overwritten by fresh compiled references before any step.', 'current_geometry_identity_verified': True, 'current_geometry_sha256': '2b1abe8fc00c9405a9662e03daaeb63178ea0e098bfadc943b3b6521fdf1a417', 'identity_check': 'all15partposes/shapes/resolvedmesharrays match; current visual-source SHA verified'}, 'selection': 'Fresh current-geometry plan informed by pinned ordinary placement guidance; readonly grasp and work endpoint checks, no native rehearsal.', 'reference': {'interval_id': 't03_v13_tailward_handle_roll_plus90', 'instruction': 'Keep a stable grasp on the current hammer handle with a quiet wrist. After the entry settle, roll the hammer smoothly +90 degrees about its own handle long axis in the fingers, keeping that handle direction and position roughly fixed. Maintain supporting contact throughout; finish in a stable held pose with the round striking face directed down.', 'keypoints': 'paired_keypoints.json', 'dense': 'paired_reference.npz', 'mode': 'object', 'duration_s': 7.2, 'commanded_relative_deg': 90, 'axis_own': [0, 0, 1], 'pivot_own': [0, 0, 0], 'position_tolerance_m': 0.02, 'rotation_tolerance_deg': 15, 'joint_tolerance_rad': 0.15, 'speed_limit_m_s': 0.1, 'spin_limit_rad_s': 1, 'transition_ticks': 10, 'history_ticks': 8, 'surface': None, 'guard_threshold': 0.3, 'F': None, 'F_scope': 's0_interval_unknown'}, 'feedback': {'max_center_taps': 3, 'flat_max_tilt_deg': 2, 'flat_max_rim_spread_m': 0.0025, 'fixed_part_ids': [317, 323, 305], 'surface_position_bound_m': 0.025, 'relative_grasp_position_bound_m': 0.02, 'relative_grasp_rotation_bound_deg': 15, 'clearance_m': 0.035, 'contact_depth_m': 0.002, 'contact_speed_m_s': 0.03, 'guard_threshold': 0.3, 'ordinary_F': None, 'ordinary_F_scope': 'not_applicable', 'retries': 0, 'reselections': 0, 'binding': 'Bind fixed body-local tool feature to frozen current lid part; retain measured wrist orientation. Surface movement during approach bounded to10mm. No candidate or order change.'}, 'end_state': 'Hammer retained after35mm center-workpoint withdrawal; no release.', 'limitations': ['All tool/palm poses are nominal conditional on actual capture and measured rigid retention.', 'Read-only grasp planning cannot establish encirclement, force balance or capture.', 'S0 held-entry and handoff remain unvalidated; F unknown.', 'All six work endpoints passed static IK/collision checks; all contact motions retain live collision/torque guards.']}
K = {'instruction': 'Keep a stable grasp on the current hammer handle with a quiet wrist. After the entry settle, roll the hammer smoothly +90 degrees about its own handle long axis in the fingers, keeping that handle direction and position roughly fixed. Maintain supporting contact throughout; finish in a stable held pose with the round striking face directed down.', 'times_s': [0, 0.6, 2.6, 4.6, 6.6, 7.2], 'palm_poses': [[-0.48000000000000004, -0.525, 1.1439300000000001, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.48000000000000004, -0.525, 1.1439300000000001, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.48000000000000004, -0.525, 1.1439300000000001, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.48000000000000004, -0.525, 1.1439300000000001, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.48000000000000004, -0.525, 1.1439300000000001, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.48000000000000004, -0.525, 1.1439300000000001, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0]], 'thing_poses': [[-0.40500045087986886, -0.49999998110492994, 1.0694258804832582, 0.5000008512618144, -0.4999926646592455, -0.4999979683245049, -0.5000085156232583], [-0.40500045087986886, -0.49999998110492994, 1.0694258804832582, 0.5000008512618144, -0.4999926646592455, -0.4999979683245049, -0.5000085156232583], [-0.40500045087986886, -0.49999998110492994, 1.0694258804832582, 0.6123754619570461, -0.6123648244644035, -0.353553326671332, -0.35356139573093603], [-0.40500045087986886, -0.49999998110492994, 1.0694258804832582, 0.6830176969182049, -0.683005333463033, -0.1830146100800056, -0.183019651007383], [-0.40500045087986886, -0.49999998110492994, 1.0694258804832582, 0.707113404574501, -0.707100157705838, -3.75025767013204e-06, -5.419521950544848e-06], [-0.40500045087986886, -0.49999998110492994, 1.0694258804832582, 0.707113404574501, -0.707100157705838, -3.75025767013204e-06, -5.419521950544848e-06]], 'finger_reference': [[1, -0.6, 1, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8], [1, -0.6, 1, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8], [1, -0.6, 1, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8], [1, -0.6, 1, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8], [1, -0.6, 1, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8], [1, -0.6, 1, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8, 1.2, 0, 1.1, 0.8]], 'mode': 'object', 'object_frame': 'world'}


def required(condition, message):
    if not condition:
        raise RuntimeError(message)


def norm(v):
    return math.sqrt(sum(float(x) * float(x) for x in v))


def sub(a, b):
    return [float(a[i]) - float(b[i]) for i in range(3)]


def add(a, b):
    return [float(a[i]) + float(b[i]) for i in range(3)]


def qm(a, b):
    w, x, y, z = [float(v) for v in a]
    v, i, j, k = [float(v) for v in b]
    return [w*v-x*i-y*j-z*k, w*i+x*v+y*k-z*j,
            w*j-x*k+y*v+z*i, w*k+x*j-y*i+z*v]


def qc(q):
    return [float(q[0]), -float(q[1]), -float(q[2]), -float(q[3])]


def rotate(q, p):
    return qm(qm(q, [0.0, float(p[0]), float(p[1]), float(p[2])]), qc(q))[1:]


def qerror(a, b):
    dot = abs(sum(float(a[i]) * float(b[i]) for i in range(4)))
    return math.degrees(2.0 * math.acos(min(1.0, max(0.0, dot))))


def obj(observation, number):
    required(observation.scene_geometry is not None, "current scene geometry unavailable")
    for item in observation.scene_geometry.get("objects", []):
        if int(item["id"]) == number:
            return item
    raise RuntimeError("required current body missing: " + str(number))


def part(observation, number, part_id):
    for item in obj(observation, number)["parts"]:
        if int(item["id"]) == part_id:
            return item
    raise RuntimeError("required frozen surface part missing: " + str(part_id))


def locate(observation, number):
    result = localize_object(observation, "#" + str(number))
    required(result.ok and result.estimate is not None, "required geometry localization failed")
    return result.estimate


def finish_skill(result, label, require_verification=False):
    print(label, "ok", result.ok, "verification", result.verification, "diagnostics", result.diagnostics)
    required(result.ok, label + " failed")
    if result.execution is not None:
        required(result.execution.ok, label + " execution failed")
    if require_verification:
        required(result.verification is not None and result.verification.passed is True,
                 label + " required verification unknown or false")
    return get_observation()


def retained(observation, turned):
    pose = obj(observation, 99)["pose"]
    wrist = observation.robot_state.palm_poses["right"]
    expected = P["tool_expected_exit"] if turned else P["tool_expected_entry"]
    nominal_wrist = P["palm_anchor"]
    relative = rotate(qc(wrist.quaternion_wxyz), sub(pose[:3], wrist.position))
    nominal = rotate(qc(nominal_wrist[3:]), sub(expected[:3], nominal_wrist[:3]))
    required(norm(sub(relative, nominal)) <= 0.02, "retained-tool relative position gate failed")
    relative_q = qm(qc(wrist.quaternion_wxyz), pose[3:])
    nominal_q = qm(qc(nominal_wrist[3:]), expected[3:])
    required(qerror(relative_q, nominal_q) <= 15.0, "retained-tool relative orientation gate failed")
    estimate = estimate_in_hand(observation, arm="right")
    required(estimate.ok and estimate.estimate is not None and estimate.estimate.confidence > 0,
             "retained-tool envelope unavailable")
    return pose


def surface_target(observation, name):
    lid_pose = obj(observation, 103)["pose"]
    required(norm(sub(lid_pose[:3], P["contact_targets"]["center"])) <= 0.025,
             "lid escaped frozen contact region")
    if name == "center":
        return [float(x) for x in lid_pose[:3]]
    row = part(observation, 103, P["contact_parts"][name])
    required(row["kind"] == "sphere", "frozen rim feature changed shape")
    return [float(row["pose"][0]), float(row["pose"][1]), float(row["pose"][2]) + 0.002]


def flat(observation):
    lid = obj(observation, 103)
    normal = rotate(lid["pose"][3:], [0, 0, 1])
    tilt = math.degrees(math.acos(min(1.0, max(-1.0, normal[2]))))
    heights = [float(row["pose"][2]) for row in lid["parts"]
               if int(row["id"]) >= 306 and int(row["id"]) <= 329]
    required(len(heights) == 24, "lid-rim geometry incomplete")
    spread = max(heights) - min(heights)
    value = tilt <= 2.0 and spread <= 0.0025
    print("public_flat_geometry", value, "tilt_deg", tilt, "rim_spread_m", spread)
    return value


def tap(observation, name, turned):
    tool_pose = retained(observation, turned)
    target = surface_target(observation, name)
    surface = locate(observation, 103)
    wrist = observation.robot_state.palm_poses["right"]
    feature = P["face_point_own"] if turned else P["side_point_own"]
    feature_offset = rotate(tool_pose[3:], feature)
    grip_offset = sub(wrist.position, tool_pose[:3])
    base = add(sub(target, feature_offset), grip_offset)
    above = Pose(add(base, [0, 0, 0.035]), wrist.quaternion_wxyz, "world")
    contact = Pose(add(base, [0, 0, -P["feedback"]["contact_depth_m"]]), wrist.quaternion_wxyz, "world")
    observation = finish_skill(move_to_pose(observation, above, arm="right", tolerance_m=0.01),
                               name + "/approach", True)
    tool_pose = retained(observation, turned)
    current_target = surface_target(observation, name)
    required(norm(sub(current_target, target)) <= 0.01, "surface moved during frozen approach")
    wrist = observation.robot_state.palm_poses["right"]
    base = add(sub(current_target, rotate(tool_pose[3:], feature)), sub(wrist.position, tool_pose[:3]))
    above = Pose(add(base, [0, 0, 0.035]), wrist.quaternion_wxyz, "world")
    contact = Pose(add(base, [0, 0, -P["feedback"]["contact_depth_m"]]), wrist.quaternion_wxyz, "world")
    surface = locate(observation, 103)
    result = tool_contact_path(observation, [contact, above], surface,
                               arm="right", speed_m_s=P["feedback"]["contact_speed_m_s"], guard_threshold=0.3)
    observation = finish_skill(result, name + "/contact_and_withdraw")
    required(result.verification is not None and result.verification.details.get("path_completed") is True,
             name + " frozen path not completed")
    required(result.execution is not None and not result.execution.stopped_on_guard,
             name + " contact path stopped on overload")
    retained(observation, turned)
    print(name, "contact_effect", "unknown; no direct tool-target effect field exposed")
    return observation


observation = get_observation()
required(observation.scene_geometry is not None and
         observation.scene_geometry.get("collision_geometry_complete") is True,
         "complete current collision geometry required")
initial_tool = obj(observation, 99)["pose"]
required(norm(sub(initial_tool[:3], P["tool_initial"][:3])) <= 0.003 and
         qerror(initial_tool[3:], P["tool_initial"][3:]) <= 3.0,
         "initial tool differs from frozen public scene")
surface_target(observation, "center")
tool = locate(observation, 99)
reference = paired_keypoints(K["instruction"], K["times_s"], K["palm_poses"],
    K["thing_poses"], K["finger_reference"], object_frame="world", mode="object")
loader = P["loader"]
interval = P["reference"]
prepared = prepare_inhand_interval(observation, reference, tool,
    expected_arm_joints=P["expected_arm_joints"], interval_id=interval["interval_id"],
    recipe_path=loader["recipe_path"], clip_id=loader["clip_id"],
    mesh_sha256=loader["mesh_sha256"], object_class=loader["object_class"],
    position_tolerance_m=0.02, rotation_tolerance_deg=15.0, joint_tolerance_rad=0.15,
    speed_limit_m_s=0.1, spin_limit_rad_s=1.0, transition_ticks=10, history_ticks=8,
    guard_threshold=0.3)
print("prepared_s0_interval", prepared.ok, prepared.diagnostics)
required(prepared.ok, "frozen S0 interval could not be prepared before motion")

grasp = P["grasp"]
region = Pose(grasp["target_pose"]["position"], grasp["target_pose"]["quaternion_wxyz"], "world")
result = grasp_scripted(observation, region, held_object=tool, **grasp["args"])
observation = finish_skill(result, "ordinary_pickup", True)
required(result.verification.details.get("held") == "yes", "pickup capture not observed")
retained(observation, False)
observation = tap(observation, "left", False)
observation = tap(observation, "right", False)
anchor = P["palm_anchor"]
observation = finish_skill(move_to_pose(observation, Pose(anchor[:3], anchor[3:], "world"),
    arm="right", tolerance_m=0.01), "return_to_frozen_entry", True)
observation = finish_skill(hold(observation, duration_s=0.4, arm="right"), "entry_settle")
retained(observation, False)
result = execute_inhand_interval(observation, interval_id=interval["interval_id"])
observation = finish_skill(result, "s0_handle_roll")
measured = result.diagnostics.get("s0_interval", {}).get("measured", {})
required(measured.get("turn_success") is True and measured.get("retained") is True,
         "S0 turn/retention not verified")
relative_turn = measured.get("relative_turn_deg")
required(relative_turn is not None and 70.0 <= float(relative_turn) <= 110.0,
         "S0 signed relative turn outside frozen bounds")
retained(observation, True)

for index in range(3):
    if index > 0 and flat(observation):
        break
    observation = tap(observation, "center", True)
lid_flat = flat(observation)
retained(observation, True)
print("bounded_chain_finished", "lid_flat_geometry", lid_flat,
      "end_state", "hammer retained above center after frozen withdrawal",
      "F_s0_interval", None, "F_ordinary", "not_applicable")
