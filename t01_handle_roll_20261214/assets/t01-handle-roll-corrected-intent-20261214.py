"""Public-reference geometric illustration. Not a counted pass or executable success claim."""
from pathlib import Path
import json, hashlib
import numpy as np
from scipy.spatial.transform import Rotation

ROOT=Path('/home/jimmy/workspace/wuji-rl-gmt')
B=ROOT/'s2/outputs/harness_round/s0skill/tracknet/runner/passes/t01_hammer_nail/p15/run/letgo/bundle_1'
G=json.loads(Path('/tmp/t01-handle-roll-geometry-20261214.json').read_text())
OUT=Path('/tmp/t01-handle-roll-corrected-intent-20261214')
with np.load(B/'scene.npz',allow_pickle=False) as f:
    source={k:f[k].copy() for k in ['thing','wrist','fingers','phase','attach_row','release_row']}
face=np.array(G['mesh']['striking_face']['center_local_m'])
middle=np.array(G['mesh']['bbox_middle_m'])
top=np.array(G['public_target_geometry']['top_nail_anchor_world_m'])
side=np.array(G['public_target_geometry']['side_nail_anchor_world_m'])
def R(p): return Rotation.from_quat(np.r_[p[4:7],p[3]]).as_matrix()
def pose(p,r):
    q=Rotation.from_matrix(r).as_quat()
    return np.r_[p,q[3],q[:3]]
def ease(t): return t*t*t*(10+t*(-15+6*t))
def face_at(o): return o[:3]+R(o)@face
def point_pose(o):
    return {'pose_world_xyz_wxyz':o.tolist(),'face_center_world_m':face_at(o).tolist(),'mesh_middle_world_m':(o[:3]+R(o)@middle).tolist(),'handle_world':R(o)[:,2].tolist(),'working_face_nominal_world':R(o)[:,1].tolist()}
things=list(source['thing'][:204].copy()); wrists=list(source['wrist'][:204].copy()); fingers=list(source['fingers'][:204].copy()); phases=list(source['phase'][:204].copy())
segments=[{'name':'unchanged_acquisition_and_initial_carry','rows_inclusive':[0,203],'source_rows_inclusive':[0,203]}]
def append(o,w,f=None,phase=4):
    things.append(o);wrists.append(w);fingers.append(fingers[-1].copy() if f is None else f);phases.append(phase)
def yaw_about_face(o,w,degrees):
    C=Rotation.from_euler('z',degrees,degrees=True).as_matrix(); pivot=face_at(o)
    return pose(pivot+C@(o[:3]-pivot),C@R(o)),pose(pivot+C@(w[:3]-pivot),C@R(w))
start=len(things); o0=source['thing'][203];w0=source['wrist'][203]
for i in range(1,101):
    o,w=yaw_about_face(o0,w0,90*ease(i/100));append(o,w,source['fingers'][203])
segments.append({'name':'coupled_carry_heading_change_plus90_world_z_about_working_face','rows_inclusive':[start,len(things)-1],'seconds':2.0,'pivot_world_m':face_at(o0).tolist()})
start=len(things)
for i in range(204,442):
    o,w=yaw_about_face(source['thing'][i],source['wrist'][i],90);append(o,w,source['fingers'][i],int(source['phase'][i]))
segments.append({'name':'top_approach_strikes_and_withdraw_with_original_face_path_preserved','rows_inclusive':[start,len(things)-1],'source_rows_inclusive':[204,441]})
roll_entry=len(things)-1;oe=things[-1].copy();we=wrists[-1].copy();fe=fingers[-1].copy()
start=len(things)
for _ in range(50): append(oe.copy(),we.copy(),fe.copy())
segments.append({'name':'pre_roll_hold','rows_inclusive':[start,len(things)-1],'seconds':1.0})
start=len(things)
for i in range(1,301):
    Q=Rotation.from_rotvec(np.radians(-90*ease(i/300))*np.array([0.,0.,1.])).as_matrix()
    append(pose(oe[:3],R(oe)@Q),we.copy(),fe.copy())
roll_end=len(things)-1
segments.append({'name':'fixed_wrist_minus90_about_handle_centerline','rows_inclusive':[start,roll_end],'seconds':6.0,'axis_local':[0,0,1],'pivot_local_m':[0,0,0],'profile':'quintic monotone angle; illustration only'})
start=len(things)
for _ in range(50): append(things[-1].copy(),wrists[-1].copy(),fe.copy())
segments.append({'name':'post_roll_hold','rows_inclusive':[start,len(things)-1],'seconds':1.0})

