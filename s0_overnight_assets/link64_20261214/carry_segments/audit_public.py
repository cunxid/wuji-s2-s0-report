"""Independent read-only audit of saved public segmented-carry evidence."""
from __future__ import annotations
import ast
from dataclasses import dataclass
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import sys
from types import SimpleNamespace
import numpy as np
from scipy import ndimage
from PIL import Image

ROOT = Path('/home/jimmy/workspace/wuji-rl-gmt')
BASE = ROOT / 's2/outputs/harness_round/s0skill/tracknet/gap/link64_scripted_qualification'
RUN = BASE / 'runs/r16_scripted_carry_segments_pa04_01'
OUT = Path('/tmp/link64-t17-p10-carry-segments-report-20261214/audit')
PUBLIC = ROOT / 's0/verification/link64-scripted-segmented-carry-20261214/public_readout.json'
inputs = {}

def guard(event, args):
    if event == 'import' and str(args[0]).split('.')[0] in {'mujoco', 'torch', 'warp', 'mujoco_warp', 'handson_bridge'}:
        raise RuntimeError('Native/model import forbidden')
    if event == 'open' and isinstance(args[0], (str, bytes, os.PathLike)):
        p = Path(os.fsdecode(args[0])).resolve()
        if p.name in {'task.json', 'rule.py'} or set(p.parts) & {'judge_private', 'evaluation', 'task_snapshot', 'judged'}:
            raise RuntimeError('Forbidden path: ' + str(p))
        mode, flags = args[1], args[2] or 0
        writing = (isinstance(mode, str) and any(c in mode for c in 'wax+')) or flags & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC)
        if writing and not p.is_relative_to(OUT):
            raise RuntimeError('Write outside audit stage')
sys.addaudithook(guard)

def sha(path):
    assert Path(path).name != 'record.npz'
    value = hashlib.sha256(Path(path).read_bytes()).hexdigest()
    inputs[str(path)] = value
    return value

def read(path):
    sha(path)
    return json.loads(Path(path).read_text())

def array_sha(array):
    return hashlib.sha256(np.ascontiguousarray(array).tobytes()).hexdigest()

assert sha(PUBLIC) == 'b372ac1f5ab3695f425e6d90fb10b2f0987e61e54374701ec1489b1cc2ea52dd'
public = read(PUBLIC)
assert sha(RUN / 'qualification.json') == public['source_sha256']
q = read(RUN / 'qualification.json')
for key, value in public['public_fields'].items():
    if key == 'boundaries':
        assert value == q['grasp_phases']['boundaries']
    elif key != 'stages':
        assert value == q[key], key
profile = read(BASE / 'profile.json')
identity = q['identity']
release = Path(identity['release_root'])
manifest = read(release / 'MANIFEST.json')
assert manifest['name'] == identity['runtime_release'] == 'r16_link64_coverplan'
assert manifest['build_root'] is False and manifest['total_digest'] == identity['release_digest']
source_checks = {}
for relative, recorded in identity['sources'].items():
    path = Path(identity['source_paths'][relative])
    assert path.resolve() == release / relative
    measured = sha(path)
    assert measured == recorded == manifest['files'][relative]['sha256'], relative
    source_checks[relative] = {'recorded': recorded, 'current': measured, 'matches_manifest': True}
assert sha(BASE / 'qualify.py') == identity['driver_sha256']
assert sha(BASE / 'profile.json') == identity['profile_sha256']
assert sha(Path(identity['scene'])) == identity['scene_sha256']
assert profile['checkpoint'] is identity['checkpoint'] is None
assert q['robot_model_sha256'] == identity['sources']['handson_bridge/robot_model.xml']
for key in ('s0_physics', 's0_contact', 'timestep_s', 'substeps_per_tick'):
    assert q['runtime_physics'][key] == profile['expected_runtime'][key]
assert len(set(q['runtime_physics']['right_training_cover_geoms'])) == profile['expected_runtime']['right_training_cover_count'] == 21

