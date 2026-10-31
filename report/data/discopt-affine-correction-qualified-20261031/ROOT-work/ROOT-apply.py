from pathlib import Path
import hashlib
import json
import shutil
import subprocess

B = Path('/home/sgusev/work/minlp-theory-speed-20261030')
P = B / 'report-discopt-affine-correction-qualified-proposal-20261031'
D = B / 'discopt-affine-report-integration-20261031'
R = Path('/home/sgusev/worktrees/minlp-campaign-report')
N = R / 'report/data/discopt-affine-correction-qualified-20261031'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def save(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('x') as stream:
        json.dump(value, stream, indent=2)
        stream.write('\n')


def git(*args):
    return subprocess.check_output(['git', '-C', str(R), *args])


seal = json.loads((P / 'SEAL.json').read_text())
assert sha(P / 'MANIFEST.json') == seal['manifest_sha256'] == '92be153f8bafb199ce49285806c04d2a6bb69f9b76e58ef4f7e5163e1ef9a4f0'
assert sha(P / 'ready.json') == seal['ready_sha256'] == '78b4f47950eb8efba97a9a765d3112f0ae83cfcf6aa391363db78a9b6beddefe'
manifest = json.loads((P / 'MANIFEST.json').read_text())
for name, entry in manifest['payload_files'].items():
    assert not Path(name).is_absolute() and '..' not in Path(name).parts
    assert (P / name).stat().st_size == entry['bytes'] and sha(P / name) == entry['sha256'], name
for name, expected in manifest['original_inputs'].items():
    assert sha(Path(name)) == expected, name
ready = json.loads((P / 'ready.json').read_text())
assert ready['task_completed'] and ready['protected476_exact_UNSTAGED']
assert not ready['actual_report_integration_reviewed']
assert sha(P / 'APPLICATION.json') == ready['application_sha256'] == '37e33a66a4fba2892d11d8fe7f35c9c1f659b99ae6bd8e5e3246457ec9717d64'
app = json.loads((P / 'APPLICATION.json').read_text())
assert git('rev-parse', 'HEAD').decode().strip() == app['expected_report_HEAD']
assert not git('diff', '--cached', '--name-only', '-z')
protected = json.loads((B / 'preserved-worktree.json').read_text())['files']
assert len(protected) == 476
for name, expected in protected.items():
    assert sha(R / name) == expected, name
assert not N.exists()
staged_edits = []
targets = set()
for operation in app['operations']:
    target = operation['target']
    assert target not in targets and target not in protected
    targets.add(target)
    assert not Path(target).is_absolute() and '..' not in Path(target).parts
    source = P / operation['postimage']
    assert sha(source) == operation['postimage_sha256']
    data = source.read_bytes()
    current = R / target
    before = None
    if operation['operation'] == 'exact_insert':
        before = current.read_bytes()
        assert hashlib.sha256(before).hexdigest() == operation['preimage_sha256']
        anchor = operation['anchor_utf8'].encode()
        added = operation['addition_utf8'].encode()
        assert before.count(anchor) == 1
        after = before.replace(anchor, added + anchor if operation['insert_before'] else anchor + added)
        assert after == data
    else:
        assert operation['operation'] == 'new_file' and not current.exists()
    staged_edits.append((target, before, data))

prior_gate = R / 'report/data/final-three-DATA-actual-integration-20261031/root-integration.json'
gate = json.loads(prior_gate.read_text())
prior_binding = B / 'final-three-DATA-integration-20261031/actual-input-binding.json'
assert sha(prior_binding) == gate['actual_input_binding_sha256']
save(D / 'entry.json', {'parent_HEAD': app['expected_report_HEAD'],
    'private_manifest_sha256': sha(P / 'MANIFEST.json'), 'private_payload_count': len(manifest['payload_files']),
    'all_application_preconditions_pass_before_write': True, 'protected476_exact_UNSTAGED': True,
    'prior_gate_sha256': sha(prior_gate), 'prior_binding_sha256': sha(prior_binding),
    'prior_PDF_sha256': sha(R / 'report/main.pdf'),
    'prior_source_inputs': json.loads(prior_binding.read_text())['source_inputs']})

chapter = 'report/chapters/discopt-affine-correction-qualified.tex'
old_tail = ('ROOT retains actual\n'
            'integration, one affected-parts review reusing unchanged reviews, and\n'
            'publication. Private component build/readback is not an actual integrated-report\n'
            'review; that readiness flag remains false.\n')
new_tail = ('Publication uses the existing source reviews and one review of the changed\n'
            'and affected report content. The accompanying ROOT integration record\n'
            'distinguishes private component preparation from actual report review.\n')
operations = []
for target, before, data in staged_edits:
    proposal_sha = hashlib.sha256(data).hexdigest()
    if target == chapter:
        text = data.decode()
        assert text.count(old_tail) == 1
        data = text.replace(old_tail, new_tail).encode()
    destination = R / target
    destination.parent.mkdir(parents=True, exist_ok=True)
    if before is not None:
        pre = D / 'preimages' / target
        pre.parent.mkdir(parents=True, exist_ok=True)
        pre.write_bytes(before)
    destination.write_bytes(data)
    operations.append({'target': target, 'bytes': len(data),
        'before_sha256': None if before is None else hashlib.sha256(before).hexdigest(),
        'private_postimage_sha256': proposal_sha, 'actual_sha256': hashlib.sha256(data).hexdigest(),
        'ROOT_wording_adaptation': target == chapter})

# Preserve proposal controls, whose pending flags are immutable preparation history.
for name in ['APPLICATION.json', 'ROOT-APPLY.md', 'MANIFEST.json', 'ready.json', 'SEAL.json']:
    target = 'report/data/discopt-affine-correction-qualified-20261031/proposal-controls/' + name
    path = R / target
    path.parent.mkdir(parents=True, exist_ok=True)
    assert not path.exists()
    shutil.copyfile(P / name, path)
    operations.append({'target': target, 'bytes': path.stat().st_size,
        'before_sha256': None, 'actual_sha256': sha(path), 'ROOT_wording_adaptation': False})
save(D / 'composed-application.json', {'parent_HEAD': app['expected_report_HEAD'],
    'private_application_sha256': sha(P / 'APPLICATION.json'), 'operations': operations,
    'ROOT_adaptation': 'Only replace private preparation readiness in the new chapter with a neutral pointer to the separate actual ROOT record. No mathematical/source/measurement change.',
    'changed_originals': [x['target'] for x in operations if x['before_sha256']],
    'no_baseline_default_tag_epoch_pin_advice_registry_ledger_or_new_vote': True})
for name, expected in protected.items():
    assert sha(R / name) == expected, name
assert not git('diff', '--cached', '--name-only', '-z')
print(json.dumps({'sealed_private_payloads_verified': len(manifest['payload_files']),
    'applied_files': len(operations), 'changed_originals': 3,
    'new_chapter_readiness_wording_adapted': True, 'protected476_exact_UNSTAGED': True}))
