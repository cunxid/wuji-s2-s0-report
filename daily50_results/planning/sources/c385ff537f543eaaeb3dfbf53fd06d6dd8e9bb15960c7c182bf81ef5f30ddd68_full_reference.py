"""Frozen geometry compiler for the owner's labelled t03 continuation.

This only constructs requested trajectories. The native driver must still bind,
evaluate, collision-plan, digest-check and execute the issued plan once.
"""
import hashlib
import json
from pathlib import Path
import numpy as np

ROOT = Path('/home/jimmy/workspace/wuji-rl-gmt')
TN = ROOT/'s2/outputs/harness_round/s0skill/tracknet'
PICKUP = TN/'runner/owner_revisions_20261216/t03_s0_lowered_pickup'
OLD = TN/'runner/owner_revisions_20261216/t03_cross_axis_back_more/planner'

def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def qm(a, b):
    a,b=np.asarray(a,float),np.asarray(b,float)
    w,x,y,z=np.moveaxis(a,-1,0); v,i,j,k=np.moveaxis(b,-1,0)
    return np.stack((w*v-x*i-y*j-z*k,w*i+x*v+y*k-z*j,w*j-x*k+y*v+z*i,w*k+x*j-y*i+z*v),axis=-1)

def qc(q): return np.asarray(q)*[1,-1,-1,-1]
def qr(q,p):
    p=np.asarray(p,float)
    return qm(qm(q,np.concatenate((np.zeros((*p.shape[:-1],1)),p),axis=-1)),qc(q))[...,1:]

def blend(a,b,n):
    a,b=np.asarray(a,float).copy(),np.asarray(b,float).copy()
    if np.dot(a[3:],b[3:])<0: b[3:]*=-1
    t=np.linspace(0,1,n); t=t*t*t*(10+t*(-15+6*t))
    out=(1-t[:,None])*a+t[:,None]*b
    out[:,3:]/=np.linalg.norm(out[:,3:],axis=1)[:,None]
    return out

def relative(palm,thing):
    return np.r_[qr(qc(palm[3:]),thing[:3]-palm[:3]),qm(qc(palm[3:]),thing[3:])]

def world(palm,rel):
    palm=np.asarray(palm,float); rel=np.asarray(rel,float)
    return np.concatenate((palm[...,:3]+qr(palm[...,3:],rel[...,:3]),qm(palm[...,3:],rel[...,3:])),axis=-1)

