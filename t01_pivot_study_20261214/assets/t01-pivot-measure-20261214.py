"""Read only named public native channels; derive development measurements, never task success."""
from pathlib import Path
import argparse, datetime, hashlib, json, sys
import numpy as np

R=Path('/home/jimmy/workspace/wuji-rl-gmt')
T=R/'s2/outputs/harness_round/s0skill/tracknet'
S=T/'gap/t01_pivot_screen_20261214'
sys.path.insert(0,str(T/'gt'))
import gt_bench as g
sys.path.insert(0,str(T/'motion'))
import scene_turn as ST
KEYS=('names','rows','offset','ref_thing','ref_wrist','obj','palm','q','finger_joint_names',
      'contact_found','contact_dist','pos_err_mm','ori_err_deg','success','first_lost_step')

def sha(path):
    with Path(path).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()

def write(path,value):
    with Path(path).open('x') as f:json.dump(value,f,indent=2,allow_nan=False);f.write('\n')

def gaps(mask):
    edges=np.diff(np.r_[False,mask,False].astype(int))
    return [(int(a),int(b)) for a,b in zip(np.flatnonzero(edges==1),np.flatnonzero(edges==-1))]

def signed_turn(rel,anchor):
    delta=g.qmul(g.qconj(rel[anchor]),rel)
    # Twist around the frozen object's own +x axis; retain a separate full quaternion error.
    angle=np.degrees(np.unwrap(2*np.arctan2(delta[:,1],delta[:,0])))
    return angle-angle[anchor]

def phase(row,spec):
    if row is None:return None
    start,end=spec['motion_rows']
    if row==0:return 'initial state'
    if row<=66:return 'pickup approach/contact'
    if row<274:return 'lift/carry prefix'
    if row<=363:return 'original top-strike motion (no nail on bench)'
    if row<=441:return 'withdraw prefix'
    if row<start:return 'pre-motion hold'
    if row>end:return 'post-motion hold'
    if spec['family']=='hold':return 'hold control'
    n=spec['duration_s']*50//3;cycle=(row-start)//n+1;u=((row-start)%n+1)/n
    if u<=.35:part='advance'
    elif spec['family']=='assisted_wrist' and .50<u<=.80:part='wrist return'
    else:part='dwell'
    return f'cycle {cycle} {part}'

