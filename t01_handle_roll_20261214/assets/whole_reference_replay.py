"""Pure semantic replay of the complete explicitly named relevant reference catalog."""
from pathlib import Path
import sys,json,hashlib,importlib.util,datetime
import numpy as np
from scipy.spatial.transform import Rotation
sys.dont_write_bytecode=True
R=Path('/home/jimmy/workspace/wuji-rl-gmt');T=R/'s2/outputs/harness_round/s0skill/tracknet';G=T/'gap';B=T/'runner/passes/t01_hammer_nail/p15/run/letgo/bundle_1';L=T.parent/'loop/overnight_1129/t01_hammer_nail/look_fast';D=Path('/tmp/t01-handle-roll-contract-20261214')
def sha(p):
    with Path(p).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def module(p,n):
    s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def rotation(poses):return Rotation.from_quat(np.asarray(poses,float)[:,[4,5,6,3]])
def readref(p):
    with np.load(p,allow_pickle=False) as f:
        d={k:f[k].copy() for k in ('thing','wrist','fingers','phase','attach_row','release_row')}
    # Same scalar metadata convention as the ordinary reference loader; poses unchanged.
    for k in ('attach_row','release_row'):d[k]=int(d[k])
    return d
def plain(x):
    if isinstance(x,np.ndarray):return x.tolist()
    if isinstance(x,np.generic):return x.item()
    raise TypeError(type(x).__name__)
checks=[];issues=[];source_pins={}
def pin(p):
    p=Path(p);source_pins[str(p)]=sha(p);return p
def check(name,ok,detail=None):
    checks.append({'name':name,'passed':bool(ok),'detail':detail})
    if not ok:issues.append(name)
live=pin(T/'motion/scene_turn.py');staged=pin(D/'files/s2/outputs/harness_round/s0skill/tracknet/motion/scene_turn.py');pin(T/'motion/motion_gen.py');pin(T/'gt/gt_bench.py');pin(D/'manifest.json');pin(D/'test_receipt.json')
check('installed_contract_matches_independently_reviewed_staged_source',sha(live)==sha(staged)=='8bff57c30b6f3180320fcd6c727595c82661875fc80da7f4d16e8dda02840e94')
sys.path.insert(0,str(T/'motion'));sys.path.insert(0,str(T/'gt'));import gt_bench as sk
ST=module(live,'whole_reference_geometry_replay')
geom_path=pin('/tmp/t01-handle-roll-geometry-20261214.json');mesh=json.loads(geom_path.read_text())['mesh'];axis=np.array(mesh['handle_axis_nominal_local']);face=np.array(mesh['striking_face']['nominal_axis_local']);point=np.zeros(3)
for p in [L/'gt/hammer.stl',L/'joints.json',R/'data/forge_releases/v9001/local_mocap/assets/hammerS_local_mocap/asset.json',R/'data/forge_releases/v9001/local_mocap/assets/hammerS_local_mocap/mesh.stl',R/'data/forge_releases/v9001/local_mocap/assets/hammerS_local_mocap/mesh_viz.stl',B/'bench.npz',B/'scene.npz']:pin(p)
joint=json.loads((L/'joints.json').read_text());mov={x['joint']:x for x in joint['movable']};top=-np.array(mov['nail_slide_joint']['axis'],float);side=-np.array(mov['frame_nail_slide_joint']['axis'],float)
check('public_attack_normals_from_low_end_joint_directions',np.array_equal(top,[0,0,-1]) and np.array_equal(side,[1,0,0]) and all(mov[k]['range']==[-20.,0.] and mov[k]['now']==0. for k in ['nail_slide_joint','frame_nail_slide_joint']))
oldbench=readref(B/'bench.npz');oldscene=readref(B/'scene.npz');qbind=rotation(oldbench['thing'][:1])[0]*rotation(oldscene['thing'][:1])[0].inv();tbind=oldbench['thing'][0,:3]-qbind.apply(oldscene['thing'][0,:3]);qframe=qbind.as_quat()[[3,0,1,2]]
check('physical_mesh_axis_and_face_explicit',np.array_equal(axis,[0,0,1]) and np.array_equal(face,[0,1,0]) and mesh['handle_fit']['axis_error_to_local_z_deg']<.001)
catalog=[('timing',G/'t01_turn_screen_20261214','reference_contracts.json','screen_manifest.json'),('pivot',G/'t01_pivot_screen_20261214','reference_contracts.json','screen_manifest.json'),('handle_axis',G/'t01_handle_roll_screen_20261214','reference_contracts.json','screen_manifest.json'),('composed',G/'t01_handle_roll_screen_20261214/composed','protocol.json','manifest.json')]
unique={};entries=[];manifest_records=[]
for group,folder,contracts_name,manifest_name in catalog:
    contracts_path=pin(folder/contracts_name);mfpath=pin(folder/manifest_name);protocol_path=pin(folder/'protocol.json');contracts=json.loads(contracts_path.read_text());mf=json.loads(mfpath.read_text());protocol=json.loads(protocol_path.read_text());manifest_records.append({'group':group,'contracts':str(contracts_path),'manifest':str(mfpath),'protocol':str(protocol_path),'entries':len(mf['items'])})
    if group!='composed':check(group+'_contract_manifest_and_protocol_hashes',contracts['manifest_sha256']==sha(mfpath) and contracts['protocol_sha256']==sha(protocol_path))
    mitems={x['name']:x for x in mf['items']};check(group+'_manifest_contract_names_equal',list(mitems)==[x['name'] for x in contracts['items']])
    for spec in contracts['items']:
        path=pin(spec['reference']);digest=sha(path);mi=mitems[spec['name']];check(group+'_'+spec['name']+'_reference_pin',digest==spec['reference_sha256']==mi['reference_sha256'] and mi['reference']==str(path))
        entry={'study':group,'name':spec['name'],'reference':str(path),'reference_sha256':digest,'family':spec['family'],'spec':spec,'protocol_axis_thing':protocol.get('axis_thing')}
        entries.append(entry)
        if digest in unique:unique[digest]['aliases'].append({k:entry[k] for k in ('study','name','reference')})
        else:unique[digest]={'canonical':entry,'aliases':[]}