# Compile only the pure geometry/perception/grip statements needed for this audit.
namespace = {'__name__': __name__, 'np': np, 'ndimage': ndimage, 'dataclass': dataclass}
def selected(path, names, nested=None):
    sha(path)
    tree = ast.parse(path.read_text())
    nodes = tree.body if nested is None else next(n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == nested).body
    chosen = [n for n in nodes if getattr(n, 'name', None) in names or
        isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id in names for t in n.targets)]
    assert len(chosen) == len(names), names
    module = ast.Module(body=[ast.ImportFrom(module='__future__', names=[ast.alias(name='annotations')], level=0), *chosen], type_ignores=[])
    exec(compile(ast.fix_missing_locations(module), '<approved-pure-source-ast>', 'exec'), namespace)

cap = release / 's2/dexharness/cap'
selected(cap / 'geometry.py', {'_finite_array', '_unit_quaternion', '_read_only', 'quaternion_wxyz_to_matrix'})
world = cap / 'providers/world.py'
assert sha(world) == manifest['files']['s2/dexharness/cap/providers/world.py']['sha256']
selected(world, {'CameraModel', 'robot_pixels'})
selected(cap / 'providers/perception.py', {'HAND_VOLUME_LOWER', 'HAND_VOLUME_UPPER', 'PerceptionConfig', '_HandGroup'})
selected(cap / 'providers/perception.py', {'_hand_group'}, 'DepthPerception')
namespace['HAND_DOF'] = 20
selected(cap / 'api.py', {'_FLEXION', 'FINGERTIP_LOADED_N', 'GRIP_FINGER_LOAD_N', 'GRIP_LOADED_FINGERS',
    'finger_stall_rad', 'finger_flexion_rad', 'finger_stalls_rad', 'grip_load'})
config = namespace['PerceptionConfig']()

with np.load(RUN / 'record.npz', allow_pickle=False) as record:
    times, policy = record['time'], record['policy_drove']
assert len(times) == len(policy) == q['ticks'] == q['recorded_ticks'] == 344
assert np.count_nonzero(policy) == q['policy_drove_ticks'] == 0
assert np.allclose(np.diff(times), profile['protocol']['control_dt_s'], atol=1e-12, rtol=0)
counter_names = ('build_calls', 'bind_calls', 'inference_calls', 'reference_write_calls', 'reference_rows')
for key in ('initial_policy_runtime', 'final_policy_runtime'):
    assert all(q[key].get(name) == 0 for name in counter_names)
    assert all(q[key].get(name) is False for name in ('engine_present_at_start', 'engine_present', 'bound'))
assert q['api_counters']['bind'] == q['api_counters']['reference_check'] == 0

