"""Stage approved v1 report bytes with explicit historical labels; no live writes."""
from pathlib import Path
import datetime
import hashlib
import json
import shutil

BASE = Path('/tmp/t01-handle-roll-report-20261214')
OUT = Path('/tmp/t01-handle-roll-report-20261214-v2')
INPUTS = Path('/tmp/t01-handle-roll-report-inputs-20261214-v2.json')
VERIFY = Path('/tmp/t01-handle-roll-report-verify-20261214-v2.py')
ASSETS = Path('t01_handle_roll_20261214/assets')


def sha(path):
    with Path(path).open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def main():
    config = json.loads(INPUTS.read_text())
    assert config['root_inputs_complete'] and config['revision']['root_inputs_complete']
    assert sha(BASE / 'manifest.json') == config['revision']['parent_manifest_sha256']
    assert not OUT.exists(), 'Preserve existing packets'
    parent = json.loads((BASE / 'manifest.json').read_text())
    source = {x['relative_path']: x for x in parent['files']}
    for entry in parent['files']:
        origin = BASE / entry['relative_path']
        assert sha(origin) == entry['sha256'], origin
        assert origin.stat().st_size == entry['bytes'], origin
        target = OUT / entry['relative_path']
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(origin, target)
    for name, replacements in config['label_replacements'].items():
        target = OUT / name
        text = target.read_text()
        for replacement in replacements:
            old, new = replacement[:2]
            expected = replacement[2] if len(replacement) == 3 else 1
            assert text.count(old) == expected, (name, old, text.count(old))
            text = text.replace(old, new, expected)
        target.write_text(text)
    provenance = {}
    for origin, name in [(Path(__file__), 'report_builder.py'), (INPUTS, 'report_inputs.json'), (VERIFY, 'report_verify.py')]:
        target = OUT / ASSETS / name
        shutil.copyfile(origin, target)
        provenance[str(target.relative_to(OUT))] = {'source': str(origin), 'source_sha256': sha(origin)}
    files = []
    for target in sorted(x for x in OUT.rglob('*') if x.is_file()):
        name = str(target.relative_to(OUT))
        entry = {'relative_path': name, 'sha256': sha(target), 'bytes': target.stat().st_size}
        if name in provenance:
            entry.update(provenance[name])
        elif entry['sha256'] == source[name]['sha256']:
            entry.update({k: v for k, v in source[name].items() if k.startswith('source')})
        files.append(entry)
    changed = [x['relative_path'] for x in files if x['sha256'] != source[x['relative_path']]['sha256']]
    assert set(changed) == set(config['label_replacements']) | {str(ASSETS / x) for x in ['report_builder.py', 'report_inputs.json', 'report_verify.py']}
    manifest = {k: v for k, v in parent.items() if k not in ('utc', 'files')}
    manifest.update(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(), files=files,
                    revision=2, parent_packet=str(BASE), parent_manifest_sha256=sha(BASE / 'manifest.json'),
                    changed_from_parent=changed, revision_scope=config['revision']['scope'])
    (OUT / 'manifest.json').write_text(json.dumps(manifest, indent=2) + '\n')
    assert sha(BASE / 'manifest.json') == config['revision']['parent_manifest_sha256']
    print(json.dumps({'staged': str(OUT), 'files': len(files), 'bytes': sum(x['bytes'] for x in files),
                      'changed_from_v1': changed, 'v1_preserved': True}, indent=2))


if __name__ == '__main__':
    main()