def rigid_carry_to_face(name,target_face,rows):
    o0=things[-1].copy();w0=wrists[-1].copy();target_p=np.asarray(target_face)-R(o0)@face
    delta=target_p-o0[:3];start=len(things)
    for i in range(1,rows+1):
        d=delta*ease(i/rows);append(np.r_[o0[:3]+d,o0[3:]],np.r_[w0[:3]+d,w0[3:]])
    segments.append({'name':name,'rows_inclusive':[start,len(things)-1],'seconds':rows/50,'target_face_center_world_m':np.asarray(target_face).tolist()})

rigid_carry_to_face('carry_to_side_ready_face_26mm_before_head',side+[-.026,0,0],120)
side_ready=len(things)-1
for rep in range(2):
    start=len(things)
    for _ in range(25):append(things[-1].copy(),wrists[-1].copy())
    segments.append({'name':'side_ready_hold_'+str(rep+1),'rows_inclusive':[start,len(things)-1],'seconds':.5})
    rigid_carry_to_face('side_strike_'+str(rep+1)+'_24mm_beyond_head',side+[.024,0,0],14)
    rigid_carry_to_face('side_retract_'+str(rep+1),side+[-.026,0,0],45)
rigid_carry_to_face('withdraw_after_side_action',[-.47,-.2,1.01],120)
start=len(things)
for _ in range(50):append(things[-1].copy(),wrists[-1].copy())
segments.append({'name':'final_hold_no_release_command','rows_inclusive':[start,len(things)-1],'seconds':1.0})
things=np.array(things);wrists=np.array(wrists);fingers=np.array(fingers);phases=np.array(phases)
np.savez(OUT.with_suffix('.npz'),thing=things,wrist=wrists,fingers=fingers,phase=phases,attach_row=source['attach_row'],release_row=np.array(len(things)-1,dtype=np.int64))

Qtop=Rotation.from_euler('x',-90,degrees=True).as_matrix()
Qside=Qtop@Rotation.from_euler('z',-90,degrees=True).as_matrix()
targets={}
for name,target_face,r in [('top_ready',top+[0,0,.010],Qtop),('top_contact',top,Qtop),('top_command_end',top+[0,0,-.024],Qtop),('side_ready',side+[-.026,0,0],Qside),('side_contact',side,Qside),('side_command_end',side+[.024,0,0],Qside)]:
    targets[name]=point_pose(pose(np.array(target_face)-r@face,r))
targets['actual_dense_withdraw_before_roll']=point_pose(things[roll_entry])
targets['actual_dense_withdraw_after_roll']=point_pose(things[roll_end])
face_path_error=max(np.linalg.norm(face_at(things[i+100])-face_at(source['thing'][i])) for i in range(204,442))
roll_h=np.stack([R(p)[:,2] for p in things[roll_entry:roll_end+1]])
h0=roll_h[0]
roll_angles=np.degrees(np.arccos(np.clip(roll_h@h0,-1,1)))
roll_lines=things[roll_entry:roll_end+1,:3]-things[roll_entry,:3]
roll_lines-=np.outer(roll_lines@h0,h0)
wrist_sweep=np.linalg.norm(wrists[204:304,:3]-source['wrist'][203,:3],axis=1)
top_action=np.stack([face_at(things[i+100]) for i in range(274,364)])
nearest_top=int(np.argmin(np.linalg.norm(top_action-top,axis=1)))
generic_contract={
 'schema':'Generic axial reorientation validation contract; no task identifiers required',
 'required_inputs':['asset_handle_axis_local','asset_handle_centerline_point_local','asset_working_face_normal_local','asset_working_face_center_local','required_working_face_direction_before_world','required_working_face_direction_after_world','roll_window','preserve_handle_direction','preserve_handle_line','wrist_motion_mode'],
 'preflight_invariants':[
  'Normalize the declared roll axis and require absolute dot with the asset handle axis near one; sign sets angle convention.',
  'Require the declared pivot to lie on the asset handle centerline: norm((pivot-line_point) cross handle_axis) <= tolerance.',
  'Check every roll row, not only endpoints: handle angle change <= tolerance and perpendicular centerline displacement <= tolerance.',
  'Check before/after working-face normals against required directions, and working-face centers against action anchors; transform actual asset-frame points.',
  'Check twist feasibility before generation: a pure roll preserves dot(working_face_normal,handle_axis); each requested world face direction must have the same axial component with the preserved world handle.',
  'For fixed-wrist mode require constant wrist pose through the roll; for coupled carry require constant wrist-in-object transform within each carry segment.',
  'Check phase-boundary continuity and the full swept geometry; geometry invariants do not establish retention, reachability, collision clearance or force response.'
 ],
 'suggested_geometry_tolerances':{'axis_angle_deg':1.0,'handle_direction_change_deg':1.0,'handle_line_drift_mm':1.0,'working_face_angle_deg':2.0,'working_face_anchor_error_mm':1.0},
 'tolerance_note':'Engineering defaults for reference validation, not hidden task success thresholds.'}
