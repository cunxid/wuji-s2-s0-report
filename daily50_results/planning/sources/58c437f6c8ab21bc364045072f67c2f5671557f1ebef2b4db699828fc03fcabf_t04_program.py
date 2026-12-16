import math

CONTACT_TOOL_CONTRACT = "tool_contact_path_world_palm_v1"

# Public geometry and one first-choice reference; all prepares precede motion.
PLAN = {'snapshot_hammer_pose': [-0.24530048567803134, -0.3351001648410284, 0.9544259077216338,
                          0.5495260598915158, -0.4449880986774109, -0.5495227934348483,
                          -0.44500719211169026],
 'grip_local': [0, 0, 0.035],
 'grasp_center': [-0.25257727906072075, -0.30086497420994435, 0.9544266281288055],
 'grasp_size_world': [0.0576, 0.0776, 0.029],
 'grasp_yaw_deg': 12.0,
 'grasp_gap_m': 0.035,
 'nominal_palm_pose': [-0.33556099792210775, -0.3185037081657125, 1.0039266281288055,
                       0.7032331762534043, -0.07391278520356671, 0.7032331762534042,
                       0.07391278520356673],
 'nominal_grip_in_palm': [0.0495, 0.0, 0.08483762450486268],
 'reference': {'instruction': 'Roll the hammer +35 degrees about its handle in the fingers. Keep '
                              'the thumb opposing index and middle, with ring and little '
                              'supporting. Advance 2 cm while the wrist rotates 10 degrees, keep '
                              'the head clear, then settle.',
               'times_s': [0, 0.6, 1.8, 3.2, 4.6, 5.2],
               'palm_poses': [[-0.4018889334080873, -0.22497925169207633, 1.1963182585441257,
                               -0.7515422670851203, 0.5871672906296541, 0.23695896661890645,
                               -0.1851195336481006],
                              [-0.4018889334080873, -0.22497925169207633, 1.1963182585441257,
                               -0.7515422670851203, 0.5871672906296541, 0.23695896661890645,
                               -0.1851195336481006],
                              [-0.40788893340808735, -0.22360967934400441, 1.191379883587198,
                               -0.7666549801352636, 0.5672929999873165, 0.2417236311623123,
                               -0.17885323518711277],
                              [-0.41488893340808736, -0.22168786211404434, 1.18571853166322,
                               -0.7836216900014015, 0.5436159060956169, 0.24707280093113634,
                               -0.17138793609596137],
                              [-0.42188893340808736, -0.2194240121938627, 1.1801850634369266,
                               -0.799857423194005, 0.5194317173240939, 0.2521914966632538,
                               -0.16376276319706598],
                              [-0.42188893340808736, -0.2194240121938627, 1.1801850634369266,
                               -0.799857423194005, 0.5194317173240939, 0.2521914966632538,
                               -0.16376276319706598]],
               'thing_poses': [[-0.41, -0.13846726634598838, 1.25396035041966, 0.03664681834370573,
                                -0.2984643840741936, 0.9466080892202501, 0.1162288585820459],
                               [-0.41, -0.13846726634598838, 1.25396035041966, 0.03664681834370573,
                                -0.2984643840741936, 0.9466080892202501, 0.1162288585820459],
                               [-0.416, -0.1402330096652958, 1.2534706664587063,
                                0.03136185677629592, -0.20984708361392973, 0.9664970664623088,
                                0.1444439543837866],
                               [-0.423, -0.1422572583440814, 1.252783526623694, 0.01898620671010181,
                                -0.10499509856856115, 0.9784232846272514, 0.1769277517252806],
                               [-0.43, -0.14423578250765304, 1.251974091017491,
                                -2.0816681711721685e-17, 0.0, 0.9781476007338067,
                                0.2079116908177595],
                               [-0.43, -0.14423578250765304, 1.251974091017491,
                                -2.0816681711721685e-17, 0.0, 0.9781476007338067,
                                0.2079116908177595]],
               'finger_reference': [[1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8,
                                     1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8],
                                    [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8,
                                     1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8],
                                    [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8,
                                     1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8],
                                    [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8,
                                     1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8],
                                    [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8,
                                     1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8],
                                    [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8,
                                     1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8]],
               'object_frame': 'world',
               'mode': 'object'},
 'reference_keypoints_sha256': '2917441e3d579d6512d839dff356dd97fccdfd31f9f50a6bf7312b6e8617d5f1',
 'densified_sha256_float64_le': {'palm_poses': '4d5dda4ab18c9bbad556cde55f7215536c1d9ecec8c2429e2b9193be010fd5b5',
                                 'thing_poses': '7593f9d42e52c8200c275e74010532dce7b5879cf11a27d3f62afabdb0500b25',
                                 'finger_reference': '3b005423356f72d747659219a8ba5dc6e2eaf0470208d4138a9a9d972b57877c'},
 'contact_object_poses': [[-0.47, -0.16757315029360054, 1.195668575405809, 0.0, 0.0,
                           0.9781476007338057, 0.20791169081775934],
                          [-0.47, -0.16757315029360054, 1.135668575405809, 0.0, 0.0,
                           0.9781476007338057, 0.20791169081775934],
                          [-0.47, -0.17537087593550216, 1.135668575405809, 0.0, 0.0,
                           0.9781476007338057, 0.20791169081775934],
                          [-0.47, -0.18316860157740375, 1.135668575405809, 0.0, 0.0,
                           0.9781476007338057, 0.20791169081775934],
                          [-0.47, -0.19096632721930537, 1.135668575405809, 0.0, 0.0,
                           0.9781476007338057, 0.20791169081775934],
                          [-0.47, -0.19876405286120696, 1.135668575405809, 0.0, 0.0,
                           0.9781476007338057, 0.20791169081775934],
                          [-0.47, -0.19163646365651424, 1.1356337597006534, 0.0, 0.0,
                           0.981627183447664, 0.1908089953765448],
                          [-0.47, -0.18450688067293394, 1.1355987913834074, 0.0, 0.0,
                           0.984807753012208, 0.17364817766693033],
                          [-0.47, -0.1773839902091035, 1.1355821493814828, 0.0, 0.0,
                           0.9876883405951378, 0.15643446504023087],
                          [-0.47, -0.17027647040985594, 1.1362141967239228, 0.0, 0.0,
                           0.9902680687415704, 0.13917310096006544],
                          [-0.47, -0.16319298069323715, 1.1367109270395646, 0.0, 0.0,
                           0.992546151641322, 0.12186934340514748],
                          [-0.47, -0.15614215120033886, 1.1371190653135348, 0.0, 0.0,
                           0.9945218953682733, 0.10452846326765347],
                          [-0.47, -0.14913257228080115, 1.1375817345675527, 0.0, 0.0,
                           0.9961946980917455, 0.08715574274765817],
                          [-0.47, -0.14217278402679467, 1.137791497453515, 0.0, 0.0,
                           0.9975640502598242, 0.0697564737441253],
                          [-0.47, -0.13527126586823368, 1.1377480984076567, 0.0, 0.0,
                           0.9986295347545738, 0.052335956242943835],
                          [-0.47, -0.128436426241897, 1.1374515903050302, 0.0, 0.0,
                           0.9993908270190958, 0.03489949670250097],
                          [-0.47, -0.12167659234704302, 1.1369024178499263, 0.0, 0.0,
                           0.9998476951563913, 0.01745240643728351],
                          [-0.47, -0.115, 1.136106007167745, 0.0, 0.0, 1.0, 0.0],
                          [-0.47, -0.10841478360009264, 1.1376952583970648, 0.0, 0.0,
                           0.9998476951563913, -0.01745240643728351],
                          [-0.47, -0.10192896621912936, 1.1391204693646428, 0.0, 0.0,
                           0.9993908270190958, -0.03489949670250097],
                          [-0.47, -0.09555044982652536, 1.140290899252839, 0.0, 0.0,
                           0.9986295347545738, -0.052335956242943835],
                          [-0.47, -0.08928700566196981, 1.1412051220731254, 0.0, 0.0,
                           0.9975640502598242, -0.0697564737441253],
                          [-0.47, -0.08314626476736761, 1.1418620239858208, 0.0, 0.0,
                           0.9961946980917455, -0.08715574274765817],
                          [-0.47, -0.07713570868959031, 1.1422608046571325, 0.0, 0.0,
                           0.9945218953682733, -0.10452846326765347],
                          [-0.47, -0.07126266036536341, 1.14240097823424, 0.0, 0.0,
                           0.992546151641322, -0.12186934340514748],
                          [-0.47, -0.06553427519939624, 1.1422823739372314, 0.0, 0.0,
                           0.9902680687415704, -0.13917310096006544]],
 'rock_angles_deg': [24, 22, 20, 18, 16, 14, 12, 10, 8, 6, 4, 2, 0, -2, -4, -6, -8, -10, -12, -14,
                     -16],
 'rock_object_poses': [[-0.47, -0.19876405286120696, 1.135668575405809, 0.0, 0.0,
                        0.9781476007338057, 0.20791169081775934],
                       [-0.47, -0.19163646365651424, 1.1356337597006534, 0.0, 0.0,
                        0.981627183447664, 0.1908089953765448],
                       [-0.47, -0.18450688067293394, 1.1355987913834074, 0.0, 0.0,
                        0.984807753012208, 0.17364817766693033],
                       [-0.47, -0.1773839902091035, 1.1355821493814828, 0.0, 0.0,
                        0.9876883405951378, 0.15643446504023087],
                       [-0.47, -0.17027647040985594, 1.1362141967239228, 0.0, 0.0,
                        0.9902680687415704, 0.13917310096006544],
                       [-0.47, -0.16319298069323715, 1.1367109270395646, 0.0, 0.0,
                        0.992546151641322, 0.12186934340514748],
                       [-0.47, -0.15614215120033886, 1.1371190653135348, 0.0, 0.0,
                        0.9945218953682733, 0.10452846326765347],
                       [-0.47, -0.14913257228080115, 1.1375817345675527, 0.0, 0.0,
                        0.9961946980917455, 0.08715574274765817],
                       [-0.47, -0.14217278402679467, 1.137791497453515, 0.0, 0.0,
                        0.9975640502598242, 0.0697564737441253],
                       [-0.47, -0.13527126586823368, 1.1377480984076567, 0.0, 0.0,
                        0.9986295347545738, 0.052335956242943835],
                       [-0.47, -0.128436426241897, 1.1374515903050302, 0.0, 0.0, 0.9993908270190958,
                        0.03489949670250097],
                       [-0.47, -0.12167659234704302, 1.1369024178499263, 0.0, 0.0,
                        0.9998476951563913, 0.01745240643728351],
                       [-0.47, -0.115, 1.136106007167745, 0.0, 0.0, 1.0, 0.0],
                       [-0.47, -0.10841478360009264, 1.1376952583970648, 0.0, 0.0,
                        0.9998476951563913, -0.01745240643728351],
                       [-0.47, -0.10192896621912936, 1.1391204693646428, 0.0, 0.0,
                        0.9993908270190958, -0.03489949670250097],
                       [-0.47, -0.09555044982652536, 1.140290899252839, 0.0, 0.0,
                        0.9986295347545738, -0.052335956242943835],
                       [-0.47, -0.08928700566196981, 1.1412051220731254, 0.0, 0.0,
                        0.9975640502598242, -0.0697564737441253],
                       [-0.47, -0.08314626476736761, 1.1418620239858208, 0.0, 0.0,
                        0.9961946980917455, -0.08715574274765817],
                       [-0.47, -0.07713570868959031, 1.1422608046571325, 0.0, 0.0,
                        0.9945218953682733, -0.10452846326765347],
                       [-0.47, -0.07126266036536341, 1.14240097823424, 0.0, 0.0, 0.992546151641322,
                        -0.12186934340514748],
                       [-0.47, -0.06553427519939624, 1.1422823739372314, 0.0, 0.0,
                        0.9902680687415704, -0.13917310096006544]],
 'claw_toe_local': [0.0, -0.092, 0.181],
 'claw_seat_local': [0.0, -0.075, 0.19],
 'table_z': 0.89,
 'board_top_z': 0.93,
 'nail_xy': [-0.47, -0.19],
 'nail_head_underside_z': 0.9374916236972609,
 'nail_shank_initial_bottom_z': 0.9219916231250563,
 'support_offset_m': 0.0,
 'claw_toe_upper_clearance_m': 0.0060960376031851116,
 'underhead_margin_m': 0.0013955860940757514,
 'rest_object_pose': [-0.24530048567803134, -0.3351001648410284, 0.9544259077216338,
                      0.5495260598915158, -0.4449880986774109, -0.5495227934348483,
                      -0.44500719211169026],
 'rest_box_center': [-0.2976904225641534, -0.2548116157684513, 0.9544871461201265],
 'rest_support_top_z': 0.94,
 'loader': {'object_class': 'hammerL_local_mocap',
            'mesh_sha256': 'd85039c20e581ce83c097ddf3a082526cca06e37c56b92994469ce52c9d9bd26',
            'recipe_path': '/home/jimmy/workspace/wuji-rl-gmt/data/recipes_local/hoi_pack_v1/c019.recipe.json',
            'clip_id': 'local_mocap/capture0925_tools/hammerL_local_mocap/session_002__pick_hammerL__20260925T140702Z__f0-2476'}}


