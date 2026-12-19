"""Read recorded states and recompute raw contact details with mj_forward only."""
import os
for key in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):os.environ[key]='4'
import argparse,pathlib,json,mujoco,numpy as np
p=argparse.ArgumentParser();p.add_argument('attempt');args=p.parse_args()
r=pathlib.Path('/home/jimmy/workspace/wuji-rl-gmt/s2/reports/dashboard/t01_direct_physics_20261217/artifacts')/args.attempt
a=np.load(r/'trace.npz');m=mujoco.MjModel.from_xml_path('/home/jimmy/workspace/wuji-rl-gmt/s2/benchmark/InHouse/daily50/t01_hammer_nail/scene.xml');d=mujoco.MjData(m);palm=m.body('right_palm_link').id;hammer=m.body('hammer').id;rows=[]
for t in [10.,11.,12.,12.5,13.,13.5,14.,14.5,15.]:
 i=np.argmin(abs(a['time']-t));d.qpos[:]=a['qpos'][i];d.qvel[:]=a['qvel'][i];d.ctrl[:]=a['ctrl'][i];mujoco.mj_forward(m,d);R=d.xmat[palm].reshape(3,3);cs=[]
 for ci,c in enumerate(d.contact):
  b1=m.geom_bodyid[c.geom1];b2=m.geom_bodyid[c.geom2];n1=m.body(b1).name;n2=m.body(b2).name
  if b1!=hammer and b2!=hammer:continue
  force=np.zeros(6);mujoco.mj_contactForce(m,d,ci,force)
  cs.append({'body1':n1,'body2':n2,'distance_m':float(c.dist),'normal_palm_frame':(R.T@c.frame[:3]).tolist(),'contact_wrench':force.tolist(),'contact_xyz':c.pos.tolist()})
 rows.append({'time':float(a['time'][i]),'hammer_xyz':d.xpos[hammer].tolist(),'palm_xyz':d.xpos[palm].tolist(),'handle_grip_palm_frame':(R.T@(d.site('hammer_handle_grip').xpos-d.xpos[palm])).tolist(),'contacts':cs})
(r/'contact_details.json').write_text(json.dumps({'analysis':'Offline mj_forward on saved qpos/qvel/ctrl only; no stepping or environmental hooks. Constraint solver warmstart can differ from rollout. Normal wrench component0 is compressive force.','states':rows},indent=2))
print(r/'contact_details.json')
