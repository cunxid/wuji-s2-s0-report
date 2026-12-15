"""Dense reference wrist diagnostics; synthetic CPU fixture, no native or scene jobs."""
import importlib.util
import json
import os
from pathlib import Path
import sys
from unittest.mock import patch

import numpy as np
import pytest
from scipy.spatial.transform import Rotation

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[2]
LIVE = Path(os.environ.get('HARNESS_TEST_SOURCE') or ROOT)


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture
def modules():
    # Legacy fixtures use same-named flat modules and edit sys.path while loading.
    # Defer all such imports until execution, and restore both namespaces afterward.
    with patch.object(sys, 'path', sys.path.copy()), patch.dict(sys.modules):
        for folder in ('runner', 'motion', 'place'):
            sys.path.insert(0, str(LIVE / folder))
        sys.modules['measure'] = load('wrist_motion_measure', LIVE / 'motion/measure.py')
        integration = load('wrist_motion_fixture', LIVE / 'search/tests/test_turn_material_sweep.py')
        tn = load('wrist_motion_tn', ROOT / 'search/tn.py')
        tn.TN = LIVE
        tn._M.update(integration.tn._M)
        integration.tn = tn
        yield tn, integration


def independent_summary(wrist, a, b, dt):
    q = Rotation.from_quat(wrist[a:b + 1, [4, 5, 6, 3]])
    e = np.degrees((q[0].inv() * q).magnitude())
    s = np.degrees((q[:-1].inv() * q[1:]).magnitude())
    return [e[-1], e.max(), s.sum(), s.max(initial=0) / dt]


def values(stats):
    return [stats[k] for k in ('net_deg', 'max_excursion_deg', 'path_deg', 'peak_rate_deg_s')]


def test_full_turn_path_sign_and_world_frame_invariance(modules):
    tn, _ = modules
    q = Rotation.from_euler('z', np.arange(721)[:, None], degrees=True)
    wrist = np.c_[np.zeros((721, 3)), q.as_quat()[:, [3, 0, 1, 2]]]
    result = tn._wrist_motion(wrist, 10, 711, .02)
    np.testing.assert_allclose(values(result['full']), [0, 180, 720, 50], atol=1e-10)
    assert result['held']['rows'] == [10, 710]
    np.testing.assert_allclose(values(result['held']), [20, 180, 700, 50], atol=1e-10)
    changed = wrist.copy()
    changed[::2, 3:] *= -1
    assert tn._wrist_motion(changed, 10, 711, .02) == result
    rotation = Rotation.from_euler('xyz', [41, -58, 113], degrees=True)
    changed[:, 3:] = (rotation * q).as_quat()[:, [3, 0, 1, 2]]
    framed = tn._wrist_motion(changed, 10, 711, .02)
    for key in ('full', 'held'):
        np.testing.assert_allclose(values(framed[key]), values(result[key]), atol=1e-10)


@pytest.mark.parametrize('motion', [{}, {'wrist': 'still', 'pivot_own': [.026, -.013, .021]},
                                   {'wrist': 'ratchet', 'feed_per_turn_m': .008}])
def test_score_and_brief_measure_final_stretched_rows(tmp_path, motion, modules):
    tn, integration = modules
    with integration.score_fixture(tmp_path, **motion) as (context, plan, _, finals):
        raw = context._score_cpu(plan, {'middle': 'recorded', 'grasp_time_scale': 1.5})
        assert raw['ok'], raw
        score = context._finish(raw)
        stats = score['motion']['wrist_motion']
        for world, final in zip(('scene', 'bench'), finals[-1]):
            for window in ('full', 'held'):
                a, b = stats[world][window]['rows']
                expected = independent_summary(final['wrist'], a, b, integration.sk.DT)
                np.testing.assert_allclose(values(stats[world][window]), expected, atol=1e-8)
        brief = tn.brief(score)
        assert brief['wrist_motion'] == {world: stats[world]['held'] for world in ('scene', 'bench')}
        brief['wrist_motion']['scene']['path_deg'] = -1
        assert stats['scene']['held']['path_deg'] >= 0
        assert score['F'] is None and score['requires_rehearsal'] is True and score['order'] == 1
        bundle = Path(context.save(plan, score, tmp_path / 'bundle'))
        saved = json.loads((bundle / 'bundle.json').read_text())
        assert saved['scores']['motion']['wrist_motion'] == stats
        with np.load(bundle / 'bench.npz', allow_pickle=False) as data:
            for window in ('full', 'held'):
                a, b = stats['bench'][window]['rows']
                np.testing.assert_allclose(values(stats['bench'][window]), independent_summary(data['wrist'], a, b, integration.sk.DT), atol=.002)


@pytest.mark.parametrize('case', ['empty', 'zero_quaternion', 'nonfinite', 'bad_dt', 'bad_window'])
def test_invalid_reference_input_is_rejected(case, modules):
    tn, _ = modules
    wrist = np.tile([0., 0., 0., 1., 0., 0., 0.], (3, 1))
    attach, release, dt = 0, 3, .02
    if case == 'empty':
        wrist = wrist[:0]
    elif case == 'zero_quaternion':
        wrist[1, 3:] = 0
    elif case == 'nonfinite':
        wrist[1, 3] = np.nan
    elif case == 'bad_dt':
        dt = 0
    else:
        release = 4
    with pytest.raises(ValueError):
        tn._wrist_motion(wrist, attach, release, dt)
