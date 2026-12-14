"""Bounded offline reference study; no numbered pass, task scene, or F dataset import."""
from pathlib import Path
import argparse, datetime, fcntl, hashlib, importlib.util, json, os, sys
import numpy as np

R = Path('/home/jimmy/workspace/wuji-rl-gmt')
T = R / 's2/outputs/harness_round/s0skill/tracknet'
S = T / 'gap/t01_turn_screen_20261214'
B = T / 'runner/passes/t01_hammer_nail/p15/run/letgo/bundle_1'
BASE_SHA = '252c10236e7109e5bb9b365ba699a7366a8534f4cfc96799f1e136d160e548ba'
CK_SHA = 'cb14ed966d6046d2d2a6deeaaf3c914dbf3560147d6e2d6eb8fa5dd9a8856b8e'
ASSET = R / 'data/forge_releases/v9001/local_mocap/assets/hammerS_local_mocap'
BASE_ROW = 441
KEYS = ('thing', 'wrist', 'fingers', 'clip_frame', 'phase', 'has_interaction', 'attach_row', 'release_row', 'clip')
PERTURBATIONS = [{}, {'toward_palm_mm': -1.5}, {'toward_palm_mm': 1.5},
                 {'sideways_mm': -1.5}, {'sideways_mm': 1.5}, {'yaw_deg': 1.0}]

