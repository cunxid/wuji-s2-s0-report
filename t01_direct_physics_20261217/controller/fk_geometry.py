import mujoco,numpy as np
m=mujoco.MjModel.from_xml_path('/home/jimmy/workspace/wuji-rl-gmt/s2/benchmark/InHouse/daily50/t01_hammer_nail/scene.xml');d=mujoco.MjData(m);mujoco.mj_forward(m,d)
b=m.body('right_palm_link').id;R=d.xmat[b].reshape(3,3);p=d.xpos[b].copy();print('PALM R',R)
for s in ['right_finger1_tip','right_finger2_tip','right_finger3_tip','right_finger4_tip','right_finger5_tip']:print(s,R.T@(d.site(s).xpos-p))
for i in range(m.ngeom):
 if m.geom_bodyid[i]==b:print('PALMGEOM',m.geom(i).name,m.geom_pos[i],m.geom_size[i])
for curl in [0.5,1.,1.5]:
 for j in range(7,27):
  name=m.joint(j).name
  d.qpos[j]=0 if 'abd' in name else curl
 mujoco.mj_forward(m,d);print('CURL',curl)
 for s in ['right_finger1_tip','right_finger2_tip','right_finger3_tip','right_finger4_tip','right_finger5_tip']:print(s,R.T@(d.site(s).xpos-p))