def add(a, b):
    return [float(a[i]) + float(b[i]) for i in range(3)]


def sub(a, b):
    return [float(a[i]) - float(b[i]) for i in range(3)]


def mul(a, b):
    w, x, y, z = a
    W, X, Y, Z = b
    return [w*W-x*X-y*Y-z*Z, w*X+x*W+y*Z-z*Y,
            w*Y-x*Z+y*W+z*X, w*Z+x*Y-y*X+z*W]


def inv(q):
    return [float(q[0]), -float(q[1]), -float(q[2]), -float(q[3])]


def rotate(q, v):
    return mul(mul(q, [0.0, float(v[0]), float(v[1]), float(v[2])]), inv(q))[1:]


def pose_row(p):
    return [float(v) for v in p.position] + [float(v) for v in p.quaternion_wxyz]


def pose(row):
    return Pose(position=[float(v) for v in row[:3]],
                quaternion_wxyz=[float(v) for v in row[3:7]], frame="world")


def relative(parent, child):
    return rotate(inv(parent[3:7]), sub(child[:3], parent[:3])) + mul(inv(parent[3:7]), child[3:7])


def compose(parent, child):
    return add(parent[:3], rotate(parent[3:7], child[:3])) + mul(parent[3:7], child[3:7])


def inverse(row):
    q = inv(row[3:7])
    return rotate(q, [-float(row[0]), -float(row[1]), -float(row[2])]) + q


