from pathlib import Path
import hashlib
import json
import shutil
import subprocess

B = Path('/home/sgusev/work/minlp-theory-speed-20261030')
P = B / 'discopt-affine-telemetry-diagnostic-20261031'
I = B / 'discopt-telemetry-intake-20261031'
D = B / 'discopt-telemetry-report-integration-20261031'
R = Path('/home/sgusev/worktrees/minlp-campaign-report')
N = R / 'report/data/discopt-returned-error-diagnostic-41214048098'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def save(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('x') as stream:
        json.dump(value, stream, indent=2)
        stream.write('\n')


assert subprocess.check_output(['git', '-C', str(R), 'rev-parse', 'HEAD']).decode().strip() == '2f032e7cece2b895e5717e770a43543b89fc6055'
assert not subprocess.check_output(['git', '-C', str(R), 'diff', '--cached', '--name-only', '-z'])
protected = json.loads((B / 'preserved-worktree.json').read_text())['files']
for name, expected in protected.items():
    assert sha(R / name) == expected
seal = json.loads((P / 'SEAL.json').read_text())
assert sha(P / 'MANIFEST.json') == seal['manifest_sha256']
assert sha(P / 'final-readiness.json') == seal['final_readiness_sha256']
manifest = json.loads((P / 'MANIFEST.json').read_text())
for name, entry in manifest['files'].items():
    assert not Path(name).is_absolute() and '..' not in Path(name).parts
    assert sha(P / name) == entry['sha256'] and (P / name).stat().st_size == entry['bytes'], name
raw_seal = json.loads((I / 'RAW-SEAL.json').read_text())
assert sha(I / 'RAW-MANIFEST.json') == raw_seal['manifest_sha256']
raw_manifest = json.loads((I / 'RAW-MANIFEST.json').read_text())
for name, entry in raw_manifest['files'].items():
    assert sha(I / name) == entry['sha256'] and (I / name).stat().st_size == entry['bytes'], name
prior = R / 'report/data/discopt-affine-correction-results-41205577690/root-integration.json'
assert sha(prior) == 'd7648b239caed0ccb6334a7d73330f69591ad007e64653c2c3a6993987ea9f08'
save(D / 'entry.json', {'parent_HEAD': '2f032e7cece2b895e5717e770a43543b89fc6055',
    'prior_gate_sha256': sha(prior), 'prior_source_inputs': json.loads(prior.read_text())['source_inputs'],
    'prior_PDF_sha256': sha(R / 'report/main.pdf'), 'source_packet_seal_sha256': sha(P / 'SEAL.json'),
    'raw_input_seal_sha256': sha(I / 'RAW-SEAL.json'), 'protected476_exact_UNSTAGED': True})
assert not N.exists()
copies = {}
for name in sorted(set(manifest['files']) | {'MANIFEST.json', 'SEAL.json'}):
    destination = N / 'code-packet' / name
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(P / name, destination)
    copies[str(destination.relative_to(R))] = {'original': str(P / name), 'bytes': destination.stat().st_size, 'sha256': sha(destination)}
for name in sorted(set(raw_manifest['files']) | {'RAW-MANIFEST.json', 'RAW-SEAL.json'}):
    destination = N / 'raw-intake' / name
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(I / name, destination)
    copies[str(destination.relative_to(R))] = {'original': str(I / name), 'bytes': destination.stat().st_size, 'sha256': sha(destination)}
save(N / 'initial-evidence-bindings.json', {'scope': 'Complete code/dispatch packet and raw diagnostic input/readback; reviews/adoption are separate later controls.', 'files': copies})

changes = {
    'report/chapters/discopt-affine-correction-results-41205577690.tex':
        '\n\\input{chapters/evidence/discopt-returned-error-diagnostic-41214048098}\n',
    'report/README.md':
        '\nThe later [returned-error diagnostic](chapters/evidence/discopt-returned-error-diagnostic-41214048098.tex)\n'
        'records all eight frozen cases from run `41214048098` on the reviewed,\n'
        'unmerged [worker PR #2](https://github.com/sergey-gusev94/minlp-bench/pull/2).\n'
        'It captures reported export, budget and nonlinear-authority refusals and\n'
        'feasible-only scope. This small development-exposed run does not identify\n'
        'the earlier full-set error distribution or rescore its results. Both feature\n'
        'holds and the decision to withhold candidate baseline promotion remain.\n'}
operations = []
for name, addition in changes.items():
    assert name not in protected
    path = R / name
    before = path.read_bytes()
    pre = D / 'preimages' / name
    pre.parent.mkdir(parents=True, exist_ok=True)
    pre.write_bytes(before)
    path.write_bytes(before + addition.encode())
    operations.append({'target': name, 'before_sha256': hashlib.sha256(before).hexdigest(),
        'after_sha256': sha(path), 'bytes': path.stat().st_size, 'kind': 'append_exact', 'addition_utf8': addition})
leaf = 'report/chapters/evidence/discopt-returned-error-diagnostic-41214048098.tex'
assert leaf not in protected and (R / leaf).is_file()
operations.append({'target': leaf, 'before_sha256': None, 'after_sha256': sha(R / leaf),
    'bytes': (R / leaf).stat().st_size, 'kind': 'new_ROOT_authored_leaf'})
for name, entry in copies.items():
    operations.append({'target': name, 'before_sha256': None, 'after_sha256': entry['sha256'],
        'bytes': entry['bytes'], 'kind': 'new_evidence'})
operations.append({'target': str((N / 'initial-evidence-bindings.json').relative_to(R)),
    'before_sha256': None, 'after_sha256': sha(N / 'initial-evidence-bindings.json'),
    'bytes': (N / 'initial-evidence-bindings.json').stat().st_size, 'kind': 'new_ROOT_control'})
save(D / 'application.json', {'parent_HEAD': '2f032e7cece2b895e5717e770a43543b89fc6055',
    'operations': operations, 'no_existing_source_data_decision_or_review_rewritten': True,
    'no_new_baseline_feature_performance_or_SOURCE_vote': True,
    'actual_report_and_diagnostic_DATA_review_pending': True})
print(json.dumps({'applied_files': len(operations), 'copied_code_payloads': len(manifest['files']),
    'copied_raw_input_files': len(raw_manifest['files']), 'protected476_exact_UNSTAGED': True}))
