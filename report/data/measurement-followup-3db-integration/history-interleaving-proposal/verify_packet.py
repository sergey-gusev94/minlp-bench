"""Verify the frozen private proposal and, optionally, ROOT's target preimages."""
import hashlib
import json
from pathlib import Path
import sys

BASE = Path(__file__).resolve().parent

def digest(data):
    return hashlib.sha256(data).hexdigest()

def require(value, message):
    if not value: raise ValueError(message)

manifest_raw = (BASE / 'payload-manifest.json').read_bytes()
freeze = json.loads((BASE / 'freeze.json').read_bytes())
require(freeze['manifest_sha256'] == digest(manifest_raw), 'manifest seal mismatch')
manifest = json.loads(manifest_raw)
for name, expected in manifest['files'].items():
    path = (BASE / name).resolve()
    require(path.is_relative_to(BASE) and path.is_file(), 'missing/escaping payload: ' + name)
    require(digest(path.read_bytes()) == expected, 'payload hash mismatch: ' + name)
if len(sys.argv) > 1:
    target = Path(sys.argv[1]).resolve()
    for name, refs in json.loads((BASE / 'preimages.json').read_bytes())['files'].items():
        path = target / name
        require((not path.exists()) if refs['before_sha256'] is None else
                (path.is_file() and digest(path.read_bytes()) == refs['before_sha256']), 'target preimage mismatch: ' + name)
ready_path = BASE / 'ready.json'
if ready_path.exists():
    ready = json.loads(ready_path.read_bytes())
    require(ready['freeze_sha256'] == digest((BASE / 'freeze.json').read_bytes()), 'ready/freeze mismatch')
    reviews = ready['reviews']
    require(len(reviews) == 2 and len({r['identity'] for r in reviews}) == 2, 'two distinct reviews required')
    for review in reviews:
        for role in ('receipt', 'review'):
            ref = review[role]
            require(digest((BASE / ref['path']).read_bytes()) == ref['sha256'], 'review hash mismatch')
        receipt = json.loads((BASE / review['receipt']['path']).read_bytes())
        require(receipt['identity'] == review['identity'] and receipt['verdict'] == 'PASS'
                and receipt['full_scope'] is True and receipt['unresolved_findings'] == []
                and receipt['freeze_sha256'] == ready['freeze_sha256'], 'invalid final review')
print(json.dumps({'verified_payload_files': len(manifest['files']), 'freeze_sha256': digest((BASE / 'freeze.json').read_bytes()), 'ready_present': ready_path.exists()}))
