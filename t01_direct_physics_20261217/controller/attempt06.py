"""Independent T01 attempt: original MJCF, raw MuJoCo, geometry FK/IK and actuators only."""
import os
for key in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS'): os.environ[key]='4'
os.environ['MUJOCO_GL']='egl'
import argparse,datetime,fcntl,hashlib,json,pathlib,subprocess,time,xml.etree.ElementTree as ET
import numpy as np
import mujoco
import imageio.v2 as imageio
from scipy.spatial.transform import Rotation
from scipy.optimize import least_squares

ROOT=pathlib.Path('/home/jimmy/workspace/wuji-rl-gmt')
BASE=ROOT/'s2/reports/dashboard/t01_direct_physics_20261217'
SCENE=ROOT/'s2/benchmark/InHouse/daily50/t01_hammer_nail/scene.xml'
START=json.loads(pathlib.Path('/tmp/t01_direct_physics_20261217/start.json').read_text())

def utc(): return datetime.datetime.now(datetime.timezone.utc).isoformat()
def write_json(path,obj): path.write_text(json.dumps(obj,indent=2))
def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def source_manifest():
    seen=set(); assets=set(); unresolved=[]
    def walk(p):
        p=p.resolve()
        if p in seen:return
        seen.add(p); x=ET.parse(p).getroot()
        compiler=x.find('compiler'); dirs={} if compiler is None else compiler.attrib
        for e in x.iter():
            f=e.get('file')
            if not f:continue
            candidates=[p.parent/f,SCENE.parent/f]
            if e.tag in ('mesh','skin'): candidates.insert(0,p.parent/dirs.get('meshdir','')/f)
            if e.tag=='texture': candidates.insert(0,p.parent/dirs.get('texturedir','')/f)
            found=next((c.resolve() for c in candidates if c.is_file()),None)
            if found is None:unresolved.append({'xml':str(p),'file':f});continue
            if e.tag in ('include','model'):walk(found)
            else:assets.add(found)
    walk(SCENE)
    return {'files':[{'path':str(p),'sha256':sha(p),'bytes':p.stat().st_size} for p in sorted(seen|assets)],'unresolved':unresolved,'controller_sha256':sha(pathlib.Path(__file__))}

