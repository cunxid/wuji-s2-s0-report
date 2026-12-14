"""One-factor pivot study on the complete pickup prefix; offline development only."""
from pathlib import Path
import argparse, fcntl, importlib.util, json, sys
import numpy as np

spec = importlib.util.spec_from_file_location('prior_study', '/tmp/t01-turn-study-20261214.py')
u = importlib.util.module_from_spec(spec); spec.loader.exec_module(u)
R,T,B,ASSET = u.R,u.T,u.B,u.ASSET
S=T/'gap/t01_pivot_screen_20261214'
LABEL='study_t01_pivot_20261214'
BASE_ROW=441

def qrot(q,v):
    q=np.asarray(q,float);q=q/np.linalg.norm(q,axis=-1,keepdims=True)
    t=2*np.cross(q[...,1:],v)
    return v+q[...,:1]*t+np.cross(q[...,1:],t)

def freeze():
    assert not S.exists(), 'New study only; never replace earlier observations.'
    assert u.sha(B/'bench.npz')==u.BASE_SHA
    old=json.loads((T/'gap/t01_turn_screen_20261214/protocol.json').read_text())
    for p,d in old['source_pins'].items():
        assert u.sha(p)==d, ('baseline source drift',p)
    mg=u.load(T/'motion/motion_gen.py','pivot_motion')
    sys.path.insert(0,str(T/'model'))
    from runtime_identity import current_identity
    identity=current_identity()
    assert identity==old['runtime_identity']
    with np.load(B/'bench.npz',allow_pickle=False) as z:base={k:np.array(z[k],copy=True) for k in u.KEYS}
    middle=mg.mesh_middle(ASSET)
    obj=base['thing'][BASE_ROW]; palm=base['wrist'][BASE_ROW]
    proxy=qrot(mg._conj(obj[3:]),palm[:3]-obj[:3])
    asset=json.loads((ASSET/'asset.json').read_text())
    assert asset['active_collision_mesh']=='collision_decomposition.parts'
    parts=asset['collision_decomposition']['parts']
    assert len(parts)==8
    pins=dict(old['source_pins'])
    for part in parts:
        path=ASSET/part['path']
        assert u.sha(path)==part['sha256'], str(path)
        pins[str(path)]=u.sha(path)
    pins[str(Path(__file__))]=u.sha(__file__)
    protocol={**old,'utc':u.now(),'label':'t01_pivot_screen_20261214','source_pins':pins,
        'parent_protocol_sha256':u.sha(T/'gap/t01_turn_screen_20261214/protocol.json'),
        'intervention':'Only pivot perpendicular to frozen object +x changes within each wrist family. No new grasp, timing, axis, finger or runtime changes.',
        'families':['hold','fixed_wrist','assisted_wrist'],'motion_durations_s':[6],
        'pivot_fractions':[0.,.5,1.], 'pivot_midpoint_own_m':middle.tolist(),
        'reference_palm_origin_proxy_own_m':proxy.tolist(),
        'proxy_limit':'Reference palm/S0 wrist origin mapped into mesh object frame, not a measured contact centroid. x is held at mesh midpoint since translation along rotation axis has no effect.',
        'collision_parts_pinned':8,
        'primary_delivery':'Existing production world/palm-relative turn and full-window contact test AND no native loss through full reference. Hold controls judged by native tracking, not rotation.',
        'engineering_delivery_gate':{**old['engineering_delivery_gate'],'final_full_relative_orientation_error_deg_max':20},
        'ranking':['production_delivered_with_native_tracking desc','prefix_tracking_and_contact_valid desc','native_full_reference_success desc','motion_fraction_before_native_failure desc','absolute_final_signed_turn_error asc','final_object_position_error asc','name asc'],
        'stop':'One 7-reference screen then best two x nominal+five frozen perturbations, if admitted. No replacement of physical failures; source/schema/integrity errors stop new launches.'}
    S.mkdir(parents=True)
    u.write(S/'protocol.json',protocol)
    prefix_keys=('thing','wrist','fingers','clip_frame','phase','has_interaction')
    items=[]; contracts=[]
    for family in protocol['families']:
        for fraction in ([0.] if family=='hold' else protocol['pivot_fractions']):
            pivot=middle.copy();pivot[1:]+=fraction*(proxy[1:]-middle[1:])
            name='t01_hold_06s' if family=='hold' else f't01_{family}_pivot{round(fraction*100):03d}_06s'
            n=400
            if family=='hold':
                out=mg.hold_block(base,BASE_ROW,n)
                out['fingers']=np.concatenate([base['fingers'][:BASE_ROW+1],np.repeat(base['fingers'][BASE_ROW:BASE_ROW+1],n,axis=0)])
                out['has_interaction']=np.r_[base['has_interaction'][:BASE_ROW+1],np.ones(n,bool)]
                meta={'base_row':BASE_ROW,'window':[442,842],'commanded_total_deg':0}
            else:
                out,meta=mg.build_turn_steps(base,'still' if family=='fixed_wrist' else 'wrist',30.,3,2.,np.array([1.,0.,0.]),None,'strokes',0.,middle,pivot=pivot,feed_per_turn=0.,base_row=BASE_ROW)
                assert out is not None,meta
            assert len(out['thing'])==842
            for k in prefix_keys:assert np.array_equal(out[k][:442],base[k][:442]),(name,k)
            for k in ('thing','wrist','fingers'):assert np.isfinite(out[k]).all()
            for k in ('thing','wrist'):assert np.max(abs(np.linalg.norm(out[k][:,3:],axis=1)-1))<1e-5
            assert np.array_equal(out['fingers'][442:],np.repeat(base['fingers'][441:442],400,axis=0))
            if family!='assisted_wrist':assert np.array_equal(out['wrist'][442:],np.repeat(base['wrist'][441:442],400,axis=0))
            if fraction==0:
                oldname='t01_'+family+'_06s'
                with np.load(T/f'gap/t01_turn_screen_20261214/references/{oldname}/reference.npz',allow_pickle=False) as oldref:
                    for k in u.KEYS:assert np.array_equal(out[k],oldref[k]),(name,k,'original control mismatch')
            folder=S/'references'/name;folder.mkdir(parents=True)
            np.savez_compressed(folder/'reference.npz',**out)
            relative_point=qrot(mg._conj(out['wrist'][:,3:]),out['thing'][:,:3]+qrot(out['thing'][:,3:],proxy)-out['wrist'][:,:3])
            sweep=float(np.linalg.norm(relative_point[491:]-relative_point[491],axis=1).max()*1000)
            info={'name':name,'family':family,'duration_s':6,'pivot_fraction':fraction,'pivot_thing_m':pivot.tolist(),
                'palm_origin_proxy_sweep_mm':sweep,'reference':str(folder/'reference.npz'),'reference_sha256':u.sha(folder/'reference.npz'),
                'rows':842,'motion_rows':[492,791],'turn_anchor_row':491,'final_row':841,'generator':meta,
                'prefix':{k:u.signature(out[k][:442]) for k in prefix_keys}}
            u.write(folder/'definition.json',info);contracts.append(info)
            items.append({'name':name,'asset':'hammerS_local_mocap','asset_dir':str(ASSET),'supplier':'local_mocap',
                'reference':info['reference'],'reference_sha256':info['reference_sha256'],
                'source':'t01_pivot_development_excluded_from_F','config':{'runtime_identity':identity,'predictor_cohort_eligible':False}})
    for fraction in protocol['pivot_fractions']:
        a=next(x for x in contracts if x['family']=='fixed_wrist' and x['pivot_fraction']==fraction)
        b=next(x for x in contracts if x['family']=='assisted_wrist' and x['pivot_fraction']==fraction)
        with np.load(a['reference']) as az,np.load(b['reference']) as bz:
            assert np.array_equal(az['thing'],bz['thing']) and np.array_equal(az['fingers'],bz['fingers'])
    manifest={'items':items,'runs':1,'record_hand':True,'policy_batch':256,'unfilled_slots':'neutralized'}
    u.write(S/'screen_manifest.json',manifest)
    u.write(S/'reference_contracts.json',{'utc':u.now(),'all_passed':True,'items':contracts,'physics_steps':0,
        'protocol_sha256':u.sha(S/'protocol.json'),'manifest_sha256':u.sha(S/'screen_manifest.json')})
    print(json.dumps({'study':str(S),'contracts_passed':True,'candidates':[{k:x[k] for k in ('name','palm_origin_proxy_sweep_mm')} for x in contracts]},indent=2))

