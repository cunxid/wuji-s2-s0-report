"""New full-sequence bench study; scene plan is geometrically corrected but nails/arm absent."""
from pathlib import Path
import fcntl,importlib.util,json,sys
import numpy as np
R=Path('/home/jimmy/workspace/wuji-rl-gmt');T=R/'s2/outputs/harness_round/s0skill/tracknet';S=T/'gap/t01_handle_roll_screen_20261214';C=S/'composed'
sp=importlib.util.spec_from_file_location('study','/tmp/t01-handle-roll-study-20261214.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);u=m.u
sys.path.insert(0,str(T/'gt'));import gt_bench as gt
SRC=Path('/tmp/t01-handle-roll-corrected-intent-20261214.npz')

def freeze():
 assert not C.exists();assert u.sha(SRC)=='8fc9c383d3a21b2a092d43aa70fda6c85c1d3c5d9a51ca82aff98aa422966379'
 with np.load(m.B/'scene.npz',allow_pickle=False) as z:old_s={k:np.array(z[k],copy=True) for k in ('thing','wrist')}
 with np.load(m.B/'bench.npz',allow_pickle=False) as z:old_b={k:np.array(z[k],copy=True) for k in u.KEYS}
 with np.load(SRC,allow_pickle=False) as z:src={k:np.array(z[k],copy=True) for k in ('thing','wrist','fingers','phase','attach_row','release_row')}
 q=gt.qmul(gt.qnorm(old_b['thing'][0,3:]),gt.qconj(gt.qnorm(old_s['thing'][0,3:])))
 p=old_b['thing'][0,:3]-gt.qrot(q,old_s['thing'][0,:3])
 out=dict(src);errors={}
 for k in ('thing','wrist'):
  mapped=np.c_[gt.qrot(q,old_s[k][:204,:3])+p,gt.qmul(q,old_s[k][:204,3:])]
  errors[k]={'max_pos_mm':float(np.max(np.linalg.norm(mapped[:,:3]-old_b[k][:204,:3],axis=1))*1000),'max_angle_deg':float(np.max(np.degrees(gt.qangle(mapped[:,3:],old_b[k][:204,3:]))))}
  assert errors[k]['max_pos_mm']<.0001 and errors[k]['max_angle_deg']<.00001
  out[k]=np.c_[gt.qrot(q,src[k][:,:3])+p,gt.qnorm(gt.qmul(q,src[k][:,3:]))]
  out[k][:204]=old_b[k][:204]
 out['fingers'][:204]=old_b['fingers'][:204]
 out['has_interaction']=np.ones(1400,bool);out['has_interaction'][:204]=old_b['has_interaction'][:204]
 out['clip_frame']=np.full(1400,172,np.int32);out['clip_frame'][:204]=old_b['clip_frame'][:204];out['clip']=old_b['clip']
 out['phase'][:204]=old_b['phase'][:204]
 mg=u.load(T/'motion/motion_gen.py','compose_motion')
 other,meta=mg.build_turn_steps(out,'still',-30.,3,2.,np.array([0.,0.,1.]),None,'strokes',0.,mg.mesh_middle(m.ASSET),pivot=np.zeros(3),feed_per_turn=0.,base_row=541)
 for key in ('thing','wrist','fingers','clip_frame','phase','has_interaction'):
  other[key]=np.concatenate([other[key],out[key][942:]])
 other['release_row']=np.int64(1399)
 C.mkdir();defs=[];items=[]
 for name,ref,profile in [('t01_corrected_sequence_quintic6',out,'6s monotonic quintic'),('t01_corrected_sequence_strokes6',other,'3x30degree strokes, sixseconds total')]:
  for k in ('thing','wrist','fingers'):assert np.array_equal(ref[k][:204],old_b[k][:204]),(name,k)
  assert len(ref['thing'])==1400
  for k in ('thing','wrist'):assert np.isfinite(ref[k]).all() and np.max(abs(np.linalg.norm(ref[k][:,3:],axis=1)-1))<1e-5
  assert np.max(np.linalg.norm(ref['thing'][542:942,:3]-ref['thing'][541,:3],axis=1))<1e-7
  assert np.max(np.linalg.norm(ref['wrist'][542:942]-ref['wrist'][541],axis=1))<1e-7
  d=C/name;d.mkdir();np.savez_compressed(d/'reference.npz',**ref)
  specs={'name':name,'reference':str(d/'reference.npz'),'reference_sha256':u.sha(d/'reference.npz'),'rows':1400,'family':'composed','duration_s':6,
    'turn_anchor_row':591,'motion_rows':[592,891],'delivery_window_rows':[542,941],'delivery_pad_rows':50,'pickup_contact_start_row':61,
    'axis_thing':[0.,0.,1.],'pivot_thing_m':[0.,0.,0.],'handle_world_max_deviation_deg':0.,'reference_scope':'Corrected continuous intended sequence, on flat bench without nails or arm','profile':profile}
  defs.append(specs);u.write(d/'definition.json',specs)
  items.append({'name':name,'asset':'hammerS_local_mocap','asset_dir':str(m.ASSET),'supplier':'local_mocap','reference':specs['reference'],'reference_sha256':specs['reference_sha256'],'source':'composed_handle_roll_development_excluded_from_F'})
 proof={'utc':u.now(),'source_scene':str(SRC),'source_scene_sha256':u.sha(SRC),'scene_to_bench':{'position_m':p.tolist(),'quaternion_wxyz':q.tolist(),'derived_from':'paired original scene/bench row0 object poses','prefix_parity':errors},
   'exact_original_pickup_prefix_rows':[0,203],'nail_scene_executed':False,'new_factors':'Coupled carry heading before top stroke; correcthandleline roll; retained faceorientation forside strokes. Two profiles only differ during roll.',
   'scope':'Pure whole-body rigid mapping of BOTH mesh object and S0 wrist; no palm offset applied again. Native bench remains groundzero.',
   'all_passed':True,'items':defs,'source_pins':{str(x):u.sha(x) for x in [SRC,SRC.with_suffix('.json'),Path('/tmp/t01-handle-roll-corrected-intent-20261214.py'),Path(__file__),m.B/'scene.npz',m.B/'bench.npz']}}
 u.write(C/'protocol.json',proof);u.write(C/'manifest.json',{'items':items,'runs':1,'record_hand':True,'policy_batch':256,'unfilled_slots':'neutralized'})
 print(json.dumps(proof,indent=2))

def run():
 assert Path(sys.executable).absolute()==R/'.pixi/envs/default/bin/python'
 import warp,mujoco,torch
 p=json.loads((S/'protocol.json').read_text());am=json.loads((S/'report_pin_amendment.json').read_text());pins=p['source_pins'].copy();pins.pop(am['original_path']);pins[am['frozen_snapshot']]=am['original_expected_sha256'];pins[am['final_snapshot']]=am['final_sha256']
 c=json.loads((C/'protocol.json').read_text());pins.update(c['source_pins']);assert c['all_passed']
 audit=json.loads((C/'preflight_audit.json').read_text());assert audit['launch_admitted'] is True
 mf=C/'manifest.json';manifest=json.loads(mf.read_text());name=m.LABEL+'_composed';assert not (gt.GT/'runs'/name).exists() and not (C/'launch.json').exists()
 with (T/'runner/.chain.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
  for path,d in pins.items():assert u.sha(path)==d,('source drift',path)
  for item in manifest['items']:assert u.sha(item['reference'])==item['reference_sha256']
  resources={'ram_available_mib':gt.ram_available_mib(),'gpu_free_mib':gt.gpu_free_mib()};estimate=max(4096,gt.estimate_gpu_mib(2,True));assert resources['ram_available_mib']>=14336 and resources['gpu_free_mib']>=estimate+4096
  u.write(C/'launch.json',{'utc':u.now(),'run_id':name,'manifest_sha256':u.sha(mf),'audit_sha256':u.sha(C/'preflight_audit.json'),'resources':resources,'preflight_passed':True})
  try:
   table=gt.run_manifest(manifest,name,runs=1,protocol='copies',seed=42,record_hand=True,policy_batch=256,unfilled_slots='neutralized');u.write(C/'table.json',table)
   for path,d in pins.items():assert u.sha(path)==d,('postflight drift',path)
   u.write(C/'completion.json',{'utc':u.now(),'run_id':name,'record_sha256':u.sha(gt.GT/'runs'/name/'record.npz'),'state':'completed','task_scene_executed':False,'F_imported':False});print(json.dumps(table['summary'],indent=2))
  except BaseException as error:u.write(C/'failure.json',{'utc':u.now(),'error_type':type(error).__name__,'error':str(error)});raise
if __name__=='__main__':
 import argparse
 p=argparse.ArgumentParser();p.add_argument('stage',choices=['freeze','run']);a=p.parse_args();freeze() if a.stage=='freeze' else run()
