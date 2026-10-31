"""ROOT's guarded application and lossless private-proposal transport.

No archived program is imported or executed. Scientific leaves are copied exactly.
"""
import collections
import hashlib
import json
import os
from pathlib import Path
import shutil
import stat
import subprocess
from datetime import datetime, timezone

B = Path('/home/sgusev/work/minlp-theory-speed-20261030')
R = Path('/home/sgusev/worktrees/minlp-campaign-report')
D = B / 'jc01-qualified-cancellation-root-integration'
N = R / 'report/data/jc01-qualified-cancellation-integration-b4ca'
ANCHOR = 'b4ca89ba883060ac8eca0db0fc93c4c606ad006e'
PROPOSALS = [
    ('code', B / 'report-jc01-code-proposal-41125218340',
     '1f6cfc7afbc051923dba0863179222921b7fe2227c7edc9fc35dde9c835a9965'),
    ('affine', B / 'report-affine-cancellation-proposal-b4ca',
     'f678c26b93111471b32e2dddcaec1128a4ce2e79cc38f601fddac3746661ebe4'),
]


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def git(*args):
    return subprocess.check_output(['git', '-C', str(R), *args])


def check_file(p, record):
    assert p.is_file() and not p.is_symlink(), p
    assert p.stat().st_size == record['bytes'] and sha(p) == record['sha256'], p


def save(p, obj):
    assert not p.exists(), p
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, indent=2) + '\n')


assert git('rev-parse', 'HEAD').decode().strip() == ANCHOR
assert not git('diff', '--cached', '--name-only'), 'preexisting staged files'
protected = json.loads((B / 'preserved-worktree.json').read_text())['files']
for name, digest in protected.items():
    assert sha(R / name) == digest, ('protected', name)
assert not N.exists()
assert (B / 'jc01-combined-proposals-root-preflight/receipt.json').is_file(), 'independent preflight incomplete'
preflight = json.loads((B / 'jc01-combined-proposals-root-preflight/receipt.json').read_text())
assert preflight['status'] == 'PASS_BOUNDED_PRIVATE_PRECONDITION_AND_NATIVE_INTAKE'
assert preflight['required_findings'] == [] and preflight['conditions'] == []

# Authenticate every sealed file and the exact membership before writing R.
inventories = []
for tag, base, seal_hash in PROPOSALS:
    assert sha(base / 'seal.json') == seal_hash, tag
    seal = json.loads((base / 'seal.json').read_text())
    records = seal['files']
    actual = {p.relative_to(base).as_posix() for p in base.rglob('*') if p.is_file()}
    assert actual == {x['path'] for x in records} | {'seal.json', 'SEAL.sha256'}, tag
    for x in records:
        check_file(base / x['path'], x)
    app = json.loads((base / 'application-manifest.json').read_text())
    for x in app['files']:
        check_file(base / 'proposed' / x['path'], x)
        if x['action'] == 'new_file':
            assert not os.path.lexists(R / x['path']), x['path']
        else:
            assert x['action'] == 'append_existing_owner_at_eof'
            pre = base / x['preimage_path']
            suffix = base / x['append_path']
            assert (base / 'proposed' / x['path']).read_bytes() == pre.read_bytes() + suffix.read_bytes()
    inventories.append((tag, base, seal_hash, app, actual))

N.mkdir(parents=True)
application_records = []
for tag, base, seal_hash, app, actual in inventories:
    reused_key = 'required_existing_files' if tag == 'code' else 'required_existing_files_after_code_application'
    for x in app[reused_key]:
        check_file(R / x['path'], x)
    for x in app['files']:
        dest = R / x['path']
        source = base / 'proposed' / x['path']
        if x['action'] == 'new_file':
            assert not os.path.lexists(dest), dest
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, dest)
        else:
            pre = base / x['preimage_path']
            assert dest.read_bytes() == pre.read_bytes(), ('owner preimage', tag)
            # Retain both original preimage and exact proposal postimage before a later append.
            pre_copy = N / 'owner-history' / (tag + '-preimage.tex')
            pre_copy.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(pre, pre_copy)
            shutil.copy2(source, N / 'owner-history' / (tag + '-postimage.tex'))
            with dest.open('ab') as handle:
                handle.write((base / x['append_path']).read_bytes())
        check_file(dest, x)
        application_records.append({'proposal': tag, **x})

