"""Verify the sealed content set and source captures; reviews/seal are external bindings."""
import hashlib,json
from pathlib import Path
P=Path(__file__).resolve().parents[1]
manifest=json.loads((P/'content-manifest.json').read_text())
for rel,expected in manifest['files'].items():
    assert hashlib.sha256((P/rel).read_bytes()).hexdigest()==expected,rel
for row in json.loads((P/'source-manifest.json').read_text())['sources']:
    assert hashlib.sha256((P/row['file']).read_bytes()).hexdigest()==row['sha256'],row['file']
scan=json.loads((P/'evidence/source-scan.json').read_text())
assert len(scan['records'])==1609 and len({r['name'] for r in scan['records']})==1609
assert sum(r['status']=='parsed' for r in scan['records'])==418
assert sum(bool(r.get('sqrt_nodes')) for r in scan['records'])==22
for r in scan['records']:
    if r.get('sqrt_nodes'):
        assert hashlib.sha256((P/'sources'/f"{r['name']}.nl").read_bytes()).hexdigest()==r['sha256']
commands=json.loads((P/'evidence/scip-read-commands.json').read_text())
assert len(commands)==22 and all(r['rc']==0 and not r['optimized'] for r in commands)
assert {r['name'] for r in commands}=={r['name'] for r in scan['records'] if r.get('sqrt_nodes')}
print('PASS',len(manifest['files']),'content hashes, source captures, corpus ledger and 22 native reader bindings')