bounds = q['grasp_phases']['boundaries']
assert [b['observation_tick'] for b in bounds] == [213, 262, 312, 313, 344]
sensor_keys = ('depth_m', 'robot_depth_m', 'intrinsics', 'camera_pose', 'tick')
sensor_checks, recomputed = [], []
for tick in (0, 213, 262, 312, 313, 344):
    stem = RUN / f'public_observations/head_{tick:05d}'
    sha(stem.with_suffix('.npz')); sha(stem.with_suffix('.png'))
    with np.load(stem.with_suffix('.npz'), allow_pickle=False) as z:
        sensor = {name: z[name] for name in sensor_keys}
    assert int(sensor['tick']) == tick
    rgb = np.asarray(Image.open(stem.with_suffix('.png')))
    assert rgb.shape[:2] == sensor['depth_m'].shape == sensor['robot_depth_m'].shape
    sensor_checks.append({'tick': tick, 'rgb_shape': list(rgb.shape), 'arrays': {
        name: {'shape': list(value.shape), 'dtype': str(value.dtype), 'sha256': array_sha(value)}
        for name, value in sensor.items()}})
    if tick not in (313, 344):
        continue
    b = next(b for b in bounds if b['observation_tick'] == tick)
    state, diagnostic = b['robot_state'], b['in_hand']['diagnostics']
    assert tick == state['tick'] == b['in_hand']['observation_tick'] == b['original_place']['observation_tick']
    rotation = namespace['quaternion_wxyz_to_matrix']
    intrinsics, pose = sensor['intrinsics'], sensor['camera_pose']
    height, width = sensor['depth_m'].shape
    model = namespace['CameraModel']('head', width, height, float(intrinsics[0, 0]), float(intrinsics[1, 1]),
        float(intrinsics[0, 2]), float(intrinsics[1, 2]), float(intrinsics[0, 1]), rotation(pose[3:]), pose[:3])
    camera = SimpleNamespace(depth_m=sensor['depth_m'], robot_depth_m=sensor['robot_depth_m'])
    core = namespace['robot_pixels'](camera, tolerance_m=config.self_filter_tolerance_m)
    rows, cols = np.nonzero((sensor['depth_m'] > 0) & ~core)
    points = model.back_project(rows, cols, sensor['depth_m'][rows, cols])
    palm = np.eye(4)
    palm[:3, :3] = rotation(state['palm_pose']['quaternion_wxyz'])
    palm[:3, 3] = state['palm_pose']['position']
    group = namespace['_hand_group'](SimpleNamespace(config=config), points, palm, diagnostic['table_z'])
    result = {'points_near_palm': int(group.index.size), 'points_in_hand_volume': int(group.seed.sum()),
        'points_standing_on_support': int(group.standing), 'points_of_object': int(group.held.sum())}
    for key, value in result.items():
        assert value == diagnostic[key], (tick, key, value, diagnostic[key])
    robot = SimpleNamespace(hand_joint_commands={'right': np.asarray(state['hand_joint_commands'])},
        hand_joint_positions={'right': np.asarray(state['hand_joint_positions'])},
        fingertip_force_n={'right': np.asarray(state['fingertip_force_n'])})
    grip = namespace['grip_load'](robot, 'right', .02)
    for key, value in grip.items():
        assert np.array_equal(value, diagnostic[key]), (tick, key)
    recomputed.append({'tick': tick, 'depth': result, 'grip': grip, 'support_z_from_saved_public_fit_m': diagnostic['table_z']})

before, start, end = bounds[-3:]
position = lambda boundary: np.asarray(boundary['robot_state']['palm_pose']['position'])
delta = position(end) - position(start)
segment = q['composition']['segmented_carry']['segments'][0]
goal = position(start) + [.01, 0, 0]
error = float(np.linalg.norm(position(end) - goal))
assert np.array_equal(delta, segment['actual_delta_world_m'])
assert abs(error - segment['position_error_m']) < 1e-15
assert error < segment['position_tolerance_m'] == .02
assert end['observation_tick'] - start['observation_tick'] == 31
assert start['robot_state']['hand_joint_commands'] == end['robot_state']['hand_joint_commands']
refresh_delta = np.asarray(start['robot_state']['hand_joint_commands']) - before['robot_state']['hand_joint_commands']
assert np.array_equal(refresh_delta, q['composition']['target_refresh']['command_delta_rad'])
assert len(q['composition']['segmented_carry']['segments']) == 1
assert q['composition']['segmented_carry']['target_refreshes'] == []
assert [c['ticks_executed'] for c in q['calls'] if 'ticks_executed' in c] == [213, 49, 50, 1, 31]
assert not any(c['call'] in ('set_down', 'release_in_place') for c in q['calls'])
assert q['verified_skills'] == [] and not q['benchmark_task_claim']
assert q['composition']['outcome'] == 'not_completed' and q['composition']['placement_verified'] is None
last = q['stages'][-1]
assert last['ok'] is False and last['verified'] is False and last['failure_reason']['code'] == 'grasp_slip'
assert last['measurement']['held'] == 'no' and last['measurement']['dropped_during_move_to_pose'] is True
assert end['in_hand']['ok'] is False and end['in_hand']['estimate'] is None
assert end['in_hand']['diagnostics']['held'] == 'unknown' and end['in_hand']['diagnostics']['held_belief'] == 'not_holding'
assert not [name for name in sys.modules if name.split('.')[0] in ('mujoco', 'torch', 'warp', 'mujoco_warp', 'handson_bridge')]

