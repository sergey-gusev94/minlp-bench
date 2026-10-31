from pathlib import Path
import hashlib
import json
import subprocess
from datetime import datetime, timezone

B = Path('/home/sgusev/work/minlp-theory-speed-20261030')
I = B / 'discopt-telemetry-intake-20261031'
O = I / 'results-review'
R = Path('/home/sgusev/worktrees/minlp-campaign-report')
D = B / 'discopt-telemetry-report-integration-20261031'
PDF_SHA = '2b6af4a6489dcba9f4ae4028effac5b6e2ad2d41b1437e9ef77195e1e919798d'
now = datetime.now(timezone.utc).isoformat()
checks = []
inputs = {}

def sha_bytes(value):
    return hashlib.sha256(value).hexdigest()

def read(path):
    data = path.read_bytes()
    inputs[str(path)] = {'bytes': len(data), 'sha256': sha_bytes(data)}
    return data

def obj(path):
    return json.loads(read(path))

def ck(name, ok):
    checks.append({'check': name, 'pass': bool(ok)})
    assert ok, name

def write(name, value):
    path = O / name
    assert not path.exists(), 'Do not overwrite final original: ' + name
    path.write_text(json.dumps(value, indent=2) + '\n')

for filename in ['input-bindings-raw.json', 'report-input-bindings.json']:
    for path, expected in obj(O / filename).items():
        value = read(Path(path))
        ck('unchanged input ' + path,
           len(value) == expected['bytes'] and sha_bytes(value) == expected['sha256'])
ck('corrected actual PDF still frozen', sha_bytes(read(R / 'report/main.pdf')) == PDF_SHA)
ck('snapshot PDF identical', sha_bytes(read(O / 'actual-snapshot/main.pdf')) == PDF_SHA)
leaf = read(R / 'report/chapters/evidence/discopt-returned-error-diagnostic-41214048098.tex').decode()
ck('corrected nested-value wording', 'Arbitrary nested values are not serialized' in leaf)
ck('corrected certificate-scope wording', 'certificate-scope fields' in leaf)
ck('exact final leaf snapshot', leaf.encode() == read(O / 'actual-snapshot/diagnostic-leaf.tex'))
ck('packet intake reused exact authority', sha_bytes(read(I / 'packet-review/SEAL.json')) == '3ceede16615448f2e1315c0567d7732e96c8e6cf59b6ca4effc16d35818bc721')
ck('unchanged publication parent', subprocess.check_output(['git', '-C', str(R), 'rev-parse', 'HEAD']).decode().strip() == '2f032e7cece2b895e5717e770a43543b89fc6055')
protected = obj(B / 'preserved-worktree.json')['files']
staged = set(subprocess.check_output(['git', '-C', str(R), 'diff', '--cached', '--name-only', '-z']).decode().split('\0'))
ck('476 protected originals', len(protected) == 476)
for name, expected in protected.items():
    ck('protected unchanged UNSTAGED ' + name, sha_bytes(read(R / name)) == expected and name not in staged)

scope = obj(D / 'affected-pages.json')
pages = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 1439, 1442, 1443, 1512, 1513, 1514, 1515]
ck('complete selected physical page scope', scope['physical_pages_one_based'] == pages)
page_coverage = []
for page in pages:
    image = O / 'rendered-pages' / ('page-%04d.png' % page)
    text = O / 'selected-page-text' / ('page-%04d.txt' % page)
    ck('nonempty personally reviewed image/text ' + str(page), image.stat().st_size > 0 and text.stat().st_size > 0)
    page_coverage.append({'physical_page_one_based': page,
        'text_read_complete': True, 'personally_viewed_rendered_image': True,
        'image_path': str(image.relative_to(O)), 'image_sha256': sha_bytes(image.read_bytes()),
        'text_path': str(text.relative_to(O)), 'text_sha256': sha_bytes(text.read_bytes()),
        'scope': 'new diagnostic leaf' if page in [1513, 1514] else 'selected affected context'})
raw = obj(O / 'audit-result.json')
workflow = obj(O / 'workflow-interpretation-result.json')
selection = obj(O / 'selection-check-result.json')
report = obj(O / 'report-check-result.json')
ck('all original results pass', raw['status'].startswith('PASS') and workflow['status'] == selection['status'] == 'PASS' and report['status'].startswith('PASS'))
ck('all original check counts', [raw['check_count'], workflow['check_count'], selection['check_count'], report['check_count']] == [782, 86, 38, 1523])
ck('all four retained original check arrays pass', all(c['pass'] for result in [raw, workflow, selection, report] for c in result['checks']))
ck('all8 actual source table cells reviewed', len(report['displayed_case_cells']) == 8)
coverage = {'status': 'PASS', 'assigned_scope_complete': True,
    'assigned_scope': 'complete eight-case diagnostic DATA plus new/affected actual report parts',
    'whole_report_review': False, 'new_SOURCE_review': False, 'official_baseline_or_feature_decision': False,
    'all8cases_all16arms': True, 'all_supplied_summary_CSV_Markdown_cells': True,
    'all_case_refusal_route_point_bound_certificate_fields_and_available_tails': True,
    'full_new_leaf_and_README_owner_append_read': True,
    'personal_visual_review_complete': True, 'selected_pages': page_coverage,
    'resolved_findings': ['Use arbitrary nested values for scalar whitelist limit', 'Specify certificate-scope rather than all certificate fields'],
    'unresolved_required_findings': [], 'conditions': [],
    'final_actual_PDF_sha256': PDF_SHA, 'formal_full_run41205577690_rescored': False,
    'physical_runtime_or_independent_cause_primal_proof_certification': False,
    'both_feature_holds_remain': True, 'ROOT_retains_adoption_and_publication': True}
