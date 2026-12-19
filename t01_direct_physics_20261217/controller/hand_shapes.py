exec(open('/tmp/t01_direct_physics_20261217/static_grasp.py').read().split('for x in [.025')[0])
p=grip-R@np.array([.045,0,.105])
def f(q):
 d.qpos[:7]=q;mujoco.mj_forward(m,d);return np.r_[d.xpos[b]-p,.16*Rotation.from_matrix(R@d.xmat[b].reshape(3,3).T).as_rotvec()]
opt=least_squares(f,seed,bounds=(lim[:,0]+.001,lim[:,1]-.001),max_nfev=100)
for mcp in [.3,.6,.9,1.2]:
 for pip in [.5,1.,1.5,2.]:
  for dip in [.5,1.,1.5]:
   d.qpos[7:27]=[.5,-.15,.5,.5]+[mcp,0,pip,dip]*4;d.qpos[:7]=opt.x;mujoco.mj_forward(m,d)
   hit=[];floor=[]
   for c in d.contact:
    a=int(m.geom_bodyid[c.geom1]);bb=int(m.geom_bodyid[c.geom2]);na=m.body(a).name;nb=m.body(bb).name
    if a==h and nb.startswith('right_') or bb==h and na.startswith('right_'):hit.append([na,nb,round(float(c.dist),4)])
    if (na=='table' and nb.startswith('right_')) or (nb=='table' and na.startswith('right_')):floor.append(round(float(c.dist),4))
   if not floor:print('SHAPE',mcp,pip,dip,'CONTACT',hit,flush=True)
