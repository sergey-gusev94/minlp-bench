from pathlib import Path
import datetime
import hashlib
import json
import shutil
import subprocess

B = Path('/home/sgusev/work/minlp-theory-speed-20261030')
D = B / 'discopt-affine-report-integration-20261031'
P = B / 'report-discopt-affine-correction-qualified-proposal-20261031'
V = B / 'discopt-affine-actual-affected-review-20261031'
T = B / 'discopt-affine-report-publication-20261031'
R = Path('/home/sgusev/worktrees/minlp-campaign-report')
N = R / 'report/data/discopt-affine-correction-qualified-20261031'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def save(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('x') as stream:
        json.dump(value, stream, indent=2)
        stream.write('\n')


def verify_review(path, expected_seal):
    assert sha(path / 'SEAL.json') == expected_seal
    seal = json.loads((path / 'SEAL.json').read_text())
    assert sha(path / 'output-manifest.json') == seal['manifest_sha256']
    assert sha(path / 'receipt.json') == seal['receipt_sha256']
    receipt = json.loads((path / 'receipt.json').read_text())
    assert receipt['verdict'] == 'PASS' and receipt['full_scope']
    assert not receipt['required_findings']
    assert sha(path / 'review.md') == receipt['review_sha256']
    for name, entry in json.loads((path / 'output-manifest.json').read_text())['payload_files'].items():
        assert not Path(name).is_absolute() and '..' not in Path(name).parts
        assert sha(path / name) == entry['sha256'] and (path / name).stat().st_size == entry['bytes'], name
    return receipt


review = verify_review(V, 'e82d465b3ca8ed03110cd323b4a8e7f39253b33ad2364c81a49774958176dcca')
intake = verify_review(D / 'private-intake', '2f6ef7482850f31bc2cf209ad7e4ec53800e9b204f361bacd3380e2ed330b5fa')
binding = json.loads((D / 'actual-input-binding.json').read_text())
assert sha(R / 'report/main.pdf') == binding['actual_report_pdf_sha256'] == review['actual_report_pdf_sha256']
assert binding['actual_report_pdf_sha256'] == 'a7ac2fe7323077dd06c164850845a778ac83c457043f073558e1450191ea9408'
for name, entry in binding['source_inputs'].items():
    assert sha(R / name) == entry['sha256'], name
assert review['selected_pages'] == 35 and review['new_chapter_pages'] == 5
assert review['narrow_LP10_domain_proof_fix_verified']
assert not review['conditions']
protected = json.loads((B / 'preserved-worktree.json').read_text())['files']
for name, expected in protected.items():
    assert sha(R / name) == expected, name
assert not subprocess.check_output(['git', '-C', str(R), 'diff', '--cached', '--name-only', '-z'])
app = json.loads((D / 'composed-application.json').read_text())
for item in app['operations']:
    assert sha(R / item['target']) == item['actual_sha256'], item['target']

# Complete selected report-preparation/review records. No executable environment is reconstructed.
copies = {}


def retain(source, relative):
    destination = N / relative
    assert not destination.exists()
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)
    assert sha(source) == sha(destination)
    copies[str(destination.relative_to(R))] = {'original': str(source),
        'bytes': destination.stat().st_size, 'sha256': sha(destination)}


proposal_manifest = json.loads((P / 'MANIFEST.json').read_text())
for name in sorted(set(proposal_manifest['payload_files']) | {'MANIFEST.json', 'ready.json', 'SEAL.json'}):
    retain(P / name, 'private-proposal/' + name)
for source in sorted(D.rglob('*')):
    if source.is_file():
        retain(source, 'ROOT-work/' + str(source.relative_to(D)))
for source in sorted(V.rglob('*')):
    if source.is_file():
        retain(source, 'affected-review/' + str(source.relative_to(V)))
save(N / 'ROOT-record-bindings.json', {'scope': 'Complete sealed private-proposal payloads/controls; complete current ROOT integration and affected-review output. Source-packet executable environments remain local under explicit portable limits.',
    'files': copies, 'private_proposal_local_derivatives_not_copied': ['recovered/', 'packaging/portable.tar.gz'],
    'source_heavy_archive_rehashed_or_published': False})
