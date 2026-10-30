"""Reproduce this review's sealed-byte validation without modifying sealed files."""
from pathlib import Path
import hashlib
import json

root = Path(__file__).resolve().parents[2]
manifest = root / 'content-manifest.json'
expected = '5ac59b2fb2b30545b95175214c7c3cc4aa8e4aabfa0cd496b77e5e78212ee7ea'
assert hashlib.sha256(manifest.read_bytes()).hexdigest() == expected
content = json.loads(manifest.read_text())
source = json.loads((root/'source-manifest.json').read_text())
for name, digest in content['files'].items():
    assert hashlib.sha256((root/name).read_bytes()).hexdigest() == digest, name
for record in source:
    data = (root/record['path']).read_bytes()
    assert len(data) == record['bytes'], record['path']
    assert hashlib.sha256(data).hexdigest() == record['sha256'], record['path']
actual = {str(p.relative_to(root)) for p in root.rglob('*')
          if p.is_file() and p.relative_to(root).parts[0] != 'reviews'
          and p.name not in ('content-manifest.json', 'seal.json')}
assert actual == set(content['files'])
print(json.dumps({'status':'PASS','content_manifest_sha256':expected,
                  'content_files':len(content['files']),'source_records':len(source),
                  'unlisted_pre_review_files':0},indent=2))
