from pathlib import Path
import datetime
import hashlib
import json
import shutil
import subprocess

B = Path('/home/sgusev/work/minlp-theory-speed-20261030')
I = B / 'discopt-telemetry-intake-20261031'
D = B / 'discopt-telemetry-report-integration-20261031'
T = B / 'discopt-telemetry-report-publication-20261031'
R = Path('/home/sgusev/worktrees/minlp-campaign-report')
N = R / 'report/data/discopt-returned-error-diagnostic-41214048098'
PARENT = '2f032e7cece2b895e5717e770a43543b89fc6055'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def save(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('x') as stream:
        json.dump(value, stream, indent=2)
        stream.write('\n')


def git(*args):
    return subprocess.check_output(['git', '-C', str(R), *args])


def verify_review(path, expected):
    assert sha(path / 'SEAL.json') == expected
    seal = json.loads((path / 'SEAL.json').read_text())
    assert sha(path / 'output-manifest.json') == seal['manifest_sha256']
    assert sha(path / 'receipt.json') == seal['receipt_sha256']
    receipt = json.loads((path / 'receipt.json').read_text())
    assert receipt['verdict'] == 'PASS' and receipt['full_scope']
    assert not receipt.get('findings', receipt.get('required_findings', ['missing finding list']))
    assert not receipt.get('conditions', [])
    assert sha(path / 'review.md') == receipt['review_sha256']
    manifest = json.loads((path / 'output-manifest.json').read_text())
    if 'entries' in manifest:
        members = {entry['path']: entry for entry in manifest['entries']}
        assert len(members) == len(manifest['entries']) == manifest['file_count']
    else:
        members = manifest.get('payload_files', manifest.get('files'))
        assert isinstance(members, dict)
    for name, entry in members.items():
        assert not Path(name).is_absolute() and '..' not in Path(name).parts
        assert sha(path / name) == entry['sha256'] and (path / name).stat().st_size == entry['bytes'], name
    return {'receipt_sha256': sha(path / 'receipt.json'), 'manifest_sha256': sha(path / 'output-manifest.json'),
        'seal_sha256': expected, 'reviewer': receipt['reviewer'], 'scope': receipt['scope']}, receipt


packet, _ = verify_review(I / 'packet-review', '3ceede16615448f2e1315c0567d7732e96c8e6cf59b6ca4effc16d35818bc721')
review, receipt = verify_review(I / 'results-review', 'c84e68bcb21192ddfde94c2a0086883896f5888c6d432d2ca1c2720b6e6ee1be')
assert receipt['actual_case_count'] == 8 and receipt['actual_arm_count'] == 16
assert receipt['selected_page_count'] == 24 and receipt['personal_visual_review_complete']
binding = json.loads((D / 'actual-input-binding.json').read_text())
assert sha(R / 'report/main.pdf') == binding['actual_report_pdf_sha256'] == receipt['actual_report_pdf_sha256']
assert binding['actual_report_pdf_sha256'] == '2b6af4a6489dcba9f4ae4028effac5b6e2ad2d41b1437e9ef77195e1e919798d'
for name, entry in binding['source_inputs'].items():
    assert sha(R / name) == entry['sha256']
app = json.loads((D / 'application.json').read_text())
for item in app['operations']:
    assert sha(R / item['target']) == item['after_sha256']
protected = json.loads((B / 'preserved-worktree.json').read_text())['files']
for name, expected in protected.items():
    assert sha(R / name) == expected
assert git('rev-parse', 'HEAD').decode().strip() == PARENT
assert not git('diff', '--cached', '--name-only', '-z')
assert git('ls-remote', 'origin', 'refs/heads/feat/solver-speed-campaign').decode().split() == [PARENT, 'refs/heads/feat/solver-speed-campaign']
copies = {}
for owner, prefix in [(I, 'complete-intake'), (D, 'ROOT-report')]:
    for source in sorted(owner.rglob('*')):
        if source.is_file():
            target = N / prefix / source.relative_to(owner)
            assert not target.exists()
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, target)
            copies[str(target.relative_to(R))] = {'original': str(source), 'bytes': target.stat().st_size, 'sha256': sha(target)}
for name in ['ROOT-publish.py', 'ROOT-publish-r2.py', 'publication-reader-incident.json', 'PR-body.md']:
    target = N / 'ROOT-publication-support' / name
    target.parent.mkdir(parents=True, exist_ok=True)
    assert not target.exists()
    shutil.copyfile(T / name, target)
    copies[str(target.relative_to(R))] = {'original': str(T / name), 'bytes': target.stat().st_size, 'sha256': sha(target)}
