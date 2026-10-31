"""Reviewer A byte/diff binding only; unchanged scientific tests are not rerun."""
from pathlib import Path
import difflib
import hashlib
import json

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[2]
digest = lambda b: hashlib.sha256(b).hexdigest()
expected_report = 'b04f5a170e446c00bc31d2be1b91cac6a03bc88b00c2ec0792f907c7b333bf6d'
expected_manifest = '73a3a63c76abcddbeeb282889e1a291f1a0a5b1fa45637daa6dda00d7edfefb2'
old_report = (BASE/'provenance-history/pre-wording-clarification/report.tex').read_bytes()
new_report = (BASE/'report.tex').read_bytes()
old_manifest_bytes = (BASE/'provenance-history/pre-wording-clarification/final-content-manifest.json').read_bytes()
new_manifest_bytes = (BASE/'final-content-manifest.json').read_bytes()
assert digest(old_report) == '8b14daa67402867ce18303bb755c785c2a86ff9c2df09e9af169c808e332897c'
assert digest(old_manifest_bytes) == 'c576d71fe568e868a5ec34f4fc7337d7d6762f29dca1830891683e99c96e47e8'
assert digest(new_report) == expected_report
assert digest(new_manifest_bytes) == expected_manifest
old_manifest = json.loads(old_manifest_bytes)
new_manifest = json.loads(new_manifest_bytes)
assert new_manifest['report_sha256'] == expected_report
assert len(new_manifest['files']) == 75
old_entries = {x['path']:x for x in old_manifest['files']}
new_entries = {x['path']:x for x in new_manifest['files']}
assert set(old_entries) <= set(new_entries)
changed = [name for name in old_entries if old_entries[name] != new_entries[name]]
assert changed == ['report.tex']
added = sorted(set(new_entries)-set(old_entries))
assert added == ['provenance-history/pre-wording-clarification/final-content-manifest.json', 'provenance-history/pre-wording-clarification/report.tex', 'wording-response.json']
for item in new_manifest['files']:
    content = (BASE/item['path']).read_bytes()
    assert len(content) == item['bytes'] and digest(content) == item['sha256'], item['path']
delta = list(difflib.unified_diff(old_report.decode().splitlines(True),new_report.decode().splitlines(True),fromfile='previous report',tofile='final report'))
deleted = [line[1:] for line in delta if line.startswith('-') and not line.startswith('---')]
inserted = [line[1:] for line in delta if line.startswith('+') and not line.startswith('+++')]
assert len(deleted) == len(inserted) == 2
assert 'overlap alone proves no membership' in deleted[0]
assert 'overlap of its exact range with the target interval proves nonemptiness' in inserted[0]
assert 'as specified in the saved generator' in deleted[1]
assert 'initialize $q_t=0$' in inserted[1] and 't=s_1-1,\\ldots,0' in inserted[1] and 't=s_2+1,\\ldots,N-1' in inserted[1]
response = json.loads((BASE/'wording-response.json').read_bytes())
assert response['prior_report_sha256'] == digest(old_report) and response['final_report_sha256'] == expected_report
assert digest((HERE/'review.md').read_bytes()) == 'a99cd8f7f9aea6217a822621b9794dc65eec3af41a068f5ce097ba05e16538d9'
assert digest((HERE/'check_review.py').read_bytes()) == '75e122303205071402f6810429a304cb2611524b73e6e8918d983a5d49dc77ef'
assert digest((HERE/'receipt.json').read_bytes()) == 'c97a09407314a8a990a34de3adafacdd61422e194dbd4cd6e486e730e487ad12'
(HERE/'final-report.diff').write_text(''.join(delta))
result = {'status':'passed','report_sha256':expected_report,'content_manifest_sha256':expected_manifest,'bound_files':75,'changed_prior_manifest_paths':changed,'added_manifest_paths':added,'report_replaced_paragraphs':2,'original_review_preserved':True,'unchanged_check_evidence_preserved':True,'unchanged_mathematical_tests_rerun':False,'limits':'Byte/diff check only; full final report reread and independent assessment are recorded in final-binding.md. No saved scientific/native program executed or imported.'}
(HERE/'final-binding-receipt.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