def distance(a, b):
    return math.sqrt(sum((float(a[i])-float(b[i]))**2 for i in range(3)))


def angle(a, b):
    dot = abs(sum(float(a[i])*float(b[i]) for i in range(4)))
    return math.degrees(2.0*math.acos(min(1.0, max(0.0, dot))))


def near(a, b, meters, degrees):
    return distance(a, b) <= meters and angle(a[3:7], b[3:7]) <= degrees


def waypoints(start, end, count=8):
    first = [float(v) for v in start[3:7]]
    last = [float(v) for v in end[3:7]]
    dot = sum(first[i]*last[i] for i in range(4))
    if dot < 0.0:
        last = [-v for v in last]
        dot = -dot
    theta = math.acos(min(1.0, max(-1.0, dot)))
    rows = []
    for index in range(1, count+1):
        u = index/count
        if theta < 0.00001:
            q = [(1-u)*first[i]+u*last[i] for i in range(4)]
            norm = math.sqrt(sum(v*v for v in q))
            q = [v/norm for v in q]
        else:
            q = [(math.sin((1-u)*theta)*first[i]+math.sin(u*theta)*last[i])/math.sin(theta)
                 for i in range(4)]
        rows.append([(1-u)*float(start[i])+u*float(end[i]) for i in range(3)] + q)
    return rows