def geometry(startface,endface,retention=False):
    x={'kind':'axial_roll','axis_own':axis.tolist(),'point_own_m':point.tolist(),'working_face_own':face.tolist(),'face_start_world':np.asarray(startface).tolist(),'face_end_world':np.asarray(endface).tolist(),'max_axis_direction_deg':2.,'max_axis_line_drift_mm':2.,'max_face_error_deg':5.}
    if retention:x['preserve_face_until']='release'
    return x
items=[]
for digest,record in unique.items():
    e=record['canonical'];spec=e['spec'];ref=readref(e['reference']);n=len(ref['thing']);family=spec['family'];group=e['study'];isold=group in ('timing','pivot');raw=family.startswith('recorded_');control=family=='hold';first,last=spec.get('delivery_window_rows',[442,n-1]);entry=first-1
    check(e['name']+'_full_reference_shape_finite',ref['thing'].shape==ref['wrist'].shape==(n,7) and ref['fingers'].shape==(n,20) and all(np.isfinite(ref[k]).all() for k in ('thing','wrist','fingers')) and n==spec['rows'])
    declaration=spec.get('axis_thing',spec.get('generator',{}).get('axis_thing',e['protocol_axis_thing']));role='hold_control_not_applicable' if control else ('raw_recording_diagnostic' if family=='recorded_roll' else ('matched_recording_ablation_diagnostic' if family=='recorded_ablation' else ('old_cross_axis_turn' if isold else ('corrected_composed_axial_turn' if group=='composed' else 'axis_isolation_axial_turn'))))
    item={'canonical_name':e['name'],'canonical_study':group,'reference':e['reference'],'reference_sha256':digest,'aliases':record['aliases'],'role':role,'family':family,'rows':n,'full_reference_channels_read':['thing','wrist','fingers','phase','attach_row','release_row'],'geometry_rows_argument':[first,last],'geometry_dense_rows_inclusive':[entry,last],'declared_axis_local':declaration,'axis_contract_replay':None,'public_scene_target_replay':None,'expected_applicable_result':None}
    if control:
        item['not_applicable_reason']='No rotation is commanded; these stationary controls cannot count as axial-roll successes or failures.';items.append(item);continue
    degrees=90. if isold else -90.;rentry=rotation(ref['thing'][entry:entry+1])[0];startface=rentry.apply(face);endface=(rentry*Rotation.from_rotvec(np.deg2rad(degrees)*axis)).apply(face);retention=group=='composed'
    local_goal=geometry(startface,endface,retention);report=ST.geometry_reference(ref,[first,last],local_goal,declaration,sk)
    item['axis_contract_declaration']=local_goal;item['intended_axial_angle_deg']=degrees;item['axis_contract_replay']=report
    # For old references, also replace the bad metadata declaration with +z without
    # changing any samples. Dense direction/line checks must still reject the tumble.
    if isold:
        forced=ST.geometry_reference(ref,[first,last],local_goal,axis,sk);item['metadata_relabeled_z_same_dense_samples_replay']=forced
        check(e['name']+'_cross_axis_rejected_even_if_metadata_relabeled',not report['ok'] and not forced['ok'] and report['declared_axis_error_deg']>89.9 and report['world']['max_axis_direction_deg']>89.9)
        item['expected_applicable_result']='reject';check(e['name']+'_expected_old_cross_axis_rejection',not report['ok'])
    elif not raw:
        item['expected_applicable_result']='pass';check(e['name']+'_expected_true_axial_acceptance',report['ok'])
    else:
        item['not_in_generated_pass_fail_denominator']='Recorded wrist/object world motion is approximately axial and not a strict fixed-world-line reference; record diagnostic outcome separately.'
    if not raw:
        task_geom=geometry(top,side,retention);taskreport=ST.geometry_reference(ref,[first,last],task_geom,declaration,sk,world_from_plan_q=qframe);item['public_scene_target_declaration']=task_geom;item['public_scene_target_replay']=taskreport
        if group=='composed':
            finalface=rotation(ref['thing'][-1:])[0].apply(face);want=qbind.apply(side);err=float(np.degrees(np.arccos(np.clip(finalface@want,-1,1))));item['terminal_survival_row_face_error_deg']=err
            check(e['name']+'_public_target_and_retention_correct',taskreport['ok'] and err<=5.)
        elif group=='handle_axis':check(e['name']+'_oldcarry_remains_incompatible_with_side_target',not taskreport['ok'] and taskreport['face_end_error_deg']>89.9)
    item['axis_line_summary']={k:report['world'][k] for k in ('max_axis_direction_deg','max_axis_line_drift_mm')};items.append(item)
