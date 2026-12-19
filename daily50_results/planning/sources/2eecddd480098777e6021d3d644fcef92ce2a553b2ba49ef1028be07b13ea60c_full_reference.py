"""Reuse immutable prior geometry/reference helpers; new case owns no helper fork."""
from pathlib import Path
import hashlib, importlib.util
_source = Path('/home/jimmy/workspace/wuji-rl-gmt/s2/outputs/harness_round/s0skill/tracknet/runner/owner_revisions_20261216/t03_s0_full_task/execution3/full_reference.py')
if hashlib.sha256(_source.read_bytes()).hexdigest() != 'c385ff537f543eaaeb3dfbf53fd06d6dd8e9bb15960c7c182bf81ef5f30ddd68':
    raise RuntimeError('pinned reference helper changed')
_spec = importlib.util.spec_from_file_location('t03_previous_reference', _source)
_module = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_module)
globals().update({key: value for key, value in vars(_module).items() if not key.startswith('_')})

PARENT = Path('/home/jimmy/workspace/wuji-rl-gmt/s2/outputs/harness_round/s0skill/tracknet/runner/owner_revisions_20261216/t03_simple_continuous_s0')

def shift_rows(stages, delta):
    weights = np.ones(stages[-1]['end'])
    first = stages[0]
    t = np.linspace(0, 1, first['rows'])
    weights[first['start']:first['end']] = t**3 * (10 + t*(-15 + 6*t))
    return weights[:, None] * np.asarray(delta)

def check_shift_contract(config, palm, stages, objects, frames, initial, onset, length, *, nominal=False):
    contract = config['grasp_shift']
    old_config_path = PARENT/'planner/full_config.json'
    old_ref_path = PARENT/'planner/requested_full_reference.npz'
    if sha(old_config_path) != contract['parent_config_sha256'] or sha(old_ref_path) != contract['parent_reference_sha256']:
        raise RuntimeError('parent frozen construction changed')
    old_config = json.loads(old_config_path.read_text())
    if config['stages'] != old_config['stages'] or config['source_pins'] != old_config['source_pins']:
        raise RuntimeError('shift changed parent stages or source pins')
    delta = np.asarray(contract['world_delta_m'])
    axis = qr(np.asarray(old_config['initial_object'])[3:], [0,0,1])
    if np.max(np.abs(delta - .015*axis)) > 1e-12:
        raise RuntimeError('declared shift is not 15mm along initial hammer body +Z')
    unshifted = np.asarray(palm).copy()
    unshifted[:, :3] -= shift_rows(stages, delta)
    with np.load(old_ref_path, allow_pickle=False) as old:
        alignment = check_alignment(old['palm'], old_config, unshifted, stages)
        if nominal and (np.max(np.abs(unshifted-old['palm'])) > 1e-12 or np.max(np.abs(objects-old['thing'])) > 1e-12 or not np.array_equal(frames, old['clip_frames'])):
            raise RuntimeError('nominal shift changed wrist attitude, object path or donor frames')
    old_objects, old_frames = pair_rows(unshifted, stages, initial, np.asarray(old_config['retained_transform_palm']), onset, length)
    position = float(np.linalg.norm(objects[:,:3]-old_objects[:,:3],axis=1).max())
    quaternion = float(np.max(np.abs(objects[:,3:]-old_objects[:,3:])))
    if position > (1e-10 if nominal else .005) or quaternion > 1e-10 or not np.array_equal(frames, old_frames):
        raise RuntimeError('shift changed the paired object path, quaternion or donor frames')
    prefix_end = stages[5]['end']; future = slice(prefix_end,prefix_end+40)
    future_gap = float(np.linalg.norm(palm[future,:3]-palm[prefix_end-1,:3],axis=1).max())
    if stages[6]['hand'] != 's0' or stages[6]['rows'] < 40 or future_gap > .005 or np.max(np.abs(objects[future]-objects[prefix_end-1])) > 1e-10:
        raise RuntimeError('shifted pickup lost 40-row continuous-S0 paired lookahead')
    return {'declared_shift':contract,'unshifted_nominal_alignment':alignment,
            'object_translation_invariance_max_m':position,'object_translation_tolerance_m':1e-10 if nominal else .005,'object_quaternion_invariance_max_abs':quaternion,
            'clip_frames_identical_to_unshifted':True,'terminal_future_rows':40,'max_future_palm_position_m':future_gap,
            'new_pickup':True,'old_actual_pickup_equality_claimed':False,
            'bound_policy_history':'one bind; continuous scene/history; no reset'}