save(N / 'ROOT-record-bindings.json', {'scope': 'Complete raw/input/review and actual ROOT report records; executable environments remain outside the selected scope.', 'files': copies})
observations = json.loads((I / 'ROOT-observations.json').read_text())
gate = {'schema': 1, 'ROOT': '/root', 'UTC': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'status': 'SCOPED_DIAGNOSTIC_DATA_AND_AFFECTED_REPORT_ACCEPTED', 'publication_parent': PARENT,
    'actual_report_integration_reviewed': True, 'complete_diagnostic_pairs': 8, 'ordinary_arm_records': 16,
    'run': 41214048098, 'harness': observations['harness'], 'candidate': observations['candidate'], 'base': observations['base'],
    'actual_results_recipe': '92664c4c92ce', 'actual_base_reused_from': None,
    'reported_messages_accepted_as_observations': observations['reported_message_census'],
    'reported_messages_not_independent_causal_point_certificate_or_population_proof': True,
    'original_full_run1550_errors_not_reannotated_or_rescored': True,
    'prior_full_DATA_accuracy_and_withheld_baseline_promotion_unchanged': True,
    'worker_code_qualification': {'PR': 'https://github.com/sergey-gusev94/minlp-bench/pull/2', 'head': observations['harness'],
        'tests': 29, 'existing_independent_changed_SOURCE_passes': 2, 'new_SOURCE_vote': False},
    'bounded_packet_intake': packet, 'diagnostic_DATA_and_affected_report_review': review,
    'affected_pages': 24, 'new_pages': 2, 'whole_report_review_repeated': False,
    'actual_PDF': {'path': 'report/main.pdf', 'pages': 2041, 'sha256': binding['actual_report_pdf_sha256']},
    'source_inputs': binding['source_inputs'], 'prior_inputs': 875, 'unchanged_prior_inputs': 874,
    'prior_input_append': binding['old_changed'], 'new_input': binding['new_inputs'],
    'actual_input_binding_sha256': sha(D / 'actual-input-binding.json'), 'application_sha256': sha(D / 'application.json'),
    'ROOT_record_bindings_sha256': sha(N / 'ROOT-record-bindings.json'),
    'all45_family_and_measured_counts_registry_ledger_advice_pins_epochs_unchanged': True,
    'both_feature_holds_remain': True, 'baseline_default_tag_merge_or_new_feature_decision': False,
    'ready_for_solver_restoration_code': False, 'physical_runtime_cache_NL_or_heavy_archive_attested': False,
    'protected476_exact_UNSTAGED': True}
save(N / 'root-integration.json', gate)
paths = {item['target'] for item in app['operations']} | {'report/main.pdf'}
paths.update(str(path.relative_to(R)) for path in N.rglob('*') if path.is_file())
assert not paths.intersection(protected)
files = {}
for name in sorted(paths):
    path = R / name
    assert path.is_file() and not path.is_symlink() and path.stat().st_size <= 33554432, name
    files[name] = {'bytes': path.stat().st_size, 'sha256': sha(path), 'git_blob': git('hash-object', '--', name).decode().strip()}
save(T / 'publication-files.json', {'parent': PARENT, 'files': files, 'root_gate_sha256': sha(N / 'root-integration.json')})
(T / 'whitelist.nul').write_bytes(b''.join(name.encode() + b'\0' for name in sorted(files)))
authored = ['report/README.md', 'report/chapters/discopt-affine-correction-results-41205577690.tex',
    'report/chapters/evidence/discopt-returned-error-diagnostic-41214048098.tex']
whitespace = subprocess.run(['git', '-C', str(R), 'diff', '--check', '--', *authored], capture_output=True)
(T / 'authored-whitespace.stdout').write_bytes(whitespace.stdout)
(T / 'authored-whitespace.stderr').write_bytes(whitespace.stderr)
assert whitespace.returncode == 0
subprocess.run(['git', '-C', str(R), '--literal-pathspecs', 'add', '-f',
    '--pathspec-from-file=' + str(T / 'whitelist.nul'), '--pathspec-file-nul'], check=True)
staged = set(git('diff', '--cached', '--name-only', '-z').decode().split('\0')) - {''}
assert staged == paths and not staged.intersection(protected)
save(T / 'stage-scope.json', {'literal_files': len(paths), 'authored_whitespace_scope': authored,
    'frozen_data_and_logs_preserved': True, 'protected476_exact_UNSTAGED': True})
commit = subprocess.run(['git', '-C', str(R), 'commit', '-m', 'Document reviewed Discopt returned-error diagnostic'], capture_output=True)
(T / 'commit.stdout').write_bytes(commit.stdout)
(T / 'commit.stderr').write_bytes(commit.stderr)
assert commit.returncode == 0
head = git('rev-parse', 'HEAD').decode().strip()
assert git('rev-parse', 'HEAD^').decode().strip() == PARENT
actual = {}
for record in git('ls-tree', '-rz', 'HEAD', '--', *sorted(paths)).split(b'\0'):
    if record:
        meta, name = record.split(b'\t', 1)
        mode, kind, oid = meta.decode().split()
        actual[name.decode()] = (mode, kind, oid)
assert set(actual) == paths
for name, entry in files.items():
    assert actual[name] == ('100644', 'blob', entry['git_blob'])
assert not git('diff', '--cached', '--name-only', '-z')
for name, expected in protected.items():
    assert sha(R / name) == expected
save(T / 'local-commit.json', {'head': head, 'parent': PARENT, 'files': len(paths),
    'root_gate_sha256': sha(N / 'root-integration.json'), 'index_empty': True, 'protected476_exact_UNSTAGED': True})
push = subprocess.run(['git', '-C', str(R), 'push', 'origin', 'HEAD:refs/heads/feat/solver-speed-campaign'], capture_output=True)
(T / 'push.stdout').write_bytes(push.stdout)
(T / 'push.stderr').write_bytes(push.stderr)
assert push.returncode == 0
save(T / 'push-accepted.json', {'head': head, 'PR': 'https://github.com/sergey-gusev94/minlp-bench/pull/1', 'merged': False})
print(json.dumps({'head': head, 'files': len(paths), 'push': 'accepted', 'index_empty': True, 'protected476_exact_UNSTAGED': True}))
