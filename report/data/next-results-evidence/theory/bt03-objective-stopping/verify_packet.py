"""Verify the sealed BT03 research packet; standard library, no solver import."""
from pathlib import Path
import hashlib
import json

P = Path(__file__).resolve().parent


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


manifest_path = P / 'payload-manifest.json'
manifest = json.loads(manifest_path.read_text())
excluded = {'payload-manifest.json', 'packet.json', 'seal.json'}
actual = {str(p.relative_to(P)) for p in P.rglob('*')
          if p.is_file() and p.relative_to(P).parts[0] != 'reviews'
          and str(p.relative_to(P)) not in excluded}
assert actual == set(manifest['files']), 'payload file inventory differs'
for rel, expected in manifest['files'].items():
    assert digest(P / rel) == expected, rel
payload_sha = digest(manifest_path)
packet = json.loads((P / 'packet.json').read_text())
assert packet['payload_manifest_sha256'] == payload_sha
assert packet['disposition'] == 'reviewed_source_cost_deferral'
assert packet['math_reviews_accepted'] is True
assert packet['theory_ready'] is False and packet['ready_for_code'] is False
assert packet['root_actual_report_gate_passed'] is False
assert len(packet['final_reviews']) >= 2
assert len({r['reviewer'] for r in packet['final_reviews']}) >= 2
assert any(r['model'] == 'gpt-6.1-sol' for r in packet['final_reviews'])
for review in packet['final_reviews']:
    assert review['payload_manifest_sha256'] == payload_sha
    assert review['verdict'] == 'PASS'
    assert digest(P / review['path']) == review['sha256']
    body = (P / review['path']).read_text()
    assert payload_sha in body and 'Verdict: PASS' in body
seal = json.loads((P / 'seal.json').read_text())
assert seal['payload_manifest_sha256'] == payload_sha
assert seal['packet_sha256'] == digest(P / 'packet.json')
review_files = {str(p.relative_to(P)) for p in (P / 'reviews').rglob('*') if p.is_file()}
assert review_files == set(seal['review_files'])
for rel, expected in seal['review_files'].items():
    assert digest(P / rel) == expected, rel
print(json.dumps({'status': 'PASS', 'payload_files': len(actual),
                  'payload_manifest_sha256': payload_sha,
                  'disposition': packet['disposition'],
                  'theory_ready': False, 'ready_for_code': False}, indent=2))