result = {'schema': 'independent_segmented_carry_public_audit_v1', 'utc': datetime.now(timezone.utc).isoformat(),
    'verdict': 'failure_confirmed_no_skill_certificate', 'run': str(RUN), 'public_readout_sha256': sha(PUBLIC),
    'qualification_sha256': sha(RUN / 'qualification.json'),
    'runtime': {'identity': identity, 'source_checks': source_checks, 'release_manifest_matches': True,
        'scene_driver_profile_hashes_match': True, 'robot_model_hash_matches': True, 'cover_count': 21,
        'physics': q['runtime_physics'], 'checkpoint': None},
    'no_s0': {'initial': q['initial_policy_runtime'], 'final': q['final_policy_runtime'],
        'api_bind': q['api_counters']['bind'], 'api_reference_check': q['api_counters']['reference_check'],
        'record': {'read_channels': ['time', 'policy_drove'], 'record_file_hashed': False,
            'samples': len(times), 'policy_drove_nonzero_count': int(np.count_nonzero(policy)),
            'all_increments_20ms': True, 'time_sha256': array_sha(times), 'policy_drove_sha256': array_sha(policy)}},
    'native_ticks': 344, 'motion_tick_counts': [213, 49, 50, 1, 31],
    'first_leg': {'start_tick': 313, 'end_tick': 344, 'ticks': 31,
        'requested_x_mm': 10, 'actual_delta_world_mm': (delta * 1000).tolist(),
        'position_error_mm': error * 1000, 'pose_tolerance_mm': 20, 'pose_within_tolerance': True,
        'accepted': False, 'endpoint_hand_targets_identical': True},
    'sensor_checks': sensor_checks, 'recomputed_public_endpoints': recomputed,
    'depth_recompute_scope': 'Immutable pure camera/backprojection, robot self-filter and hand-group AST on saved public arrays, using the saved public support-plane fit. No segmentation/render/native rerun; the support plane itself was not refitted.',
    'api_skill_endpoint': {'ok': False, 'verified': False, 'failure_code': 'grasp_slip', 'held': 'no',
        'dropped_during_move_to_pose': True, 'grip_loaded': False, 'fingers_gripping': 2},
    'separate_same_tick_in_hand': {'ok': False, 'estimate': None, 'failure_code': 'perception_failed',
        'held': 'unknown', 'held_belief': 'not_holding'},
    'stopped_without_later_renewal_segment_or_placement': True, 'verified_skills': [],
    'limitations': ['Endpoint evidence does not identify the physical cause or timing of loss, or establish a continuous object path.',
        'The existing 20 mm pose tolerance exceeds the 10 mm leg; the measured endpoint is reported separately.',
        'No full 30 mm carry, placement, general grasp, task success or new certificate follows.',
        'Historical capability/source prose was excluded from the measurement and conclusion.'],
    'scope': {'hidden_record_fields_read': False, 'judged_material_read': False, 'native_or_model_imports': False,
        'simulation_or_render_started': False, 'live_edits': False, 'record_arrays_enumerated': False}}
(OUT / 'independent_audit.json').write_text(json.dumps(result, indent=2, allow_nan=False) + '\n')
(OUT / 'inputs.json').write_text(json.dumps(inputs, indent=2) + '\n')
print(json.dumps({'verdict': result['verdict'], 'first_leg': result['first_leg'], 'recomputed': recomputed,
    'source_hashes_checked': len(source_checks), 'no_s0_samples': len(policy)}, indent=2))
