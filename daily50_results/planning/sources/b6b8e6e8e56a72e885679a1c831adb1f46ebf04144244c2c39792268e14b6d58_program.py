import math

INTERVAL_ID = 't05_head_first_v1'
INITIAL_TARGET = [-0.3696833743943396, -0.47055578067588816, 0.924425979238868, 0.5035202559095568, -0.49645635378216074, -0.503509595241052, -0.49646402505951054]
BOARD_POSE = [-0.260006, -0.0557103, 0.89, 0.8660253028382761, 0.0, 0.0, -0.5000001748438417]
SHELF_POSE = [-0.260006, -0.0557103, 0.89, 0.8660254028383291, 0.0, 0.0, -0.5000000016387101]
GRASP_CENTER = [-0.37024773924103016, -0.43055976222678605, 0.9244267133420292]
SUPPORT_LOCAL = [[0, -0.032, 0.18222028351427594], [0, 0.032, 0.18151366010051034]]
PREINSERT = [-0.20900016720904574, -0.24565514731442759, 1.0899892920539, 0.8660253028382761, 0.0, 0.0, -0.5000001748438417]
INSERTED = [-0.2715001234980776, -0.13740194660484534, 1.0899892920539, 0.8660253028382761, 0.0, 0.0, -0.5000001748438417]
SEATED = [-0.2715001234980776, -0.13740194660484534, 1.0700863398994898, 0.8660253028382761, 0.0, 0.0, -0.5000001748438417]
NOMINAL_PALMS = {'s0_expected_entry': [-0.1790002406434721, -0.4275205245065258, 1.129, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], 's0_expected_exit': [-0.13150019518406528, -0.37988910105239315, 1.1789892920539, 0.35355339059327384, -0.6123724356957945, 0.3535533905932738, 0.6123724356957946], 'preinsert': [-0.17150016720904573, -0.3106070525982605, 1.1789892920539, 0.35355339059327384, -0.6123724356957945, 0.3535533905932738, 0.6123724356957946], 'inserted': [-0.2340001234980776, -0.20235385188867827, 1.1789892920539, 0.35355339059327384, -0.6123724356957945, 0.3535533905932738, 0.6123724356957946], 'seated': [-0.2340001234980776, -0.20235385188867827, 1.1590863398994897, 0.35355339059327384, -0.6123724356957945, 0.3535533905932738, 0.6123724356957946]}
KEY_TIMES = [0, 0.6, 1.6, 2.6, 3.6, 4.6, 5.6, 6.6, 7.2]
PALM_KEYS = [[-0.1790002406434721, -0.4275205245065258, 1.129, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.1790002406434721, -0.4275205245065258, 1.129, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.18531051295918077, -0.4344081471329567, 1.13733154867565, 0.6963642403200191, -0.12278780396897283, 0.696364240320019, 0.12278780396897286], [-0.18312022539092654, -0.4382018189870277, 1.1456630973513, 0.6644630243886749, -0.24184476264797525, 0.6644630243886748, 0.24184476264797528], [-0.1740002179137687, -0.43618076542137585, 1.1539946460269501, 0.6123724356957946, -0.35355339059327373, 0.6123724356957945, 0.3535533905932738], [-0.160357156995554, -0.42632555349046436, 1.1623261947026, 0.541675220419702, -0.4545194776720436, 0.541675220419702, 0.45451947767204376], [-0.14514325610227996, -0.4075616653674701, 1.17065774337825, 0.4545194776720438, -0.5416752204197018, 0.45451947767204365, 0.541675220419702], [-0.13150019518406528, -0.37988910105239315, 1.1789892920539, 0.35355339059327384, -0.6123724356957945, 0.3535533905932738, 0.6123724356957946], [-0.13150019518406528, -0.37988910105239315, 1.1789892920539, 0.35355339059327384, -0.6123724356957945, 0.3535533905932738, 0.6123724356957946]]
OBJECT_KEYS = [[-0.10343587579678154, -0.46751654295562783, 1.079999265896839, 0.5035202559095568, -0.49645635378216074, -0.503509595241052, -0.4964640250595106], [-0.10343587579678154, -0.46751654295562783, 1.079999265896839, 0.5035202559095568, -0.49645635378216074, -0.503509595241052, -0.4964640250595106], [-0.11199757453002576, -0.44733359150778673, 1.0781445136087968, 0.5959515347347469, -0.4286054089629444, -0.4346946802895613, -0.521708449790651], [-0.12144217733992331, -0.42449172434034044, 1.0768648036329134, 0.6773457520911522, -0.352816663888405, -0.35782919137882224, -0.5372907998504228], [-0.1318720848643139, -0.39929164049206467, 1.0768688439361578, 0.7461954817405528, -0.2704937310828426, -0.2743366823995274, -0.5429224890947959], [-0.1433170440620164, -0.372207927460067, 1.0787706822455252, 0.8012256221789518, -0.18316123665544282, -0.185763440088228, -0.5384992182699879], [-0.15573195475331733, -0.34385406641373245, 1.0830444278454603, 0.8414170115999705, -0.0924365841248432, -0.09374984669566269, -0.5241029066414776], [-0.16900019518406528, -0.3149371957685602, 1.0899892920539, 0.8660253028382761, 0.0, 0.0, -0.5000001748438417], [-0.16900019518406528, -0.3149371957685602, 1.0899892920539, 0.8660253028382761, 0.0, 0.0, -0.5000001748438417]]
FINGER_KEYS = [[1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8]]
INSTRUCTION = 'Retain the observed hammer handle grasp. Settle for 0.6 s, then turn the hammer head upward relative to the palm while the wrist moves toward the open front staging point and turns its fingers toward the board. Keep the declared handle point in the fingers, preserve support from the other fingers, and finish with the handle down and the head spanning the two hook prongs. Settle the last 0.6 s. This is an object-mode held reorientation; do not release or acquire a new grasp.'
KEYPOINT_SHA256 = 'fd4e8e2464a88158c383898928ed69caf36209e687e614b1408a4e2dfefb06a0'
RECIPE_PATH = '/home/jimmy/workspace/wuji-rl-gmt/data/recipes_local/hoi_pack_v1/c019.recipe.json'
CLIP_ID = 'local_mocap/capture0925_tools/hammerL_local_mocap/session_002__pick_hammerL__20260925T140702Z__f0-2476'
MESH_SHA256 = 'd85039c20e581ce83c097ddf3a082526cca06e37c56b92994469ce52c9d9bd26'
OBJECT_CLASS = 'hammerL_local_mocap'