def contact_completed(skill_result):
    if not skill_result.ok or skill_result.error is not None or skill_result.verification is None:
        return False
    details = skill_result.verification.details
    if details.get("path_completed") is not True or details.get("held") != "yes":
        return False
    if skill_result.execution is None or skill_result.execution.stopped_on_guard:
        return False
    for error_key, limit_key in (("position_error_m", "position_tolerance_m"),
                                 ("orientation_error_deg", "orientation_tolerance_deg")):
        error, limit = details.get(error_key), details.get(limit_key)
        if error is None or limit is None or not math.isfinite(float(error)) or float(error) > float(limit):
            return False
    return True


def scene_object(observation, object_id):
    geometry = observation.scene_geometry
    if geometry is None:
        return None
    for item in geometry.get("objects", []):
        if item.get("id") == object_id:
            return item
    return None


def part(observation, object_id, part_id):
    item = scene_object(observation, object_id)
    if item is not None:
        for piece in item.get("parts", []):
            if piece.get("id") == part_id:
                return piece
    return None


def estimate(observation, object_id):
    for item in ctx.locate_objects(observation):
        if item.segment_id == object_id:
            return item
    return None


def bounds_z(piece):
    row, size = piece["pose"], piece["size"]
    half = sum(abs(rotate(row[3:7], axis)[2])*float(size[i])
               for i, axis in enumerate(([1,0,0], [0,1,0], [0,0,1])))
    return float(row[2])-half, float(row[2])+half


