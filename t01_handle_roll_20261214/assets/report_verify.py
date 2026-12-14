"""Read-only staged/published report allowlist and local-link verification."""
from pathlib import Path
from html.parser import HTMLParser
import hashlib
import json
import sys
from urllib.parse import unquote, urlsplit

STAGED = Path('/tmp/t01-handle-roll-report-20261214-v2')
SITE = Path('/home/jimmy/workspace/wuji-s2-s0-report')
root = Path(sys.argv[1]) if len(sys.argv) > 1 else STAGED
manifest = json.loads((STAGED / 'manifest.json').read_text())

def sha(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        for key in ('href', 'src', 'poster'):
            if attrs.get(key):
                self.links.append(attrs[key])

errors = []
links_checked = 0
for file in manifest['files']:
    path = root / file['relative_path']
    if not path.is_file() or sha(path) != file['sha256']:
        errors.append('hash mismatch/missing: ' + str(path))
        continue
    if path.suffix != '.html':
        continue
    parser = Links()
    parser.feed(path.read_text())
    for link in parser.links:
        target = urlsplit(link)
        if target.scheme or target.netloc or not target.path:
            continue
        relative = (path.parent / unquote(target.path)).resolve()
        try:
            rel = relative.relative_to(root.resolve())
        except ValueError:
            errors.append('link escapes site: ' + str(path) + ' -> ' + link)
            continue
        if not relative.exists() and not (SITE / rel).exists():
            errors.append('missing link: ' + str(path) + ' -> ' + link)
        links_checked += 1
result = {'root': str(root), 'files': len(manifest['files']), 'local_links_checked': links_checked,
          'errors': errors, 'passed': not errors}
print(json.dumps(result, indent=2))
raise SystemExit(bool(errors))
