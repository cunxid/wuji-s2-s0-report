import sys
assert sys.dont_write_bytecode
import json, hashlib
from pathlib import Path
import numpy as np
import trimesh
from scipy.spatial.transform import Rotation as R

# Reads only named public pose/contact arrays after the caller supplies a closed record hash.
def load_public(path, expected_hash):
    assert hashlib.sha256(path.read_bytes()).hexdigest() == expected_hash, 'record hash mismatch'
    with np.load(path, allow_pickle=False) as z:
        return dict(body_names=z['body_names'], joint_names=z['joint_names'], jnt_type=z['jnt_type'],
                    jnt_qposadr=z['jnt_qposadr'], jnt_bodyid=z['jnt_bodyid'], body_parentid=z['body_parentid'],
                    qpos=z['qpos'], xpos=z['xpos'], xquat=z['xquat'], qpos_start=z['qpos_start'],
                    xpos_start=z['xpos_start'], xquat_start=z['xquat_start'], qpos_settled=z['qpos_settled'],
                    xpos_settled=z['xpos_settled'], xquat_settled=z['xquat_settled'],
                    c_tick=z['c_tick'], c_body1=z['c_body1'], c_body2=z['c_body2'],
                    c_force_max=z['c_force_max'], ref_palm=z['ref_palm'])

def rotation(q):
    return R.from_quat(np.asarray(q)[...,[1,2,3,0]])

def turn_metrics(ro, rp, middle, palm_pos, start, end):
    sl=slice(start,end+1); rel=rp.inv()*ro; delta=rel[start].inv()*rel[sl]
    q=delta.as_quat(); twistq=np.zeros_like(q);twistq[:,2:]=q[:,2:]
    norms=np.linalg.norm(twistq,axis=1);assert np.all(norms>1e-10), 'swing/twist singularity'
    twistq/=norms[:,None];twist=R.from_quat(twistq)
    angles=np.unwrap(2*np.arctan2(twistq[:,2],twistq[:,3]))*180/np.pi
    swing=(delta*twist.inv()).magnitude()*180/np.pi
    own_axis=np.tile([0.,0.,1.],(len(ro),1));world_axis=ro.apply(own_axis);palm_axis=rp.inv().apply(world_axis)
    palm_middle=rp.inv().apply(middle-palm_pos)
    return {'rows':[start,end], 'relative_twist_exit_deg':float(angles[-1]),
            'relative_twist_min_max_deg':[float(angles.min()),float(angles.max())],
            'relative_swing_exit_deg':float(swing[-1]),'relative_swing_max_deg':float(swing.max()),
            'world_axis_tilt_max_deg':float(np.rad2deg(np.arccos(np.clip(world_axis[sl,2],-1,1))).max()),
            'palm_axis_drift_max_deg':float(np.rad2deg(np.arccos(np.clip(palm_axis[sl]@palm_axis[start],-1,1))).max()),
            'palm_middle_displacement_max_mm':float(np.linalg.norm(palm_middle[sl]-palm_middle[start],axis=1).max()*1000),
            'wrist_rotation_excursion_deg':float((rp[start].inv()*rp[sl]).magnitude().max()*180/np.pi),
            'world_object_rotation_exit_deg':float((ro[start].inv()*ro[end]).magnitude()*180/np.pi)}