def grip_transform(observation):
    hammer = scene_object(observation, 84)
    if hammer is None:
        return None
    return relative(pose_row(observation.robot_state.palm_poses["right"]), hammer["pose"])


def retained(observation):
    held = ctx.estimate_in_hand(observation, arm="right")
    return held.ok and held.estimate is not None and held.estimate.point_count > 0


def nail_measurement(observation):
    board = part(observation, 85, 266)
    head = part(observation, 85, 283)
    shank = part(observation, 85, 280)
    if board is None or head is None or shank is None:
        return {"extracted": None, "head_rise_m": None, "shank_clearance_m": None,
                "shank_bore_clearance_xy_m": None}
    board_top = bounds_z(board)[1]
    axis = rotate(head["pose"][3:7], [0,0,1])
    head_half = float(head["size"][0])*math.sqrt(max(0.0, 1.0-axis[2]**2)) + float(head["size"][1])*abs(axis[2])
    head_bottom = float(head["pose"][2])-head_half
    clearance = bounds_z(shank)[0]-board_top
    rise = head_bottom-PLAN["nail_head_underside_z"]
    horizontal_radius = 0.0
    for index, local_axis in enumerate(([1,0,0], [0,1,0], [0,0,1])):
        world_axis = rotate(shank["pose"][3:7], local_axis)
        horizontal_radius += math.sqrt(world_axis[0]**2+world_axis[1]**2)*float(shank["size"][index])
    bore_distance = math.sqrt(sum((float(shank["pose"][i])-PLAN["nail_xy"][i])**2 for i in range(2)))
    return {"extracted": bool(clearance > .0015 and rise >= .009),
            "head_rise_m": float(rise), "shank_clearance_m": float(clearance),
            "shank_bore_clearance_xy_m": float(bore_distance-horizontal_radius-.002)}