def sha(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()

def write(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('x') as stream:
        json.dump(data, stream, indent=2, allow_nan=False)
        stream.write('\n')

def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()

def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def signature(array):
    a = np.ascontiguousarray(array)
    return {'dtype': str(a.dtype), 'shape': list(a.shape), 'sha256': hashlib.sha256(a.tobytes()).hexdigest()}

def freeze():
    assert not S.exists(), 'Preserve previous study; do not overwrite.'
    assert sha(B / 'bench.npz') == BASE_SHA
    assert sha(R / 's0/checkpoints/s0_link64_v25/model_39999.pt') == CK_SHA
    mg = load(T / 'motion/motion_gen.py', 't01_motion_generator')
    sys.path.insert(0, str(T / 'model'))
    from runtime_identity import current_identity
    identity = current_identity()
    assert identity['scene_release'] == 'r16_link64_coverplan' and identity['checkpoint_sha256'] == CK_SHA
    with np.load(B / 'bench.npz', allow_pickle=False) as source:
        base = {k: np.array(source[k], copy=True) for k in KEYS}
    assert len(base['thing']) == 1397 and int(base['attach_row']) == 61
    assert int(base['release_row']) > BASE_ROW
    # Binary STL is explicitly checked so mesh_middle's missing-file fallback cannot admit a guessed pivot.
    raw = (ASSET / 'mesh.stl').read_bytes()
    triangles = int(np.frombuffer(raw[80:84], '<u4')[0])
    assert len(raw) == 84 + 50 * triangles and triangles > 0
    middle = mg.mesh_middle(ASSET)
    assert np.isfinite(middle).all()
    source_paths = [B / 'bench.npz', B / 'bundle.json', T / 'motion/motion_gen.py', T / 'gt/gt_bench.py',
                    T / 'model/runtime_identity.py', R / 's0/configs/v25-profiles.json',
                    R / 's0/checkpoints/s0_link64_v25/model_39999.pt', Path(__file__),
                    ASSET / 'mesh.stl', ASSET / 'mesh_viz.stl', ASSET / 'asset.json',
                    R / 's0/v25/source/src/wuji_mjlab/assets/robots/wh120/mjcf/right_mjlab_cover.xml']
    pins = {str(p): sha(p) for p in source_paths}
    protocol = {'utc': now(), 'label': 't01_turn_screen_20261214', 'task': 't01_hammer_nail',
        'kind': 'offline_development_not_counted', 'runtime_identity': identity, 'source_pins': pins,
        'baseline_reference': str(B / 'bench.npz'), 'baseline_sha256': BASE_SHA, 'base_row': BASE_ROW,
        'unchanged_prefix_rows': [0, BASE_ROW], 'selected_before_new_rollouts': 'p15 candidate1, original rank; no new-grasp search',
        'prefix_scope': 'Includes original pickup/lift/first-strike wrist motion/withdraw. Flat bench contains no nails; no strike effect tested.',
        'axis_thing': [1., 0., 0.], 'pivot_thing_m': middle.tolist(), 'feed_per_turn_m': 0.,
        'mode': 'object reference and wrist; reference fingers unchanged, hidden from policy',
        'families': ['hold', 'fixed_wrist', 'assisted_wrist'], 'motion_durations_s': [6, 12, 18],
        'turn_strokes': 3, 'degrees_per_stroke': 30, 'turn_total_deg': 90,
        'timing': {'hz': 50, 'pre_motion_hold_s': 1, 'post_motion_hold_s': 1,
                   'stroke_fraction': mg.STROKE, 'wrist_return_start_fraction': mg.EASE_AT, 'wrist_return_end_fraction': mg.BACK_AT},
        'prefix_preview_limit': 'Reference prefix is exact. S0 sees up to40future rows; last0.8s of pre-motion hold may respond to the future turn.',
        'screen': {'runs_per_candidate': 1, 'seed': 42, 'policy_batch': 256, 'record_hand': True},
        'confirmation': {'top_two_from': 'six turn references; hold controls excluded from turn ranking',
                         'spread_table': PERTURBATIONS, 'perturbed_rollouts': 10, 'mandatory_nominal_controls': 2,
                         'reason_for_controls': 'Existing spread protocol requires run0 nominal; no simulator or runner change.'},
        'ranking': ['delivered_while_tracked_and_contact_retained desc', 'prefix_tracking_and_contact_valid desc',
                    'native_full_reference_success desc', 'motion_fraction_before_native_failure desc',
                    'absolute_final_signed_turn_error asc', 'final_object_position_error asc', 'duration asc', 'name asc'],
        'engineering_delivery_gate': {'native_full_reference_required': True, 'signed_relative_turn_error_deg_max': 10,
                                     'max_zero_finger_contact_gap_rows': 4, 'final_finger_contact_required': True,
                                     'native_position_error_mm_max': 50, 'native_orientation_error_deg_max': 45},
        'contact_limit': 'Five finger-subtree sensors; no palm-contact/force-closure guarantee. Report all gaps and measured endpoints.',
        'stop': 'One screen and one confirmation only; no replacement of physical failures. Source/runtime/schema/integrity error stops new launches.',
        'predictor_cohort_eligible': False, 'F_training_permitted': False, 'task_success_claim': False}
    S.mkdir(parents=True, exist_ok=False)
    write(S / 'protocol.json', protocol)
    prefix_keys = ('thing', 'wrist', 'fingers', 'clip_frame', 'phase', 'has_interaction')
    items, contracts = [], []
    for family in protocol['families']:
        for seconds in protocol['motion_durations_s']:
            name = f't01_{family}_{seconds:02d}s'
            n = 2 * mg.PAD + seconds * 50
            if family == 'hold':
                out = mg.hold_block(base, BASE_ROW, n)
                out['fingers'] = np.concatenate([base['fingers'][:BASE_ROW+1], np.repeat(base['fingers'][BASE_ROW:BASE_ROW+1], n, axis=0)])
                out['has_interaction'] = np.r_[base['has_interaction'][:BASE_ROW+1], np.ones(n, bool)]
                meta = {'base_row': BASE_ROW, 'window': [BASE_ROW+1, BASE_ROW+1+n], 'commanded_total_deg': 0}
            else:
                out, meta = mg.build_turn_steps(base, 'still' if family == 'fixed_wrist' else 'wrist',
                    30., 3, seconds/3, np.array([1.,0.,0.]), None, 'strokes', 0., middle,
                    pivot=middle, feed_per_turn=0., base_row=BASE_ROW)
                assert out is not None, meta
            assert len(out['thing']) == BASE_ROW + 1 + n
            for k in prefix_keys:
                assert np.array_equal(out[k][:BASE_ROW+1], base[k][:BASE_ROW+1]), (name,k)
            for k in ('thing','wrist','fingers'):
                assert np.isfinite(out[k]).all()
            assert np.array_equal(out['fingers'][BASE_ROW+1:], np.repeat(base['fingers'][BASE_ROW:BASE_ROW+1], n, axis=0))
            assert np.max(np.abs(np.linalg.norm(out['wrist'][:,3:],axis=1)-1)) < 1e-5
            assert np.max(np.abs(np.linalg.norm(out['thing'][:,3:],axis=1)-1)) < 1e-5
            if family in ('hold','fixed_wrist'):
                assert np.array_equal(out['wrist'][BASE_ROW+1:], np.repeat(base['wrist'][BASE_ROW:BASE_ROW+1], n, axis=0))
            if family == 'hold':
                assert np.array_equal(out['thing'][BASE_ROW+1:], np.repeat(base['thing'][BASE_ROW:BASE_ROW+1], n, axis=0))
            folder = S / 'references' / name
            folder.mkdir(parents=True)
            np.savez_compressed(folder / 'reference.npz', **out)
            motion_start = BASE_ROW+1+mg.PAD
            motion_end = motion_start+seconds*50-1
            info = {'name':name,'family':family,'duration_s':seconds,'reference':str(folder/'reference.npz'),
                    'reference_sha256':sha(folder/'reference.npz'),'rows':len(out['thing']), 'motion_rows':[motion_start,motion_end],
                    'turn_anchor_row':motion_start-1,'final_row':len(out['thing'])-1,
                    'prefix':{k:signature(out[k][:BASE_ROW+1]) for k in prefix_keys},'generator':meta}
            write(folder/'definition.json',info);contracts.append(info)
            items.append({'name':name,'asset':'hammerS_local_mocap','asset_dir':str(ASSET),'supplier':'local_mocap',
                          'reference':str(folder/'reference.npz'),'reference_sha256':info['reference_sha256'],
                          'source':'t01_isolated_turn_development_excluded_from_F','config':{'runtime_identity':identity,'predictor_cohort_eligible':False}})
    # Fixed/assisted conditions have identical object and finger references at each duration.
    for seconds in protocol['motion_durations_s']:
        with np.load(S/f'references/t01_fixed_wrist_{seconds:02d}s/reference.npz',allow_pickle=False) as a, np.load(S/f'references/t01_assisted_wrist_{seconds:02d}s/reference.npz',allow_pickle=False) as b:
            assert np.array_equal(a['thing'],b['thing']) and np.array_equal(a['fingers'],b['fingers'])
            assert not np.array_equal(a['wrist'],b['wrist'])
    manifest = {'items':items,'runs':1,'record_hand':True,'policy_batch':256,'unfilled_slots':'neutralized'}
    write(S/'screen_manifest.json',manifest)
    write(S/'reference_contracts.json',{'utc':now(),'all_nine_passed':True,'items':contracts,'protocol_sha256':sha(S/'protocol.json'),
                                     'manifest_sha256':sha(S/'screen_manifest.json'),'physics_steps':0})
    print(json.dumps({'study':str(S),'references':len(items),'contracts_passed':True,'protocol_sha256':sha(S/'protocol.json')},indent=2))

def run(stage):
    protocol = json.loads((S/'protocol.json').read_text())
    for p,d in protocol['source_pins'].items():
        assert sha(p)==d, ('source drift',p)
    assert json.loads((S/'reference_contracts.json').read_text())['all_nine_passed']
    sys.path.insert(0,str(T/'gt'))
    import gt_bench as gt
    if stage == 'screen':
        mf=S/'screen_manifest.json';count=1;kind='copies'
    else:
        mf=S/'confirmation_manifest.json';count=6;kind='spread'
    manifest=json.loads(mf.read_text())
    name='study_t01_turn_20261214_'+stage
    assert not (gt.GT/'runs'/name).exists(), 'Native study labels run once.'
    assert not (S/(stage+'_launch.json')).exists(), 'No replacement attempt.'
    with (T/'runner/.chain.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        resources={'ram_available_mib':gt.ram_available_mib(),'gpu_free_mib':gt.gpu_free_mib()}
        estimate=max(4096,gt.estimate_gpu_mib(len(manifest['items'])*count,True))
        assert resources['ram_available_mib']>=14336 and resources['gpu_free_mib']>=estimate+4096,resources
        for item in manifest['items']:assert sha(item['reference'])==item['reference_sha256']
        write(S/(stage+'_launch.json'),{'utc':now(),'run_id':name,'manifest_sha256':sha(mf),'resources':resources,
                                      'estimated_gpu_mib':estimate,'gpu_reserve_mib':4096,'rollouts':len(manifest['items'])*count})
        try:
            table=gt.run_manifest(manifest,name,runs=count,protocol=kind,seed=42,record_hand=True,policy_batch=256)
            write(S/(stage+'_table.json'),table)
            for p,d in protocol['source_pins'].items():assert sha(p)==d, ('source drift after run',p)
            write(S/(stage+'_completion.json'),{'utc':now(),'run_id':name,'record_sha256':sha(gt.GT/'runs'/name/'record.npz'),
                    'table_sha256':sha(S/(stage+'_table.json')),'state':'completed','task_scene_executed':False,'F_imported':False})
            print(json.dumps(table['summary'],indent=2))
        except BaseException as error:
            write(S/(stage+'_failure.json'),{'utc':now(),'state':'failed_or_unknown','error_type':type(error).__name__,'error':str(error)})
            raise

if __name__ == '__main__':
    parser=argparse.ArgumentParser();parser.add_argument('stage',choices=('freeze','screen','confirmation'));args=parser.parse_args()
    if args.stage=='freeze':freeze()
    else:run(args.stage)