counts={'manifest_entries':len(entries),'unique_npz_references':len(unique),'duplicate_manifest_entries':len(entries)-len(unique),'old_wrong_axis_unique':sum(x['role']=='old_cross_axis_turn' for x in items),'new_axis_isolation_unique':sum(x['role']=='axis_isolation_axial_turn' for x in items),'new_composed_unique':sum(x['role']=='corrected_composed_axial_turn' for x in items),'hold_controls_unique_not_applicable':sum(x['role']=='hold_control_not_applicable' for x in items),'raw_recording_unique_diagnostic':sum(x['role']=='raw_recording_diagnostic' for x in items),'matched_recording_ablation_unique_diagnostic':sum(x['role']=='matched_recording_ablation_diagnostic' for x in items)}
check('complete_named_catalog_counts',counts=={'manifest_entries':25,'unique_npz_references':21,'duplicate_manifest_entries':4,'old_wrong_axis_unique':10,'new_axis_isolation_unique':4,'new_composed_unique':2,'hold_controls_unique_not_applicable':3,'raw_recording_unique_diagnostic':1,'matched_recording_ablation_unique_diagnostic':1})
old=[x for x in items if x['role']=='old_cross_axis_turn'];new=[x for x in items if x['role'] in ('axis_isolation_axial_turn','corrected_composed_axial_turn')];composed=[x for x in new if x['role']=='corrected_composed_axial_turn'];axis_screen=[x for x in new if x['role']=='axis_isolation_axial_turn'];raw=[x for x in items if 'diagnostic' in x['role']]
results={'old_wrong_axis_rejected':sum(not x['axis_contract_replay']['ok'] for x in old),'old_wrong_axis_rejected_after_metadata_only_z_relabel':sum(not x['metadata_relabeled_z_same_dense_samples_replay']['ok'] for x in old),'new_axial_geometry_accepted':sum(x['axis_contract_replay']['ok'] for x in new),'axis_screen_public_side_target_rejected':sum(not x['public_scene_target_replay']['ok'] for x in axis_screen),'composed_public_face_targets_and_retention_accepted':sum(x['public_scene_target_replay']['ok'] for x in composed),'recording_strict_fixed_world_line_diagnostics':[{'name':x['canonical_name'],'accepted':x['axis_contract_replay']['ok'],'direction_deg':x['axis_line_summary']['max_axis_direction_deg'],'line_drift_mm':x['axis_line_summary']['max_axis_line_drift_mm'],'errors':x['axis_contract_replay']['errors']} for x in raw]}
check('catalog_expected_semantic_behavior',results['old_wrong_axis_rejected']==results['old_wrong_axis_rejected_after_metadata_only_z_relabel']==10 and results['new_axial_geometry_accepted']==6 and results['axis_screen_public_side_target_rejected']==4 and results['composed_public_face_targets_and_retention_accepted']==2)
pin(__file__)
out={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'whole_relevant_reference_replay_passed':not issues,'scope':'All unique sanitized references enumerated by the explicitly named timing, pivot, physical-handle-axis and corrected-composed study manifests; no directory sweep or unrelated record search. Reference-only semantic replay, zero native jobs.','counts':counts,'results':results,'checks':checks,'issues':issues,'source_pins':source_pins,'manifest_catalog':manifest_records,'items':items,'contract':{'function':'current installed scene_turn.geometry_reference, byte-identical to independently reviewed staged source','physical_axis_local':axis.tolist(),'physical_axis_point_local_m':point.tolist(),'physical_working_face_normal_local':face.tolist(),'tolerances':{'direction_deg':2.,'transverse_axis_point_mm':2.,'face_deg':5.},'axial_goal_normals':'Start normal comes from entry quaternion applied to physical+y face. End normal is entry quaternion times the requested local+z rotation applied to physical+y face; it is NOT fitted to the observed final quaternion. Old requested angle+90; new requestedangle−90.','public_goal_normals':{'start_scene_world':top.tolist(),'end_scene_world':side.tolist(),'bench_from_scene_quaternion_wxyz':qframe.tolist(),'bench_from_scene_translation_m':tbind.tolist(),'provenance':'Negative joint axes toward the low endpoint of the public slide ranges; frame transformation independently derived from original paired scene/bench row0.'},'dense_windows':'All prehold/turn/posthold samples in each declared delivery window, with entry=first−1. Composed line invariance ends941; later intended carriage is excluded from line stationarity.','face_retention':'Composed checks retain side face through release_row−1; terminal survival row1399 additionally checked explicitly.','deduplication':'NPZ SHA256; aliases retained. Ten old turn references include fixed/assisted streams as distinct complete references even when their object streams match.','baseline_exclusion':'Original p15 paired scene/bench references are coordinate/provenance sources, not additional study candidates.','raw_exclusion':'One original recording and one matched recorded ablation are reported as separate fixed-world-line diagnostics; no claim of generated-reference pass/fail improvement is based on them.'},'limits':['This establishes behavior across the complete named relevant reference catalog, not all repository motion types or assets.','Old wrong-axis references are rejected physically even if their metadata alone is relabeled+z.','Four new axis-isolation references pass physical shaft geometry but still point the face roughly90degrees away from the public side attack target because their inherited carry heading is unchanged.','Only the two corrected-composed references pass both physical shaft geometry and public top/side face-direction targets.','Face normal alignment does not validate face-center contact, arm reachability, scene collision or nail response.','All results are reference-only. The separately measured current-S0 results retain their failures and precision limitations; this replay cannot change native admission.'],'native_jobs_started':0,'physics_steps':0,'live_edits':False,'forbidden_content_read':False}
Path('/tmp/t01-handle-roll-whole-reference-replay-20261214.json').write_text(json.dumps(out,indent=2,default=plain,allow_nan=False)+'\n')
print(json.dumps({'whole_relevant_reference_replay_passed':out['whole_relevant_reference_replay_passed'],'counts':counts,'results':results,'checks':len(checks),'issues':issues,'audit_sha256':sha('/tmp/t01-handle-roll-whole-reference-replay-20261214.json')},indent=2))