def run(args):
    out=BASE/'artifacts'/args.name;out.mkdir(parents=True,exist_ok=True)
    begin=time.monotonic(); info={'name':args.name,'start_utc':utc(),'start_monotonic':begin,'deadline_monotonic':min(begin+460,START['deadline_monotonic']),'global_start':START,'source_manifest':source_manifest(),'custom_text_exposure':'Initial broad scene.xml read accidentally exposed embedded custom text. Disclosed before planning; no custom text values used in controller. No environmental hook code read/imported/executed.','estimated_memory_gib':2,'estimated_gpu_gib':1,'state_mutation_policy':'Simulation state uses only normal MjData reset and mj_step; IK writes a separate planning MjData, never live object qpos. Controller writes actuator ctrl only.'}
    available=int(next(x.split()[1] for x in pathlib.Path('/proc/meminfo').read_text().splitlines() if x.startswith('MemAvailable:')))*1024
    freegpu=int(subprocess.check_output(['nvidia-smi','--query-gpu=memory.free','--format=csv,noheader,nounits'],text=True).splitlines()[0])*1024**2
    info['resource_preflight']={'mem_available_gib':available/1024**3,'gpu_free_gib':freegpu/1024**3}
    assert available>=14*1024**3 and freegpu>=4*1024**3,'resource floor'
    write_json(out/'metadata.json',info)
    lock=open(ROOT/'s2/outputs/harness_round/s0skill/tracknet/runner/.chain.lock','a')
    while True:
        try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB);break
        except BlockingIOError:
            if time.monotonic()>min(begin+30,info['deadline_monotonic']):raise TimeoutError('coordination lock busy')
            time.sleep(.1)
    renderer=None;writer=None
    try:
        m=mujoco.MjModel.from_xml_path(str(SCENE));d=mujoco.MjData(m); k=mujoco.MjData(m)
        mujoco.mj_forward(m,d);mujoco.mj_forward(m,k)
        palm=m.body('right_palm_link').id; hammer=m.body('hammer').id
        arm=np.arange(7);left=np.arange(27,34);fingers=np.arange(7,27)
        motor=np.r_[arm,left];baseq=d.qpos.copy();limits=m.jnt_range[arm]
        joint_names=[m.joint(i).name for i in range(m.njnt)]
        site_names=['hammer_handle_grip','hammer_face','nail_top','frame_nail_top']
        sid=[m.site(s).id for s in site_names]
        grip0=d.site_xpos[sid[0]].copy();face0=d.site_xpos[sid[1]].copy();nail0=d.site_xpos[sid[2]].copy();side0=d.site_xpos[sid[3]].copy()
        handle_axis=d.xmat[hammer].reshape(3,3)[:,2].copy();handle_axis[2]=0;handle_axis/=np.linalg.norm(handle_axis)
        palm_normal=np.array([0.,0.,-1.]);R0=np.column_stack([palm_normal,handle_axis,np.cross(palm_normal,handle_axis)])
        grip_local=np.array([.065,0,.085])
        p0=grip0-R0@grip_local
        jp=np.zeros((3,m.nv));jr=np.zeros((3,m.nv))
        rng=np.random.default_rng(41)
        def ik(p,R,seed):
            def residual(q):
                k.qpos[:7]=q;mujoco.mj_forward(m,k)
                return np.r_[k.xpos[palm]-p,.16*Rotation.from_matrix(R@k.xmat[palm].reshape(3,3).T).as_rotvec()]
            best=None
            for trial in range(12):
                initial=seed if trial==0 else np.zeros(7) if trial==1 else rng.uniform(limits[:,0]+.01,limits[:,1]-.01)
                opt=least_squares(residual,np.clip(initial,limits[:,0]+.002,limits[:,1]-.002),bounds=(limits[:,0]+.001,limits[:,1]-.001),max_nfev=160,ftol=1e-8,xtol=1e-8,gtol=1e-8)
                error=np.linalg.norm(opt.fun)
                if best is None or error<best[0]:best=(error,opt.x.copy(),{'position_error_m':float(np.linalg.norm(opt.fun[:3])),'rotation_error_rad':float(np.linalg.norm(opt.fun[3:])/.16),'iterations':int(opt.nfev),'seed_trial':trial})
                if error<.0005:break
            return best[1],best[2]
        openhand=np.zeros(20);closehand=np.array([.65,-.15,.65,.65,1.05,0,1.25,1.05,1.05,0,1.25,1.05,1.05,0,1.25,1.05,1.05,0,1.25,1.05])
        if args.variant==2:closehand=np.array([.2111959725,-.6896107495,1.4318723889,-.0250644650]+[1.0,0,1.0,1.0]*4)
        preshape=openhand.copy();preshape[:4]=closehand[:4]
        # Bias the original position-servo targets to press the thumb against opposing fingers.
        squeeze_q,_=ik(p0,R0,baseq[:7]);k.qpos[:7]=squeeze_q;k.qpos[7:27]=closehand;mujoco.mj_forward(m,k)
        mujoco.mj_jacSite(m,k,jp,jr,m.site('right_finger1_tip').id)
        thumb_bias=(jp[:,7:11].T@(R0[:,2]*2.0))/m.actuator_gainprm[7:11,0]
        closehand[:4]=np.clip(closehand[:4]+thumb_bias,m.actuator_ctrlrange[7:11,0],m.actuator_ctrlrange[7:11,1])
        Ry=Rotation.from_rotvec(handle_axis*np.pi/2).as_matrix();Rtop=Ry@R0
        faceoffset=face0-grip0
        # This plan is geometric and runs even if the grasp fails, preserving observable failures.
        topgrip=nail0-Ry@faceoffset+np.array([0,0,.12]);topP=topgrip-Rtop@grip_local
        sidegrip=side0-faceoffset+np.array([-.12,0,0]);sideP=sidegrip-R0@grip_local
        phases=[];qprev=baseq[:7].copy();elapsed=0
        def add(name,duration,p=None,R=None,hand=None,description=''):
            nonlocal qprev,elapsed
            if p is None:q=qprev.copy();diag={'position_error_m':0,'rotation_error_rad':0}
            else:q,diag=ik(p,R,qprev)
            phase={'name':name,'start_s':elapsed,'end_s':elapsed+duration,'duration_s':duration,'target_arm_qpos':q.tolist(),'target_palm_xyz':None if p is None else p.tolist(),'target_palm_rotation':None if R is None else R.tolist(),'target_finger_qpos':(openhand if hand is None else hand).tolist(),'ik':diag,'description':description}
            phases.append(phase);qprev=q;elapsed+=duration
        add('settle_and_hold_original_start',1.0,description='Hold both arms with gravity compensated PD; let hammer settle physically.')
        qprev=ik(p0,R0,baseq[:7])[0]
        add('approach_above_handle',4.0,p0+[0,0,.16],R0,preshape,description='Pre-shape opposing thumb and move palm down above original handle site, fingers across handle axis.')
        add('descend_to_handle',4.0,p0,R0,preshape,description='Pre-shaped opposing thumb and open fingers descend with fingertips above table; no object state changes.')
        add('close_fingers',3.0,p0,R0,closehand,description='Close four fingers against opposing thumb; original thumb position servos receive a bounded geometry-derived 2 N squeeze bias.')
        hookhand=closehand.copy()
        hookhand[4:]=[1.0296732066,-.2408831428,.6777535497,.7501646897,1.1669951525,.0142732485,.5889225185,.6411401232,1.0074073020,.1476634200,.6226030427,.7030253755,.8980419421,.2101569292,.5437935632,.6477192412]
        add('lift_to_hook_height',.8,p0+[0,0,.035],R0,closehand,description='Lift35mm using opposed pinch to clear space for fingertip support.')
        add('hook_fingers_under_handle',.8,p0+[0,0,.035],R0,hookhand,description='FK-solved fingertips move below the handle to support its weight after clearing the table.')
        closehand=hookhand
        add('lift_and_retain',3.0,p0+[0,0,.18],R0,closehand,description='Raise hand18cm while keeping fingertip support and opposed thumb.')
        add('orient_face_for_top_nail',4.0,topP,Rtop,closehand,description='Rotate hand and transport predicted face above flat-board nail.')
        add('top_nail_downstroke_1',.45,topP+[0,0,-.13],Rtop,closehand)
        add('top_nail_retract_1',.85,topP,Rtop,closehand)
        add('top_nail_downstroke_2',.45,topP+[0,0,-.13],Rtop,closehand)
        add('top_nail_retract_2',.85,topP,Rtop,closehand)
        rollhand=closehand.copy();rollhand[[0,1,2,3]]=[.4,.2,.4,.4];rollhand[[4,8]]-=.25
        add('finger_roll_begin',1.2,topP+[0,0,.08],Rtop,rollhand,description='Relax thumb/index while other fingers retain; attempt axial reorientation during hand rotation.')
        add('finger_roll_and_regrasp',3.0,sideP,R0,closehand,description='Return striking face toward upright nail; relative roll is not assumed; quaternion traces are recorded.')
        add('side_nail_forward_stroke_1',.45,sideP+[.13,0,0],R0,closehand)
        add('side_nail_retract_1',.85,sideP,R0,closehand)
        add('side_nail_forward_stroke_2',.45,sideP+[.13,0,0],R0,closehand)
        add('side_nail_retract_2',.85,sideP,R0,closehand)
        add('return_above_original_handle',3.0,p0+[0,0,.16],R0,closehand)
        add('lower_tool',2.0,p0,R0,closehand)
        add('release',1.5,p0,R0,openhand)
        add('retreat',2.0,p0+[0,0,.16],R0,openhand)
        H0=d.xmat[hammer].reshape(3,3).copy();object_in_palm=R0.T@(d.xpos[hammer]-p0)
        for ph in phases:
            if ph['target_palm_xyz'] is not None:
                Rp=np.array(ph['target_palm_rotation']);pp=np.array(ph['target_palm_xyz']);Hp=Rp@R0.T@H0
                ph['predicted_hammer_xyz_if_retained']=(pp+Rp@object_in_palm).tolist()
                xyzw=Rotation.from_matrix(Hp).as_quat();ph['predicted_hammer_quat_wxyz_if_retained']=np.r_[xyzw[3],xyzw[:3]].tolist()
        # Dense commands are frozen before live physics; local IK follows Cartesian paths.
        dense_time=[];dense_phase=[];dense_q=[];dense_p=[];dense_R=[];dense_errors=[]
        qlast=baseq[:7].copy()
        for pi,ph in enumerate(phases):
            startq=baseq[:7] if pi==0 else np.array(phases[pi-1]['target_arm_qpos'])
            startfinger=openhand if pi==0 else np.array(phases[pi-1]['target_finger_qpos'])
            endq=np.array(ph['target_arm_qpos']);endfinger=np.array(ph['target_finger_qpos'])
            startp=np.array(phases[pi-1]['target_palm_xyz']) if pi>=2 else None
            startr=np.array(phases[pi-1]['target_palm_rotation']) if pi>=2 else None
            endp=np.array(ph['target_palm_xyz']) if ph['target_palm_xyz'] is not None else None
            endr=np.array(ph['target_palm_rotation']) if ph['target_palm_rotation'] is not None else None
            for tt in np.linspace(ph['start_s'],ph['end_s'],int(np.ceil(ph['duration_s']/.025))+1):
                if dense_time and tt<=dense_time[-1]+1e-10:continue
                a=np.clip((tt-ph['start_s'])/ph['duration_s'],0,1);u=a*a*(3-2*a)
                if pi<2:
                    qcmd=startq+(endq-startq)*u;k.qpos[:7]=qcmd;mujoco.mj_forward(m,k);pcmd=k.xpos[palm].copy();rcmd=k.xmat[palm].reshape(3,3).copy();ee=0.
                else:
                    pcmd=startp+(endp-startp)*u;rv=Rotation.from_matrix(endr@startr.T).as_rotvec();rcmd=Rotation.from_rotvec(rv*u).as_matrix()@startr
                    qcmd=qlast.copy()
                    for local_it in range(55):
                        k.qpos[:7]=qcmd;mujoco.mj_forward(m,k)
                        er=Rotation.from_matrix(rcmd@k.xmat[palm].reshape(3,3).T).as_rotvec();ep=pcmd-k.xpos[palm];err=np.r_[ep,.16*er]
                        if np.linalg.norm(err)<.00008:break
                        mujoco.mj_jacBody(m,k,jp,jr,palm);J=np.vstack((jp[:,:7],jr[:,:7]*.16));dq=J.T@np.linalg.solve(J@J.T+np.eye(6)*.00002,err)
                        qcmd=np.clip(qcmd+np.clip(dq,-.04,.04),limits[:,0]+.002,limits[:,1]-.002)
                    ee=float(np.linalg.norm(err))
                qfull=baseq.copy();qfull[:7]=qcmd;qfull[7:27]=startfinger+(endfinger-startfinger)*u
                dense_time.append(tt);dense_phase.append(pi);dense_q.append(qfull);dense_p.append(pcmd);dense_R.append(rcmd);dense_errors.append(ee);qlast=qcmd.copy()
            ph['target_arm_qpos']=qlast.tolist()
            k.qpos[:7]=qlast;mujoco.mj_forward(m,k)
            if endp is not None:ph['ik']={'position_error_m':float(np.linalg.norm(k.xpos[palm]-endp)),'rotation_error_rad':float(np.linalg.norm(Rotation.from_matrix(endr@k.xmat[palm].reshape(3,3).T).as_rotvec()))}
        dense_time=np.asarray(dense_time);dense_phase=np.asarray(dense_phase);dense_q=np.asarray(dense_q);dense_p=np.asarray(dense_p);dense_R=np.asarray(dense_R)
        np.savez_compressed(out/'dense_plan.npz',time=dense_time,phase=dense_phase,qpos=dense_q,palm_xyz=dense_p,palm_rotation=dense_R,ik_error=np.array(dense_errors))
        plan={'task_prompt':'Drive both nails flush: the nail on top of the flat wood offcut and the side nail in the upright offcut. Keep holding the handle and roll the hammer in your fingers about the handle long axis to turn its striking face between the two nail directions.','created_utc':utc(),'created_monotonic':time.monotonic(),'duration_s':elapsed,'phases':phases,'observed_initial_sites':{n:d.site_xpos[i].tolist() for n,i in zip(site_names,sid)},'grip_assumption_palm_local':grip_local.tolist(),'thumb_position_target_bias':thumb_bias.tolist(),'thumb_nominal_squeeze_force_N':2.0,'finger_servo_model_changed':False,'dense_plan_file':'dense_plan.npz','dense_plan_max_weighted_ik_error':float(max(dense_errors)),'dense_plan_max_joint_step_rad':float(np.max(np.abs(np.diff(dense_q[:,:7],axis=0)))),'control':'Dense Cartesian palm paths at 40 Hz, local Jacobian IK and linear joint interpolation between frozen samples. Raw MuJoCo FK with bounded multi-start least-squares IK; palm-down approach aligned to physical handle axis. Original arm torque motors receive gravity/bias plus PD. Original finger position servos receive joint targets. No object forces, attachment, teleportation or model changes.'}
        write_json(out/'plan.json',plan)
        info['first_planned_utc']=plan['created_utc'];info['model']={'mujoco_version':mujoco.__version__,'nq':m.nq,'nv':m.nv,'nu':m.nu,'nbody':m.nbody,'ngeom':m.ngeom,'timestep':float(m.opt.timestep),'integrator':int(m.opt.integrator),'solver':int(m.opt.solver),'iterations':int(m.opt.iterations),'gravity':m.opt.gravity.tolist(),'environmental_custom_text_present':bool(m.ntext),'environmental_hooks_executed':False};info['joint_names']=joint_names;info['site_names']=site_names
        write_json(out/'metadata.json',info)
        print('PLAN',out/'plan.json','duration',elapsed,'IK errors',[(x['name'],round(x['ik']['position_error_m'],3)) for x in phases],flush=True)
        renderer=mujoco.Renderer(m,height=480,width=640)
        cam=mujoco.MjvCamera();cam.lookat[:]=[-.4,-.35,1.08];cam.distance=1.10;cam.azimuth=140;cam.elevation=-30
        writer=imageio.get_writer(str(out/'attempt.mp4'),fps=25,codec='libx264',quality=7,macro_block_size=16,ffmpeg_params=['-threads','2'])
        fields={key:[] for key in ('time','phase','qpos','qvel','ctrl','palm_xyz','palm_quat','hammer_xyz','hammer_quat','site_xyz','contact_counts','loaded_hand_contact_counts','opposed_loaded_hand_contacts','hammer_nail_contacts','hammer_contact_force','joint_target','qpos_target','palm_target')}
        kp=np.array([220,220,180,180,90,75,65]);kd=np.array([25,25,20,20,8,7,6]);pidx=0;lastreport=time.monotonic();initial_h=d.xpos[hammer].copy();startsim=time.monotonic()
        info['first_observed_utc']=utc();info['first_observed_monotonic']=startsim;write_json(out/'metadata.json',info)
        max_arm_error=0.;simulation_completed=False
        for step in range(int(np.ceil(elapsed/m.opt.timestep))+1):
            if time.monotonic()>info['deadline_monotonic']-15:break
            if step%4==0:mujoco.mj_forward(m,d)
            t=float(d.time)
            while pidx<len(phases)-1 and t>phases[pidx]['end_s']:pidx+=1
            ph=phases[pidx];prevq=baseq[:7] if pidx==0 else np.array(phases[pidx-1]['target_arm_qpos']);prevhand=openhand if pidx==0 else np.array(phases[pidx-1]['target_finger_qpos'])
            a=np.clip((t-ph['start_s'])/ph['duration_s'],0,1);u=a*a*(3-2*a)
            di=min(max(int(np.searchsorted(dense_time,t,side='right'))-1,0),len(dense_time)-2);dt=dense_time[di+1]-dense_time[di];du=np.clip((t-dense_time[di])/dt,0,1)
            commanded_q=dense_q[di]+(dense_q[di+1]-dense_q[di])*du
            target=commanded_q[:7];vel=(dense_q[di+1,:7]-dense_q[di,:7])/dt
            d.ctrl[:7]=np.clip(d.qfrc_bias[:7]+kp*(target-d.qpos[:7])+kd*(vel-d.qvel[:7]),m.actuator_ctrlrange[:7,0],m.actuator_ctrlrange[:7,1])
            d.ctrl[27:34]=np.clip(d.qfrc_bias[27:34]+kp*(baseq[27:34]-d.qpos[27:34])-kd*d.qvel[27:34],m.actuator_ctrlrange[27:34,0],m.actuator_ctrlrange[27:34,1])
            d.ctrl[7:27]=commanded_q[7:27];d.ctrl[34:54]=0
            max_arm_error=max(max_arm_error,float(np.max(np.abs(target-d.qpos[:7]))))
            if step%4==0:
                handcontacts=set();loadedcontacts=set();loadednormals=[];nailcontacts=[0,0];hforce=0.
                for ci in range(d.ncon):
                    c=d.contact[ci];b1=int(m.geom_bodyid[c.geom1]);b2=int(m.geom_bodyid[c.geom2]);other=b2 if b1==hammer else b1 if b2==hammer else -1
                    if other<0:continue
                    if m.body(other).name.startswith('right_'):handcontacts.add(other)
                    if other==m.body('nail').id:nailcontacts[0]+=1
                    if other==m.body('frame_nail').id:nailcontacts[1]+=1
                    force=np.zeros(6);mujoco.mj_contactForce(m,d,ci,force);hforce+=float(np.linalg.norm(force[:3]))
                    if m.body(other).name.startswith('right_') and force[0]>.05:
                        loadedcontacts.add(other);loadednormals.append(c.frame[:3].copy()*(1 if b2==hammer else -1))
                qgoal=baseq.copy();qgoal[:7]=target;qgoal[7:27]=d.ctrl[7:27]
                values={'time':t,'phase':pidx,'qpos':d.qpos.copy(),'qvel':d.qvel.copy(),'ctrl':d.ctrl.copy(),'palm_xyz':d.xpos[palm].copy(),'palm_quat':d.xquat[palm].copy(),'hammer_xyz':d.xpos[hammer].copy(),'hammer_quat':d.xquat[hammer].copy(),'site_xyz':d.site_xpos[sid].copy(),'contact_counts':len(handcontacts),'loaded_hand_contact_counts':len(loadedcontacts),'opposed_loaded_hand_contacts':any(float(x@y)<-.5 for x in loadednormals for y in loadednormals),'hammer_nail_contacts':nailcontacts,'hammer_contact_force':hforce,'joint_target':target.copy(),'qpos_target':qgoal,'palm_target':dense_p[di]+(dense_p[di+1]-dense_p[di])*du}
                for key,value in values.items():fields[key].append(value)
            if step%20==0:
                renderer.update_scene(d,camera='front');aimg=renderer.render().copy();renderer.update_scene(d,camera=cam);bimg=renderer.render().copy();writer.append_data(np.concatenate([aimg,bimg],axis=1))
                if step==0:imageio.imwrite(out/'initial.png',np.concatenate([aimg,bimg],axis=1))
            if time.monotonic()-lastreport>20:
                print('PROGRESS',round(t,2),ph['name'],'hammer',np.round(d.xpos[hammer],3).tolist(),'elapsed_wall',round(time.monotonic()-begin,1),flush=True);lastreport=time.monotonic()
            mujoco.mj_step(m,d)
            if not np.all(np.isfinite(d.qpos)):raise FloatingPointError('non-finite state')
        mujoco.mj_forward(m,d)
        simulation_completed=float(d.time)>=elapsed
        writer.close();writer=None
        renderer.update_scene(d,camera=cam);imageio.imwrite(out/'final.png',renderer.render());renderer.close();renderer=None
        arr={key:np.asarray(value) for key,value in fields.items()};np.savez_compressed(out/'trace.npz',**arr)
        # Observations are physical measurements, not a benchmark verdict.
        lift=arr['hammer_xyz'][:,2]-initial_h[2];held=arr['contact_counts']>=2
        graspdist=np.linalg.norm(arr['site_xyz'][:,0]-arr['palm_xyz'],axis=1)
        liftphase=np.isin(arr['phase'],[i for i,x in enumerate(phases) if 'lift' in x['name'] or 'hook_fingers' in x['name']]); retained=liftphase & held & (lift>.03)
        topjid=m.joint('nail_slide_joint').qposadr[0];sidejid=m.joint('frame_nail_slide_joint').qposadr[0]
        result={'status':'recorded_physical_attempt_no_official_grade','completed_planned_sequence':simulation_completed,'simulation_seconds':float(d.time),'wall_seconds':time.monotonic()-begin,'finish_utc':utc(),'first_planned_utc':info['first_planned_utc'],'first_observed_utc':info['first_observed_utc'],'initial_hammer_xyz':initial_h.tolist(),'final_hammer_xyz':d.xpos[hammer].tolist(),'max_hammer_height_gain_m':float(lift.max()),'max_distinct_hand_contact_links':int(arr['contact_counts'].max()),'samples_with_two_hand_contact_links':int(held.sum()),'lift_phase_samples_with_two_links_and_height_gain_over_3cm':int(retained.sum()),'max_top_nail_contact_count':int(arr['hammer_nail_contacts'][:,0].max()),'max_side_nail_contact_count':int(arr['hammer_nail_contacts'][:,1].max()),'nail_slide_range_m':[float(arr['qpos'][:,topjid].min()),float(arr['qpos'][:,topjid].max())],'side_nail_slide_range_m':[float(arr['qpos'][:,sidejid].min()),float(arr['qpos'][:,sidejid].max())],'max_arm_tracking_error_rad':max_arm_error,'limitations':['Raw MuJoCo only: scene-declared environmental hooks were not executed; nail task effects may be incomplete.','No harness, rule or official success evaluation.','Initial broad scene read exposed custom text; disclosed; controller and observations do not use its values.','Finger roll phase is a commanded attempt; retained in-hand roll is not assumed.'],'artifacts':{'video':'attempt.mp4','trace':'trace.npz','plan':'plan.json','metadata':'metadata.json'}}
        spans=np.diff(np.r_[False,retained,False].astype(int));starts=np.flatnonzero(spans==1);ends=np.flatnonzero(spans==-1)
        result['longest_lift_phase_two_link_contact_seconds']=float(max(ends-starts,default=0)*4*m.opt.timestep)
        result['pose_cache_synchronized']=True
        result['max_loaded_hand_contact_links']=int(arr['loaded_hand_contact_counts'].max())
        result['opposed_loaded_contact_samples']=int(arr['opposed_loaded_hand_contacts'].sum())
        result['lift_samples_with_opposed_loaded_contacts_and_3cm_gain']=int((retained & arr['opposed_loaded_hand_contacts']).sum())
        result['dense_plan_max_weighted_ik_error']=float(max(dense_errors))
        result['dense_plan_max_joint_step_rad']=float(np.max(np.abs(np.diff(dense_q[:,:7],axis=0))))
        result['artifacts']['dense_plan']='dense_plan.npz'
        result['max_ik_endpoint_position_error_m']=float(max(x['ik']['position_error_m'] for x in phases))
        result['max_ik_endpoint_rotation_error_rad']=float(max(x['ik']['rotation_error_rad'] for x in phases))
        result['observable_outcome']='No retained lift observed.' if not retained.any() else 'Some lift samples show multi-link hand contact; inspect trace and video for retention.'
        write_json(out/'result.json',result);print('RESULT',json.dumps(result),flush=True)
    finally:
        if writer is not None:writer.close()
        if renderer is not None:renderer.close()
        fcntl.flock(lock,fcntl.LOCK_UN);lock.close()

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--name',default='attempt01');parser.add_argument('--variant',type=int,default=1);run(parser.parse_args())
