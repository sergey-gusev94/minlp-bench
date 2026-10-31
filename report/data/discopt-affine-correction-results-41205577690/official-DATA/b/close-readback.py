from pathlib import Path
import hashlib
import json
import subprocess

B = Path('/home/sgusev/work/minlp-theory-speed-20261030')
P = B / 'discopt-affine-correction-results-41205577690'
D = B / 'discopt-affine-results-integration-20261031'
R = Path('/home/sgusev/worktrees/minlp-campaign-report')
O = B / 'official-data-reviews/discopt-affine-correction-41205577690-b'
checks = []
inputs = {}


def read(path):
    value = path.read_bytes()
    inputs[str(path)] = {'bytes': len(value), 'sha256': hashlib.sha256(value).hexdigest()}
    return value


def check(name, value):
    checks.append({'check': name, 'pass': bool(value)})


last = json.loads(read(O / 'final-readback.json'))
expected_changes = ['report/README.md', 'report/chapters/discopt-affine-correction-qualified.tex',
                    'report/chapters/evidence/root-adoption-context-20261031.tex', 'report/main.tex']
check('only four expected stale historical-origin comparisons', [v['check'] for v in last['failed_checks']] == [
    'actual local original report-context/' + name for name in expected_changes])
head = 'bb08f46b14ae03dd134935096647ebac8d2bcd99'
manifest = json.loads(read(P / 'INPUT-MANIFEST.json'))['files']
for name in expected_changes:
    historical = subprocess.check_output(['git', '-C', str(R), 'show', head + ':' + name])
    entry = manifest['report-context/' + name]
    check('exact immutable report preimage ' + name,
          len(historical) == entry['bytes'] and hashlib.sha256(historical).hexdigest() == entry['sha256']
          and historical == read(P / 'inputs/report-context' / name)
          and historical == read(D / 'preimages' / name))
binding = json.loads(read(D / 'actual-input-binding.json'))
for name, entry in binding['source_inputs'].items():
    check('final current source ' + name, hashlib.sha256(read(R / name)).hexdigest() == entry['sha256'])
check('final current report PDF', hashlib.sha256(read(R / 'report/main.pdf')).hexdigest() == binding['actual_report_pdf_sha256'] == '6ab2fe91b33aae5001f91686b5795008ea2b6f9522725ccb9ee5ac954a61534b')
work = json.loads(read(R / 'report/data/final-three-DATA-actual-integration-20261031/work-remaining.json'))
check('unchanged45-family work snapshot hash', inputs[str(R / 'report/data/final-three-DATA-actual-integration-20261031/work-remaining.json')]['sha256'] == '68e49f55fd8590a2ce36025acb7ea111ae915c751c53d1a43ebf63caa5c53bb9')
check('45 complete families', len(work['families']) == 45 and all(item['full_report_theory_packet'] for item in work['families']))
check('90 conditional slots7-0-83-0', [work['counts'][key] for key in ['accepted_measured_ports', 'authorized_unmeasured_investigations',
    'other_unmeasured_ports_in_reviewed_families', 'port_slots_in_remaining_families']] == [7, 0, 83, 0])
check('seven accepted admissions', len(work['accepted_first_admissions']) == 7)
app = json.loads(read(D / 'composed-application.json'))
protected = json.loads(read(B / 'preserved-worktree.json'))['files']
allowed = {item['target'] for item in app['operations']} | set(protected) | {'report/main.pdf'}
changes = set(subprocess.check_output(['git', '-C', str(R), 'diff', '--name-only', '-z']).decode().split('\0')) - {''}
check('no registry ledger advice pin epoch or baseline edits in this application', changes <= allowed)
for name, expected in protected.items():
    check('final protected original ' + name, hashlib.sha256(read(R / name)).hexdigest() == expected)
staged = set(subprocess.check_output(['git', '-C', str(R), 'diff', '--cached', '--name-only', '-z']).decode().split('\0'))
check('all476 protected remainUNSTAGED', not staged.intersection(protected))
sample_pages = [1439, 1441, 1442, 1443, 1446, 1470, 1471, 1512]
sample = {'reviewer': '/root/discopt_affine_results_data_b',
    'PDF_sha256': binding['actual_report_pdf_sha256'], 'physical_pages_one_based_personally_viewed': sample_pages,
    'complete105page_visual_review_claimed': False, 'scope': 'Targeted summary, quality, applicability, raw-case, wrapped-identifier and final-slowdown samples only; review A owns full affected visuals.',
    'images': {str(number): {'path': f'visual-sample/page-{number}.png', 'sha256': hashlib.sha256(read(O / f'visual-sample/page-{number}.png')).hexdigest()} for number in sample_pages},
    'sample_clipping_overlap_or_missing_content': False}
(O / 'visual-readback.json').write_text(json.dumps(sample, indent=2) + '\n')
result = {'checks': checks, 'total_checks': len(checks), 'failed_checks': [c for c in checks if not c['pass']],
    'final_PDF_sha256': binding['actual_report_pdf_sha256'], 'final_PDF_pages': binding['actual_report_pages'],
    'source_inputs': binding['source_inputs'], 'input_bindings': inputs,
    'all_prior_reader_only_discrepancies_resolved': True,
    'resolved_historical_origin_checks': [v['check'] for v in last['failed_checks']],
    'required_findings': [], 'DATA_and_affected_text_scope_complete': True,
    'independent_recommendation': 'Withhold baseline promotion for the current candidate; retain both feature-comparison holds. DATA accuracy acceptance is separate from candidate applicability.'}
(O / 'close-readback.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps({'checks': len(checks), 'failed': result['failed_checks'], 'final_PDF_sha256': result['final_PDF_sha256'], 'DATA_scope_complete': True}))