gate = {
    'schema': 1, 'ROOT': '/root', 'UTC': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'status': 'ACTUAL_CORRECTION_REPORT_AND_AFFECTED_PARTS_ACCEPTED_FOR_PUBLICATION',
    'actual_report_integration_reviewed': True, 'publication_parent': app['parent_HEAD'],
    'private_proposal_seal_sha256': sha(P / 'SEAL.json'), 'private_intake_receipt_sha256': sha(D / 'private-intake/receipt.json'),
    'actual_input_binding_sha256': sha(D / 'actual-input-binding.json'),
    'composed_application_sha256': sha(D / 'composed-application.json'),
    'source_inputs': binding['source_inputs'], 'previous_inputs': 872, 'previous_inputs_unchanged': 870,
    'intentional_prior_input_changes': binding['changed_old_inputs'], 'new_input': binding['new_inputs'],
    'actual_PDF': {'path': 'report/main.pdf', 'sha256': binding['actual_report_pdf_sha256'], 'pages': 1965},
    'affected_review': {'reviewer': review['reviewer'], 'receipt_sha256': sha(V / 'receipt.json'),
        'manifest_sha256': sha(V / 'output-manifest.json'), 'seal_sha256': sha(V / 'SEAL.json'),
        'selected_pages': 35, 'all_five_new_pages_reviewed': True, 'unresolved_findings': []},
    'whole_report_review_repeated': False,
    'unchanged_mathematical_SOURCE_DATA_and_presentation_reviews_reused': True,
    'LP_domain_exposition_correction': app['ROOT_domain_correction_evidence'],
    'ROOT_record_bindings_sha256': sha(N / 'ROOT-record-bindings.json'),
    'Discopt': {'PR': 'https://github.com/sergey-gusev94/discopt-dev/pull/30',
        'candidate': 'ef4ab0d18d430cbd432eee2e9b21202f4dbea30c', 'base': '8740242d1688072bd9b444cc106a5b2370ccad86',
        'scope': 'Existing exact scalar/affine SOURCE25 qualification and ROOT comparison-only acceptance; material capability reduction remains.',
        'comparison_request_accepted': True, 'unique_run_identity_in_authenticated_receipt': None,
        'redispatch_or_monitoring': False, 'results_speed_or_baseline_acceptance': False},
    'both_feature_comparison_holds_remain': True,
    'SCIP_exact_transition_authorization_absent': True,
    '45_theory_families_90_conditional_slots_7_OFF_83_other_reviewed_unchanged': True,
    '26_topics_47_assessments_13_ON_34_OFF_69_matrix_80_ledger_unchanged': True,
    'registry_advice_pins_algorithms_epochs_ledger_defaults_tags_or_merge_change': False,
    'selected_portable_evidence': {'members': 6694, 'parts': 5, 'all_originals_retained_locally': True,
        'heavy_archive_bytes': 14265098991, 'heavy_archive_physically_recertified': False,
        'complete_remote_executable_environment_recovery_claimed': False},
    'all476_protected_exact_UNSTAGED': True,
    'staging_whitespace_scope': 'Authored report source insertions/new chapter only; inert frozen evidence, PDF extraction, logs and source snapshots remain byte-exact.'}
save(N / 'root-integration.json', gate)

whitelist = {item['target'] for item in app['operations']} | {'report/main.pdf'}
whitelist.update(str(path.relative_to(R)) for path in N.rglob('*') if path.is_file())
assert not (whitelist & set(protected))
files = {}
for name in sorted(whitelist):
    path = R / name
    assert path.is_file() and not path.is_symlink()
    assert path.stat().st_size <= 33554432, name
    files[name] = {'bytes': path.stat().st_size, 'sha256': sha(path),
        'git_blob': subprocess.check_output(['git', '-C', str(R), 'hash-object', '--', name]).decode().strip()}
save(T / 'publication-files.json', {'parent': app['parent_HEAD'], 'files': files,
    'root_gate_sha256': sha(N / 'root-integration.json'), 'scope': 'Exact literal publication whitelist; all protected user files excluded.'})
(T / 'whitelist.nul').write_bytes(b''.join(name.encode() + b'\0' for name in sorted(files)))
print(json.dumps({'publication_files': len(files), 'logical_bytes': sum(x['bytes'] for x in files.values()),
    'source_inputs': len(binding['source_inputs']), 'root_gate_sha256': sha(N / 'root-integration.json'),
    'all476_protected_exact_UNSTAGED': True}))