def build(base):
    base=Path(base); folder=base/'planner'
    preview_file=PICKUP/'public/grasp_preview/preview_result1.json'
    preview=json.loads(preview_file.read_text()); tr=preview['trajectory']; d=tr['palm_poses']
    archive=preview_file.parent/d['archive']
    with np.load(archive,allow_pickle=False) as z: prefix=np.asarray(z[d['key']],float).copy()
    initial=np.asarray(json.loads((OLD/'plan.json').read_text())['tool_initial'],float)
    prior=json.loads((PICKUP/'operator_result.json').read_text())['post_hold_measurement']
    prior_palm=np.r_[prior['palm_pose']['position'],prior['palm_pose']['quaternion_wxyz']]
    rel=relative(prior_palm,np.asarray(prior['pose']))
    anchor=prefix[-1].copy(); anchor[3:]/=np.linalg.norm(anchor[3:])
    plan=json.loads((OLD/'plan.json').read_text())
    side=np.asarray(plan['side_point_own']); face=np.asarray([.011629852,.053274907,.197317540])
    targets={'left':[-.235,-.150,1.01533073], 'right':[-.235,-.220,1.01854825],
             'center':[-.235,-.185,1.016939489783317]}
    stages=[]; palms=[]; start=0
    def append(label,path,hand,kind='follow',role='carry',angle0=0.,angle1=0.):
        path=np.asarray(path,float); assert path.ndim==2 and path.shape[1]==7
        offset=sum(len(x) for x in palms); palms.append(path)
        stages.append(dict(label=label,start=offset,end=offset+len(path),rows=len(path),hand=hand,
                           kind=kind,role=role,angle0=float(angle0),angle1=float(angle1)))
    for i,end in enumerate(tr['segment_ends']):
        append('pickup/'+['approach','descent','acquire','settle','lift','hold'][i],prefix[start:end],
               's0','linear' if i==1 else 'follow','pickup')
        start=end
    append('pickup/lookahead_hold',np.repeat(anchor[None],40,axis=0),'hold',role='pickup_tail')
    append('ordinary/hold_handoff',np.repeat(anchor[None],40,axis=0),'hold',role='handoff')
    current=anchor.copy()
    def travel(label,end,hand='hold',speed=.12,role='carry',angle=0.,kind='follow'):
        nonlocal current
        end=np.asarray(end,float)
        n=max(3,int(np.ceil(1.875*np.linalg.norm(end[:3]-current[:3])/speed/.02))+1)
        append(label,blend(current,end,n),hand,kind,role,angle,angle)
        current=end.copy()
    def offset_pose(p,z):
        v=np.asarray(p,float).copy(); v[2]+=z; return v
    def tap(name,angle,feature):
        rotated=rel.copy(); rotated[3:]=qm(rel[3:],[np.cos(angle/2),0,0,np.sin(angle/2)])
        obj=world(current,rotated)
        base=np.asarray(targets[name])-qr(obj[3:],feature)-(obj[:3]-current[:3])
        above=np.r_[base+[0,0,.035],anchor[3:]]
        contact=np.r_[base+[0,0,-.002],anchor[3:]]
        cruise=current.copy(); cruise[2]=max(current[2],above[2],1.24)
        travel(name+'/clearance_rise',cruise,angle=angle)
        cruise=above.copy(); cruise[2]=max(cruise[2],1.24)
        travel(name+'/transit',cruise,angle=angle)
        travel(name+'/approach',above,angle=angle)
        travel(name+'/tap',contact,speed=.03,role='contact',angle=angle,kind='linear')
        travel(name+'/withdraw',above,speed=.03,role='contact_withdraw',angle=angle,kind='linear')
    tap('left',0.,side); tap('right',0.,side)
    cruise=current.copy(); cruise[2]=max(1.24,current[2]); travel('roll/clearance_rise',cruise)
    cruise=anchor.copy(); cruise[2]=1.24; travel('roll/return',cruise)
    travel('roll/descend_to_anchor',anchor)
    append('roll/ordinary_entry_context',np.repeat(anchor[None],40,axis=0),'hold',role='carry')
    append('roll/s0_entry',np.repeat(anchor[None],40,axis=0),'s0',role='carry')
    append('roll/handle_axis_plus90',np.repeat(anchor[None],300,axis=0),'s0',role='roll',angle1=np.pi/2)
    append('roll/s0_exit_context',np.repeat(anchor[None],40,axis=0),'s0',role='carry',angle0=np.pi/2,angle1=np.pi/2)
    tap('center',np.pi/2,face)
    append('final/retained_hold',np.repeat(current[None],50,axis=0),'hold',role='carry',angle0=np.pi/2,angle1=np.pi/2)
    palm=np.vstack(palms)
    config={'schema':'frozen_mixed_s0_ordinary_development_v1','dt_s':.02,'stages':stages,
            'initial_object':initial.tolist(),'palm_anchor':anchor.tolist(),'retained_transform_palm':rel.tolist(),
            'contact_targets':targets,'side_point_own':side.tolist(),'face_point_own':face.tolist(),
            'tool_body_bounds':plan['tool_body_bounds'],'experience_sha256':'a693145690f8bf9784337666f8d3c6ff6a5273f335dca87258cfb33dff3de71b',
            'source_pins':{str(p):sha(p) for p in [preview_file,archive,OLD/'plan.json',PICKUP/'operator_result.json',base/'experience_used.json',base/'operator_geometry_review_v1.json']},
            'prior_measured_transform':{'source':'labelled development continuation; prior actual final measured object-to-palm transform only',
               'record_sha256':'7cb5e871089e0db4ae8333ee816fdb5e7cf9195505c16a025c43f2c154de5b2c',
               'no_recorded_motion_replay':True},
            'mode':'object','controllers':{'pickup':'s0','routine':'hold','roll':'s0'},
            'reference_lookahead_rows':40,'task_success':None,'F':None,'F_scope':'S0 intervals unknown; ordinary not applicable',
            'contact_geometry_notes':'Current lid disk plane at x=-0.235, y=center +/-35mm. Conditional prior-actual orientation: left fixed-rim clearance ~1.54mm after 2mm press. No physical effect assumed.',
            'limitations':['Single issued plan has no between-stage pose gates or feedback replanning.',
              'r16 overload guards stop individual linear segments; there is no stop_plan capability.',
              'Hold freezes last finger targets; policy computation continues but policy does not drive routine targets.']}
    thing,frames=pair_rows(palm,stages,initial,rel,249,2477)
    np.savez_compressed(folder/'requested_full_reference.npz',palm=palm,thing=thing,
        clip_frames=frames,segment_ends=np.asarray([s['end'] for s in stages]),dt_s=.02)
    (folder/'full_config.json').write_text(json.dumps(config,indent=2)+'\n')
    config['rows']=len(palm); config['duration_s']=len(palm)*.02
    config['paired_reference_path']=str(folder/'requested_full_reference.npz')
    config['paired_reference_sha256']=sha(folder/'requested_full_reference.npz')
    config['paired_anchors']=[{'label':s['label'],'start_row':s['start'],'end_row':s['end'],
        'hand':s['hand'],'palm_start':palm[s['start']].tolist(),'palm_end':palm[s['end']-1].tolist(),
        'object_start':thing[s['start']].tolist(),'object_end':thing[s['end']-1].tolist()} for s in stages]
    (folder/'report_plan.json').write_text(json.dumps(config,indent=2)+'\n')
    return config,palm