metadata={
 'label':'corrected intended-task geometric illustration, unvalidated and uncounted',
 'status':'No native rollout, collision solver, arm IK, grasp-retention verification, or task evaluation was run.',
 'reference':str(OUT.with_suffix('.npz')),'sha256':hashlib.sha256(OUT.with_suffix('.npz').read_bytes()).hexdigest(),
 'rows':len(things),'hz':50,'attach_row':int(source['attach_row']),'release_row':len(things)-1,'release_row_semantics':'terminal survival boundary, inclusive; final phase holds the object and commands no opening or release. This is a geometric illustration, not approved for direct task deployment',
 'source_reference':str(B/'scene.npz'),'source_sha256':hashlib.sha256((B/'scene.npz').read_bytes()).hexdigest(),
 'geometry_audit':'/tmp/t01-handle-roll-geometry-20261214.json',
 'prefix_rows_unchanged':[0,203],'source_to_new_row_after_heading_insertion':'new_row = source_row + 100 for source rows204..441',
 'roll_entry_row':roll_entry,'roll_end_row':roll_end,'side_ready_row':side_ready,
 'segments':segments,'exact_nominal_target_poses':targets,
 'invariants_measured':{'prefix_thing_equal':bool(np.array_equal(things[:204],source['thing'][:204])),'prefix_wrist_equal':bool(np.array_equal(wrists[:204],source['wrist'][:204])),'prefix_fingers_equal':bool(np.array_equal(fingers[:204],source['fingers'][:204])),
  'preserved_top_face_path_max_error_mm':float(face_path_error*1000),'roll_handle_direction_max_change_deg':float(roll_angles.max()),'roll_handle_line_max_drift_mm':float(np.linalg.norm(roll_lines,axis=1).max()*1000),'roll_wrist_translation_max_mm':float(np.linalg.norm(wrists[roll_entry:roll_end+1,:3]-wrists[roll_entry,:3],axis=1).max()*1000),
  'heading_change_wrist_translation_max_mm':float(wrist_sweep.max()*1000),'top_action_nearest_sample_to_anchor_mm':float(np.linalg.norm(top_action[nearest_top]-top)*1000),'top_action_nearest_sample_new_row':274+nearest_top+100,
  'side_face_ready_error_mm':float(np.linalg.norm(face_at(things[side_ready])-(side+[-.026,0,0]))*1000),'side_working_face_nominal_error_deg':float(np.degrees(np.arccos(np.clip(R(things[side_ready])[0,1],-1,1))))},
 'generic_planner_validation_contract':generic_contract,
 'limitations':['This new heading changes the carried hand and object trajectory and is a distinct reference family; it cannot be compared as an isolated axis change with the old row441 prefix.','Top-strike working-face positions are preserved from the old public reference; exact nominal top contact is also given as a separate waypoint.','The rigid carry heading change sweeps the wrist significantly and requires fresh reachability/clearance validation.','Fixed wrist with an object rolling relative to it is only a requested geometry; this artifact provides no claim that the frozen finger reference can realize it.','Side strikes preserve actual postroll attitude explicitly; they do not reuse the old side action attitude that was misaligned by55.2 degrees.']}
OUT.with_suffix('.json').write_text(json.dumps(metadata,indent=2)+'\n')
print(json.dumps({'reference':metadata['reference'],'rows':metadata['rows'],'segments':segments,'targets':targets,'invariants':metadata['invariants_measured']},indent=2))
