from pathlib import Path
import gzip
import hashlib
import json
import shutil
import subprocess

B = Path('/home/sgusev/work/minlp-theory-speed-20261030')
T = B / 'discopt-affine-report-publication-20261031'
D = B / 'discopt-affine-report-integration-20261031'
P = B / 'report-discopt-affine-correction-qualified-proposal-20261031'
R = Path('/home/sgusev/worktrees/minlp-campaign-report')
N = R / 'report/data/discopt-affine-correction-qualified-20261031'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def save(path, value):
    path.write_text(json.dumps(value, indent=2) + '\n')


history = T / 'pre-transport-fix'
history.mkdir()
for name in ['ROOT-record-bindings.json', 'root-integration.json']:
    shutil.copyfile(N / name, history / name)
save(T / 'publication-preflight-incident.json', {
    'stage': 'Before staging or any remote write',
    'failure': 'The complete private manifest includes a35,670,618-byte omitted-file index and the160,770,404-byte redundant concatenated portable tar; both exceed the chosen32MiB publication bound.',
    'original_failed_program': 'ROOT-prepare.py',
    'report_source_PDF_and_affected_review_unchanged': True,
    'correction': 'Lossless gzip for the index; exact concatenation aliases to the existing five parts for the redundant tar. Originals remain local and immutable.',
    'old_record_preimages': str(history)})

records = json.loads((N / 'ROOT-record-bindings.json').read_text())
aliases = {}
index_name = 'private-proposal/omitted-declared-originals.json'
original = N / index_name
assert original.stat().st_size == 35670618 and sha(original) == sha(P / 'omitted-declared-originals.json')
compressed = N / (index_name + '.gz')
with compressed.open('xb') as raw:
    with gzip.GzipFile(filename='', mode='wb', fileobj=raw, mtime=0) as stream:
        stream.write(original.read_bytes())
restored = gzip.decompress(compressed.read_bytes())
assert restored == original.read_bytes()
aliases[index_name] = {'operation': 'gzip_decompress', 'stored_path': index_name + '.gz',
    'stored_bytes': compressed.stat().st_size, 'stored_sha256': sha(compressed),
    'restored_bytes': len(restored), 'restored_sha256': hashlib.sha256(restored).hexdigest(),
    'exact_original': str(P / 'omitted-declared-originals.json')}
original.unlink()  # Only an unpublished task-owned byte copy; the original and compressed copy remain.
key = str((N / index_name).relative_to(R))
records['files'].pop(key)
records['files'][str(compressed.relative_to(R))] = {'original': str(P / 'omitted-declared-originals.json'),
    'bytes': compressed.stat().st_size, 'sha256': sha(compressed), 'representation': 'gzip; exact recovered index bound in RECOVERY-ALIASES.json'}

tar_name = 'private-proposal/packaging/portable.tar.gz'
archive = N / tar_name
assert archive.stat().st_size == 160770404 and sha(archive) == sha(P / 'packaging/portable.tar.gz')
parts = [f'private-proposal/portable/portable.tar.gz.part-{number:03d}' for number in range(5)]
aggregate = hashlib.sha256()
length = 0
for name in parts:
    data = (N / name).read_bytes()
    aggregate.update(data)
    length += len(data)
assert length == archive.stat().st_size and aggregate.hexdigest() == sha(archive)
aliases[tar_name] = {'operation': 'concatenate_in_order', 'stored_paths': parts,
    'stored_sha256': [sha(N / name) for name in parts],
    'restored_bytes': length, 'restored_sha256': aggregate.hexdigest(),
    'exact_original': str(P / 'packaging/portable.tar.gz')}
archive.unlink()  # The exact public parts and immutable private concatenated original remain.
records['files'].pop(str((N / tar_name).relative_to(R)))
alias_path = N / 'RECOVERY-ALIASES.json'
save(alias_path, {'scope': 'Two data-only transport representations within the complete sealed private-proposal logical payload. Original private MANIFEST hashes remain unchanged.',
    'aliases_relative_to_this_directory': aliases,
    'fresh_exact_byte_recovery_verified': True, 'archived_program_execution': False})
records['files'][str(alias_path.relative_to(R))] = {'bytes': alias_path.stat().st_size,
    'sha256': sha(alias_path), 'original': 'Fresh ROOT transport reconciliation'}
records['compressed_or_redundant_logical_payloads'] = aliases
records['scope'] = 'Complete sealed private-proposal logical payloads/controls with two explicit lossless recovery aliases; complete current ROOT integration and affected-review output. Source-packet executable environments remain local.'
save(N / 'ROOT-record-bindings.json', records)
gate = json.loads((N / 'root-integration.json').read_text())
gate['ROOT_record_bindings_sha256'] = sha(N / 'ROOT-record-bindings.json')
gate['publication_transport_delta'] = {'index_gzip_and_redundant_archive_part_aliases': True,
    'recovery_aliases_sha256': sha(alias_path), 'both_exact_byte_recoveries_verified': True,
    'PDF_source_or_scientific_scope_changed': False}
save(N / 'root-integration.json', gate)

# Preserve this packaging correction and its failure preimages as inert publication evidence.
support = N / 'ROOT-publication-transport'
support.mkdir()
for path in sorted(T.rglob('*')):
    if path.is_file():
        destination = support / path.relative_to(T)
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(path, destination)

app = json.loads((D / 'composed-application.json').read_text())
whitelist = {item['target'] for item in app['operations']} | {'report/main.pdf'}
whitelist.update(str(path.relative_to(R)) for path in N.rglob('*') if path.is_file())
protected = json.loads((B / 'preserved-worktree.json').read_text())['files']
assert not whitelist.intersection(protected)
for name, expected in protected.items():
    assert sha(R / name) == expected
files = {}
for name in sorted(whitelist):
    path = R / name
    assert path.is_file() and not path.is_symlink() and path.stat().st_size <= 33554432, name
    files[name] = {'bytes': path.stat().st_size, 'sha256': sha(path),
        'git_blob': subprocess.check_output(['git', '-C', str(R), 'hash-object', '--', name]).decode().strip()}
save(T / 'publication-files.json', {'parent': app['parent_HEAD'], 'files': files,
    'root_gate_sha256': sha(N / 'root-integration.json'),
    'scope': 'Exact literal publication whitelist; all476protected user files excluded.'})
(T / 'whitelist.nul').write_bytes(b''.join(name.encode() + b'\0' for name in sorted(files)))
print(json.dumps({'publication_files': len(files), 'logical_bytes': sum(x['bytes'] for x in files.values()),
    'root_gate_sha256': sha(N / 'root-integration.json'), 'recovery_aliases_verified': len(aliases),
    'no_source_PDF_or_affected_review_change': True, 'protected476_exact_UNSTAGED': True}))