def run():
    log = []
    reference = PLAN["reference"]
    observation = ctx.get_observation()
    effect = {"extracted": None, "after_rock": None, "after_clearance": None,
              "after_release": None, "hammer_set_down": False, "release_verified": False}
    def finish(status, stage):
        return {"status": status, "stage": stage, "task": "daily50_t04_pull_nail",
                "task_effect": effect, "log": log, "ordinary_F": None,
                "ordinary_F_scope": "not_applicable", "S0_F": None,
                "S0_F_scope": "held_entry_unknown", "reference_keypoints_sha256": PLAN["reference_keypoints_sha256"],
                "rehearsal": False, "attempt": "t04_first_development"}
    def step(skill_result, label, require_verification=True):
        verification = skill_result.verification
        verified = verification is not None and verification.passed is True
        log.append({"stage": label, "ok": bool(skill_result.ok), "verified": verified,
                    "verification_passed": verification.passed if verification is not None else None})
        if skill_result.error is not None:
            log[-1]["error_code"] = skill_result.error.code
            log[-1]["error_message"] = skill_result.error.message
        obs = skill_result.execution.final_observation if skill_result.execution is not None else None
        if obs is None:
            obs = ctx.get_observation()
        return obs, bool(skill_result.ok) and (verified or not require_verification)
    if observation.tick != 0 or observation.scene_geometry is None:
        return finish("stopped", "fresh_tick_zero_required")
    if observation.scene_geometry.get("source") != "simulator_ground_truth":
        return finish("stopped", "perception_provenance_unknown")
    hammer = estimate(observation, 84)
    support = estimate(observation, 82)
    board = part(observation, 85, 266)
    head = part(observation, 85, 283)
    shank = part(observation, 85, 280)
    hammer_geometry = scene_object(observation, 84)
    initial_supports = [scene_object(observation, 82), scene_object(observation, 83)]
    if any(item is None for item in initial_supports):
        return finish("stopped", "rest_support_geometry_missing")
    support_poses = [[float(v) for v in item["pose"]] for item in initial_supports]
    support_region_center = [(support_poses[0][i]+support_poses[1][i])/2 for i in range(2)] + [PLAN["rest_support_top_z"]]
    if hammer is None or support is None or board is None or head is None or shank is None or hammer_geometry is None:
        return finish("stopped", "required_geometry_missing")
    if any(abs(float(hammer.center[i])-support_region_center[i])+float(hammer.size[i])/2 > .15 for i in range(2)):
        return finish("stopped", "rest_shape_outside_observed_support_region")
    if not near(hammer_geometry["pose"], PLAN["snapshot_hammer_pose"], .002, 2.0):
        return finish("stopped", "initial_hammer_geometry_changed")
    board_top = bounds_z(board)[1]
    head_bottom = float(head["pose"][2]) - float(head["size"][1])
    if distance(head["pose"], [PLAN["nail_xy"][0], PLAN["nail_xy"][1], .9377416236972609]) > .001:
        return finish("stopped", "initial_nail_geometry_changed")
    if abs(board_top-PLAN["board_top_z"]) > .001 or head_bottom-board_top-PLAN["claw_toe_upper_clearance_m"] < .0005:
        return finish("stopped", "claw_clearance_insufficient")
    nominal_entry_palm = reference["palm_poses"][0]
    nominal_exit_palm = reference["palm_poses"][-1]
    nominal_exit_object = reference["thing_poses"][-1]
    expected_exit_relative = relative(nominal_exit_palm, nominal_exit_object)
    hover_palm = compose(PLAN["contact_object_poses"][0], inverse(expected_exit_relative))
    last_rock_palm = compose(PLAN["contact_object_poses"][-1], inverse(expected_exit_relative))
    rest_high = [float(v) for v in PLAN["rest_object_pose"]]
    rest_high[2] += .14
    rest_high_palm = compose(rest_high, inverse(expected_exit_relative))
    start_lifted = [float(v) for v in PLAN["nominal_palm_pose"]]
    start_lifted[2] += .14
    staging = waypoints(start_lifted, nominal_entry_palm)
    nominal_after_rock_lift = [float(v) for v in last_rock_palm]
    nominal_after_rock_lift[2] += .06
    nominal_return = waypoints(nominal_after_rock_lift, rest_high_palm)
    # Resolve the documented contact tool before motion; no fallback or replacement.
    contact_tool = ctx.tool_contact_path
    # These are checks of one plan, never candidate selection or native rollouts.
    entry_ik = ctx.solve_ik(observation, pose(nominal_entry_palm), arm="right", hand="close")
    if not entry_ik.ok or entry_ik.joint_positions is None:
        return finish("stopped", "expected_entry_ik")
    for target in staging + [hover_palm, last_rock_palm] + nominal_return:
        checked = ctx.solve_ik(observation, pose(target), arm="right", hand="close")
        if not checked.ok or checked.joint_positions is None:
            return finish("stopped", "ordinary_endpoint_ik")
    paired = ctx.paired_keypoints(reference["instruction"], reference["times_s"],
        reference["palm_poses"], reference["thing_poses"], reference["finger_reference"],
        object_frame="world", mode="object")
    loader = PLAN["loader"]
    prepared = ctx.prepare_inhand_interval(observation, paired, hammer,
        expected_arm_joints=entry_ik.joint_positions, interval_id="t04_claw_roll35_once",
        recipe_path=loader["recipe_path"], clip_id=loader["clip_id"],
        mesh_sha256=loader["mesh_sha256"], object_class=loader["object_class"],
        position_tolerance_m=.02, rotation_tolerance_deg=15.0,
        joint_tolerance_rad=.15, speed_limit_m_s=.08, spin_limit_rad_s=.5,
        transition_ticks=10, history_ticks=8)
    log.append({"stage": "prepare", "ok": bool(prepared.ok), "receipt": prepared.diagnostics})
    if not prepared.ok:
        return finish("stopped", "prepare_failed_before_motion")
    region = Pose(position=PLAN["grasp_center"], quaternion_wxyz=[1,0,0,0], frame="world")
    observation, ok = step(ctx.grasp_scripted(observation, region, arm="right",
        approach=[0,0,-1], preshape="cup", closure="close", squeeze=1.0,
        close_ticks=60, lift_m=.14, size_m=PLAN["grasp_size_world"],
        palm_yaw_deg=PLAN["grasp_yaw_deg"], palm_gap_m=PLAN["grasp_gap_m"],
        held_object=hammer), "grasp_full_hammer_by_handle")
    if not ok or not retained(observation):
        return finish("stopped", "grasp_unverified")
    if not near(pose_row(observation.robot_state.palm_poses["right"]), start_lifted, .02, 5.0):
        return finish("stopped", "ordinary_grasp_endpoint_changed")
    for index, target in enumerate(staging):
        observation, ok = step(ctx.move_to_pose(observation, pose(target), arm="right",
            hand=HandCommand("hold"), tolerance_m=.008), "stage_"+str(index+1))
        if not ok:
            return finish("stopped", "staging_failed")
    observation, ok = step(ctx.hold(observation, duration_s=.6, arm="right"), "entry_settle")
    current_object = scene_object(observation, 84)
    if not ok or current_object is None or not retained(observation):
        return finish("stopped", "entry_retention_unknown")
    if not near(current_object["pose"], reference["thing_poses"][0], .02, 15.0):
        return finish("stopped", "observed_entry_rejected")
    actual_entry_relative = grip_transform(observation)
    observation, ok = step(ctx.execute_inhand_interval(observation,
        interval_id="t04_claw_roll35_once"), "inhand_roll_once")
    if not ok or not retained(observation):
        return finish("stopped", "inhand_completion_unverified")
    actual_exit_relative = grip_transform(observation)
    if actual_entry_relative is None or actual_exit_relative is None:
        return finish("stopped", "relative_grasp_unknown")
    turn = mul(inv(actual_entry_relative[3:7]), actual_exit_relative[3:7])
    signed_turn = math.degrees(2.0*math.atan2(float(turn[3]), float(turn[0])))
    if signed_turn > 180.0:
        signed_turn -= 360.0
    if signed_turn < -180.0:
        signed_turn += 360.0
    swing = math.degrees(2.0*math.asin(min(1.0, math.sqrt(turn[1]**2+turn[2]**2))))
    log.append({"stage": "observed_turn", "signed_degrees": signed_turn, "swing_degrees": swing})
    if signed_turn < 20.0 or signed_turn > 50.0 or swing > 15.0:
        return finish("stopped", "inhand_turn_not_observed")
    if not near(actual_exit_relative, expected_exit_relative, .02, 15.0):
        return finish("stopped", "ordinary_exit_geometry_rejected")
    # One declared observed tool/palm transform converts frozen object targets; no S0 regeneration.
    tool_to_palm = inverse(actual_exit_relative)
    contact_palms = [pose(compose(row, tool_to_palm)) for row in PLAN["contact_object_poses"]]
    observation, ok = step(ctx.move_to_pose(observation, contact_palms[0], arm="right",
        hand=HandCommand("hold"), tolerance_m=.0025), "claw_hover")
    if not ok or not retained(observation):
        return finish("stopped", "contact_hover_unverified")
    current_hammer = scene_object(observation, 84)
    if current_hammer is None or not near(current_hammer["pose"], PLAN["contact_object_poses"][0], .003, 1.0):
        return finish("stopped", "contact_alignment_rejected")
    # The fixed 26-pose work path is split only for the API's sixteen-pose limit.
    for index, endpoints in enumerate(((0,16), (16,26))):
        surface = estimate(observation, 85)
        if surface is None:
            return finish("stopped", "contact_surface_unobserved")
        contact_result = ctx.tool_contact_path(observation, contact_palms[endpoints[0]:endpoints[1]],
            surface, arm="right", speed_m_s=.02, guard_threshold=.20)
        observation, ok = step(contact_result, "claw_contact_"+str(index+1), require_verification=False)
        if not ok or not contact_completed(contact_result):
            return finish("stopped", "contact_path_or_grip_unverified")
        log[-1]["contact_evidence"] = contact_result.verification.details
        measured_relative = grip_transform(observation)
        measured_hammer = scene_object(observation, 84)
        if measured_relative is None or not near(measured_relative, actual_exit_relative, .008, 8.0):
            return finish("stopped", "tool_slip_after_contact")
        if measured_hammer is None or not near(measured_hammer["pose"],
                PLAN["contact_object_poses"][endpoints[1]-1], .006, 3.0):
            return finish("stopped", "contact_terminal_geometry_rejected")
    effect["after_rock"] = nail_measurement(observation)
    observation, ok = step(ctx.lift(observation, height_m=.06, arm="right"), "clear_board")
    if not ok or not retained(observation):
        return finish("stopped", "clearance_or_retention_unverified")
    effect["after_clearance"] = nail_measurement(observation)
    measured_relative = grip_transform(observation)
    if measured_relative is None or not near(measured_relative, actual_exit_relative, .008, 8.0):
        return finish("stopped", "tool_slip_before_return")
    expected_cleared_object = [float(v) for v in PLAN["contact_object_poses"][-1]]
    expected_cleared_object[2] += .06
    cleared = scene_object(observation, 84)
    if cleared is None or not near(cleared["pose"], expected_cleared_object, .015, 5.0):
        return finish("stopped", "cleared_tool_geometry_rejected")
    for index, ids in enumerate(((82,245), (83,248))):
        current_support = scene_object(observation, ids[0])
        current_surface = part(observation, ids[0], ids[1])
        if current_support is None or current_surface is None:
            return finish("stopped", "rest_support_unobserved")
        if not near(current_support["pose"], support_poses[index], .003, 2.0):
            return finish("stopped", "rest_support_moved")
        if abs(bounds_z(current_surface)[1]-PLAN["rest_support_top_z"]) > .003:
            return finish("stopped", "rest_support_height_changed")
    return_target = compose(rest_high, tool_to_palm)
    return_start = pose_row(observation.robot_state.palm_poses["right"])
    # A bounded observed start feeds the same eight-waypoint transfer to the frozen rest pose.
    for index, target in enumerate(waypoints(return_start, return_target)):
        observation, ok = step(ctx.move_to_pose(observation, pose(target), arm="right",
            hand=HandCommand("hold"), tolerance_m=.008), "return_"+str(index+1))
        if not ok:
            return finish("stopped", "return_motion_failed")
    current_hammer = scene_object(observation, 84)
    support = estimate(observation, 82)
    if support is None or current_hammer is None or not near(current_hammer["pose"], rest_high, .012, 3.0):
        return finish("stopped", "setdown_entry_unverified")
    rest_at = Pose(position=PLAN["rest_box_center"],
        quaternion_wxyz=PLAN["rest_object_pose"][3:7], frame="world")
    support_region = Pose(position=support_region_center, quaternion_wxyz=[1,0,0,0], frame="world")
    observation, ok = step(ctx.set_down(observation, rest_at, arm="right",
        approach_height_m=.025, release=False, onto=support_region, press_m=0.0,
        guard_threshold=.20, aim="object"), "set_down_on_original_supports")
    placed = scene_object(observation, 84)
    if not ok or placed is None or not near(placed["pose"], PLAN["rest_object_pose"], .012, 5.0):
        return finish("stopped", "support_or_placement_unverified")
    effect["hammer_set_down"] = True
    observation, ok = step(ctx.release_in_place(observation, arm="right",
        open_ticks=50, back_m=.03, rise_m=.10, look=True), "release_hammer")
    released = scene_object(observation, 84)
    if not ok or released is None or not near(released["pose"], PLAN["rest_object_pose"], .02, 8.0):
        return finish("stopped", "released_placement_unverified")
    effect["release_verified"] = True
    effect["after_release"] = nail_measurement(observation)
    final_nail = effect["after_release"]
    earlier_extraction = effect["after_rock"]["extracted"] is True or effect["after_clearance"]["extracted"] is True
    if final_nail["extracted"] is None:
        effect["extracted"] = None
    else:
        effect["extracted"] = earlier_extraction and (final_nail["extracted"] is True or
            final_nail["shank_bore_clearance_xy_m"] > .003)
    if effect["extracted"] is True:
        return finish("completed", "nail_out_and_hammer_set_down")
    return finish("effect_unconfirmed", "hammer_set_down_nail_effect_unconfirmed")


result = run()
