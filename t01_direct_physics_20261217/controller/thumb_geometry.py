import os
for key in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):os.environ[key]='4'
import mujoco,numpy as np,json
from scipy.optimize import least_squares
m=mujoco.MjModel.from_xml_path('/home/jimmy/workspace/wuji-rl-gmt/s2/benchmark/InHouse/daily50/t01_hammer_nail/scene.xml');d=mujoco.MjData(m);mujoco.mj_forward(m,d);b=m.body('right_palm_link').id;sid=m.site('right_finger1_tip').id;p=d.xpos[b].copy();R=d.xmat[b].reshape(3,3).copy();rng=np.random.default_rng(7);lim=m.jnt_range[7:11]
results=[]
for target in [[.065,.02,.055],[.065,.02,.065],[.060,.02,.06],[.055,.02,.06],[.055,.02,.075],[.065,.035,.075]]:
 def f(q):
  d.qpos[7:11]=q;mujoco.mj_forward(m,d);return R.T@(d.site_xpos[sid]-p)-target
 best=None
 for i in range(12):
  q=rng.uniform(lim[:,0]+.001,lim[:,1]-.001)
  o=least_squares(f,q,bounds=(lim[:,0]+.0001,lim[:,1]-.0001),max_nfev=150)
  if best is None or np.linalg.norm(o.fun)<best['err']:best={'target':target,'q':o.x.tolist(),'err':float(np.linalg.norm(o.fun)),'tip':(np.array(target)+o.fun).tolist()}
  if best['err']<.0001:break
 results.append(best);print(best,flush=True)
json.dump(results,open('/tmp/t01_direct_physics_20261217/thumb_solutions.json','w'),indent=2)
