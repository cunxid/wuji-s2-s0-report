import os
for key in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):os.environ[key]='4'
import numpy as np,mujoco,json
from scipy.optimize import least_squares
m=mujoco.MjModel.from_xml_path('/home/jimmy/workspace/wuji-rl-gmt/s2/benchmark/InHouse/daily50/t01_hammer_nail/scene.xml');d=mujoco.MjData(m);mujoco.mj_forward(m,d);b=m.body('right_palm_link').id;p=d.xpos[b].copy();R=d.xmat[b].reshape(3,3).copy();rows=[]
for n,yy in zip(range(2,6),[.03,.0,-.025,-.045]):
 start=11+(n-2)*4;j=np.arange(start,start+4);sid=m.site(f'right_finger{n}_tip').id;target=np.array([.085,yy,.075]);seed=np.array([1.,0,1.,1.])
 def f(q):
  d.qpos[j]=q;mujoco.mj_forward(m,d);return np.r_[(R.T@(d.site_xpos[sid]-p)-target),.002*(q-seed)]
 o=least_squares(f,seed,bounds=(m.jnt_range[j,0]+.001,m.jnt_range[j,1]-.001),max_nfev=300)
 row={'finger':n,'q':o.x.tolist(),'tip_error_m':float(np.linalg.norm(o.fun[:3])),'tip_target':target.tolist(),'tip_actual':(target+o.fun[:3]).tolist()};rows.append(row);print(row)
json.dump(rows,open('/tmp/t01_direct_physics_20261217/finger_hook_solutions.json','w'),indent=2)
