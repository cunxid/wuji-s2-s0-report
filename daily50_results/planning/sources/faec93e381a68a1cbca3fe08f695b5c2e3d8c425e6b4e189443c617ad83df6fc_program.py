import math

def qmul(a, b):
    w,x,y,z = a
    v,i,j,k = b
    return [w*v-x*i-y*j-z*k, w*i+x*v+y*k-z*j, w*j-x*k+y*v+z*i, w*k+x*j-y*i+z*v]

def slerp(a, b, u):
    dot = sum(a[i]*b[i] for i in range(4))
    if dot < 0.0:
        b = [-v for v in b]
        dot = -dot
    dot = max(-1.0, min(1.0, dot))
    if dot > 0.9995:
        q = [a[i] + u*(b[i]-a[i]) for i in range(4)]
        norm = math.sqrt(sum(v*v for v in q))
        return [v/norm for v in q]
    theta = math.acos(dot)
    scale = math.sin(theta)
    return [(math.sin((1.0-u)*theta)*a[i] + math.sin(u*theta)*b[i])/scale for i in range(4)]

def densify(times, palms, things, fingers):
    count = int(round(times[-1]*50.0)) + 1
    assert count <= 3000
    output = [[], [], [], []]
    segment = 0
    for tick in range(count):
        t = float(tick)/50.0
        while segment < len(times)-2 and t > times[segment+1]:
            segment += 1
        u = (t-times[segment])/(times[segment+1]-times[segment])
        u = min(1.0, max(0.0, u))
        u = u*u*(3.0-2.0*u)
        output[0].append(t)
        for column, poses in [(1,palms),(2,things)]:
            a,b = poses[segment], poses[segment+1]
            output[column].append([a[i]+u*(b[i]-a[i]) for i in range(3)] + slerp(a[3:],b[3:],u))
        output[3].append([fingers[segment][i]+u*(fingers[segment+1][i]-fingers[segment][i]) for i in range(20)])
    return output

