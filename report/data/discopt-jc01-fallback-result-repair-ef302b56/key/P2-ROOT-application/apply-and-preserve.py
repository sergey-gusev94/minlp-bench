from pathlib import Path
import datetime
import gzip
import hashlib
import io
import json
import os
import shutil
import stat
import subprocess
import tarfile

B = Path('/home/sgusev/work/minlp-theory-speed-20261030')
R = Path('/home/sgusev/worktrees/minlp-campaign-report')
P = B / 'report-jc01-complete-results-proposal-41125218340'
D = B / 'jc01-complete-results-root-application'
T = R / 'report/data/jc01-results-integration-next'


def digest(data):
    return hashlib.sha256(data).hexdigest()


def emit(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, allow_nan=False) + '\n')


def check(path, meta):
    data = path.read_bytes()
    assert len(data) == meta['bytes'] and digest(data) == meta['sha256'], str(path)
    return data


assert not (D / 'application-receipt.json').exists(), 'Application already recorded'
assert not T.exists(), 'Fresh custody destination required'
assert digest((P / 'seal.json').read_bytes()) == '2be925e75e3eb2bb7d7d986358d31a7e128edf9c96d3e1f6982eb4ad59495d34'
assert digest((P / 'application-manifest.json').read_bytes()) == '301402edb51263c80de25d93aa9344020834a5c9788cb392878630014298d028'
outer = json.loads((P / 'output-manifest.json').read_text())
for item in outer['files']:
    check(P / item['path'], item)
physical = {str(p.relative_to(P)) for p in P.rglob('*') if p.is_file()}
assert physical == {x['path'] for x in outer['files']} | set(outer['excluded_exact_top_level'])
dependencies = json.loads((P / 'proposed/report/data/discopt-jc01-complete-results-41125218340/required-dependencies.json').read_text())
for rel, meta in dependencies['files'].items():
    check(R / rel, meta)
app = json.loads((P / 'application-manifest.json').read_text())
assert len(app['files']) == 152
protected = json.loads((B / 'preserved-worktree.json').read_text())['files']
staged = set(subprocess.check_output(['git', '-C', str(R), 'diff', '--cached', '--name-only', '-z']).decode().split('\0'))
for rel, expected in protected.items():
    assert digest((R / rel).read_bytes()) == expected and rel not in staged, rel
for item in app['files']:
    rel = item['path']
    assert rel not in protected
    assert not Path(rel).is_absolute() and '..' not in Path(rel).parts
    proposed = check(P / 'proposed' / rel, item)
    if item['action'] == 'new_file':
        assert not (R / rel).exists(), rel
    else:
        assert item['action'] == 'append_existing_owner_at_EOF'
        old = check(R / rel, item['preimage'])
        append = check(P / item['append_path'], item['append'])
        assert proposed == old + append

# Preserve every private original, the earlier unapproved candidate and both
# complete failed actual-review outputs before changing the candidate manuscript.
roots = [
    'report-jc01-complete-results-proposal-41125218340',
    'jc01-complete-results-root-preflight',
    'b12-unapproved-candidate-preservation',
    'final-actual-reviews-jc01-qualified-cancellation-b4ca/a',
    'final-actual-reviews-jc01-qualified-cancellation-b4ca/b',
]
archive = D / 'private-originals.tar.gz'
inventory = []
with archive.open('wb') as raw:
    with gzip.GzipFile(fileobj=raw, mode='wb', filename='', mtime=0, compresslevel=6) as compressed:
        with tarfile.open(fileobj=compressed, mode='w|', format=tarfile.PAX_FORMAT) as tar:
            for root in roots:
                for path in sorted((B / root).rglob('*')):
                    relative = str(path.relative_to(B))
                    info = path.lstat()
                    item = {'original': str(path), 'archive_member': relative,
                            'mode': stat.S_IMODE(info.st_mode), 'mtime_ns': info.st_mtime_ns}
                    if path.is_symlink():
                        item.update(type='symlink', target=os.readlink(path))
                    elif path.is_dir():
                        item.update(type='directory')
                    elif path.is_file():
                        content = path.read_bytes()
                        item.update(type='file', bytes=len(content), sha256=digest(content),
                                    inode=[info.st_dev, info.st_ino], links=info.st_nlink)
                    else:
                        raise AssertionError('Unsupported file type: ' + str(path))
                    inventory.append(item)
                    tar.add(path, arcname=relative, recursive=False)
