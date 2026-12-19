import math

P = {'schema': 'frozen_hybrid_first_choice_v1', 'instruction': 'First tap only the left and right sides of the paint-lid rim, viewed from the robot. Then, while keeping hold, roll the hammer 90 degrees in either direction around the length of its handle in your fingers, keeping the handle direction roughly unchanged. Finally tap the center of the lid until it sits flat.', 'initial_observation_tick': 0, 'task_motion_ticks_at_planning': 0, 'task_budget_start': '2026-12-16T18:33:00Z', 'task_budget_deadline': '2026-12-16T19:03:00Z', 'selection': 'Two readonly grasp previews: initial grasp path passed but left work endpoint failed; selected tailward region clears the hand from the can. Three initial unqueried alternatives discarded. No native trial.', 'grasp': {'target_pose': {'position': [-0.405, -0.51, 0.94943], 'quaternion_wxyz': [1, 0, 0, 0]}, 'held_object_id': 99, 'args': {'arm': 'right', 'approach': [0, 0, -1], 'preshape': 'cup', 'closure': 'close', 'squeeze': 1.0, 'close_ticks': 40, 'lift_m': 0.14, 'size_m': [0.03, 0.045, 0.029], 'palm_yaw_deg': 0, 'palm_gap_m': 0.025}}, 'loader': {'recipe_path': '/home/jimmy/workspace/wuji-rl-gmt/data/recipes_local/hoi_pack_v1/c019.recipe.json', 'recipe_sha256': 'b89199ddc1b762f6c259644d25b2aecd69a0054320ca39e3815a1a3d413b12be', 'clip_id': 'local_mocap/capture0925_tools/hammerL_local_mocap/session_002__pick_hammerL__20260925T140702Z__f0-2476', 'object_class': 'hammerL_local_mocap', 'mesh_sha256': 'd85039c20e581ce83c097ddf3a082526cca06e37c56b92994469ce52c9d9bd26', 'source_to_body_pose': [0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0], 'geometry_identity': 'complete compound visual surface in the observed free-body frame', 'loader_only': 'The existing recipe and clip initialize the pinned runtime; all motion references must be overwritten by fresh compiled references before any step.', 'current_geometry_identity_verified': True, 'current_geometry_sha256': '2b1abe8fc00c9405a9662e03daaeb63178ea0e098bfadc943b3b6521fdf1a417', 'identity_check': 'all15partposes/shapes/resolvedmesharrays match; current visual-source SHA verified'}, 'palm_anchor': [-0.488, -0.51, 1.12893, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], 'tool_initial': [-0.40500045087986886, -0.49999998110492994, 0.9494258804832582, 0.5000008512618144, -0.4999926646592455, -0.4999979683245049, -0.5000085156232583], 'tool_expected_entry': [-0.40500045087986886, -0.49999998110492994, 1.0894258804832582, 0.5000008512618144, -0.4999926646592455, -0.4999979683245049, -0.5000085156232583], 'tool_expected_exit': [-0.40500045087986886, -0.49999998110492994, 1.0894258804832582, 0.7071134045745017, -0.7071001577058385, -3.75025767013204e-06, -5.419521950544848e-06], 'expected_arm_joints': [-0.30223589248971766, 0.25525844108697415, -0.4925663895007512, -1.8898065066871292, -0.12037894961268855, 0.09241472246946231, -0.7701311912544799], 'side_point_own': [-0.014337, 0.045174, 0.191644], 'face_point_own': [0.000943, 0.053274, 0.190463], 'tool_body_bounds': [[-0.014432, -0.093093, -0.05], [0.01455, 0.053294, 0.206106]], 'contact_targets': {'left': [-0.22961093248097564, -0.13062624060769112, 1.0087683292482534], 'right': [-0.23934212063187366, -0.24010684454331704, 1.0131617792482452], 'center': [-0.23499999999311572, -0.18500000000208613, 1.016939489783317]}, 'contact_parts': {'left': 314, 'right': 326, 'center': 305}, 'nominal_paths': {'left': [{'wrist_pose': [-0.3577851199100787, -0.33227042140874463, 1.0976052727019163, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], 'object_pose': [-0.2747855707899476, -0.32227040251367456, 1.0581011531851745, 0.5000008512618148, -0.4999926646592459, -0.49999796832450527, -0.5000085156232588]}, {'wrist_pose': [-0.3577851199100787, -0.33227042140874463, 1.0601052727019165, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], 'object_pose': [-0.2747855707899476, -0.32227040251367456, 1.0206011531851746, 0.5000008512618148, -0.4999926646592459, -0.49999796832450527, -0.5000085156232588]}, {'wrist_pose': [-0.3577851199100787, -0.33227042140874463, 1.0976052727019163, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], 'object_pose': [-0.2747855707899476, -0.32227040251367456, 1.0581011531851745, 0.5000008512618148, -0.4999926646592459, -0.49999796832450527, -0.5000085156232588]}], 'right': [{'wrist_pose': [-0.36751630806097674, -0.4417510253443706, 1.1019987227019081, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], 'object_pose': [-0.2845167589408456, -0.43175100644930053, 1.0624946031851663, 0.5000008512618148, -0.4999926646592459, -0.49999796832450527, -0.5000085156232588]}, {'wrist_pose': [-0.36751630806097674, -0.4417510253443706, 1.0644987227019083, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], 'object_pose': [-0.2845167589408456, -0.43175100644930053, 1.0249946031851664, 0.5000008512618148, -0.4999926646592459, -0.49999796832450527, -0.5000085156232588]}, {'wrist_pose': [-0.36751630806097674, -0.4417510253443706, 1.1019987227019081, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], 'object_pose': [-0.2845167589408456, -0.43175100644930053, 1.0624946031851663, 0.5000008512618148, -0.4999926646592459, -0.49999796832450527, -0.5000085156232588]}], 'center': [{'wrist_pose': [-0.3189436895751392, -0.38546401466599567, 1.1447140289394397, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], 'object_pose': [-0.23594414045500803, -0.3754639957709256, 1.105209909422698, 0.7071134045745017, -0.7071001577058385, -3.75025767013204e-06, -5.419521950544848e-06]}, {'wrist_pose': [-0.3189436895751392, -0.38546401466599567, 1.1072140289394399, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], 'object_pose': [-0.23594414045500803, -0.3754639957709256, 1.067709909422698, 0.7071134045745017, -0.7071001577058385, -3.75025767013204e-06, -5.419521950544848e-06]}, {'wrist_pose': [-0.3189436895751392, -0.38546401466599567, 1.1447140289394397, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], 'object_pose': [-0.23594414045500803, -0.3754639957709256, 1.105209909422698, 0.7071134045745017, -0.7071001577058385, -3.75025767013204e-06, -5.419521950544848e-06]}]}, 'reference': {'interval_id': 't03_v13_handle_roll_plus90', 'instruction': 'Keep the retained hammer in the same grasp, with the palm and handle direction nearly fixed. Roll the object +90 degrees around its own +Z handle centerline through the body origin over six seconds with a smooth continuous speed, then stabilize the retained grasp. Remain clear of the lid and table throughout.', 'keypoints': 'paired_keypoints.json', 'dense': 'paired_reference.npz', 'mode': 'object', 'duration_s': 7.0, 'commanded_relative_deg': 90, 'axis_own': [0, 0, 1], 'pivot_own': [0, 0, 0], 'position_tolerance_m': 0.02, 'rotation_tolerance_deg': 15, 'joint_tolerance_rad': 0.15, 'speed_limit_m_s': 0.1, 'spin_limit_rad_s': 1.0, 'transition_ticks': 10, 'history_ticks': 8, 'surface': None, 'guard_threshold': 0.3, 'F': None, 'F_scope': 's0_interval_unknown'}, 'experience': {'manifest': '../public/planner_capability_guidance.json', 'selected_id': 'exp_a4951461e08c52fd', 'scope': 'S0 timing heuristic only', 'exact_mesh_match': False, 'transfer': 'hammerS to hammerL is unvalidated', 'used': 'six-second smooth continuous axial turn with still wrist; no recorded grasp or path', 'source_memory_digest': '93f89c5cd1af6a92a2ab290046db949c6187a88eed6cd34bfc10ee464bfc7aec'}, 'feedback': {'max_center_taps': 3, 'flat_max_tilt_deg': 2, 'flat_max_rim_spread_m': 0.0025, 'fixed_part_ids': [314, 326, 305], 'surface_position_bound_m': 0.025, 'relative_grasp_position_bound_m': 0.02, 'relative_grasp_rotation_bound_deg': 15, 'clearance_m': 0.035, 'contact_depth_m': 0.0025, 'contact_speed_m_s': 0.05, 'guard_threshold': 0.3, 'ordinary_F': None, 'ordinary_F_scope': 'not_applicable', 'binding': 'At approach and once immediately before contact, translate the fixed body-local tool feature to the current frozen lid part; preserve measured wrist orientation. Surface motion during approach is bounded to10mm. No candidate, workpoint or path-order change.', 'contact_effect': 'unknown; guard/path/retention gates permit progression, task effect measured separately', 'retries': 0, 'reselections': 0}, 'end_state': 'Hammer retained after35mm center-workpoint withdrawal; latest owner scope ends at center tapping.', 'limitations': ['Ordinary capture remains unvalidated until observed.', 'S0 held-entry physical transfer and F remain unknown.', 'Contact path completion is not proof of a tap or lid seating.', 'No native rehearsal or task motion was used in planning.']}
K = {'instruction': 'Keep the retained hammer in the same grasp, with the palm and handle direction nearly fixed. Roll the object +90 degrees around its own +Z handle centerline through the body origin over six seconds with a smooth continuous speed, then stabilize the retained grasp. Remain clear of the lid and table throughout.', 'mode': 'object', 'times_s': [0.0, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4, 1.6, 1.8, 2.0, 2.2, 2.4, 2.6, 2.8, 3.0, 3.2, 3.4, 3.6, 3.8, 4.0, 4.2, 4.4, 4.6, 4.8, 5.0, 5.2, 5.4, 5.6, 5.8, 6.0, 6.2, 6.4, 7.0], 'palm_poses': [[-0.488, -0.51, 1.12893, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.488, -0.51, 1.12893, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.488, -0.51, 1.12893, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.488, -0.51, 1.12893, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.488, -0.51, 1.12893, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.488, -0.51, 1.12893, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.488, -0.51, 1.12893, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.488, -0.51, 1.12893, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.488, -0.51, 1.12893, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.488, -0.51, 1.12893, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.488, -0.51, 1.12893, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.488, -0.51, 1.12893, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.488, -0.51, 1.12893, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.488, -0.51, 1.12893, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.488, -0.51, 1.12893, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.488, -0.51, 1.12893, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.488, -0.51, 1.12893, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.488, -0.51, 1.12893, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.488, -0.51, 1.12893, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.488, -0.51, 1.12893, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.488, -0.51, 1.12893, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.488, -0.51, 1.12893, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.488, -0.51, 1.12893, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.488, -0.51, 1.12893, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.488, -0.51, 1.12893, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.488, -0.51, 1.12893, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.488, -0.51, 1.12893, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.488, -0.51, 1.12893, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.488, -0.51, 1.12893, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.488, -0.51, 1.12893, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.488, -0.51, 1.12893, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.488, -0.51, 1.12893, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.488, -0.51, 1.12893, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0]], 'thing_poses': [[-0.40500045087986886, -0.49999998110492994, 1.0894258804832582, 0.5000008512618148, -0.4999926646592459, -0.49999796832450527, -0.5000085156232588], [-0.40500045087986886, -0.49999998110492994, 1.0894258804832582, 0.5000008512618148, -0.4999926646592459, -0.49999796832450527, -0.5000085156232588], [-0.40500045087986886, -0.49999998110492994, 1.0894258804832582, 0.5001391033584853, -0.5001309138395035, -0.49985968237471307, -0.49987022740915893], [-0.40500045087986886, -0.49999998110492994, 1.0894258804832582, 0.5010500656037533, -0.5010418568635991, -0.498946581020817, -0.4989571110995299], [-0.40500045087986886, -0.49999998110492994, 1.0894258804832582, 0.5033510876419504, -0.5033428303153505, -0.4966252392013703, -0.4966357312235796], [-0.40500045087986886, -0.49999998110492994, 1.0894258804832582, 0.507489779747737, -0.5074814349031019, -0.49239539627252293, -0.49240581882214535], [-0.40500045087986886, -0.49999998110492994, 1.0894258804832582, 0.5137434101733671, -0.5137349327648422, -0.485867319233131, -0.4858776342473005], [-0.40500045087986886, -0.49999998110492994, 1.0894258804832582, 0.5222212728224535, -0.5222126150550369, -0.47674376526501727, -0.47675392937028915], [-0.40500045087986886, -0.49999998110492994, 1.0894258804832582, 0.532872126307622, -0.5328632408369803, -0.4648089926049155, -0.4648189582651592], [-0.40500045087986886, -0.49999998110492994, 1.0894258804832582, 0.545497712450921, -0.5454885553220287, -0.4499254038775451, -0.44993512051086454], [-0.40500045087986886, -0.49999998110492994, 1.0894258804832582, 0.5597726472939375, -0.5597631805148144, -0.4320368210947134, -0.43204623629867567], [-0.40500045087986886, -0.49999998110492994, 1.0894258804832582, 0.5752704227932367, -0.5752606164397553, -0.41117618634234987, -0.411185247324858], [-0.40500045087986886, -0.49999998110492994, 1.0894258804832582, 0.5914947051675983, -0.591484538923618, -0.3874747388617755, -0.3874833941177481], [-0.40500045087986886, -0.49999998110492994, 1.0894258804832582, 0.6079145048493384, -0.6079039689056123, -0.36116948601797816, -0.36117768722901167], [-0.40500045087986886, -0.49999998110492994, 1.0894258804832582, 0.6240011604986148, -0.6239902557655985, -0.3326060639123542, -0.33261376798727993], [-0.40500045087986886, -0.49999998110492994, 1.0894258804832582, 0.6392645370611741, -0.6392532746944544, -0.3022348157213238, -0.30224198684874454], [-0.40500045087986886, -0.49999998110492994, 1.0894258804832582, 0.6532855276894931, -0.6532739279784497, -0.2705989801630695, -0.2706055917193406], [-0.40500045087986886, -0.49999998110492994, 1.0894258804832582, 0.6657419945418641, -0.6657300852661172, -0.23831509942354545, -0.23832113557495188], [-0.40500045087986886, -0.49999998110492994, 1.0894258804832582, 0.676425744506036, -0.6764135589122475, -0.20604691301097805, -0.20605236986690809], [-0.40500045087986886, -0.49999998110492994, 1.0894258804832582, 0.6852489861668848, -0.6852365607526872, -0.1744748946109864, -0.17447978082164875], [-0.40500045087986886, -0.49999998110492994, 1.0894258804832582, 0.6922398412896151, -0.6922272135956247, -0.14426405581198487, -0.14426839255236212], [-0.40500045087986886, -0.49999998110492994, 1.0894258804832582, 0.6975277150887159, -0.6975149216906489, -0.1160326120561545, -0.1160364323884065], [-0.40500045087986886, -0.49999998110492994, 1.0894258804832582, 0.7013204737956062, -0.7013075486569792, -0.09032361395795085, -0.09032696160848303], [-0.40500045087986886, -0.49999998110492994, 1.0894258804832582, 0.7038762705228939, -0.703863243818572, -0.06758081860175634, -0.06758374621975126], [-0.40500045087986886, -0.49999998110492994, 1.0894258804832582, 0.7054733937235271, -0.7054602911818904, -0.04812910353672395, -0.04813167051457151], [-0.40500045087986886, -0.49999998110492994, 1.0894258804832582, 0.7063816468067875, -0.7063684895511387, -0.03215882477530534, -0.032161094708434305], [-0.40500045087986886, -0.49999998110492994, 1.0894258804832582, 0.7068385170080524, -0.7068253218139251, -0.01971287610490524, -0.019714913952927016], [-0.40500045087986886, -0.49999998110492994, 1.0894258804832582, 0.7070327946500984, -0.7070195744817008, -0.010674939878085208, -0.010676808867158936], [-0.40500045087986886, -0.49999998110492994, 1.0894258804832582, 0.7070973878465472, -0.7070841524996474, -0.0047575545757675974, -0.004759312860460552], [-0.40500045087986886, -0.49999998110492994, 1.0894258804832582, 0.7071118331136189, -0.707098589780637, -0.001489084255679507, -0.0014907813426384697], [-0.40500045087986886, -0.49999998110492994, 1.0894258804832582, 0.707113376038218, -0.7071001296316759, -0.00019929012307801086, -0.00020096305055344876], [-0.40500045087986886, -0.49999998110492994, 1.0894258804832582, 0.7071134045745017, -0.7071001577058385, -3.75025767013204e-06, -5.419521950544848e-06], [-0.40500045087986886, -0.49999998110492994, 1.0894258804832582, 0.7071134045745017, -0.7071001577058385, -3.75025767013204e-06, -5.419521950544848e-06]], 'finger_reference': [[1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8]], 'angles_deg': [0.0, 0.0, 0.031688888888888864, 0.24071111111111113, 0.7703999999999999, 1.7294222222222224, 3.1944444444444438, 5.212800000000004, 7.805155555555554, 10.968177777777777, 14.677200000000008, 18.888888888888886, 23.543911111111115, 28.569600000000005, 33.882622222222224, 39.391644444444466, 45.0, 50.60835555555555, 56.11737777777775, 61.43039999999996, 66.45608888888887, 71.11111111111109, 75.32279999999997, 79.03182222222219, 82.19484444444447, 84.78720000000008, 86.80555555555557, 88.2705777777776, 89.22959999999995, 89.7592888888889, 89.96831111111106, 90.0, 90.0]}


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
    contact = Pose(add(base, [0, 0, -0.0025]), wrist.quaternion_wxyz, "world")
    observation = finish_skill(move_to_pose(observation, above, arm="right", tolerance_m=0.01),
                               name + "/approach", True)
    tool_pose = retained(observation, turned)
    current_target = surface_target(observation, name)
    required(norm(sub(current_target, target)) <= 0.01, "surface moved during frozen approach")
    wrist = observation.robot_state.palm_poses["right"]
    base = add(sub(current_target, rotate(tool_pose[3:], feature)), sub(wrist.position, tool_pose[:3]))
    above = Pose(add(base, [0, 0, 0.035]), wrist.quaternion_wxyz, "world")
    contact = Pose(add(base, [0, 0, -0.0025]), wrist.quaternion_wxyz, "world")
    surface = locate(observation, 103)
    result = tool_contact_path(observation, [contact, above], surface,
                               arm="right", speed_m_s=0.05, guard_threshold=0.3)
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