# Preserve ALL private originals, including uninstalled administrative/history/build files.
# Application objects are referenced in place; owner postimages use immutable archival copies.
transport = []
directory_records = []
hardlink_groups = []
for tag, base, seal_hash, app, actual in inventories:
    groups = collections.defaultdict(list)
    for rel in sorted(actual):
        source = base / rel
        st = source.lstat()
        assert stat.S_ISREG(st.st_mode), source
        groups[(st.st_dev, st.st_ino)].append(rel)
        if rel.startswith('proposed/'):
            candidate = R / rel[len('proposed/'):]
            if candidate.name == 'jc01-cardinality-anchors.tex':
                candidate = N / 'owner-history' / (tag + '-postimage.tex')
            check_file(candidate, {'bytes': st.st_size, 'sha256': sha(source)})
            dest = candidate
        else:
            dest = N / 'private-proposals' / tag / rel
            assert not os.path.lexists(dest), dest
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, dest)
        transport.append({'proposal': tag, 'original': str(source), 'source_path': rel,
                          'path': dest.relative_to(R).as_posix(), 'bytes': st.st_size,
                          'sha256': sha(source), 'mode': stat.S_IMODE(st.st_mode),
                          'mtime_ns': st.st_mtime_ns})
    for members in groups.values():
        if len(members) > 1:
            hardlink_groups.append({'proposal': tag, 'members': sorted(members)})
    for p in [base, *sorted(p for p in base.rglob('*') if p.is_dir())]:
        st = p.stat()
        directory_records.append({'proposal': tag, 'path': p.relative_to(base).as_posix(),
                                  'mode': stat.S_IMODE(st.st_mode), 'mtime_ns': st.st_mtime_ns})

preflight_root = B / 'jc01-combined-proposals-root-preflight'
for source in sorted(p for p in preflight_root.rglob('*') if p.is_file()):
    dest = N / 'independent-preflight' / source.relative_to(preflight_root)
    dest.parent.mkdir(parents=True, exist_ok=True)
    assert not dest.exists()
    shutil.copy2(source, dest)

save(N / 'private-proposals-transport.json', {
    'schema': 1, 'role': 'Exact custody, including rejected and uninstalled originals; no execution authority',
    'files': transport, 'directories': directory_records, 'hardlink_groups': hardlink_groups,
    'notes': 'Recorded mode/mtime/alias metadata permits recovery; publication inodes and mtimes are not original identity.'})
save(N / 'ROOT-application.json', {
    'schema': 1, 'status': 'ROOT_APPLIED_PENDING_ACTUAL_BUILD_AND_TWO_FRESH_WHOLE_REVIEWS',
    'recorded_utc': datetime.now(timezone.utc).isoformat(), 'published_predecessor': ANCHOR,
    'proposals': [{'name': tag, 'seal_sha256': sh} for tag, _, sh in PROPOSALS],
    'application_records': application_records,
    'private_originals_preserved': len(transport), 'no_scientific_leaf_changes': True,
    'DATA_acceptance': False, 'new_admission': False, 'code_release': False,
    'independent_preflight': {'path': str(preflight_root), 'receipt_sha256': sha(preflight_root / 'receipt.json')},
    'protected_files': len(protected), 'new_whole_actual_votes_pending': True})
for name, digest in protected.items():
    assert sha(R / name) == digest, ('protected after', name)
assert not git('diff', '--cached', '--name-only')
save(D / 'application-completed.json', {
    'status': 'PASS_EXACT_SEQUENTIAL_APPLICATION_AND_ALL_PRIVATE_ORIGINALS_TRANSPORT',
    'application_records': len(application_records), 'private_originals': len(transport),
    'owner_sha256': sha(R / 'report/chapters/jc01-cardinality-anchors.tex'),
    'root_application_sha256': sha(N / 'ROOT-application.json'),
    'transport_sha256': sha(N / 'private-proposals-transport.json')})
print((D / 'application-completed.json').read_text())