def run(stage):
    protocol=json.loads((S/'protocol.json').read_text())
    assert json.loads((S/'reference_contracts.json').read_text())['all_passed'] is True
    sys.path.insert(0,str(T/'gt'));import gt_bench as gt
    mf=S/(stage+'_manifest.json');manifest=json.loads(mf.read_text())
    count=1 if stage=='screen' else 6;kind='copies' if stage=='screen' else 'spread'
    name=LABEL+'_'+stage
    assert not (gt.GT/'runs'/name).exists() and not (S/(stage+'_launch.json')).exists()
    with (T/'runner/.chain.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        for p,d in protocol['source_pins'].items():assert u.sha(p)==d,('source drift',p)
        resources={'ram_available_mib':gt.ram_available_mib(),'gpu_free_mib':gt.gpu_free_mib()}
        estimate=max(4096,gt.estimate_gpu_mib(len(manifest['items'])*count,True))
        assert resources['ram_available_mib']>=14336 and resources['gpu_free_mib']>=estimate+4096,resources
        for item in manifest['items']:assert u.sha(item['reference'])==item['reference_sha256']
        if stage=='confirmation':assert manifest['spread_table']==u.PERTURBATIONS
        u.write(S/(stage+'_launch.json'),{'utc':u.now(),'run_id':name,'manifest_sha256':u.sha(mf),'resources':resources,
            'estimated_gpu_mib':estimate,'gpu_reserve_mib':4096,'rollouts':len(manifest['items'])*count,'preflight_passed':True})
        try:
            table=gt.run_manifest(manifest,name,runs=count,protocol=kind,seed=42,record_hand=True,policy_batch=256)
            u.write(S/(stage+'_table.json'),table)
            for p,d in protocol['source_pins'].items():assert u.sha(p)==d,('postflight source drift',p)
            u.write(S/(stage+'_completion.json'),{'utc':u.now(),'run_id':name,'record_sha256':u.sha(gt.GT/'runs'/name/'record.npz'),
                'state':'completed','table_sha256':u.sha(S/(stage+'_table.json')),'task_scene_executed':False,'F_imported':False})
            print(json.dumps(table['summary'],indent=2))
        except BaseException as error:
            u.write(S/(stage+'_failure.json'),{'utc':u.now(),'error_type':type(error).__name__,'error':str(error)})
            raise

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('stage',choices=['freeze','screen','confirmation']);a=p.parse_args()
    freeze() if a.stage=='freeze' else run(a.stage)
