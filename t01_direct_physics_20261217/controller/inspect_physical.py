import os
os.environ['MUJOCO_GL']='egl'
import time,json,fcntl,pathlib,mujoco,numpy as np,imageio.v3 as iio
p=pathlib.Path('/home/jimmy/workspace/wuji-rl-gmt')
lock=open(p/'s2/outputs/harness_round/s0skill/tracknet/runner/.chain.lock','a')
fcntl.flock(lock,fcntl.LOCK_EX)
m=mujoco.MjModel.from_xml_path(str(p/'s2/benchmark/InHouse/daily50/t01_hammer_nail/scene.xml'));d=mujoco.MjData(m);mujoco.mj_forward(m,d)
print('MODEL',m.nq,m.nv,m.nu,m.nbody,m.ngeom,m.opt.timestep,flush=True)
for i in range(m.njnt):print('JOINT',i,m.joint(i).name,'pos',m.jnt_qposadr[i],'dof',m.jnt_dofadr[i],'range',m.jnt_range[i].tolist(),'q0',d.qpos[m.jnt_qposadr[i]],flush=True)
for i in range(m.nu):print('ACTUATOR',i,m.actuator(i).name,'joint',m.actuator_trnid[i,0], 'range',m.actuator_ctrlrange[i].tolist(),'gain',m.actuator_gainprm[i,:3].tolist(),'bias',m.actuator_biasprm[i,:3].tolist(),flush=True)
for i in range(m.nbody):
 if any(w in m.body(i).name.lower() for w in ['hand','palm','wrist','hammer','nail','finger','right']):print('BODY',i,m.body(i).name,d.xpos[i].tolist(),flush=True)
for i in range(m.nsite):print('SITE',i,m.site(i).name,d.site_xpos[i].tolist(),flush=True)
for i in range(m.ncam):print('CAMERA',i,m.camera(i).name,flush=True)
r=mujoco.Renderer(m,height=720,width=960);r.update_scene(d,camera='front');iio.imwrite('/tmp/t01_direct_physics_20261217/initial.png',r.render());r.close()
fcntl.flock(lock,fcntl.LOCK_UN)
