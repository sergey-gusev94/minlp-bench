"""Reviewer B's final byte/provenance check; no mathematical tests are repeated."""
from pathlib import Path
import difflib
import hashlib
import json

out = Path(__file__).resolve().parent
base = out.parents[2]
digest = lambda b: hashlib.sha256(b).hexdigest()
manifest_raw = (base/'final-content-manifest.json').read_bytes()
manifest = json.loads(manifest_raw)
prior_dir = base/'provenance-history/pre-wording-clarification'
prior_raw = (prior_dir/'final-content-manifest.json').read_bytes()
prior = json.loads(prior_raw)
assert digest(manifest_raw) == '73a3a63c76abcddbeeb282889e1a291f1a0a5b1fa45637daa6dda00d7edfefb2'
assert digest(prior_raw) == 'c576d71fe568e868a5ec34f4fc7337d7d6762f29dca1830891683e99c96e47e8'
for entry in manifest['files']:
    raw = (base/entry['path']).read_bytes()
    assert len(raw) == entry['bytes'] and digest(raw) == entry['sha256'], entry['path']
new = {e['path']:e for e in manifest['files']}
old = {e['path']:e for e in prior['files']}
assert set(old) <= set(new)
changed = [p for p in old if old[p] != new[p]]
assert changed == ['report.tex'], changed
previous_report = (prior_dir/'report.tex').read_bytes()
current_report = (base/'report.tex').read_bytes()
assert digest(previous_report) == '8b14daa67402867ce18303bb755c785c2a86ff9c2df09e9af169c808e332897c'
assert digest(current_report) == 'b04f5a170e446c00bc31d2be1b91cac6a03bc88b00c2ec0792f907c7b333bf6d'
report_diff = ''.join(difflib.unified_diff(previous_report.decode().splitlines(True),current_report.decode().splitlines(True),fromfile='prior/report.tex',tofile='final/report.tex'))
(out/'final-report.diff').write_text(report_diff)
receipt = dict(report_sha256=digest(current_report),manifest_sha256=digest(manifest_raw),files_verified=len(new),changed_prior_files=changed,added_files=sorted(set(new)-set(old)),prior_review_preserved=(out/'review.md').is_file(),mathematical_tests_repeated=False)
(out/'final-byte-receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