TRACE = []

def qmul(a, b):
    w,x,y,z = a
    v,s,t,u = b
    return [w*v-x*s-y*t-z*u, w*s+x*v+y*u-z*t,
            w*t-x*u+y*v+z*s, w*u+x*t-y*s+z*v]

def qinv(q):
    return [q[0],-q[1],-q[2],-q[3]]

def rotate(q, v):
    return qmul(qmul(q, [0,v[0],v[1],v[2]]), qinv(q))[1:]

def compose(a, b):
    p = rotate(a[3:], b[:3])
    return [a[i]+p[i] for i in range(3)] + qmul(a[3:], b[3:])

def inverse(p):
    q = qinv(p[3:])
    return rotate(q, [-p[0],-p[1],-p[2]]) + q

def distance(a, b):
    return math.sqrt(sum((a[i]-b[i])**2 for i in range(3)))

def angle(a, b):
    dot = abs(sum(a[i]*b[i] for i in range(4)))
    return 2*math.degrees(math.acos(min(1.0,dot)))

def near(a, b, position_m, rotation_deg):
    return a is not None and b is not None and distance(a,b) <= position_m and angle(a[3:],b[3:]) <= rotation_deg

def pose(p):
    return Pose(position=p[:3], quaternion_wxyz=p[3:])

def palm_row(observation):
    p = observation.robot_state.palm_poses['right']
    return list(p.position) + list(p.quaternion_wxyz)

