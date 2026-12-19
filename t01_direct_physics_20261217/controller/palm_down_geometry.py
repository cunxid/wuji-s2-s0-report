import os
for key in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):os.environ[key]='4'
import mujoco,numpy as np,json
from scipy.spatial.transform import Rotation
from scipy.optimize import least_squares
m=mujoco.MjModel.from_xml_path('/home/jimmy/workspace/wuji-rl-gmt/s2/benchmark/InHouse/daily50/t01_hammer_nail/scene.xml');d=mujoco.MjData(m);mujoco.mj_forward(m,d)
b=m.body('right_palm_link').id;h=m.body('hammer').id;grip=d.site('hammer_handle_grip').xpos.copy();R=Rotation.from_rotvec([0,-np.pi/2,0]).as_matrix()@np.diag([-1.,1.,-1.]);lim=m.jnt_range[:7];seed=np.array(json.load(open('/tmp/t01_direct_physics_20261217/kinematic_solutions.json'))[0]['q'])
for x in [.045,.055,.065,.075]:
 for z in [.07,.085,.100,.115]:
  p=grip-R@np.array([x,0,z])
  def f(q):
   d.qpos[:7]=q;mujoco.mj_forward(m,d);return np.r_[d.xpos[b]-p,.16*Rotation.from_matrix(R@d.xmat[b].reshape(3,3).T).as_rotvec()]
  opt=least_squares(f,seed,bounds=(lim[:,0]+.001,lim[:,1]-.001),max_nfev=100)
  for curl in [.6,.8,1.,1.2,1.4]:
   d.qpos[7:27]=[.5,-.15,.5,.5,curl,0,curl,curl,curl,0,curl,curl,curl,0,curl,curl,curl,0,curl,curl];d.qpos[:7]=opt.x;mujoco.mj_forward(m,d)
   hit=[];other=[]
   for c in d.contact:
    a=int(m.geom_bodyid[c.geom1]);bb=int(m.geom_bodyid[c.geom2]);na=m.body(a).name;nb=m.body(bb).name
    if a==h and nb.startswith('right_') or bb==h and na.startswith('right_'):hit.append([na,nb,round(float(c.dist),4)])
    elif (na.startswith('right_') or nb.startswith('right_')) and (not na.startswith('right_') or not nb.startswith('right_')):other.append([na,nb,round(float(c.dist),4)])
   if hit and not other:print('GRASP',x,z,curl,'CONTACT',hit,'OTHER',other,flush=True)
