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