ENTRY_JOINTS = [-0.09693040540838457, -0.1109309331069655, -0.2816842252338275, -2.029215528754561, 0.03643923800733546, 0.5647259040087986, -0.3965574685279305]
INITIAL_ROOT = [-0.26999965540932913, -0.3700013199275593, 0.9399984853315125, 0.24192229821732517, 6.542048232066223e-06, -1.2002689530198386e-05, 0.9702956257957597]
SEGMENTS = [{'interval_id': 't36_repair1_roll_to_elevated_front', 'instruction': 'Retain the flask and roll it in the fingers while moving around the free negative-Y side of the shelf. Finish with flask axis80degrees from upright, elevated outside the shelf front.', 'times_s': [0.0, 1.0, 6.0, 12.0, 14.0], 'palm_poses': [[-0.3529993, -0.3700026, 1.2249999999999999, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.3529993, -0.3700026, 1.2249999999999999, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.51, -0.42, 1.145, 0.737277336810124, 0.0, 0.6755902076156602, 0.0], [-0.7180339867962459, -0.485, 1.14, 0.766044443118978, 0.0, 0.6427876096865393, 0.0], [-0.7180339867962459, -0.485, 1.14, 0.766044443118978, 0.0, 0.6427876096865393, 0.0]], 'thing_poses': [[-0.26999965540932913, -0.3700013199275593, 1.0399984853315125, 0.24192229821732517, 6.542048232066223e-06, -1.2002689530198386e-05, 0.9702956257957597], [-0.26999965540932913, -0.3700013199275593, 1.0399984853315125, 0.24192229821732517, 6.542048232066223e-06, -1.2002689530198386e-05, 0.9702956257957597], [-0.4341666184208622, -0.40249999999999997, 1.0178231462162584, 0.23072900585218195, 0.2917797611727045, 0.07273599093489243, 0.9253854183264306], [-0.6777211629518312, -0.45, 1.101414040977459, 0.1853309473960671, 0.6236990174942559, 0.15549546120737148, 0.7432853671759475], [-0.6777211629518312, -0.45, 1.101414040977459, 0.1853309473960671, 0.6236990174942559, 0.15549546120737148, 0.7432853671759475]], 'finger_reference': [[1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8]], 'mode': 'object', 'object_frame': 'world'}, {'interval_id': 't36_repair1_insert_pour_withdraw', 'instruction': 'Guide the mouth under the shelf and above the mug, then coordinate19degrees of wrist tilt with20degrees of object tilt for a further1degree finger-relative roll. Hold four seconds for transfer; reverse and withdraw to the identical elevated entry.', 'times_s': [0.0, 1.0, 9.0, 13.0, 15.0, 19.0, 21.0, 25.0, 33.0, 34.0], 'palm_poses': [[-0.7180339867962459, -0.485, 1.14, 0.766044443118978, 0.0, 0.6427876096865393, 0.0], [-0.7180339867962459, -0.485, 1.14, 0.766044443118978, 0.0, 0.6427876096865393, 0.0], [-0.7180339867962459, -0.1495, 1.010538732372501, 0.766044443118978, 0.0, 0.6427876096865393, 0.0], [-0.606389533711753, -0.14950000000000002, 1.0422739840915227, 0.7101853756232854, 0.0, 0.7040147244559684, 0.0], [-0.5784193566438067, -0.14950000000000002, 1.0707948536918133, 0.6494480483301837, 0.0, 0.7604059656000309, 0.0], [-0.5784193566438067, -0.14950000000000002, 1.0707948536918133, 0.6494480483301837, 0.0, 0.7604059656000309, 0.0], [-0.606389533711753, -0.14950000000000002, 1.0422739840915227, 0.7101853756232854, 0.0, 0.7040147244559684, 0.0], [-0.7180339867962459, -0.1495, 1.010538732372501, 0.766044443118978, 0.0, 0.6427876096865393, 0.0], [-0.7180339867962459, -0.485, 1.14, 0.766044443118978, 0.0, 0.6427876096865393, 0.0], [-0.7180339867962459, -0.485, 1.14, 0.766044443118978, 0.0, 0.6427876096865393, 0.0]], 'thing_poses': [[-0.6777211629518312, -0.45, 1.101414040977459, 0.1853309473960671, 0.6236990174942559, 0.15549546120737148, 0.7432853671759475], [-0.6777211629518312, -0.45, 1.101414040977459, 0.1853309473960671, 0.6236990174942559, 0.15549546120737148, 0.7432853671759475], [-0.6777211629518312, -0.1145, 0.9719527733499604, 0.1853309473960671, 0.6236990174942559, 0.15549546120737148, 0.7432853671759475], [-0.573, -0.1145, 0.998, 0.17107338477286413, 0.6861072426824941, 0.17105641040654557, 0.6860979908291588], [-0.5527211629518312, -0.1145, 1.0220472266500396, 0.15551385039460566, 0.7432937774710385, 0.18531551703584126, 0.6236889944948665], [-0.5527211629518312, -0.1145, 1.0220472266500396, 0.15551385039460566, 0.7432937774710385, 0.18531551703584126, 0.6236889944948665], [-0.573, -0.1145, 0.998, 0.17107338477286413, 0.6861072426824941, 0.17105641040654557, 0.6860979908291588], [-0.6777211629518312, -0.1145, 0.9719527733499604, 0.1853309473960671, 0.6236990174942559, 0.15549546120737148, 0.7432853671759475], [-0.6777211629518312, -0.45, 1.101414040977459, 0.1853309473960671, 0.6236990174942559, 0.15549546120737148, 0.7432853671759475], [-0.6777211629518312, -0.45, 1.101414040977459, 0.1853309473960671, 0.6236990174942559, 0.15549546120737148, 0.7432853671759475]], 'finger_reference': [[1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8]], 'mode': 'object', 'object_frame': 'world'}, {'interval_id': 't36_repair1_return_upright', 'instruction': 'Maintain the flask grasp and reverse the finger-relative roll while returning around the same free side to the original upright lifted pose.', 'times_s': [0.0, 1.0, 7.0, 12.0, 13.0], 'palm_poses': [[-0.7180339867962459, -0.485, 1.14, 0.766044443118978, 0.0, 0.6427876096865393, 0.0], [-0.7180339867962459, -0.485, 1.14, 0.766044443118978, 0.0, 0.6427876096865393, 0.0], [-0.51, -0.42, 1.145, 0.737277336810124, 0.0, 0.6755902076156602, 0.0], [-0.3529993, -0.3700026, 1.2249999999999999, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0], [-0.3529993, -0.3700026, 1.2249999999999999, 0.7071067811865476, 0.0, 0.7071067811865475, 0.0]], 'thing_poses': [[-0.6777211629518312, -0.45, 1.101414040977459, 0.1853309473960671, 0.6236990174942559, 0.15549546120737148, 0.7432853671759475], [-0.6777211629518312, -0.45, 1.101414040977459, 0.1853309473960671, 0.6236990174942559, 0.15549546120737148, 0.7432853671759475], [-0.4341666184208622, -0.40249999999999997, 1.0178231462162584, 0.23072900585218195, 0.2917797611727045, 0.07273599093489243, 0.9253854183264306], [-0.26999965540932913, -0.3700013199275593, 1.0399984853315125, 0.24192229821732517, 6.542048232066223e-06, -1.2002689530198386e-05, 0.9702956257957597], [-0.26999965540932913, -0.3700013199275593, 1.0399984853315125, 0.24192229821732517, 6.542048232066223e-06, -1.2002689530198386e-05, 0.9702956257957597]], 'finger_reference': [[1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8], [1.0, -0.6, 1.0, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8, 1.2, 0.0, 1.1, 0.8]], 'mode': 'object', 'object_frame': 'world'}]

