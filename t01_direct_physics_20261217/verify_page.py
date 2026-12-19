"""Check independent-report links, media, provenance and complete displayed timelines."""
import gzip
import hashlib
import json
import subprocess
import urllib.parse
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

import numpy as np
import imageio.v2 as imageio

BASE = Path(__file__).resolve().parent
URL = 'http://localhost:8640/t01_direct_physics_20261217/'


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key in ('href', 'src'):
                self.links.append(value)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    page = (BASE / 'index.html').read_text()
    parser = Links()
    parser.feed(page)
    urls = {urllib.parse.urljoin(URL, x) for x in parser.links if not x.startswith('#')}
    manifest = json.loads((BASE / 'motion/manifest.json').read_text())
    counts = {'attempts': len(manifest['attempts']), 'display_payloads': 0, 'videos': 0}
    for name, views in manifest['attempts'].items():
        folder = BASE / 'artifacts' / name
        result = json.loads((folder / 'result.json').read_text())
        plan = json.loads((folder / 'plan.json').read_text())
        meta = json.loads((folder / 'metadata.json').read_text())
        assert sha(BASE / 'controller' / (name + '.py')) == meta['source_manifest']['controller_sha256']
        for source in meta['source_manifest']['files']:
            assert sha(Path(source['path'])) == source['sha256']
        with np.load(folder / 'trace.npz', allow_pickle=False) as trace:
            assert np.isfinite(trace['qpos']).all()
            assert np.all(np.diff(trace['time']) > 0)
            duration = float(trace['time'][-1])
            assert abs(duration - result['simulation_seconds']) < .02
        for kind, entry in views.items():
            path = BASE / 'motion' / entry['file']
            assert sha(path) == entry['sha256']
            data = json.loads(gzip.decompress(path.read_bytes()))
            assert sha(BASE / data['source']['path']) == data['source']['sha256']
            n = len(data['times_s'])
            assert len(data['wrist']) == 7 * n
            assert all(len(o['poses']) == 7 * n for o in data['objects'])
            assert abs(data['times_s'][-1] - (plan['duration_s'] if kind == 'planned' else duration)) < .02
            assert len(data['stages']) == len(plan['phases'])
            for obj in data['objects']:
                assert np.isfinite(obj['poses']).all()
                for part in obj['parts']:
                    mesh = BASE / 'motion' / part['mesh']['url']
                    assert mesh.is_file()
                    urls.add(URL + 'motion/' + part['mesh']['url'])
            urls.add(URL + 'motion/' + entry['file'])
            if kind == 'executed' and result.get('pose_cache_synchronized'):
                assert max(data['cached_pose_delta'].values()) < 1e-9
            counts['display_payloads'] += 1
        with imageio.get_reader(folder / 'attempt.mp4') as video:
            info = video.get_meta_data()
            frames = video.count_frames()
            assert abs(frames / info['fps'] - result['simulation_seconds']) < .1
            assert video.get_data(frames - 1).shape[1] >= 640
        counts['videos'] += 1
    urls.add(URL + 'motion/viewer.js')
    for url in sorted(urls):
        with urllib.request.urlopen(urllib.request.Request(url, method='HEAD'), timeout=10) as response:
            assert response.status == 200, url
    subprocess.run(['node', '--check', str(BASE / 'motion/viewer.js')], check=True)
    counts['http_resources'] = len(urls)
    counts['page_sha256'] = sha(BASE / 'index.html')
    counts['browser_visual_check'] = 'unavailable: no connected browser'
    counts['passed'] = True
    (BASE / 'verification.json').write_text(json.dumps(counts, indent=2))
    print(json.dumps(counts, indent=2))


if __name__ == '__main__':
    main()