expected = {item['archive_member']: item for item in inventory}
with tarfile.open(archive, 'r:gz') as tar:
    members = tar.getmembers()
    assert len(members) == len(expected)
    for member in members:
        item = expected[member.name]
        if item['type'] == 'file':
            stream = tar.extractfile(member)
            assert stream is not None
            content = stream.read()
            assert len(content) == item['bytes'] and digest(content) == item['sha256']
        elif item['type'] == 'symlink':
            assert member.issym() and member.linkname == item['target']
        else:
            assert member.isdir()
T.mkdir(parents=True)
parts = []
with archive.open('rb') as stream:
    index = 0
    while chunk := stream.read(32 * 1024 * 1024):
        rel = 'private-originals.tar.gz.part-%03d' % index
        (T / rel).write_bytes(chunk)
        parts.append({'path': rel, 'bytes': len(chunk), 'sha256': digest(chunk)})
        index += 1
joined = hashlib.sha256()
for part in parts:
    joined.update(check(T / part['path'], part))
assert joined.hexdigest() == digest(archive.read_bytes())
emit(T / 'private-originals-map.json', {
    'schema': 1, 'container': 'Concatenate ordered parts, decode gzip and read TAR; never execute stored programs.',
    'archive_bytes': archive.stat().st_size, 'archive_sha256': joined.hexdigest(),
    'parts': parts, 'roots': roots, 'entries': inventory,
    'b12_status': 'UNAPPROVED; two terminal FAIL/full_scope=false actual reviews preserved verbatim',
    'b12_dependency_rule': 'The b12 recovery map retains 10708 bindings, including unsnapshotted immutable dependencies. Preserve exact preimages before later changing any such dependency.',
    'review_A_metadata_erratum': 'The review says staged tools diff empty; the actual staged tool change was the exact TRANCHE trust pin. Original FAIL review is preserved unchanged.',
    'custody_roundtrip': 'Every physical file and type verified; original modes, timestamps and inode alias identities recorded; no recovery tree written.'
})

written = []
for item in app['files']:
    rel = item['path']
    dest = R / rel
    dest.parent.mkdir(parents=True, exist_ok=True)
    if item['action'] == 'new_file':
        with dest.open('xb') as stream:
            stream.write((P / 'proposed' / rel).read_bytes())
    else:
        # Recheck the actual prefix immediately before the one permitted append.
        check(dest, item['preimage'])
        with dest.open('ab') as stream:
            stream.write((P / item['append_path']).read_bytes())
    dest.chmod(item['mode'])
    check(dest, item)
    written.append({'path': rel, 'action': item['action'], 'bytes': item['bytes'], 'sha256': item['sha256']})
for rel, expected_hash in protected.items():
    assert digest((R / rel).read_bytes()) == expected_hash and rel not in staged
current_staged = set(subprocess.check_output(['git', '-C', str(R), 'diff', '--cached', '--name-only', '-z']).decode().split('\0'))
assert staged == current_staged
receipt = {'schema': 1, 'status': 'EXACT_P2_APPLICATION_AND_COMPLETE_PRIVATE_CUSTODY_PASS',
           'recorded_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
           'proposal': str(P), 'proposal_seal_sha256': digest((P / 'seal.json').read_bytes()),
           'application_manifest_sha256': digest((P / 'application-manifest.json').read_bytes()),
           'new_files': 151, 'owner_append_bytes': 393, 'application_files': written,
           'dependency_count': len(dependencies['files']), 'private_original_files': sum(x['type'] == 'file' for x in inventory),
           'private_custody_map': str(T / 'private-originals-map.json'),
           'private_custody_map_sha256': digest((T / 'private-originals-map.json').read_bytes()),
           'protected_476': 'EXACT_UNSTAGED', 'index_changed': False,
           'old_b12_subject': 'Deliberately superseded after both terminal FAIL reviews; exact old subject/PDF and complete failed outputs preserved.',
           'working_PDF': 'Still old b12 until the combined actual build; no current PDF approval.',
           'JC01_DATA': 'PRELIMINARY_UNACCEPTED, bd R1 unchanged',
           'repair_ef_and_repeat': 'Separate qualified source/repeat epoch, not retroactive R1 repair',
           'actual_report_integration_reviewed': False, 'official_DATA_vote': False,
           'ROOT_performance_judgment': False, 'admission': False, 'publication': False}
emit(D / 'application-receipt.json', receipt)
emit(T / 'ROOT-application-receipt.json', receipt)
print(json.dumps({'status': receipt['status'], 'private_original_files': receipt['private_original_files'],
                  'archive_parts': len(parts), 'owner_sha256': digest((R / 'report/chapters/jc01-cardinality-anchors.tex').read_bytes()),
                  'receipt_sha256': digest((D / 'application-receipt.json').read_bytes())}))
