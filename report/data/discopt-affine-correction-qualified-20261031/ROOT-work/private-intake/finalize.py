from pathlib import Path
import datetime
import hashlib
import json
import subprocess

B = Path('/home/sgusev/work/minlp-theory-speed-20261030')
O = B / 'discopt-affine-report-integration-20261031/private-intake'
P = B / 'report-discopt-affine-correction-qualified-proposal-20261031'
R = Path('/home/sgusev/worktrees/minlp-campaign-report')


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def new(name, data):
    with (O / name).open('x') as output:
        json.dump(data, output, indent=2)
        output.write('\n')


audit = json.loads((O / 'audit-result.json').read_text())
supplement = json.loads((O / 'supplement-result-r2.json').read_text())
assert audit['verdict'] == supplement['verdict'] == 'PASS'
proposal_manifest = json.loads((P / 'MANIFEST.json').read_text())
for name, entry in proposal_manifest['payload_files'].items():
    assert sha(P / name) == entry['sha256'], name
protected = json.loads((B / 'preserved-worktree.json').read_text())['files']
staged = set(subprocess.check_output(['git', '-C', str(R), 'diff', '--cached', '--name-only', '-z']).decode().split('\0'))
for name, digest in protected.items():
    assert sha(R / name) == digest and name not in staged, name
work_path = R / 'report/data/final-three-DATA-actual-integration-20261031/work-remaining.json'
work = json.loads(work_path.read_text())
assert work['counts']['inventory_families'] == work['counts']['completed_report_theory_packets'] == 45
assert work['counts']['remaining_family_theory_source_packets'] == 0
assert work['counts']['conditional_first_port_slots'] == 90
assert work['counts']['accepted_measured_ports'] == 7
assert work['counts']['other_unmeasured_ports_in_reviewed_families'] == 83
assert work['measured_metadata_unchanged'] == {'topics': 26, 'assessments': 47, 'ON': 13, 'OFF': 34, 'matrix': 69, 'ledger': 80}
new('final-readback.json', {
    'proposal_payloads_unchanged': len(proposal_manifest['payload_files']),
    'protected_originals_exact_UNSTAGED': len(protected),
    'work_remaining_path': str(work_path), 'work_remaining_sha256': sha(work_path),
    'counts': work['counts'], 'measured_counts': work['measured_metadata_unchanged']})

excluded = {'output-manifest.json', 'receipt.json', 'SEAL.json'}
payload = {str(path.relative_to(O)): {'bytes': path.stat().st_size, 'sha256': sha(path)}
           for path in sorted(O.rglob('*')) if path.is_file() and path.name not in excluded}
new('output-manifest.json', {'schema': 1, 'payload_files': payload,
    'controls_excluded': sorted(excluded), 'scope': 'Complete bounded private-intake outputs, including failed reader and corrected supplement.'})
receipt = {'schema': 1, 'UTC': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'reviewer': '/root/discopt_affine_report_private_intake', 'verdict': 'PASS',
    'full_scope': True, 'scope': 'Complete assigned private-proposal bytes/scope/application/portable-evidence intake only',
    'required_findings': [], 'checks': audit['checks'] + supplement['checks'],
    'distinct_inputs_hashed_main_audit': audit['distinct_inputs_hashed'],
    'portable_members_physically_streamed': 6694, 'portable_bytes_physically_streamed': 552748225,
    'heavy_archive_physically_rehashed': False, 'protected476_exact_UNSTAGED': True,
    'existing_SOURCE_reviews_reused': ['source25-a', 'source25-b'],
    'new_SOURCE_DATA_actual_report_or_publication_vote': False,
    'review_sha256': sha(O / 'review.md'), 'manifest_sha256': sha(O / 'output-manifest.json'),
    'proposal_seal_sha256': sha(P / 'SEAL.json'), 'proposal_application_sha256': sha(P / 'APPLICATION.json'),
    'final_readback_sha256': sha(O / 'final-readback.json'),
    'nonblocking_clarity': 'Both SOURCE25 receipts bind the same five unchanged history snapshots; chapter mentions A accurately.'}
new('receipt.json', receipt)
new('SEAL.json', {'schema': 1, 'acyclic': True, 'manifest_sha256': sha(O / 'output-manifest.json'),
    'receipt_sha256': sha(O / 'receipt.json'), 'graph': 'SEAL -> receipt and manifest -> payload; terminal controls excluded.'})
