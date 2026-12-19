import os
for key in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):os.environ[key]='4'
import mujoco,numpy as np,json,time
from scipy.spatial.transform import Rotation
from scipy.optimize import least_squares
m=mujoco.MjModel.from_xml_path('/home/jimmy/workspace/wuji-rl-gmt/s2/benchmark/InHouse/daily50/t01_hammer_nail/scene.xml');d=mujoco.MjData(m);mujoco.mj_forward(m,d)
b=m.body('right_palm_link').id;grip=d.site('hammer_handle_grip').xpos.copy();rng=np.random.default_rng(41);limits=m.jnt_range[:7];jp=np.zeros((3,m.nv));jr=np.zeros((3,m.nv))
R0=np.diag([-1.,1.,-1.]);local=np.array([.045,0,.100]);results=[]
for angle in [0,-30,30,-60,60,90,-90]:
 R=Rotation.from_rotvec([0,np.deg2rad(angle),0]).as_matrix()@R0;p=grip-R@local
 def fun(q):
  d.qpos[:7]=q;mujoco.mj_forward(m,d)
  return np.r_[d.xpos[b]-p,.15*Rotation.from_matrix(R@d.xmat[b].reshape(3,3).T).as_rotvec()]
 best=None
 for n in range(30):
  q=rng.uniform(limits[:,0]+.02,limits[:,1]-.02) if n else np.zeros(7)
  r=least_squares(fun,q,bounds=(limits[:,0]+.001,limits[:,1]-.001),max_nfev=120,ftol=1e-7,xtol=1e-7,gtol=1e-7)
  cost=np.linalg.norm(r.fun)
  if best is None or cost<best['cost']:best={'angle':angle,'palm_xyz':p.tolist(),'R':R.tolist(),'q':r.x.tolist(),'cost':cost,'position_error':float(np.linalg.norm(r.fun[:3])),'rotation_error':float(np.linalg.norm(r.fun[3:])/.15)}
  if cost<.001:break
 results.append(best);print(best,flush=True)
json.dump(results,open('/tmp/t01_direct_physics_20261217/kinematic_solutions.json','w'),indent=2)