def current_object(observation, object_id):
    if observation.scene_geometry is None or observation.scene_geometry.get('source') != 'simulator_ground_truth':
        return None
    for obj in locate_objects(observation):
        if obj.segment_id == object_id and obj.seen.get('source') == 'simulator_ground_truth' and obj.seen.get('tick') == observation.tick:
            return obj
    return None

def object_pose(obj):
    if obj is None or obj.seen.get('pose') is None:
        return None
    return list(obj.seen['pose'])

def note(name, value):
    TRACE.append({'stage':name, 'value':value})
    print({'stage':name, 'value':value})

def stop(stage, reason):
    return {'status':'stopped', 'stage':stage, 'reason':reason, 'task_effect':'unknown',
            'F':None, 'F_scope':'held_entry_unknown', 'ordinary_F_scope':'not_applicable',
            'candidate_count':1, 'retries':0, 'trace':TRACE}

def checked(name, skill, verification=True):
    code = None if skill.error is None else skill.error.code
    message = None if skill.error is None else skill.error.message
    passed = None if skill.verification is None else skill.verification.passed
    note(name, {'ok':skill.ok,'error':code,'message':message,'passed':passed,
                'details':None if skill.verification is None else skill.verification.details})
    if not skill.ok or skill.error is not None or skill.execution is None or not skill.execution.ok or skill.execution.stopped_on_guard:
        return None
    if verification and passed is not True:
        return None
    if skill.execution.final_observation is not None:
        return skill.execution.final_observation
    return get_observation()

def seated_geometry(observation):
    obj = current_object(observation,83)
    board = current_object(observation,84)
    shelf = current_object(observation,87)
    body = object_pose(obj)
    if not near(object_pose(board),BOARD_POSE,.002,.2) or not near(object_pose(shelf),SHELF_POSE,.002,.2):
        return None
    if not near(body,SEATED,.004,2.0):
        return None
    gaps=[]
    for i in range(2):
        point=compose(body,SUPPORT_LOCAL[i]+[1,0,0,0])[:3]
        local=compose(inverse(BOARD_POSE),point+[1,0,0,0])[:3]
        gap=point[2]-1.2516
        if local[0] < .04 or local[0] > .085 or abs(local[1]-[-.0828,-.0188][i]) > .005 or gap < -.002 or gap > .004:
            return None
        gaps.append(gap)
    up=rotate(body[3:],[0,0,1])
    if up[2] < math.cos(math.radians(2.0)):
        return None
    head_top=compose(body,[0,0,.2061060071677452,1,0,0,0])[2]
    butt=compose(body,[0,0,-.05,1,0,0,0])[2]
    if head_top > 1.297 or butt < .90:
        return None
    return {'body_pose':body,'support_gaps_m':gaps,'head_top_z':head_top,'butt_z':butt,
            'support':'inferred_from_geometry','source':'simulator_ground_truth'}

