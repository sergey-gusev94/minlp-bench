"""Fresh one-time selection from authenticated completed data, never new results."""
import hashlib
import json
import re
from pathlib import Path

PACKET = Path(__file__).resolve().parent
DATA = PACKET.parent / 'discopt-affine-correction-results-41205577690'
RAW = PACKET.parent / 'discopt-affine-correction-run-identity-20261031/artifact/results.jsonl'
ROOT = Path('/home/sgusev/.t3/worktrees/minlp-bench/t3-5e66d9c3')


def digest(b):
    return hashlib.sha256(b).hexdigest()


def select(rows):
    selected = []

    def take(label, candidates, count):
        for row in sorted(candidates, key=lambda r: r['instance']):
            if row['instance'] not in {r['instance'] for _, r in selected}:
                selected.append((label, row))
                count -= 1
                if count == 0:
                    break
        return count

    errors = [r for r in rows if r['cand_class'] == 'error']
    early = [r for r in errors if r['cand_wall'] < 5]
    for warning in (True, False):
        missing = take('early-warning' if warning else 'early-no-warning',
                       [r for r in early if r['cand_warning'] == warning], 2)
        if missing:
            missing = take('early-fallback', early, missing)
        if missing:
            assert take('error-fallback', errors, missing) == 0
    near = [r for r in errors if r['cand_wall'] >= 50]
    def prefix(r):
        name = r['instance']
        m = re.match(r'[A-Za-z]+', name)
        return m.group() if m else name[0]
    missing = take('near-cap-first', near, 1)
    if not missing:
        first_prefix = prefix(selected[-1][1])
        missing = take('near-cap-distinct-prefix', [r for r in near if prefix(r) != first_prefix], 1)
    else:
        missing = 2
    if missing:
        missing = take('near-cap-fallback', near, missing)
    if missing:
        assert take('error-fallback', errors, missing) == 0
    feasible = [r for r in rows if r['cand_status'] == 'feasible' and r['cand_class'] == 'limit']
    for label, candidates in [
        ('feasible-formerly-finished', [r for r in feasible if r['base_class'] in ('solved', 'unverified')]),
        ('feasible-both-limit', [r for r in feasible if r['both_limit']]),
    ]:
        if take(label, candidates, 1):
            assert take('feasible-fallback', feasible, 1) == 0
    assert len(selected) == 8
    return sorted(selected, key=lambda item: item[1]['instance'])


def main():
    bindings = json.loads((PACKET / 'cohort-input-bindings.json').read_text())
    for path, expected in bindings.items():
        p = ROOT / path if not Path(path).is_absolute() else Path(path)
        assert digest(p.read_bytes()) == expected, path
    lines = (DATA / 'paired-normalized.jsonl').read_bytes().splitlines(keepends=True)
    rows = [json.loads(line) for line in lines]
    normalized = {r['instance']: (i, digest(line)) for i, (r, line) in enumerate(zip(rows, lines), 1)}
    raw = RAW.read_bytes().splitlines(keepends=True)
    full = {n for n in (ROOT / 'sets/full.txt').read_text().splitlines() if n and not n.startswith('#')}
    selected = select(rows)
    assert len(full) == len(rows) == len({r['instance'] for r in rows}) == 1609
    evidence = []
    for stratum, row in selected:
        assert row['instance'] in full
        for arm in ('base', 'cand'):
            line = raw[row[f'{arm}_line'] - 1]
            assert digest(line) == row[f'{arm}_line_sha256']
            value = json.loads(line)
            assert (value['name'], value['arm']) == (row['instance'], arm)
        number, sha = normalized[row['instance']]
        evidence.append({'stratum': stratum, 'normalized_line': number, 'normalized_line_sha256': sha,
                         'row': row})
    # Exclusive writes make accidental reselection fail instead of changing the cohort.
    with (PACKET / 'cohort-selection.json').open('x') as f:
        json.dump({'rule_sha256': digest((PACKET / 'cohort-rule.json').read_bytes()),
                   'input_bindings': bindings, 'selected': evidence}, f, indent=2)
        f.write('\n')
    with (ROOT / 'sets/diag-discopt-affine-telemetry-20261031.txt').open('x') as f:
        f.write('# Development-exposed diagnostics only; frozen from run 41205577690.\n')
        f.write('\n'.join(row['instance'] for _, row in selected) + '\n')
    print('\n'.join(f'{stratum}: {row["instance"]}' for stratum, row in selected))


if __name__ == '__main__':
    main()