def require(result, phase):
    assert result.ok, phase + ': ' + str(result.error)
    return result

def geometry(observation, number):
    assert observation.scene_geometry and observation.scene_geometry.get('source') == 'simulator_ground_truth'
    for item in observation.scene_geometry['objects']:
        if item['id'] == number:
            return item
    assert False, 'missing current object geometry: ' + str(number)

def distance(a,b):
    return math.sqrt(sum((a[i]-b[i])**2 for i in range(3)))

def upright(pose):
    w,x,y,z = pose[3:]
    return 1.0 - 2.0*(x*x+y*y)

def retained(observation, expected_root):
    held = require(estimate_in_hand(observation, arm='right'), 'retained observation')
    assert held.estimate is not None, 'retained contents unknown'
    assert held.diagnostics.get('held') == 'yes', 'observed held state is not yes'
    root = geometry(observation,79)['pose']
    assert distance(root,expected_root) < .03, 'flask left expected held region'
    assert root[2] > INITIAL_ROOT[2]+.05, 'support separation missing'
    return root

def particle_positions(observation):
    output = {}
    for item in observation.scene_geometry['objects']:
        if any(part['kind'] == 'sphere' and part['size'][0] < .005 for part in item['parts']):
            output[item['id']] = list(item['pose'][:3])
    return output

def measure_transfer(observation, baseline):
    mug = geometry(observation,80)['pose']
    current = particle_positions(observation)
    inside, elsewhere, inactive, missing = [], [], [], []
    for number, old in baseline.items():
        if number not in current:
            missing.append(number)
            continue
        p = current[number]
        if distance(p,old) < .001:
            inactive.append(number)
        elif (p[0]-mug[0])**2+(p[1]-mug[1])**2 < .036**2 and mug[2]+.014 < p[2] < mug[2]+.078:
            inside.append(number)
        else:
            elsewhere.append(number)
    return {'new_particles_inside_mug':inside,'displaced_particles_elsewhere':elsewhere,'unchanged_inactive_particles':inactive,'missing_particles':missing,'transfer_observed':len(inside)>0,'spill_status':'uncertain; no material quantity or unobserved fluid inferred'}

