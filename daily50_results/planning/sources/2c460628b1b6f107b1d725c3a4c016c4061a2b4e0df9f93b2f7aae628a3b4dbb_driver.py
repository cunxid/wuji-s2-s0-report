#!/usr/bin/env python3
"""Owner-labelled simplified continuous-S0 full-task continuation, pinned r16 release."""
from __future__ import annotations
import argparse
import dataclasses
import hashlib
import json
import os
from pathlib import Path
import sys
import traceback
import numpy as np
import full_reference as FR

REPO = Path('/home/jimmy/workspace/wuji-rl-gmt')
TN = REPO / 's2/outputs/harness_round/s0skill/tracknet'
LOADER = REPO / 's2/outputs/harness_round/geometry_integration_20261216/t03_loader'


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def clean(value):
    if dataclasses.is_dataclass(value):
        return {f.name: clean(getattr(value, f.name)) for f in dataclasses.fields(value)}
    if isinstance(value, np.ndarray):
        return value.tolist()
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, dict) or hasattr(value, 'items'):
        return {str(k): clean(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [clean(v) for v in value]
    if hasattr(value, 'value'):
        return value.value
    return value


def references(palm, ends, initial, onset, length):
    palm = np.asarray(palm, float)
    assert palm.ndim == 2 and palm.shape[1] == 7 and np.isfinite(palm).all()
    assert len(ends) == 6 and ends[-1] == len(palm) and np.all(np.diff(ends) > 0)
    lift, lifted = int(ends[3]), int(ends[4])
    assert 0 < onset < length - 1 and lift > 0 and len(palm) - lifted >= 25
    # Frames establish donor-posture evaluation phases; no donor wrist/object motion is replayed.
    frames = np.empty(len(palm), np.int32)
    frames[:lift] = np.floor(np.linspace(0, onset - 1, lift)).astype(np.int32)
    last = min(length - 1, onset + 30)
    frames[lift:lifted] = np.floor(np.linspace(onset, last, lifted - lift)).astype(np.int32)
    frames[lifted:] = last
    objects = np.repeat(np.asarray(initial, float)[None], len(palm), axis=0)
    objects[:, 3:] /= np.linalg.norm(objects[:, 3:], axis=1, keepdims=True)
    rise = np.clip(palm[lift:, 2] - palm[lift - 1, 2], 0.0, 0.12)
    objects[lift:, 2] += rise
    assert np.all(np.diff(frames) >= 0) and frames[0] <= onset <= frames[-1]
    assert abs(float(rise[-1]) - 0.12) < 0.005
    return objects, frames


def check_plan_alignment(requested, requested_ends, actual, actual_ends):
    before = np.diff([0, *requested_ends])
    after = np.diff([0, *actual_ends])
    if len(before) != 6 or len(after) != 6 or np.any(before <= 0) or np.any(after <= 0):
        raise RuntimeError('S0 plan changed the six pickup phases')
    delta = after - before
    if delta[1] not in (0, 1) or np.any(delta[[0, 2, 3, 4, 5]]):
        raise RuntimeError('S0 plan retiming exceeds one added descent tick: ' + str(delta.tolist()))
    rows = []
    old_start = new_start = 0
    for i, (old_end, new_end) in enumerate(zip(requested_ends, actual_ends)):
        nominal = np.asarray(requested[old_start:old_end], float).copy()
        measured = np.asarray(actual[new_start:new_end], float)
        for k in range(1, len(nominal)):
            if np.dot(nominal[k - 1, 3:], nominal[k, 3:]) < 0:
                nominal[k, 3:] *= -1
        sample = np.linspace(0, len(nominal) - 1, len(measured))
        aligned = np.column_stack([np.interp(sample, np.arange(len(nominal)), nominal[:, j]) for j in range(7)])
        aligned[:, 3:] /= np.linalg.norm(aligned[:, 3:], axis=1, keepdims=True)
        position = float(np.max(np.linalg.norm(measured[:, :3] - aligned[:, :3], axis=1)))
        cosine = np.clip(np.abs(np.sum(measured[:, 3:] * aligned[:, 3:], axis=1)), 0, 1)
        rotation = float(np.max(2 * np.degrees(np.arccos(cosine))))
        row = {'segment': i, 'requested_rows': int(before[i]), 'issued_rows': int(after[i]),
               'phase_normalized_max_position_m': position, 'phase_normalized_max_rotation_deg': rotation}
        rows.append(row)
        if position > .005 or rotation > 1.0:
            raise RuntimeError('S0 plan exceeds 5mm/1deg phase path tolerance: ' + str(row))
        old_start, new_start = old_end, new_end
    return rows


def self_check():
    p = np.zeros((100, 7)); p[:, 3] = 1
    p[60:80, 2] = np.linspace(0, .12, 20); p[80:, 2] = .12
    p = np.concatenate((p, p[-1:].repeat(10, axis=0)))
    obj, f = references(p, [10, 20, 40, 60, 80, 110], [1, 2, 3, 1, 0, 0, 0], 40, 200)
    assert np.all(obj[:60, :3] == [1, 2, 3]) and abs(obj[-1, 2] - 3.12) < 1e-10
    assert f[59] < 40 <= f[60] and np.all(np.diff(f) >= 0)
    print('reference self-check passed')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--base', type=Path, required=True)
    parser.add_argument('--task-folder', type=Path, required=True)
    parser.add_argument('--initial-pose', nargs=7, type=float, required=True)
    parser.add_argument('--episode-index', type=int, default=961216)
    parser.add_argument('--expect-version', type=int, default=13)
    args = parser.parse_args()
    if os.environ.get('HARNESS_RELEASE') != 'r16_link64_coverplan':
        raise RuntimeError('launch through release.py pyrun r16_link64_coverplan')
    release_root = Path(os.environ['HARNESS_RELEASE_ROOT']).resolve()
    sys.path.insert(0, str(release_root))
    profiles_file = release_root / 's0/configs/v25-profiles.json'
    profile = next(p for p in json.loads(profiles_file.read_text()) if p['id'] == 's0_link64_v25_m39999__object')
    checkpoint = (release_root / 's0' / profile['checkpoint_local']).resolve()
    expected_checkpoint = 'cb14ed966d6046d2d2a6deeaaf3c914dbf3560147d6e2d6eb8fa5dd9a8856b8e'
    if profile['sha256'] != expected_checkpoint or sha(checkpoint) != expected_checkpoint or '_V_OURS_' not in profile['task_id']:
        raise RuntimeError('current covered-hand V25 checkpoint/profile identity differs')
    base = args.base.resolve()
    preview_dir = FR.PICKUP / 'public/grasp_preview'
    preview_file = preview_dir / 'preview_result1.json'
    preview = json.loads(preview_file.read_text())
    assert preview['ok'] and preview['trajectory']['collision_aware']
    trajectory = preview['trajectory']
    desc = trajectory['palm_poses']
    archive = preview_dir / desc['archive']
    with np.load(archive, allow_pickle=False) as z:
        palm = np.asarray(z[desc['key']], float).copy()
    ends = [int(x) for x in trajectory['segment_ends']]
    assert len(ends) == 6 and trajectory['dt_s'] == .02
    assert np.linalg.norm(palm[-1, :2] - [-.510, -.495]) < .005
    assert abs(palm[-1, 2] - 1.13393) < .005
    config = json.loads((base / 'planner/full_config.json').read_text())
    with np.load(base / 'planner/requested_full_reference.npz', allow_pickle=False) as z:
        full_palm = np.asarray(z['palm'], float).copy()
    frozen = base / 'execution/frozen'
    frozen.mkdir(exist_ok=False)
    loader = json.loads((LOADER / 'loader_binding.json').read_text())
    info = {'kind': 'owner_authorized_simple_continuous_s0_development', 'task_success': None,
            'controller': 'continuous_s0_fingers_with_cartesian_arm', 's0_mode': 'object', 'status': 'starting',
            'first_result_preserved': True, 'preview_sha256': sha(preview_file),
            'preview_arrays_sha256': sha(archive), 'loader_sha256': sha(LOADER / 'loader_binding.json'),
            'driver_sha256': sha(__file__), 'F': None, 'F_status': 'unknown',
            'references_frozen_before_motion': False,
            'runtime': {'release': 'r16_link64_coverplan', 'profile': profile, 'profile_sha256': sha(profiles_file),
                'checkpoint': str(checkpoint), 'checkpoint_sha256': expected_checkpoint,
                'source': str((release_root / 's0' / profile['source_local']).resolve()),
                'source_pins': {name: sha(release_root / name) for name in ('handson_bridge/cosim.py', 'handson_bridge/skill_server.py', 'handson_bridge/s0_physics.py')}}}
    def dump():
        (base / 'execution/operator_result.json').write_text(json.dumps(clean(info), indent=2) + '\n')
    dump()
    sys.path.insert(0, str(TN / 'runner'))
    sys.path.insert(0, str(TN.parent / 'probe/build_track'))
    import perception_config as PC
    import public_body_geometry as BG
    import track_driver as TD
    import s2.dexharness.cap.run as R
    import s2.dexharness.cap.api as A
    from s2.dexharness.cap.contracts import (DexGrasp, Pose, HandCommand, MotionSegment,
        ReferenceSpec, ContactGuard, InHandEstimate, Verification, MotionLimits)
    info['observation_runtime_identity'] = PC.OI.current()
    bank = loader['surface_bank']
    if sha(bank['manifest_path']) != bank['manifest_sha256'] or sha(Path(bank['manifest_path']).parent / bank['file']) != bank['file_sha256']:
        raise RuntimeError('verified exact-surface bank changed')
    info['surface_bank'] = bank
    provider_factory = PC.install_provider_config(R, PC.profile(32, body_geometry=True))
    api_holder = []
    original_register = A.DexApi.register_tools
    def register(api, registry):
        api_holder[:] = [api]
        return original_register(api, registry)
    A.DexApi.register_tools = register

    def run_pickup(api):
        observation = api.get_observation()
        perception = provider_factory._last_perception
        snapshot = perception.snapshot(observation)
        rows = BG.catalog(snapshot)
        wanted = np.asarray(args.initial_pose, float)
        distances = [np.linalg.norm(np.asarray(r['pose_world'])[:3] - wanted[:3]) for r in rows]
        selected = rows[int(np.argmin(distances))]
        if min(distances) > .02 or not selected['free_joint']:
            raise RuntimeError('current geometry has no unique nearby free target')
        if sum(d < .02 for d in distances) != 1:
            raise RuntimeError('current geometry target identity is ambiguous')
        target = perception.select(observation, selected['body_ref'])
        initial = np.asarray(selected['pose_world'], float)
        info.update(initial_public_geometry=selected, initial_tick=observation.tick)
        (frozen / 'initial_public_geometry.json').write_text(json.dumps(selected, indent=2) + '\n')
        recipe = json.loads(Path(loader['recipe_path']).read_text())
        selected_clips = [(selection['supplier'], clip) for selection in recipe['selections'] for clip in selection['clips']]
        if len(selected_clips) != 1:
            raise RuntimeError('loader recipe must select exactly one clip')
        supplier, clip_id = selected_clips[0]
        if supplier + '/' + clip_id != loader['clip_id']:
            raise RuntimeError('loader provenance differs from the recipe clip')
        info['loader_clip_identity'] = {'wire_clip_id': clip_id, 'canonical_provenance_id': loader['clip_id'], 'recipe_sha256': sha(loader['recipe_path'])}
        clip_path = REPO / 'data/forge_releases/v9001' / supplier / 'trajectories' / (clip_id + '.npz')
        grasp = DexGrasp(clip_id=clip_id, clip_path=str(clip_path), recipe_path=loader['recipe_path'],
            object_class=loader['object_class'], psi_rad=0.0,
            anchor=Pose(initial[:3], [1, 0, 0, 0], 'world'), f_pre=0, f_cut=1, raise_m=0.0, score=1.0,
            diagnostics={'clip_source': 'local_mocap', 'loader_only': True})
        adapter = TD.cosim_adapter(api)
        bound_preview = adapter.preview_reference(grasp)
        if not bound_preview.ok:
            raise RuntimeError('loader preview refused: ' + str(bound_preview.error))
        onset, length = int(bound_preview.lift_onset), int(bound_preview.clip_length)
        cut = min(length - 1, onset + 10)
        grasp = dataclasses.replace(grasp, f_cut=cut, diagnostics={**dict(grasp.diagnostics),
            'palm_at_f_cut': np.asarray(bound_preview.palm_path[cut]).tolist()})
        donor_fingers = np.asarray(bound_preview.finger_reference, float)
        objects, frames = references(palm, ends, initial, onset, length)
        full_objects, full_frames = FR.pair_rows(full_palm, config['stages'], initial, np.asarray(config['retained_transform_palm']), onset, length)
        contact_rows = BG.contact_catalog(snapshot)
        lid = min(contact_rows, key=lambda r: np.linalg.norm(np.asarray(r['pose_world'])[:3] - config['contact_targets']['center']))
        if np.linalg.norm(np.asarray(lid['pose_world'])[:3] - config['contact_targets']['center']) > .02:
            raise RuntimeError('current lid surface differs from frozen current geometry')
        contact_surface = np.r_[(np.asarray(lid['low']) + lid['high']) / 2, (np.asarray(lid['high']) - lid['low']) / 2]
        info['frozen_chain'] = config
        info['contact_surface'] = lid
        np.savez_compressed(frozen / 'complete_requested_reference.npz', palm=full_palm, thing=full_objects, clip_frames=full_frames, segment_ends=np.asarray([s['end'] for s in config['stages']]), dt_s=.02)
        np.savez_compressed(frozen / 'requested_paired_reference.npz', palm=palm, thing=objects,
            clip_frames=frames, evaluator_fingers=donor_fingers[frames], segment_ends=np.array(ends), dt_s=.02)
        state = {}
        def prepare(ctx):
            error = api._bind_grasp(ctx, observation, target, 'right', grasp,
                evaluate_rows={'palm_path': palm, 'finger_ref': donor_fingers[frames], 'clip_frames': frames})
            info['binder'] = clean(ctx.notes)
            if error is None:
                state['bound'] = ctx.values['bound']
                ev = ctx.values['evaluation']
                info['binder_evaluation'] = {'ok': ev.ok, 'f_pre': ev.f_pre, 'f_cut': ev.f_cut, 'raise_m': ev.raise_m, 'diagnostics': clean(ev.diagnostics)}
            dump()
            return error
        def build(ctx):
            q = palm[ends[3] - 1, 3:]
            center = TD.qrot(TD.qconj(q), np.asarray(target.center) - palm[ends[3] - 1, :3])
            acquisition_held = InHandEstimate(arm='right', box_center_palm=center, box_half_palm=np.asarray(target.size)/2,
                box_quat_palm=TD.qconj(q), point_count=0, source='carried', confidence=.5)
            bounds = config['tool_body_bounds']
            lo, hi = np.asarray(bounds['min']), np.asarray(bounds['max'])
            local_center, half = (lo + hi) / 2, (hi - lo) / 2
            expected_rel = np.asarray(config['retained_transform_palm'])
            def carried(stage):
                rel = expected_rel.copy()
                angle = stage['angle1']
                rel[3:] = TD.qmul(rel[3:], [np.cos(angle/2), 0, 0, np.sin(angle/2)])
                if stage['role'] == 'roll':
                    corners = np.array([[x,y,z] for x in (lo[0],hi[0]) for y in (lo[1],hi[1]) for z in (lo[2],hi[2])])
                    sweep = []
                    for a in np.linspace(stage['angle0'], stage['angle1'], 19):
                        rq = TD.qmul(expected_rel[3:], [np.cos(a/2),0,0,np.sin(a/2)])
                        sweep.extend(expected_rel[:3] + TD.qrot(rq, corners))
                    sweep = np.asarray(sweep); low, high = sweep.min(0), sweep.max(0)
                    return InHandEstimate('right', (low+high)/2, (high-low)/2, [1,0,0,0], 0, 'carried', .5)
                return InHandEstimate('right', rel[:3]+TD.qrot(rel[3:], local_center), half, rel[3:], 0, 'carried', .5)
            segments = []
            for i, stage in enumerate(config['stages']):
                start, end = stage['start'], stage['end']
                pp, ff = full_palm[start:end], full_frames[start:end]
                kwargs = dict(arm='right', hand=HandCommand(stage['hand']), label=stage['label'])
                if i >= 1:
                    kwargs.update(exclude=target.point_cloud, contact_links=('fingers',))
                if i >= 4:
                    kwargs['attached'] = acquisition_held if i < 8 else carried(stage)
                if stage['role'] in ('contact', 'contact_withdraw'):
                    kwargs.update(contact_with=contact_surface, contact_links=('attached',), depart_contact=True)
                if i >= 8:
                    kwargs['limits'] = MotionLimits(np.pi*.5, 6., .03 if stage['role'] in ('contact','contact_withdraw') else .12, 1., 1.5)
                if stage['kind'] == 'linear':
                    if i == 1:
                        raw = trajectory['guards'][0][2]
                        if raw.get('stop_plan', False): raise RuntimeError('r16 cannot represent stop-plan guard')
                        guard = ContactGuard(raw['stop_on'], raw['threshold'], raw['max_travel_m'])
                    else:
                        guard = ContactGuard('arm_torque', .3, float(np.linalg.norm(pp[-1,:3]-pp[0,:3]))+.01)
                    segments.append(MotionSegment('linear', goal=Pose.from_vector(pp[-1]), duration_ticks=len(pp),
                        reference=ReferenceSpec('rest', clip_frames=[int(ff[0])]), hand_posture=donor_fingers[ff[0]], guard=guard, **kwargs))
                else:
                    segments.append(MotionSegment('follow', path=pp, reference=ReferenceSpec('clip', clip_frames=ff),
                        hand_posture=donor_fingers[ff], **kwargs))
            return segments
        execute_original = api.execute_plan
        def freeze_and_execute(plan, **kwargs):
            if state.get('execution_attempted'):
                raise RuntimeError('the frozen pickup can execute once')
            tr = plan.trajectory
            actual_palm = np.asarray(tr.palm_poses, float)
            issued = FR.issued_stages(config, list(tr.segment_ends))
            obj, fr = FR.pair_rows(actual_palm, issued, initial, np.asarray(config['retained_transform_palm']), onset, length)
            alignment = FR.check_alignment(full_palm, config, actual_palm, issued)
            prior_path = FR.PICKUP / 'frozen_v4/executed_paired_reference.npz'
            with np.load(prior_path, allow_pickle=False) as old:
                prefix_rows = len(old['palm'])
                if issued[5]['end'] != prefix_rows:
                    raise RuntimeError('issued acquisition timing differs from successful 353-row pickup')
                prefix_position = float(np.linalg.norm(actual_palm[:prefix_rows,:3]-old['palm'][:,:3],axis=1).max())
                prefix_rotation = float((2*np.degrees(np.arccos(np.clip(np.abs(np.sum(actual_palm[:prefix_rows,3:]*old['palm'][:,3:],axis=1)),0,1)))).max())
                object_position = float(np.linalg.norm(obj[:prefix_rows,:3]-old['thing'][:,:3],axis=1).max())
                object_rotation = float((2*np.degrees(np.arccos(np.clip(np.abs(np.sum(obj[:prefix_rows,3:]*old['thing'][:,3:],axis=1)),0,1)))).max())
                if max(prefix_position,object_position)>.005 or max(prefix_rotation,object_rotation)>1. or not np.array_equal(fr[:prefix_rows],old['clip_frames']):
                    raise RuntimeError('issued acquisition differs from successful reference beyond 5mm/1deg or donor frame identity')
                future = slice(prefix_rows, prefix_rows+40)
                if issued[6]['hand']!='s0' or issued[6]['rows']<40 or np.linalg.norm(obj[future,:3]-obj[prefix_rows-1,:3],axis=1).max()>1e-12:
                    raise RuntimeError('pickup future reference padding or continuous S0 context changed')
                future_palm_gap = float(np.linalg.norm(actual_palm[future,:3]-actual_palm[prefix_rows-1,:3],axis=1).max())
                if future_palm_gap>.005:
                    raise RuntimeError('pickup future palm padding moved beyond 5mm')
            preserved_prefix = {'source_sha256':sha(prior_path),'rows':prefix_rows,
                'max_palm_position_m':prefix_position,'max_palm_rotation_deg':prefix_rotation,
                'max_object_position_m':object_position,'max_object_rotation_deg':object_rotation,
                'clip_frames_identical':True,'terminal_future_rows':40,'max_future_palm_position_m':future_palm_gap,
                'mode_after_prefix':'s0','bound_policy_history':'one bind; continuous scene/history; no reset'}
            expected_schedule = []
            previous = None
            for stage in issued:
                if stage['hand'] != previous:
                    expected_schedule.append((stage['start'], stage['hand']))
                    previous = stage['hand']
            actual_schedule = [(int(row), command.mode) for row, command in tr.hand_schedule]
            if actual_schedule != expected_schedule or len(tr.guards) != 7:
                raise RuntimeError('issued plan lost continuous S0 routing or one of seven linear guards: '+str((actual_schedule, expected_schedule, len(tr.guards))))
            if tr.rows > 3000:
                raise RuntimeError('full plan exceeds public task control budget')
            state.update(thing=obj, frames=fr, execution_attempted=True)
            np.savez_compressed(frozen / 'executed_paired_reference.npz', palm=actual_palm, thing=obj,
                clip_frames=fr, arm_joint_positions=tr.joint_positions, segment_ends=np.array(tr.segment_ends), dt_s=.02)
            manifest = {'controller': 'continuous_s0_fingers_with_cartesian_arm', 'mode': 'object', 'initialization': 'actual settled empty-hand scene; loader bind only',
                'plan_id': tr.plan_id, 'plan_digest': tr.digest, 'rows': tr.rows, 'segment_ends': list(tr.segment_ends),
                'hand_schedule': clean(tr.hand_schedule), 'guards': clean(tr.guards),
                'nominal_path_alignment': alignment, 'allowed_retiming': 'follow phases unchanged; guarded linear phases at most +25% rows with 5mm geometric and 1deg rotation agreement',
                'stages': issued, 'lookahead_rows': 40,
                'preserved_acquisition': preserved_prefix,
                'files': {p.name: sha(p) for p in frozen.iterdir() if p.is_file()},
                'task_success': None, 'full_task_planned': True}
            (frozen / 'manifest.json').write_text(json.dumps(clean(manifest), indent=2) + '\n')
            info.update(references_frozen_before_motion=True, issued_plan=manifest, status='executing')
            dump()
            return execute_original(plan, **kwargs)
        def source(request):
            if len(request['q']) != len(state['thing']):
                raise RuntimeError('issued trajectory/reference row mismatch')
            return state['thing'], state['frames']
        def verify(ctx, plan, execution):
            after = execution.final_observation or api.get_observation()
            latest = BG.catalog(perception.snapshot(after))
            row = next(r for r in latest if r['body_ref'] == selected['body_ref'])
            pose = np.asarray(row['pose_world'])
            rise = float(pose[2] - initial[2])
            wrist = after.robot_state.palm_poses['right']
            info['post_hold_measurement'] = {'provenance': 'simulator_ground_truth', 'body_ref': row['body_ref'],
                'pose': pose.tolist(), 'initial_z': float(initial[2]), 'rise_m': rise,
                'geometry_bottom_rise_m': float(row['bottom_z'] - selected['bottom_z']),
                'palm_pose': clean(wrist), 'fingertip_force_n': clean((after.robot_state.fingertip_force_n or {}).get('right')), 'continuous_retention': 'pending safe physical record analysis',
                'task_success': None}
            return Verification('none', None, {'full_task_effect': 'unknown', 'rise_m': rise}), None
        api.execute_plan = freeze_and_execute
        try:
            with TD.TrackReference(source, keep_hand=True) as sent:
                result = api._skill('acquire', observation, build, prepare=prepare, verify=verify,
                    check_reference=True, arm='right', target=target,
                    arguments={'diagnostic': 'simple_continuous_s0_development', 'mode': 'object', 'lowering_m': .01, 'lift_m': .12})
            summary = {'ok': result.ok, 'error': clean(result.error), 'diagnostics': clean(result.diagnostics), 'verification': clean(result.verification)}
            if result.execution is not None:
                ex = result.execution
                summary['execution'] = {'ok': ex.ok, 'steps_executed': ex.steps_executed, 'error': clean(ex.error), 'diagnostics': clean(ex.diagnostics), 'stopped_on_guard': ex.stopped_on_guard}
            info.update(status='completed' if result.ok else 'refused_or_failed', skill_result=summary,
                execute_requests=len(sent.requests), run_dir=str(adapter.run_dir))
        finally:
            api.execute_plan = execute_original
            dump()

    class HostProgram(R.ProgramExecutor):
        def execute_program(self, source):
            if info.get('host_called'):
                raise RuntimeError('operator host called twice')
            info['host_called'] = True
            try:
                run_pickup(api_holder[0])
            except Exception:
                info.update(status='operator_error', error=traceback.format_exc())
                dump()
                raise
            return super().execute_program(source)
    R.ProgramExecutor = HostProgram
    noop = base / 'execution/noop_program.py'
    noop.write_text('result = {"diagnostic": "simple continuous-S0 full-task development"}\n')
    os.environ.update(S0_NO_REHEARSAL='1', RUN_BUNDLE_NO_TRIAL='1', S0_EXEC_VIDEO='1')
    env = {**loader['startup_env'], 'VIDEO': '1', 'ARM_SERVO': 'implicit', 'S0_CONTACT': 'table', 'AKP': '3350'}
    # The old native runtime consumes the verified bank asset; no new geometry is synthesized here.
    env.pop('S0_GEOMETRY_MANIFEST', None)
    argv = [str(noop), '--task-folder', str(args.task_folder), '--expect-version', str(args.expect_version),
        '--task-id', 't03_simple_continuous_s0', '--output-root', str(base / 'native'), '--no-evaluate',
        '--slots', '0', '--free-planning-time', '--render', 'cpu',
        '--min-available-ram-mib', '14336', '--min-free-gpu-mib', '16384', '--resource-wait-s', '30',
        '--startup-timeout-s', '240', '--request-timeout-s', '600', '--nice', '10',
        '--expect-scene-sha256', 'fb5b2e43fba74a76a4d1ebfbcabad569b6b540c170692301ac096155cada6586',
        '--series', 'probe', '--episode-index', str(args.episode_index), '--agent', 'owner-simple-s0-full-task',
        '--policy-engine', 'v25', '--clip-release', 'data/recipes_local/hoi_pack_v1/index.json', '--clip-release', 'default']
    for key, value in env.items():
        argv += ['--sim-env', key + '=' + value]
    PC.OI.require_launch([key + '=' + value for key, value in env.items()], 'v25')
    info['run_argv'] = argv
    dump()
    code = R.main(argv)
    info['run_exit_code'] = code
    # Only allowlisted physical channels; never inspect meta, judge, hook or measurement channels.
    if info.get('run_dir') and info.get('post_hold_measurement'):
        path = Path(info['run_dir']) / 'record.npz'
        if path.exists():
            with np.load(path, allow_pickle=False) as z:
                names = [str(x) for x in z['body_names']]
                body = names.index(info['initial_public_geometry']['body_ref']['body'])
                pos = np.asarray(z['xpos'][:, body], float)
                quat = np.asarray(z['xquat'][:, body], float)
                drove = np.asarray(z['policy_drove'], bool)
                tail = pos[-25:]
                drift = float(np.max(np.linalg.norm(tail - tail[0], axis=1))) if len(tail) else None
                rise_min = float(tail[:, 2].min() - info['initial_public_geometry']['pose_world'][2]) if len(tail) else None
                info['retention_0p5s'] = {'provenance': 'simulator_ground_truth_physical_record',
                    'samples': len(tail), 'min_rise_m': rise_min, 'max_position_drift_m': drift,
                    's0_drove_all_samples': bool(drove[-25:].all()), 'object_pose_last': np.r_[pos[-1], quat[-1]].tolist(),
                    'retained': None, 'retention_status': 'provisional geometry only; physical-contact audit pending',
                    'geometric_retention_candidate': bool(len(tail) == 25 and rise_min > .03 and drift < .02),
                    'policy_drove_total': int(drove.sum()), 'physical_rows': len(drove),
                    'record_sha256': sha(path), 'task_success': None}
    dump()
    return 0 if info['status'] == 'completed' else 2

if __name__ == '__main__':
    if '--self-check' in sys.argv:
        self_check()
    else:
        raise SystemExit(main())