if __name__=='__main__':
    assert len(sys.argv)==3, 'usage: measure.py CLOSED_RUN EXPECTED_RECORD_SHA256'
    run=Path(sys.argv[1]); expected=sys.argv[2];d=load_public(run/'record.npz',expected)
    print(json.dumps({'record_sha256':expected,'shapes':{k:list(v.shape) for k,v in d.items()},
                      'body_names':d['body_names'].tolist(),'joint_names':d['joint_names'].tolist()},indent=2))
    root=Path('/home/jimmy/workspace/wuji-rl-gmt/s2/outputs/harness_round/s0skill/tracknet')
    p=root/'runner/attempts/t17_shape_sorter/pdevelopment_20261215_a';look=root/'gap/t17_observer_capture_20261215/look_current'
    with np.load(p/'bundle_1/scene.npz',allow_pickle=False) as z:
        sp=z['palm']; st=z['thing']; attach=int(z['attach_row']); release=int(z['release_row']); ph=z['phase']
    bundle=json.loads((p/'bundle_1/bundle.json').read_text()); nominal=json.loads((p/'plan.json').read_text())
    verts=np.unique(np.asarray(trimesh.load(look/'gt/block.stl',process=False).vertices),axis=0)
    mid=np.array(bundle['thing']['middle_in_its_frame']); names=d['body_names'].tolist(); oi=names.index('block'); pi=names.index('right_palm_link'); si=names.index('sorter')
    fingers=np.array([i for i,n in enumerate(names) if n.startswith('right_finger')],dtype=int); hand=np.r_[pi,names.index('right_wuji2_wrist_link'),fingers]
    n=len(d['xpos']); ref=d['ref_palm'];cost=[]
    for off in range(n-len(sp)+1):
        dist=np.linalg.norm(ref[off:off+len(sp),:3]-sp[:,:3],axis=1)
        cost.append(float(np.nanmean(dist)))
    offset=int(np.argmin(cost));match=np.linalg.norm(ref[offset:offset+len(sp),:3]-sp[:,:3],axis=1)
    qdots=np.abs(np.sum(ref[offset:offset+len(sp),3:]*sp[:,3:],axis=1));qerrs=np.rad2deg(2*np.arccos(np.clip(qdots,-1,1)))
    op=d['xpos'][:,oi];pp=d['xpos'][:,pi];ro=rotation(d['xquat'][:,oi]);rp=rotation(d['xquat'][:,pi]);middle=op+ro.apply(np.tile(mid,(n,1)))
    worldverts=op[:,:,None]+np.einsum('nij,vj->niv',ro.as_matrix(),verts);bottom=worldverts[:,2].min(1);top=worldverts[:,2].max(1)
    target=np.array([nominal['calls'][0]['keypoints'][-1][k] for k in ['x','y','z']]);xyerr=np.linalg.norm(middle[:,:2]-target[:2],axis=1)*1000
    b1=d['c_body1'];b2=d['c_body2'];ct=d['c_tick'].astype(int);forces=d['c_force_max'];hit=(b1==oi)|(b2==oi);other=np.where(b1==oi,b2,b1)
    finger_hit=hit&np.isin(other,fingers)&(forces>0);hand_hit=hit&np.isin(other,hand)&(forces>0);sorter_hit=hit&(other==si)&(forces>0)
    def contact_window(a,e,mask):
        ticks=np.unique(ct[mask&(ct>=a)&(ct<=e)]);missing=np.setdiff1d(np.arange(a,e+1),ticks)
        runs=[]
        if len(missing):
            bounds=np.r_[0,np.flatnonzero(np.diff(missing)>1)+1,len(missing)]
            runs=[[int(missing[x]),int(missing[y-1])] for x,y in zip(bounds[:-1],bounds[1:])]
        return {'rows':[a,e],'ticks_with_positive_contact':len(ticks),'missing_ticks':len(missing),'missing_runs':runs,'max_recorded_force':float(forces[mask&(ct>=a)&(ct<=e)].max(initial=0))}
    a=offset+154;e=offset+354;ar=offset+attach;rr=offset+release
    srot=rotation(st[:,3:]);sm=st[:,:3]+srot.apply(np.tile(mid,(len(st),1)));poserr=np.linalg.norm(middle[offset:offset+len(st)]-sm,axis=1)*1000
    orienterr=(srot.inv()*ro[offset:offset+len(st)]).magnitude()*180/np.pi
    axis=ro.apply(np.tile([0,0,1],(n,1)));face=ro.apply(np.tile([0,-1,0],(n,1)))
    result={'record_sha256':expected,'record_bytes':(run/'record.npz').stat().st_size,'rows':n,'reference_offset':offset,'ref_position_match_max_mm':float(match.max()*1000),'ref_position_match_mean_mm':float(match.mean()*1000),'ref_rotation_match_max_deg':float(qerrs.max()),'contact_tick_range':[int(ct.min()),int(ct.max())],'turn':turn_metrics(ro,rp,middle,pp,a,e),'finger_contacts':{'loaded':contact_window(ar,rr-1,finger_hit),'turn':contact_window(a,e,finger_hit)},'hand_contacts':{'loaded':contact_window(ar,rr-1,hand_hit),'turn':contact_window(a,e,hand_hit)},'object_contact_bodies':[],'samples':[], 'first_deviations':{}}
    for oth in np.unique(other[hit]):
        mask=hit&(other==oth);result['object_contact_bodies'].append({'body':names[int(oth)],'first_tick':int(ct[mask].min()),'last_tick':int(ct[mask].max()),'event_count':int(mask.sum()),'unique_ticks':len(np.unique(ct[mask])),'max_force':float(forces[mask].max())})
    for threshold in [5,10,20,50]:
        bad=np.flatnonzero(poserr>threshold);result['first_deviations'][f'position_gt_{threshold}mm']={'scene_row':int(bad[0]),'native_row':int(bad[0]+offset),'phase':int(ph[bad[0]]),'mm':float(poserr[bad[0]])} if len(bad) else None
    for threshold in [5,10,20,45]:
        bad=np.flatnonzero(orienterr>threshold);result['first_deviations'][f'rotation_gt_{threshold}deg']={'scene_row':int(bad[0]),'native_row':int(bad[0]+offset),'phase':int(ph[bad[0]]),'deg':float(orienterr[bad[0]])} if len(bad) else None
    special=[0,offset,ar,offset+118,a,offset+205,offset+254,e,rr,offset+593,offset+705,offset+918,n-1,int(bottom.argmax())]
    for i in sorted(set(special)):
        result['samples'].append({'native_row':i,'scene_row':i-offset,'middle':middle[i].tolist(),'bottom_z':float(bottom[i]),'top_z':float(top[i]),'target_xy_error_mm':float(xyerr[i]),'axis_tilt_deg':float(np.rad2deg(np.arccos(np.clip(axis[i,2],-1,1)))),'base_face_error_deg':float(np.rad2deg(np.arccos(np.clip(-face[i,1],-1,1)))),'finger_contact':bool(np.any(finger_hit&(ct==i))),'hand_contact':bool(np.any(hand_hit&(ct==i)))})
    result['support']={'max_bottom_z':float(bottom.max()),'max_bottom_row':int(bottom.argmax()),'first_bottom_over_table_by_5mm':int(np.flatnonzero(bottom>.895)[0]) if np.any(bottom>.895) else None,'minimum_target_xy_error_mm':float(xyerr.min()),'minimum_target_xy_error_row':int(xyerr.argmin()),'final_top_below_lid_lower_surface':bool(top[-1]<.978),'last_50_rows_middle_range_mm':((middle[-50:].max(0)-middle[-50:].min(0))*1000).tolist(),'last_50_rows_max_step_mm':float(np.linalg.norm(np.diff(middle[-50:],axis=0),axis=1).max()*1000),'last_50_rows_rotation_excursion_deg':float((ro[-50].inv()*ro[-50:]).magnitude().max()*180/np.pi)}
    for label in ['start','settled']:
        pos=d['xpos_'+label][oi];rot=rotation(d['xquat_'+label][oi]);vv=rot.apply(verts)+pos
        result[label]={'middle':(pos+rot.apply(mid)).tolist(),'bottom_z':float(vv[:,2].min()),'top_z':float(vv[:,2].max()),'target_xy_error_mm':float(np.linalg.norm((pos+rot.apply(mid))[:2]-target[:2])*1000),'axis_world':rot.apply([0,0,1]).tolist()}
    out=Path('/tmp/t17_development_native_review_20261215');result['script_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest();result['reference_measurements_sha256']=hashlib.sha256(Path('/tmp/t17_development_public_review_20261215/measurements.json').read_bytes()).hexdigest();(out/'measurements.json').write_text(json.dumps(result,indent=2)+'\n');print('MEASUREMENTS',json.dumps(result,indent=2))
