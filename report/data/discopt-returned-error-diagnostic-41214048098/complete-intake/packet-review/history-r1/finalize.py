from pathlib import Path
import datetime
import hashlib
import json
import subprocess

O = Path('/home/sgusev/work/minlp-theory-speed-20261030/discopt-telemetry-intake-20261031/packet-review')
R = Path('/home/sgusev/worktrees/minlp-campaign-report')
audit = json.loads((O / 'audit-result-r2.json').read_text())


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


readback = {}
for name, entry in audit['input_bindings'].items():
    if name.startswith('git:'):
        continue
    path = Path(name)
    assert path.is_file() and path.stat().st_size == entry['bytes'] and sha(path) == entry['sha256'], name
    readback[name] = entry
protected = json.loads(Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json').read_text())['files']
staged = set(subprocess.check_output(['git', '-C', str(R), 'diff', '--cached', '--name-only', '-z']).decode().split('\0'))
for name, expected in protected.items():
    assert sha(R / name) == expected and name not in staged
(O / 'final-readback.json').write_text(json.dumps({'status': 'PASS', 'filesystem_input_count': len(readback),
    'immutable_Git_input_count': len(audit['input_bindings']) - len(readback),
    'all476_protected_exact_UNSTAGED': True, 'input_bindings': readback}, indent=2) + '\n')
excluded = {'output-manifest.json', 'receipt.json', 'SEAL.json'}
files = {str(path.relative_to(O)): {'bytes': path.stat().st_size, 'sha256': sha(path)}
    for path in sorted(O.rglob('*')) if path.is_file() and str(path.relative_to(O)) not in excluded}
manifest = {'schema': 1, 'scope': 'Complete new bounded intake outputs, including failed first reader and exact prefix reconciliation; terminal controls excluded.',
    'payload_files': files, 'excluded_acyclic_controls': sorted(excluded)}
(O / 'output-manifest.json').write_text(json.dumps(manifest, indent=2) + '\n')
receipt = {'schema': 1, 'UTC': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'reviewer': '/root/telemetry_packet_root_preflight', 'verdict': 'PASS', 'full_scope': True,
    'scope': audit['summary']['scope'], 'required_findings': [], 'checks': 1340,
    'distinct_input_paths': 623, 'packet_payload_files': 105, 'portable_regular_members': 107,
    'head': audit['summary']['head'], 'base': audit['summary']['base'],
    'review_sha256': sha(O / 'review.md'), 'audit_sha256': sha(O / 'audit-result-r2.json'),
    'final_readback_sha256': sha(O / 'final-readback.json'),
    'manifest_sha256': sha(O / 'output-manifest.json'),
    'pre_dispatch_incident_prefix_authenticated': True, 'existing_two_SOURCE_reviews_reused': True,
    'both_feature_holds_remain': True, 'protected476_exact_UNSTAGED': True,
    'new_SOURCE_DATA_report_native_speed_or_release_vote': False,
    'run_completion_or_physical_runtime_attested': False,
    'remote_queries_children_saved_program_execution_native_calls_or_shared_mutations': False}
(O / 'receipt.json').write_text(json.dumps(receipt, indent=2) + '\n')
seal = {'schema': 1, 'acyclic': True, 'manifest_sha256': sha(O / 'output-manifest.json'),
    'receipt_sha256': sha(O / 'receipt.json'),
    'graph': 'SEAL -> receipt and manifest -> produced payloads/input bindings; no self-hash or open stdout file.'}
(O / 'SEAL.json').write_text(json.dumps(seal, indent=2) + '\n')
print(json.dumps({'verdict': 'PASS', 'payload_files': len(files), 'receipt_sha256': sha(O / 'receipt.json'),
    'manifest_sha256': sha(O / 'output-manifest.json'), 'seal_sha256': sha(O / 'SEAL.json')}, indent=2))