def main():
    obs=get_observation()
    if obs.tick != 0:
        return stop('initial','Preparation requires tick zero; no reset is allowed.')
    target=current_object(obs,83)
    if not near(object_pose(target),INITIAL_TARGET,.002,.2):
        return stop('initial','Fresh whole hammer geometry does not match the frozen observation.')
    if not near(object_pose(current_object(obs,84)),BOARD_POSE,.002,.2) or not near(object_pose(current_object(obs,87)),SHELF_POSE,.002,.2):
        return stop('initial','Shelf or hook geometry is missing or changed.')
    geometry=target.seen.get('geometry')
    if geometry is None or sorted([p['id'] for p in geometry]) != list(range(246,261)):
        return stop('initial','Complete hammer geometry is required; the grasp region is not the tool mesh.')
    expected_arm=None
    for name in ['s0_expected_entry','s0_expected_exit','preinsert','inserted','seated']:
        ik=solve_ik(obs,pose(NOMINAL_PALMS[name]),arm='right',hand='close')
        note('ik_'+name, {'ok':ik.ok,'error':None if ik.error is None else ik.error.code,
                         'message':None if ik.error is None else ik.error.message})
        if not ik.ok or ik.joint_positions is None or len(ik.joint_positions.shape) != 2 or ik.joint_positions.shape[0] == 0 or ik.joint_positions.shape[1] != 7:
            return stop('preflight_'+name,'The single frozen endpoint failed public IK; no alternative is selected.')
        if name == 's0_expected_entry':
            expected_arm=list(ik.joint_positions[0])
    reference=paired_keypoints(INSTRUCTION,KEY_TIMES,PALM_KEYS,OBJECT_KEYS,FINGER_KEYS,object_frame='world',mode='object')
    prepared=prepare_inhand_interval(obs,reference,target,expected_arm_joints=expected_arm,
        interval_id=INTERVAL_ID,recipe_path=RECIPE_PATH,clip_id=CLIP_ID,mesh_sha256=MESH_SHA256,
        object_class=OBJECT_CLASS,position_tolerance_m=.02,rotation_tolerance_deg=12,
        joint_tolerance_rad=.15,speed_limit_m_s=.1,spin_limit_rad_s=1.0,transition_ticks=10,history_ticks=8)
    note('frozen_prepare',{'ok':prepared.ok,'keypoint_sha256':KEYPOINT_SHA256,
         'diagnostics':prepared.diagnostics,'error':None if prepared.error is None else prepared.error.code,
         'message':None if prepared.error is None else prepared.error.message})
    if not prepared.ok or prepared.diagnostics.get('interval_id') != INTERVAL_ID:
        return stop('prepare','The selected S0 interval did not prepare; no motion or replacement reference.')
    obs=checked('grasp_handle',grasp_scripted(obs,pose(GRASP_CENTER+[1,0,0,0]),arm='right',
        approach=[0,0,-1],preshape='cup',closure='close',squeeze=1.0,close_ticks=40,lift_m=.08,
        size_m=[.037,.055,.028],palm_yaw_deg=0,palm_gap_m=.035,held_object=target))
    if obs is None:
        return stop('grasp_handle','Required capture, support separation or grip-load evidence failed.')
    obs=checked('carry_to_entry',move_to_pose(obs,pose(NOMINAL_PALMS['s0_expected_entry']),arm='right',tolerance_m=.005))
    if obs is None:
        return stop('carry_to_entry','Checked carry did not arrive with required verification.')
    obs=checked('entry_hold',hold(obs,duration_s=.6,arm='right'))
    if obs is None:
        return stop('entry_hold','Stable retained grip is unknown.')
    entry_body=object_pose(current_object(obs,83))
    if not near(entry_body,OBJECT_KEYS[0],.02,12) or not near(palm_row(obs),PALM_KEYS[0],.01,5):
        return stop('entry_gate','Measured grasp does not match the same frozen conditional entry; no reanchor or retry.')
    actual_arm=obs.robot_state.arm_joint_positions['right']
    if max(abs(actual_arm[i]-expected_arm[i]) for i in range(7)) > .15:
        return stop('entry_gate','Measured arm branch does not match the frozen entry branch.')
    inhand=estimate_in_hand(obs,arm='right')
    if not inhand.ok or inhand.estimate is None or inhand.estimate.point_count <= 0:
        return stop('entry_gate','Observed in-hand geometry is missing.')
    entry_relative=compose(inverse(palm_row(obs)),entry_body)
    note('observed_entry',{'body_pose':entry_body,'palm_pose':palm_row(obs),'object_to_palm':entry_relative,
                          'F':None,'F_scope':'held_entry_unknown'})
    obs=checked('s0_head_first',execute_inhand_interval(obs,interval_id=INTERVAL_ID))
    if obs is None:
        return stop('s0_head_first','S0 tracking, retained grasp or controller exit failed or is unknown.')
    obs=checked('ordinary_exit_hold',hold(obs,duration_s=.4,arm='right'))
    if obs is None:
        return stop('ordinary_exit_hold','Ordinary controller did not verify the retained terminal grasp.')
    body=object_pose(current_object(obs,83))
    if body is None:
        return stop('align','The held hammer identity or pose is unobserved.')
    relative=compose(inverse(palm_row(obs)),body)
    correction=compose(PREINSERT,inverse(relative))
    if not near(correction,NOMINAL_PALMS['preinsert'],.02,5):
        return stop('align','The single ordinary alignment correction exceeds 20 mm or 5 degrees.')
    note('measured_inhand_turn',{'entry_object_to_palm':entry_relative,'exit_object_to_palm':relative,
                               'relative_turn_deg':angle(entry_relative[3:],relative[3:])})
    obs=checked('align_preinsert',move_to_pose(obs,pose(correction),arm='right',tolerance_m=.002))
    if obs is None or not near(object_pose(current_object(obs,83)),PREINSERT,.002,.5):
        return stop('align_preinsert','One alignment pass did not reach 2 mm / 0.5 degree insertion tolerance.')
    surface=current_object(obs,84)
    if not near(object_pose(surface),BOARD_POSE,.002,.2) or not near(object_pose(current_object(obs,87)),SHELF_POSE,.002,.2):
        return stop('insert','Fresh declared hook surface or shelf geometry is missing or changed.')
    path=[pose(compose(INSERTED,inverse(relative))),pose(compose(SEATED,inverse(relative)))]
    contact=tool_contact_path(obs,path,surface,arm='right',speed_m_s=.02,guard_threshold=.25)
    obs=checked('insert_and_lower',contact,verification=False)
    details=None if contact.verification is None else contact.verification.details
    if obs is None or details is None or details.get('path_completed') is not True or details.get('held') != 'yes' or details.get('guards') != 0:
        return stop('insert_and_lower','Path completion, retention or guard-free execution is unknown/failed.')
    pe=details.get('position_error_m'); re=details.get('orientation_error_deg')
    if pe is None or re is None or pe > .0025 or re > .5:
        return stop('insert_and_lower','Measured contact-path arrival exceeds the frozen tolerance.')
    seat0=seated_geometry(obs)
    if seat0 is None:
        return stop('seat','Measured support overlap, gaps, handle direction or clearance do not support release.')
    stamp=obs.timestamp_s
    obs=checked('seat_hold',hold(obs,duration_s=.6,arm='right'))
    if obs is None:
        return stop('seat_hold','Retained grip became unknown before release.')
    seat1=seated_geometry(obs)
    if seat1 is None or obs.timestamp_s-stamp < .5 or not near(seat1['body_pose'],seat0['body_pose'],.002,1):
        return stop('seat_hold','Geometric seating did not remain stable for the declared interval.')
    note('prerelease_support',seat1)
    obs=checked('release',release_in_place(obs,arm='right',open_ticks=50,back_m=.06,rise_m=0.0,look=True))
    if obs is None:
        return stop('release','Release/empty-hand verification failed or is unknown.')
    released0=seated_geometry(obs)
    if released0 is None:
        return stop('postrelease','The hammer was not observed seated after opening and withdrawal.')
    stamp=obs.timestamp_s
    wait=hold(obs,duration_s=1.0,arm='right')
    note('postrelease_settle',{'error':None if wait.error is None else wait.error.code,
                             'execution_ok':None if wait.execution is None else wait.execution.ok})
    if wait.error is not None or wait.execution is None or not wait.execution.ok or wait.execution.stopped_on_guard:
        return stop('postrelease_settle','The fixed empty-hand settling observation could not complete.')
    obs=wait.execution.final_observation if wait.execution.final_observation is not None else get_observation()
    released1=seated_geometry(obs)
    if released1 is None or obs.timestamp_s-stamp < .9 or not near(released1['body_pose'],released0['body_pose'],.002,1):
        return stop('postrelease_settle','Postrelease supported placement was not observed stable.')
    note('observed_task_effect',released1)
    return {'status':'completed_observed','task_effect':'released_hammer_stable_at_geometric_hook_seat',
            'support_basis':'current_geometry_and_postrelease_stability','judge_verdict':'not_observed',
            'F':None,'F_scope':'held_entry_unknown','ordinary_F_scope':'not_applicable',
            'candidate_count':1,'retries':0,'trace':TRACE}

result=main()