observation = get_observation()
assert observation.tick == 0, 'requires fresh frozen scene'
assert distance(geometry(observation,79)['pose'],INITIAL_ROOT) < .002, 'initial flask changed'
flask = require(localize_object(observation,'#79'),'localize flask').estimate
assert flask is not None
support = require(localize_object(observation,'#71'),'localize counter').estimate
assert support is not None
baseline_particles = particle_positions(observation)
expected_joints = ENTRY_JOINTS
for segment in SEGMENTS:
    times,palms,things,fingers = densify(segment['times_s'],segment['palm_poses'],segment['thing_poses'],segment['finger_reference'])
    reference = paired_keypoints(segment['instruction'],times,palms,things,fingers,object_frame='world',mode='object')
    prepared = prepare_inhand_interval(observation,reference,flask,expected_arm_joints=expected_joints,interval_id=segment["interval_id"],recipe_path='/home/jimmy/workspace/wuji-rl-gmt/data/recipes_local/hoi_pack_v1/c010.recipe.json',clip_id='local_mocap/capture0925_rotate/cyl45x200z50_local_mocap/session_006__rotate_cyl45x200z50__20260925T133817Z__f0-2972',mesh_sha256='aad396e50191133efeb2affdaad3d1afb0fb7da4dc34f03086ac2e0a7cb12207',object_class='cyl45x200z50_local_mocap',position_tolerance_m=.02,rotation_tolerance_deg=15.0,joint_tolerance_rad=.15,speed_limit_m_s=.10,spin_limit_rad_s=1.0,transition_ticks=10,history_ticks=8)
    require(prepared,'prepare '+segment['interval_id'])
    assert prepared.trajectory is not None, 'prepared terminal joints unavailable'
    expected_joints = [float(v) for v in prepared.trajectory.joint_positions[-1]]
print({'phase':'all_three_intervals_prepared','ordinary_F':None,'S0_F':'unknown for each held-entry interval'})
# All three references and conditional joint bindings are frozen before pickup.
result = grasp_scripted(observation,Pose(position=[-.2699993,-.3700026,1.065],quaternion_wxyz=[1.,0.,0.,0.],frame='world'),arm='right',approach=[0.,0.,-1.],preshape='cup',closure='close',squeeze=1.0,close_ticks=60,lift_m=.10,size_m=[.045,.045,.050],palm_yaw_deg=0.0,palm_gap_m=.035,held_object=flask)
require(result,'ordinary pickup')
assert result.verification is not None and result.verification.passed is True, 'pickup capture unknown'
observation = get_observation()
root = retained(observation,SEGMENTS[0]['thing_poses'][0][:3])
assert upright(root) > .94, 'pickup orientation incompatible'
for segment in SEGMENTS:
    retained(observation,segment['thing_poses'][0][:3])
    result = execute_inhand_interval(observation,interval_id=segment['interval_id'])
    require(result,'execute '+segment['interval_id'])
    assert result.verification is not None and result.verification.passed is True, 'S0 exit unknown'
    observation = get_observation()
    root = retained(observation,segment['thing_poses'][-1][:3])
    print({'phase':segment['interval_id'],'measured_root':list(root),'effect':measure_transfer(observation,baseline_particles)})
assert upright(root) > .97, 'flask not upright after return'
result = set_down(observation,Pose(position=[INITIAL_ROOT[0],INITIAL_ROOT[1],.89],quaternion_wxyz=[1.,0.,0.,0.],frame='world'),arm='right',release=True,onto=support,aim='object')
require(result,'ordinary stand flask on counter')
observation = get_observation()
final_root = geometry(observation,79)['pose']
assert distance(final_root,INITIAL_ROOT) < .03 and upright(final_root) > .97, 'upright supported return unconfirmed'
final_effect = measure_transfer(observation,baseline_particles)
print({'phase':'final','flask_root':list(final_root),'upright_supported_return':True,'effect':final_effect,'task_effect_observed':final_effect['transfer_observed'],'task_completion':'requires independent effect and spill review'})
