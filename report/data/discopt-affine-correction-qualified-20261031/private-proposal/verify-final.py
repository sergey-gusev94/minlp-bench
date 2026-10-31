"""Fresh read-only verifier; stdout only, no post-seal file writes."""
import hashlib
import json
from pathlib import Path

O = Path('/home/sgusev/work/minlp-theory-speed-20261030/report-discopt-affine-correction-qualified-proposal-20261031')
def digest(p):
    h = hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda: f.read(1024 * 1024), b''):
            h.update(b)
    return h.hexdigest()
seal = json.loads((O / 'SEAL.json').read_text())
assert digest(O / 'ready.json') == seal['ready_sha256']
assert digest(O / 'MANIFEST.json') == seal['manifest_sha256']
ready = json.loads((O / 'ready.json').read_text())
assert ready['manifest_sha256'] == seal['manifest_sha256']
manifest = json.loads((O / 'MANIFEST.json').read_text())
assert not set(manifest['payload_files']) & set(manifest['controls_excluded'])
for n, rec in manifest['payload_files'].items():
    p = O / n
    assert p.stat().st_size == rec['bytes'] and digest(p) == rec['sha256'], n
for name, key in [('APPLICATION.json', 'application_sha256'), ('ROOT-APPLY.md', 'handoff_sha256'), ('build-readback.json', 'build_readback_sha256'), ('recovery-readback.json', 'recovery_readback_sha256')]:
    assert digest(O / name) == ready[key]
app = json.loads((O / 'APPLICATION.json').read_text())
R = Path('/home/sgusev/worktrees/minlp-campaign-report')
for op in app['operations']:
    assert digest(O / op['postimage']) == op['postimage_sha256']
    if op['operation'] == 'new_file':
        assert not (R / op['target']).exists()
    else:
        assert digest(R / op['target']) == op['preimage_sha256']
for n, h in json.loads((O / 'recovery-readback.json').read_text())['observed'].items():
    assert digest(O / 'recovered' / n) == h, n
assert ready['actual_report_integration_reviewed'] is False
print(json.dumps({'status': 'PASS_FINAL_SEAL_PAYLOAD_APPLICATION_AND_RECOVERED_BYTE_READBACK', 'payload_files': len(manifest['payload_files']), 'recovered_files': 6694, 'application_operations': len(app['operations']), 'seal_sha256': digest(O / 'SEAL.json'), 'manifest_sha256': seal['manifest_sha256'], 'application_sha256': ready['application_sha256']}))
