from pathlib import Path
import datetime
import hashlib
import json
import subprocess

B = Path('/home/sgusev/work/minlp-theory-speed-20261030')
O = B / 'official-data-reviews/discopt-affine-correction-41205577690-b'
D = B / 'discopt-affine-results-integration-20261031'
R = Path('/home/sgusev/worktrees/minlp-campaign-report')


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def save(name, value):
    with (O / name).open('x') as stream:
        json.dump(value, stream, indent=2)
        stream.write('\n')


results = {name: json.loads((O / name).read_text()) for name in [
    'recompute-result.json', 'supplement-result.json', 'delivery-result.json',
    'final-readback.json', 'close-readback.json', 'workflow-crosscheck.json']}
assert not results['close-readback.json']['failed_checks']
assert not results['workflow-crosscheck.json']['failed_checks']
assert len(results['recompute-result.json']['failed_checks']) == 71
assert len(results['supplement-result.json']['failed_checks']) == 2
assert len(results['delivery-result.json']['failed_checks']) == 1
assert len(results['final-readback.json']['failed_checks']) == 4
assert results['close-readback.json']['all_prior_reader_only_discrepancies_resolved']
binding = json.loads((D / 'actual-input-binding.json').read_text())
assert sha(R / 'report/main.pdf') == binding['actual_report_pdf_sha256'] == '6ab2fe91b33aae5001f91686b5795008ea2b6f9522725ccb9ee5ac954a61534b'
for name, entry in binding['source_inputs'].items():
    assert sha(R / name) == entry['sha256']
protected = json.loads((B / 'preserved-worktree.json').read_text())['files']
for name, expected in protected.items():
    assert sha(R / name) == expected
staged = set(subprocess.check_output(['git', '-C', str(R), 'diff', '--cached', '--name-only', '-z']).decode().split('\0'))
assert not staged.intersection(protected)
total = sum(value['total_checks'] for value in results.values())
all_paths = set()
for value in results.values():
    all_paths.update(value.get('input_bindings', {}))
visual = json.loads((O / 'visual-readback.json').read_text())
assert visual['physical_pages_one_based_personally_viewed'] == [1439, 1441, 1442, 1443, 1446, 1470, 1471, 1512]
payload = {}
for path in sorted(O.rglob('*')):
    if path.is_file() and path.name not in ['output-manifest.json', 'receipt.json', 'SEAL.json']:
        assert path.stat().st_size <= 33554432
        payload[str(path.relative_to(O))] = {'bytes': path.stat().st_size, 'sha256': sha(path)}
save('output-manifest.json', {'schema': 1, 'scope': 'Complete review B programs/results/logs/text and eight visual samples. Failed reader-assumption outputs remain; no scientific result was discarded.',
    'excluded_acyclic_controls': ['output-manifest.json', 'receipt.json', 'SEAL.json'],
    'payload_files': payload})
receipt = {'schema': 1, 'UTC': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'reviewer': '/root/discopt_affine_results_data_b', 'verdict': 'PASS', 'full_scope': True,
    'scope': 'Complete independent official NEW-run DATA and all affected report-text accuracy; eight-page visual sample only, no full105-page/whole-report visual vote.',
    'official_NEW_run_DATA_review': True, 'DATA_verdict': 'PASS', 'affected_report_text_verdict': 'PASS',
    'required_findings': [], 'conditions': [],
    'run': 41205577690,
    'actual_report_pdf_sha256': binding['actual_report_pdf_sha256'], 'actual_report_pages': binding['actual_report_pages'],
    'actual_source_inputs': len(binding['source_inputs']), 'actual_input_binding_sha256': sha(D / 'actual-input-binding.json'),
    'complete_pairs': 1609, 'raw_arms_checked': 3218, 'typeset_case_rows_checked': 3218,
    'checks_executed': total, 'distinct_hashed_input_paths': len(all_paths),
    'retained_reader_assumption_failures_resolved': 78,
    'all_final_closure_and_direct_workflow_checks_pass': True,
    'personal_visual_sample_pages': visual['physical_pages_one_based_personally_viewed'],
    'full_visual_report_or_whole_report_review': False,
    'independent_recommendation': 'Withhold baseline promotion for this candidate and retain both feature-comparison holds; ROOT retains the judgment.',
    'candidate_error_causes': 'All1550 returned causes unknown; actual unsupported-refusal count unknown.',
    'physical_build_cache_runtime_or_heavy_archive_attested': False,
    'new_SOURCE_vote_or_solver_execution': False,
    'baseline_default_tag_epoch_pin_advice_ledger_registry_merge_or_release_authority': False,
    'both_feature_holds_remain': True, 'all476_protected_exact_UNSTAGED': True,
    'review_sha256': sha(O / 'review.md'), 'incidents_sha256': sha(O / 'incidents.md'),
    'manifest_sha256': sha(O / 'output-manifest.json'), 'final_readback_sha256': sha(O / 'close-readback.json'),
    'reused_existing_reviews': ['Complete SOURCE25-A and SOURCE25-B with their exact original scope',
        'Unchanged mathematical/source/old-DATA reviews through parentbb08; no transfer of failed votes']}
save('receipt.json', receipt)
save('SEAL.json', {'schema': 1, 'acyclic': True,
    'manifest_sha256': sha(O / 'output-manifest.json'), 'receipt_sha256': sha(O / 'receipt.json'),
    'graph': 'SEAL -> receipt and manifest -> complete produced payloads and named external input bindings; terminal controls excluded.'})
# Read-only final verification after every produced payload/log is closed.
for name, entry in payload.items():
    assert sha(O / name) == entry['sha256']
assert sha(O / 'receipt.json') == json.loads((O / 'SEAL.json').read_text())['receipt_sha256']
assert sha(O / 'output-manifest.json') == receipt['manifest_sha256']
print(json.dumps({'verdict': 'PASS', 'full_scope': True, 'checks_executed': total,
    'receipt_sha256': sha(O / 'receipt.json'), 'manifest_sha256': sha(O / 'output-manifest.json'),
    'seal_sha256': sha(O / 'SEAL.json'), 'payload_files': len(payload)}))
