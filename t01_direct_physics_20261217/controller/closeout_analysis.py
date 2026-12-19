"""Audit this independent batch's own artifacts, source hashes and original asset hashes."""
import os
for key in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):os.environ[key]='4'
import pathlib,json,hashlib,datetime,time,fcntl,shutil
import numpy as np
import imageio.v2 as imageio
ROOT=pathlib.Path('/home/jimmy/workspace/wuji-rl-gmt');BASE=ROOT/'s2/reports/dashboard/t01_direct_physics_20261217';A=BASE/'artifacts';C=BASE/'controller';TMP=pathlib.Path('/tmp/t01_direct_physics_20261217')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
start=json.loads((TMP/'start.json').read_text());attempts=[]
diagnoses={
 'attempt01':'No hand-hammer contact. Endpoint IK residuals were6.8–21.1cm; hammer stayed still.',
 'attempt02':'Accurate endpoint IK, but intermediate hand/table collisions prevented acquisition. Later empty-hand contact knocked the hammer; height peak had no hand contact.',
 'attempt03':'Continuous Cartesian acquisition reached correctly. Ring/pinky contacts were same-side without opposing thumb; tool slid toward wrist and slipped.',
 'attempt04b':'Opposing thumb produced a brief supported lift, then the grasp slipped before transport.',
 'attempt05':'Best partial: loaded opposed hand contacts support an airborne hammer around13–14s; peak body rise8.10cm. It drops by14.5s and lands on floor. No nail contact.',
 'attempt06':'Added fingertips-under-handle phase did not stabilize retention; transient supported lift then slip.',
 'attempt07':'Tighter flexed-thumb posture failed to acquire opposed loaded contact. Dense IK path remained within0.08mm; no retained lift or strike.'}
for name in diagnoses:
 d=A/name;m=json.loads((d/'metadata.json').read_text());r=json.loads((d/'result.json').read_text());p=C/(name+'.py');tr=np.load(d/'trace.npz')
 reader=imageio.get_reader(d/'attempt.mp4');vm=reader.get_meta_data();frames=reader.count_frames();reader.close()
 entry={'name':name,'start_utc':m['start_utc'],'first_planned_utc':r['first_planned_utc'],'first_observed_utc':r['first_observed_utc'],'finish_utc':r['finish_utc'],'wall_seconds':r['wall_seconds'],'simulation_seconds':r['simulation_seconds'],'source':str(p.relative_to(BASE)),'source_sha256':sha(p),'source_matches_recorded_sha':sha(p)==m['source_manifest']['controller_sha256'],'trace_samples':len(tr['time']),'qpos_shape':list(tr['qpos'].shape),'trace_finite':bool(all(np.isfinite(tr[k]).all() for k in tr.files if np.issubdtype(tr[k].dtype,np.number))),'time_strictly_increasing':bool(np.all(np.diff(tr['time'])>0)),'video_frames':frames,'video_fps':vm['fps'],'video_size':list(vm['size']),'video_duration_s':vm['duration'],'result':str((d/'result.json').relative_to(BASE)),'video':str((d/'attempt.mp4').relative_to(BASE)),'trace':str((d/'trace.npz').relative_to(BASE)),'plan':str((d/'plan.json').relative_to(BASE)),'max_height_gain_m':r['max_hammer_height_gain_m'],'max_hammer_top_nail_contacts':r['max_top_nail_contact_count'],'max_hammer_side_nail_contacts':r['max_side_nail_contact_count'],'diagnosis':diagnoses[name]}
 if (d/'dense_plan.npz').exists():entry['dense_plan']=str((d/'dense_plan.npz').relative_to(BASE));entry['dense_plan_sha256']=sha(d/'dense_plan.npz')
 attempts.append(entry)
 log=TMP/(name+'.log')
 if log.exists():shutil.copy2(log,d/'run.log')
first=json.loads((A/'attempt01/metadata.json').read_text());asset_results=[]
for f in first['source_manifest']['files']:
 p=pathlib.Path(f['path']);asset_results.append({'path':str(p),'sha256':sha(p),'matches_original':sha(p)==f['sha256']})
active=[]
for proc in pathlib.Path('/proc').iterdir():
 if not proc.name.isdigit():continue
 try:
  argv=proc.joinpath('cmdline').read_bytes().split(b'\0');argv=[x.decode(errors='replace') for x in argv if x]
  if argv and pathlib.Path(argv[0]).name.startswith(('python','ffmpeg')) and len(argv)>1 and any(str(C) in arg or str(A)+'/attempt' in arg for arg in argv[1:]) and int(proc.name)!=os.getpid():active.append({'pid':int(proc.name),'argv':argv})
 except (FileNotFoundError,PermissionError,ProcessLookupError):pass