def pair_rows(palm,stages,initial,rel,onset,length):
    palm=np.asarray(palm,float); objects=np.repeat(np.asarray(initial)[None],len(palm),axis=0)
    frames=np.full(len(palm),min(length-1,onset+30),np.int32)
    lift=stages[4]['start']; lifted=stages[4]['end']; pickup_end=stages[5]['end']
    frames[:lift]=np.floor(np.linspace(0,onset-1,lift)).astype(np.int32)
    frames[lift:lifted]=np.floor(np.linspace(onset,min(length-1,onset+30),lifted-lift)).astype(np.int32)
    objects[lift:pickup_end,2]+=np.clip(palm[lift:pickup_end,2]-palm[lift-1,2],0,.12)
    nominal=objects[pickup_end-1].copy()
    for s in stages[6:]:
        a,b=s['start'],s['end']; poses=palm[a:b]
        if s['role']=='pickup_tail': objects[a:b]=nominal
        elif s['role']=='handoff': objects[a:b]=blend(nominal,world(poses[-1],rel),b-a)
        else:
            rr=np.repeat(np.asarray(rel)[None],b-a,axis=0)
            angle=np.linspace(s['angle0'],s['angle1'],b-a)
            rr[:,3:]=qm(rr[:,3:],np.c_[np.cos(angle/2),np.zeros((b-a,2)),np.sin(angle/2)])
            objects[a:b]=world(poses,rr)
    objects[:,3:]/=np.linalg.norm(objects[:,3:],axis=1)[:,None]
    assert np.all(np.diff(frames)>=0) and frames[0]<=onset<=frames[-1]
    return objects,frames

def issued_stages(config,ends):
    assert len(ends)==len(config['stages'])
    out=[]; start=0
    for s,end in zip(config['stages'],ends):
        out.append({**s,'start':start,'end':int(end),'rows':int(end)-start}); start=int(end)
    return out

def check_alignment(requested,config,actual,stages):
    result=[]
    for i,(old,new) in enumerate(zip(config['stages'],stages)):
        a=requested[old['start']:old['end']]; b=actual[new['start']:new['end']]
        delta=new['rows']-old['rows']
        if old['kind']=='follow' and delta: raise RuntimeError('follow timing changed: '+old['label'])
        if old['kind']=='linear' and not 0<=delta<=max(1,int(old['rows']*.25)):
            raise RuntimeError('linear retiming outside frozen bound: '+old['label'])
        if old['kind']=='linear':
            line=a[-1,:3]-a[0,:3]; d=float(line@line)
            t=np.clip((b[:,:3]-a[0,:3])@line/max(d,1e-16),0,1)
            distance=np.linalg.norm(b[:,:3]-(a[0,:3]+t[:,None]*line),axis=1)
            pos=max(float(distance.max()),float(np.linalg.norm(b[-1,:3]-a[-1,:3])))
        else: pos=float(np.linalg.norm(b[:,:3]-a[:,:3],axis=1).max())
        dot=np.abs(b[:,3:]@a[-1,3:]); rot=float((2*np.degrees(np.arccos(np.clip(dot,0,1)))).max()) if np.max(np.abs(a[:,3:]-a[-1,3:]))<1e-5 else 0.
        if pos>.005 or rot>1.: raise RuntimeError('issued path differs: '+old['label']+str((pos,rot)))
        result.append({'label':old['label'],'requested_rows':len(a),'issued_rows':len(b),'max_position_m':pos,'max_rotation_deg':rot})
    return result
