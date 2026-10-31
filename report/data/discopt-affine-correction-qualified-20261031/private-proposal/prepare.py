"""Fresh stdlib data intake only. Never imports or executes packet programs."""
import collections
import hashlib
import json
import os
from pathlib import Path
import subprocess

B = Path('/home/sgusev/work/minlp-theory-speed-20261030')
P = B / 'upstream-fixes/discopt-certified-affine-r2'
D = B / 'discopt-affine-correction-dispatch-20261031'
R = Path('/home/sgusev/worktrees/minlp-campaign-report')
O = B / 'report-discopt-affine-correction-qualified-proposal-20261031'

def digest(p):
    h = hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda: f.read(1024 * 1024), b''):
            h.update(b)
    return h.hexdigest()

def save(name, data):
    p = O / name
    p.parent.mkdir(parents=True, exist_ok=True)
    assert not p.exists(), p
    p.write_text(json.dumps(data, indent=2, sort_keys=True) + '\n')

def protected():
    expected = json.loads((P / 'entry-state.json').read_text())['protected_files']
    actual = {n: digest(R / n) for n in expected}
    assert actual == expected
    staged = subprocess.check_output(['git', '-C', str(R), 'diff', '--cached', '--name-only', '-z'], env={**os.environ, 'GIT_OPTIONAL_LOCKS': '0'}).decode().split('\0')
    assert not set(staged) & set(expected)
    return {'count': len(expected), 'all_exact': True, 'all_UNSTAGED': True, 'files': actual, 'staged_paths': staged}

if __name__ == '__main__':
    save('protected-initial.json', protected())
    m = json.loads((P / 'MANIFEST.json').read_text())
    indexes = {}
    for name in ['custody/payload-index.json', 'custody/late-index.json']:
        assert digest(P / name) == m['custody_files'][name]
        indexes.update(json.loads((P / name).read_text())['entries'])
    assert len(m['payload_files']) == 135560
    assert all(indexes[n]['sha256'] == h for n, h in m['payload_files'].items())
    selected = {}
    omitted = {}
    group = collections.defaultdict(lambda: {'files': 0, 'bytes': 0})
    for n, h in m['payload_files'].items():
        parts = Path(n).parts
        top = parts[0]
        include = (
            len(parts) == 1
            or top.startswith('source-review-')
            or top in {'history', 'reviews', 'fixes', 'helpers', 'inputs', 'publication'}
            or (top in {'runs', 'qualification'} and not n.endswith('.tar.gz') and 'task-ruff-cache' not in parts)
            or (top == 'builds' and (len(parts) == 3 or n.startswith('builds/corrected-25/source/')) and not n.endswith('.tar.gz'))
            or (top == 'build-inputs' and n.endswith('.json'))
            or (top == 'runtime' and len(parts) == 3 and n.endswith('.json'))
        )
        rec = indexes[n]
        if include:
            assert digest(P / n) == h, n
            selected['source-packet/' + n] = {'original': str(P / n), 'bytes': rec['bytes'], 'sha256': h, 'mode': rec['mode'], 'mtime_ns': rec['mtime_ns']}
        else:
            omitted[n] = {'sha256': h, 'bytes': rec['bytes'], 'class': top, 'status': 'LOCAL_ONLY_INDEXED_NOT_PHYSICALLY_REHASHED_HERE'}
            group[top]['files'] += 1
            group[top]['bytes'] += rec['bytes']
    for n in ['MANIFEST.json', 'SEAL.json', 'ready.json', *m['custody_files']]:
        if n == 'custody/payload.tar.gz':
            continue
        p = P / n
        h = digest(p)
        if n in m['custody_files']:
            assert h == m['custody_files'][n]
        selected['source-packet/' + n] = {'original': str(p), 'bytes': p.stat().st_size, 'sha256': h}
    for p in sorted(D.rglob('*')):
        if p.is_file() and not p.is_symlink():
            selected['dispatch/' + str(p.relative_to(D))] = {'original': str(p), 'bytes': p.stat().st_size, 'sha256': digest(p)}
    source_files = json.loads((P / 'source-review-25/files.json').read_text())
    for n, rec in source_files.items():
        assert digest(P / 'source-review-25/source' / n) == rec['sha256']
    report_paths = ['report/main.tex', 'report/README.md', 'report/chapters/evidence/root-adoption-context-20261031.tex', 'report/preamble/ot05-calibration.tex', 'report/chapters/evidence/shared-core-correction-progress-20261031.tex', 'report/chapters/evidence/discopt-certified-affine-correction-20261031.tex']
    for n in report_paths:
        p = O / 'before' / n
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes((R / n).read_bytes())
    save('selected-originals.json', selected)
    save('omitted-declared-originals.json', omitted)
    save('intake-scope.json', {'declared_payloads': 135560, 'indexes_reconciled': True, 'selected': len(selected), 'selected_bytes': sum(r['bytes'] for r in selected.values()), 'omitted_classes': dict(group), 'heavy_archive': {'path': str(P / 'custody/payload.tar.gz'), 'bytes_stat': (P / 'custody/payload.tar.gz').stat().st_size, 'supplied_sha256': m['custody_files']['custody/payload.tar.gz'], 'physically_rehashed_here': False}, 'no_archived_program_execution': True})
    print(json.dumps({'selected': len(selected), 'selected_bytes': sum(r['bytes'] for r in selected.values()), 'omitted_classes': dict(group)}))