def main(stage):
    completion=json.loads((S/f'{stage}_completion.json').read_text())
    record=T/'gt/runs'/completion['run_id']/'record.npz'
    assert sha(record)==completion['record_sha256']
    manifest=json.loads((S/f'{stage}_manifest.json').read_text())
    specs={x['name']:x for x in json.loads((S/'reference_contracts.json').read_text())['items']}
    with np.load(record,allow_pickle=False) as z:d={k:np.array(z[k],copy=True) for k in KEYS}
    assert d['finger_joint_names'].tolist()==[f'right_finger{i}_joint{j}' for i in range(1,6) for j in range(1,5)]
    out=S/f'measurements_{stage}';out.mkdir(exist_ok=False)
    results=[]
    for i,name0 in enumerate(d['names']):
        name=str(name0);spec=specs[name];start,end=spec['motion_rows'];anchor=spec['turn_anchor_row']
        a,b=map(int,d['offset'][i:i+2]);sl=slice(a,b);n=b-a;assert n==spec['rows']==int(d['rows'][i])
        with np.load(spec['reference'],allow_pickle=False) as z:ref={k:np.array(z[k],copy=True) for k in ('thing','wrist','fingers')}
        # gt's frozen native inputs are float32; generated geometry may be float64.
        assert np.array_equal(d['ref_thing'][sl],ref['thing'].astype(np.float32))
        assert np.array_equal(d['ref_wrist'][sl],ref['wrist'].astype(np.float32))
        rr=g.qmul(g.qconj(g.qnorm(ref['wrist'][:,3:])),g.qnorm(ref['thing'][:,3:]))
        target=signed_turn(rr,anchor)
        for run in range(d['obj'].shape[0]):
            actual={k:d[k][run,sl] for k in ('obj','palm','q','contact_found','contact_dist','pos_err_mm','ori_err_deg')}
            assert all(np.isfinite(actual[k]).all() for k in ('obj','palm','q'))
            rel=g.qmul(g.qconj(g.qnorm(actual['palm'][:,3:])),g.qnorm(actual['obj'][:,3:]))
            turn=signed_turn(rel,anchor);relative_error=np.degrees(g.qangle(rel,rr))
            pos=np.linalg.norm(actual['obj'][:,:3]-ref['thing'][:,:3],axis=1)*1000
            ori=np.degrees(g.qangle(actual['obj'][:,3:],ref['thing'][:,3:]))
            palm_pos=np.linalg.norm(actual['palm'][:,:3]-ref['wrist'][:,:3],axis=1)*1000
            palm_ori=np.degrees(g.qangle(actual['palm'][:,3:],ref['wrist'][:,3:]))
            contact=actual['contact_found'].astype(bool).any(axis=1)
            lost=int(d['first_lost_step'][run,i]);lost=None if lost<0 else lost
            native_ok=bool(d['success'][run,i])
            prefix_gaps=gaps(~contact[61:start]);maxprefix=max((v-u for u,v in prefix_gaps),default=0)
            turn_gaps=[(u+anchor,v+anchor) for u,v in gaps(~contact[anchor:])]
            maxgap=max((v-u for u,v in turn_gaps),default=0)
            sustained=[(u,v) for u,v in turn_gaps if v-u>=5]
            contact_loss=sustained[0][0] if sustained else None
            prefix_ok=(lost is None or lost>=start) and maxprefix<=4 and bool(contact[anchor])
            good=native_ok and abs(float(turn[-1]-target[-1]))<=10 and maxgap<=4 and bool(contact[-1])
            fraction=1. if lost is None else float(np.clip((lost-start)/(end-start+1),0,1))
            first=min([x for x in (lost,contact_loss) if x is not None],default=None)
            last_valid=(n-1 if lost is None else max(0,lost-1))
            if spec['family']=='hold':
                production=None
            else:
                rec={'bench_rows':[442,n-1],'axis_thing':[1.,0.,0.],'degrees':90.,'pad_rows':50}
                production=ST.turn_of_runs(actual['obj'][None,:,3:].astype(float),actual['contact_found'][None],d['ref_thing'][sl,3:].astype(float),rec,
                    palm_q=actual['palm'][None,:,3:].astype(float),ref_palm_q=d['ref_wrist'][sl,3:].astype(float))
            production_good=bool(native_ok and production is not None and production['delivered'][0])
            good=bool(good and relative_error[-1]<=20)
            condition=({} if stage=='screen' else manifest['spread_table'][run])
            folder=out/f'{name}__run{run}';folder.mkdir()
            series=folder/'series.npz'
            np.savez_compressed(series,row=np.arange(n),time_s=np.arange(n)/50,
                reference_wrist=ref['wrist'],reference_object=ref['thing'],reference_fingers=ref['fingers'],
                actual_palm=actual['palm'],actual_object=actual['obj'],actual_fingers=actual['q'],
                target_signed_turn_deg=target,actual_signed_turn_deg=turn,relative_error_deg=relative_error,
                object_position_error_mm=pos,object_orientation_error_deg=ori,
                palm_position_error_mm=palm_pos,palm_orientation_error_deg=palm_ori,
                native_position_error_mm=actual['pos_err_mm'],native_orientation_error_deg=actual['ori_err_deg'],
                contact_found=actual['contact_found'],contact_distance_m=actual['contact_dist'],
                phase=np.array([phase(k,spec) for k in range(n)]))
            item={'name':name,'family':spec['family'],'duration_s':spec['duration_s'],'run':run,'perturbation':condition,
                'pivot_fraction':spec['pivot_fraction'],'pivot_thing_m':spec['pivot_thing_m'],'palm_origin_proxy_sweep_mm':spec['palm_origin_proxy_sweep_mm'],
                'production_delivered_with_native_tracking':production_good,'production_turn_evidence':production,
                'first_native_failure_position_mm':None if lost is None else float(actual['pos_err_mm'][lost]),
                'first_native_failure_orientation_deg':None if lost is None else float(actual['ori_err_deg'][lost]),
                'first_native_failure_contact_fingers':None if lost is None else int((actual['contact_found'][lost]>0).sum()),
                'last_tracked_row_is_before_turn_anchor':bool(last_valid<anchor),
                'rows':n,'motion_rows':[start,end],'anchor_row':anchor,'native_success':native_ok,
                'delivered_while_tracked_and_contact_retained':bool(good),'prefix_tracking_and_contact_valid':bool(prefix_ok),
                'first_native_failure_row':lost,'first_native_failure_time_s':None if lost is None else lost/50,
                'native_failure_after_motion_start_s':None if lost is None else (lost-start)/50,
                'first_native_failure_phase':phase(lost,spec),'first_sustained_contact_loss_row':contact_loss,
                'first_sustained_contact_loss_phase':phase(contact_loss,spec),
                'first_failure_row':first,'first_failure_phase':phase(first,spec),
                'motion_fraction_before_native_failure':fraction,
                'target_final_signed_turn_deg':float(target[-1]),'actual_final_signed_turn_deg':float(turn[-1]),
                'absolute_final_signed_turn_error':abs(float(turn[-1]-target[-1])),
                'final_relative_orientation_error_deg':float(relative_error[-1]),
                'actual_signed_turn_last_native_tracked_deg':float(turn[last_valid]),'last_native_tracked_row':last_valid,
                'reference_signed_turn_last_native_tracked_deg':float(target[last_valid]),
                'final_object_position_error_mm':float(pos[-1]),'final_object_orientation_error_deg':float(ori[-1]),
                'final_finger_contact':bool(contact[-1]),'motion_contact_fraction':float(contact[start:end+1].mean()),
                'maximum_zero_contact_gap_rows':maxgap,'prefix_maximum_zero_contact_gap_rows':maxprefix,
                'zero_contact_intervals_rows_inclusive':[[u,v-1] for u,v in turn_gaps],
                'initial_contact':bool(contact[0]),'first_finger_contact_row':int(np.flatnonzero(contact)[0]) if contact.any() else None,
                'initial_object_pose':actual['obj'][0].tolist(),'initial_palm_pose':actual['palm'][0].tolist(),
                'object_lift_at_row100_mm':float((actual['obj'][100,2]-actual['obj'][0,2])*1000),
                'object_lift_at_anchor_mm':float((actual['obj'][anchor,2]-actual['obj'][0,2])*1000),
                'series_file':str(series),'series_sha256':sha(series),'reference':spec['reference'],
                'reference_sha256':spec['reference_sha256'],
                'metric_note':'Geometric pose errors shown separately from native failure rule; post-failure motion is observed but not successful delivery.'}
            results.append(item)
    payload={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'stage':stage,'run_id':completion['run_id'],
        'native_record_sha256':sha(record),'analysis_script_sha256':sha(__file__),'native_keys_read':list(KEYS),
        'items':results,'task_success_claim':False,'F_training_permitted':False,
        'contact_gap_definition':'Five consecutive 50Hz rows without any finger-subtree contact; contact alone is not a stable-grasp certificate.',
        'signed_turn_definition':'Twist component about frozen anchor object +x of q_relative(anchor)^-1 q_relative(t); unwrap through time. Full relative quaternion error also supplied.',
        'measurements_note':'Pose arrays retain all rows after native failure. Row0 is measured reset state; native error metrics start at row1.'}
    write(S/f'{stage}_readout.json',payload)
    if stage=='screen':
        eligible=[x for x in results if x['family']!='hold']
        ranked=sorted(eligible,key=lambda x:(-int(x['production_delivered_with_native_tracking']),-int(x['prefix_tracking_and_contact_valid']),-int(x['native_success']),-x['motion_fraction_before_native_failure'],x['absolute_final_signed_turn_error'],x['final_object_position_error_mm'],x['duration_s'],x['name']))
        write(S/'confirmation_selection.json',{'utc':payload['utc'],'screen_readout_sha256':sha(S/'screen_readout.json'),
            'ranking_from_frozen_protocol':True,'ranked_names':[x['name'] for x in ranked],'selected':[x['name'] for x in ranked[:2]],'best_means_least_failed_if_no_delivery':True})
    for x in results:print(json.dumps({k:x[k] for k in ('name','run','native_success','prefix_tracking_and_contact_valid','first_native_failure_phase','native_failure_after_motion_start_s','actual_signed_turn_last_native_tracked_deg','actual_final_signed_turn_deg','maximum_zero_contact_gap_rows')}))

if __name__=='__main__':
    # Metric sanity checks cover quaternion sign and a known off-axis rotation.
    q=np.array([[1.,0,0,0],[np.sqrt(.5),np.sqrt(.5),0,0]])
    assert np.allclose(signed_turn(q,0),[0,90])
    assert np.allclose(signed_turn(q*np.array([[1],[-1]]),0),[0,90])
    off=np.array([[1.,0,0,0],[np.sqrt(.5),0,np.sqrt(.5),0]])
    assert np.allclose(signed_turn(off,0),[0,0])
    assert np.allclose(np.degrees(g.qangle(off,np.broadcast_to([1.,0,0,0],off.shape))),[0,90])
    assert gaps(np.array([False,True,True,False]))==[(1,3)]
    a=argparse.ArgumentParser();a.add_argument('stage',choices=['screen','confirmation']);main(a.parse_args().stage)
