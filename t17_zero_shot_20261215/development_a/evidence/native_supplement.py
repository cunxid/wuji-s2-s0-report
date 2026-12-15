import sys
assert sys.dont_write_bytecode
import json,hashlib
from pathlib import Path
import numpy as np
import trimesh
from measure import load_public,rotation
run=Path('/home/jimmy/workspace/wuji-rl-gmt/s2/outputs/harness_round/s0skill/tracknet/harness/runs/s0skill_v2_cases_direct_t17_shape_sorter_development_20261215_a_cnt/20261215T120406Z-4bd80024'); sha='77a2ce33154ceff61a4fd9b52ace1c84471bab2c7dfa6de572489b4c02841226'
d=load_public(run/'record.npz',sha); names=d['body_names'].tolist();oi=names.index('block');pi=names.index('right_palm_link');ti=names.index('table')
p=Path('/home/jimmy/workspace/wuji-rl-gmt/s2/outputs/harness_round/s0skill/tracknet/runner/attempts/t17_shape_sorter/pdevelopment_20261215_a/bundle_1')
with np.load(p/'scene.npz',allow_pickle=False) as z:sp=z['palm']
look=Path('/home/jimmy/workspace/wuji-rl-gmt/s2/outputs/harness_round/s0skill/tracknet/gap/t17_observer_capture_20261215/look_current');v=np.unique(np.asarray(trimesh.load(look/'gt/block.stl',process=False).vertices),axis=0)
r=rotation(d['xquat'][:,oi]);m=d['xpos'][:,oi]+r.apply(np.tile([0,.0075,0],(len(r),1)));end=r[-1].apply(v)+d['xpos'][-1,oi]
b1=d['c_body1'];b2=d['c_body2'];ct=d['c_tick'];force=d['c_force_max'];table=((b1==oi)&(b2==ti))|((b2==oi)&(b1==ti));table_positive=table&(force>0)
axis=r.apply(np.tile([0,0,1],(len(r),1)));tilt=np.rad2deg(np.arccos(np.clip(axis[:,2],-1,1)))
result={'record_sha256':sha,'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'offset_cost_mean_mm':{str(i):float(np.linalg.norm(d['ref_palm'][i:i+len(sp),:3]-sp[:,:3],axis=1).mean()*1000) for i in [218,219,220,221,222]},'final_mesh_bounds':np.stack([end.min(0),end.max(0)]).tolist(),'table_missing_contact_ticks':np.setdiff1d(np.arange(len(r)),np.unique(ct[table])).tolist(),'table_missing_positive_contact_ticks':np.setdiff1d(np.arange(len(r)),np.unique(ct[table_positive])).tolist(),'terminal_horizontal_displacement_from_start_mm':float(np.linalg.norm(m[-1,:2]-m[0,:2])*1000),'maximum_axis_tilt_deg':float(tilt.max()),'maximum_axis_tilt_native_row':int(tilt.argmax()),'early_samples':[{'native':i,'scene':i-220,'middle':m[i].tolist(),'tilt_deg':float(tilt[i]),'table_contact':bool(np.any(table&(ct==i))),'table_positive_contact':bool(np.any(table_positive&(ct==i)))} for i in [254,264,267,268,269,270,271,272,273,274,275,280,300]]}
Path('/tmp/t17_development_native_review_20261215/supplement.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