lockfile=ROOT/'s2/outputs/harness_round/s0skill/tracknet/runner/.chain.lock';lock=open(lockfile,'a')
try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB);lock_available=True;fcntl.flock(lock,fcntl.LOCK_UN)
except BlockingIOError:lock_available=False
finally:lock.close()
for name in ['finger_hook_geometry.py']:
 if (TMP/name).exists():shutil.copy2(TMP/name,C/name)
if (TMP/'finger_hook_solutions.json').exists():shutil.copy2(TMP/'finger_hook_solutions.json',A/'finger_hook_solutions.json')
closed=datetime.datetime.now(datetime.timezone.utc).isoformat()
closeout={'status':'CLOSED_UNSUCCESSFUL_TASK_ATTEMPT_WITH_TRANSIENT_GRASP_PROGRESS','start':start,'closed_utc':closed,'closed_monotonic':time.monotonic(),'within_original_deadline':time.monotonic()<start['deadline_monotonic'],'completed_physics_rollouts':len(attempts),'planning_only_aborts':[{'name':'attempt04','pid':2281015,'stop':'Own SIGINT before any mj_step; process exit130, lock released by finally.','metadata':'artifacts/attempt04/metadata.json','source':'controller/attempt04.py'}],'attempts':attempts,'best_partial':'attempt05','latest':'attempt07','best_partial_observation':'At13.0,13.496 and14.0s offline raw contact checks find loaded thumb and finger contacts and no loaded table contact. Hammer body rises8.10cm, then leaves the hand and falls to floor. This is transient acquisition, not retained transport or task completion.','latest_observation':diagnoses['attempt07'],'task_effects':{'retained_grasp_through_transport':False,'verified_in_hand_axial_roll':False,'hammer_top_nail_contact':False,'hammer_side_nail_contact':False,'nails_driven_flush':False,'official_grade_run':False},'model':first['model'],'original_scene_and_asset_files_checked':len(asset_results),'original_scene_and_assets_unchanged':all(x['matches_original'] for x in asset_results),'asset_verification':asset_results,'sources_match_recorded_sha':all(x['source_matches_recorded_sha'] for x in attempts),'all_recordings_finite':all(x['trace_finite'] for x in attempts),'active_task_controller_or_video_processes':active,'all_task_processes_closed':not active,'coordination_lock_available_and_released_after_check':lock_available,'completed_exec_sessions':[6001,89591,88844,22894,64838,28671,17590],'interrupted_exec_sessions':[65171],'pid_recording_limitation':'Launch PID was not logged for completed rollouts; completion is evidenced by tool process exits, finalized recordings and absence of task controller/video processes at closeout. Interrupted04 PID2281015 was verified directly before SIGINT.','limitations':['Raw MuJoCo only; embedded environmental hooks never executed, so task-state effects are not equivalent to the benchmark runtime.','Initial broad scene.xml read accidentally exposed custom text. This was disclosed immediately; no custom conditions/values were used in controller or grading.','No harness, existing solution content, trained policy, prior trajectory, probe or scoring rule was read or imported. Required AGENTS content was read.','No official success criterion was evaluated; all claims are physical observations.','Attempt01 cached pose/render state lags qpos by one2ms step; qpos is canonical for replay. Later attempts synchronize pose caches.','Attempt03 endpoint IK summary fields were computed before dense-plan endpoint rewrite; dense-plan errors and offline FK are authoritative. Corrected in04b onward.','Attempts05/06 loaded-force channels precede the next ctrl assignment and opposition did not explicitly require distinct bodies; contact_details.json provides conservative offline checks. Attempt07 fixes both measurement semantics.','Contact-count entries can include inactive margin contacts; multiple entries alone do not demonstrate retained grasp.'],'concrete_next_change':'A new separately authorized experiment should use fingertip feedback to maintain physical opposed contact as the handle slips/rotates, with a sustained airborne grasp gate before transport. The present batch stops after07; no further tuning or environmental hook integration was attempted.'}
(A/'closeout.json').write_text(json.dumps(closeout,indent=2));print(json.dumps({k:closeout[k] for k in ['status','closed_utc','within_original_deadline','completed_physics_rollouts','original_scene_and_assets_unchanged','sources_match_recorded_sha','all_recordings_finite','all_task_processes_closed','coordination_lock_available_and_released_after_check']},indent=2))