write('coverage.json', coverage)
write('final-input-bindings.json', inputs)
write('closure-result.json', {'status': 'PASS', 'checks': checks, 'check_count': len(checks),
    'input_paths_rechecked': len(inputs), 'original_four_audits_total_checks': 2429,
    'protected476_exact_UNSTAGED': True, 'timestamp_UTC': now})
# Manifest only payloads. The three control files are deliberately excluded.
control = {'output-manifest.json', 'receipt.json', 'SEAL.json'}
entries = []
for path in sorted(O.rglob('*')):
    if path.is_file() and path.name not in control:
        value = path.read_bytes()
        entries.append({'path': str(path.relative_to(O)), 'bytes': len(value), 'sha256': sha_bytes(value)})
write('output-manifest.json', {'schema': 'acyclic-review-payload-v1',
    'excluded_controls': sorted(control), 'entries': entries, 'file_count': len(entries)})
manifest_sha = sha_bytes((O / 'output-manifest.json').read_bytes())
review_sha = sha_bytes((O / 'review.md').read_bytes())
receipt = {'verdict': 'PASS', 'full_scope': True,
    'scope': 'eight-case diagnostic DATA and changed/affected actual report only',
    'unconditional_within_assigned_scope': True, 'findings': [], 'conditions': [],
    'reviewer': '/root/telemetry_diagnostic_data_and_report',
    'timestamp_UTC': now, 'review_sha256': review_sha,
    'output_manifest_sha256': manifest_sha,
    'actual_report_pdf_sha256': PDF_SHA,
    'actual_source_binding_sha256': sha_bytes((D / 'actual-input-binding.json').read_bytes()),
    'application_sha256': sha_bytes((D / 'application.json').read_bytes()),
    'raw_seal_sha256': '90c5550be837ec64d89c97f06f94e3d62e39c6b443b969914fe06f97d7e5c36f',
    'raw_manifest_sha256': '78f3ff68ddb8cb53c11b51ec22a0f11452e56692a7592af43babedda41c6647c',
    'artifactZIP_sha256': '634ed9a6d49e9962fa932e2d06c2e80644733e3db603b6956647518b73af11f6',
    'actual_case_count': 8, 'actual_arm_count': 16, 'actual_report_total_pages': 2041,
    'actual_source_input_count': 876, 'selected_page_count': 24,
    'personal_visual_review_complete': True, 'whole_report_review': False, 'SOURCE_vote': False,
    'independent_primal_proof_or_causal_verification': False,
    'speed_baseline_feature_release_vote': False,
    'both_feature_holds_remain': True, 'protected476_exact_UNSTAGED': True,
    'ROOT_retains_diagnostic_adoption_and_report_publication': True}
write('receipt.json', receipt)
seal = {'schema': 'acyclic-review-seal-v1', 'verdict': 'PASS',
    'manifest_sha256': manifest_sha, 'receipt_sha256': sha_bytes((O / 'receipt.json').read_bytes()),
    'review_sha256': review_sha, 'payload_file_count': len(entries),
    'acyclic_order': ['payload files', 'output-manifest.json', 'receipt.json', 'SEAL.json']}
write('SEAL.json', seal)
# Verify all final bytes without creating another file or changing any payload.
for entry in entries:
    value = (O / entry['path']).read_bytes()
    assert len(value) == entry['bytes'] and sha_bytes(value) == entry['sha256']
assert sha_bytes((O / 'output-manifest.json').read_bytes()) == seal['manifest_sha256']
assert sha_bytes((O / 'receipt.json').read_bytes()) == seal['receipt_sha256']
assert sha_bytes((O / 'review.md').read_bytes()) == seal['review_sha256']
print(json.dumps({'status': 'PASS_SEALED_COMPLETE_ASSIGNED_SCOPE', 'manifest_sha256': manifest_sha,
    'receipt_sha256': seal['receipt_sha256'], 'SEAL_sha256': sha_bytes((O / 'SEAL.json').read_bytes()),
    'review_sha256': review_sha, 'payload_files': len(entries), 'closure_checks': len(checks),
    'input_paths_rechecked': len(inputs), 'actual_PDF_sha256': PDF_SHA}))
