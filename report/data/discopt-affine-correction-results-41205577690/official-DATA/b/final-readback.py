from pathlib import Path
import hashlib
import io
import json
import subprocess
import tarfile
from fractions import Fraction

B = Path('/home/sgusev/work/minlp-theory-speed-20261030')
P = B / 'discopt-affine-correction-results-41205577690'
I = B / 'discopt-affine-correction-run-identity-20261031'
D = B / 'discopt-affine-results-integration-20261031'
R = Path('/home/sgusev/worktrees/minlp-campaign-report')
O = B / 'official-data-reviews/discopt-affine-correction-41205577690-b'
checks = []
inputs = {}


def read(path):
    raw = path.read_bytes()
    inputs[str(path)] = {'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest()}
    return raw


def check(name, value):
    checks.append({'check': name, 'pass': bool(value)})


initial = json.loads(read(O / 'recompute-result.json'))
supplement = json.loads(read(O / 'supplement-result.json'))
delivery = json.loads(read(O / 'delivery-result.json'))
check('one prefix-only archive discrepancy left', [v['check'] for v in delivery['failed_checks']] == ['all409 selected archive members exactly read back'])
directory = P / 'proposal/postimages/report/data/discopt-affine-correction-results-41205577690'
members = json.loads(read(directory / 'EVIDENCE-MEMBERS.json'))['all_members']
seen = {}
with tarfile.open(fileobj=io.BytesIO(read(directory / 'evidence.tar.gz')), mode='r:gz') as archive:
    for member in archive:
        if member.isfile():
            check('documented archive prefix ' + member.name, member.name.startswith('payload/'))
            name = member.name[len('payload/'):]
            value = archive.extractfile(member).read()
            seen[name] = {'bytes': len(value), 'sha256': hashlib.sha256(value).hexdigest()}
check('all409 physical inert members match logical index', len(seen) == 409 and seen == members)
input_manifest = json.loads(read(P / 'INPUT-MANIFEST.json'))['files']
origin_count = 0
for name, entry in input_manifest.items():
    origin = entry.get('original', entry.get('origin'))
    if isinstance(origin, str) and origin.startswith('/') and Path(origin).is_file():
        raw = read(Path(origin))
        check('actual local original ' + name, hashlib.sha256(raw).hexdigest() == entry['sha256'] and len(raw) == entry['bytes'])
        origin_count += 1
old_chapter = read(D / 'history-r1/chapter.tex')
new_chapter = read(R / 'report/chapters/discopt-affine-correction-results-41205577690.tex')
old_prefix = '\\texttt{\\seqsplit{PRELIMINARY\\_UNACCEPTED}}. This private owner calculation'
new_prefix = 'This results account'
check('only exact opening editorial delta', old_chapter.decode().replace(old_prefix, new_prefix, 1).encode() == new_chapter)
check('prior chapter and PDF readback preserved exactly', hashlib.sha256(old_chapter).hexdigest() == initial['input_bindings'][str(R / 'report/chapters/discopt-affine-correction-results-41205577690.tex')]['sha256']
      and hashlib.sha256(read(D / 'history-r1/actual-report.pdf')).hexdigest() == '422fe315dd23c3a77faf157b4de0b13e35f2cd0308193ae0d14e15f45f4e4f15')
binding = json.loads(read(D / 'actual-input-binding.json'))
check('final corrected PDF bound', binding['actual_report_pdf_sha256'] == hashlib.sha256(read(R / 'report/main.pdf')).hexdigest() == '6ab2fe91b33aae5001f91686b5795008ea2b6f9522725ccb9ee5ac954a61534b')
check('final875source inputs retained', len(binding['source_inputs']) == 875)
for name, entry in binding['source_inputs'].items():
    check('final actual source ' + name, hashlib.sha256(read(R / name)).hexdigest() == entry['sha256'])
meta = json.loads(read(I / 'run-metadata.json'))
run = json.loads(read(I / 'artifact/run.json'))
check('exact completed run identity', meta['id'] == 41205577690 and meta['head_sha'] == run['bench_commit']
      and meta['head_branch'] == 'main' and meta['event'] == 'workflow_dispatch' and meta['status'] == 'completed' and meta['conclusion'] == 'success')
records = [json.loads(line) for line in read(I / 'artifact/results.jsonl').decode().splitlines()]
norm = {row['instance']: row for row in map(json.loads, read(P / 'paired-normalized.jsonl').decode().splitlines())}


def finite(value):
    import math
    try:
        x = float(value)
        return x if math.isfinite(x) else None
    except (TypeError, ValueError):
        return None


def threshold(x):
    return Fraction.from_float(0.000001 + 0.0001 * max(1, abs(x)))


# A second gate calculation compares exact binary64 rational values at the frozen tolerance.
for rec in records:
    row = norm[rec['name']]
    sense = -1 if row['sense'] == 'max' else 1
    p = finite(row['reference_primal'])
    d = finite(row['reference_dual'])
    obj = finite(rec.get('objective'))
    bound = finite(rec.get('bound'))
    gates = []
    if p is not None and bound is not None:
        gates.append(sense * Fraction.from_float(bound) > sense * Fraction.from_float(p) + threshold(p))
    if d is not None and obj is not None:
        gates.append(sense * Fraction.from_float(obj) < sense * Fraction.from_float(d) - threshold(d))
    if rec.get('status') == 'optimal' and p is not None and obj is not None:
        gates.append(sense * Fraction.from_float(obj) > sense * Fraction.from_float(p) + threshold(p))
    check('exact rational scalar-gate crosscheck ' + rec['name'] + '/' + rec['arm'], not any(gates))
protected = json.loads(read(B / 'preserved-worktree.json'))['files']
for name, expected in protected.items():
    check('final protected ' + name, hashlib.sha256(read(R / name)).hexdigest() == expected)
staged = set(subprocess.check_output(['git', '-C', str(R), 'diff', '--cached', '--name-only', '-z']).decode().split('\0'))
check('protected unstaged after ROOT editorial change', not set(protected).intersection(staged))

samples = [1439, 1441, 1442, 1443, 1446, 1470, 1471, 1512]
images = O / 'visual-sample'
images.mkdir()
for number in samples:
    subprocess.run(['pdftoppm', '-f', str(number), '-l', str(number), '-scale-to', '1500', '-png', '-singlefile',
        str(R / 'report/main.pdf'), str(images / ('page-%04d' % number))], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
result = {'checks': checks, 'total_checks': len(checks), 'failed_checks': [c for c in checks if not c['pass']],
    'actual875_source_binding': binding, 'actual_local_input_origins_checked': origin_count,
    'final_PDF_sha256': binding['actual_report_pdf_sha256'], 'final_PDF_pages': binding['actual_report_pages'],
    'visual_sample_pages_rendered': samples, 'visual_sample_personally_viewed': 'Pending direct image tools',
    'full105page_visual_review_claimed': False,
    'reader_assumption_failures_retained_and_resolved': len(initial['failed_checks']) + len(supplement['failed_checks']) + len(delivery['failed_checks']),
    'input_bindings': inputs}
(O / 'final-readback.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps({'checks': len(checks), 'failed': result['failed_checks'], 'local_origins': origin_count,
    'final_PDF_sha256': result['final_PDF_sha256'], 'rendered_sample': samples}))
