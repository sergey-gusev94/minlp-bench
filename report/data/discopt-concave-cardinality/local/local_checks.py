"""Reproduce activation and repeated default-off qualification; no timing claim."""

import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
WORKTREE = Path('/home/sgusev/worktrees/minlp-discopt-concave-cardinality')
PYTHON = '/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python'
CORPUS = Path('/home/sgusev/minlp-bench-data/minlplib/nl')


def environment(candidate=False, enabled=False):
    env = os.environ.copy()
    env.pop('PYTHONPATH', None)
    if candidate:
        env['PYTHONPATH'] = str(WORKTREE / 'python')
    for key in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS', 'NUMEXPR_NUM_THREADS'):
        env[key] = '1'
    env.update(DISCOPT_MILP_CONCURRENT_CROSS='0', DISCOPT_DETERMINISTIC='1',
               DISCOPT_CONCAVE_CARDINALITY='1' if enabled else '0')
    return env


def run(label, paths, candidate=False, enabled=False):
    process = subprocess.run(
        [PYTHON, str(ROOT / 'local_worker.py'), *map(str, paths)],
        env=environment(candidate, enabled), text=True, capture_output=True, check=True,
    )
    records = json.loads(process.stdout)
    (ROOT / (label + '.json')).write_text(json.dumps(records, indent=2) + '\n')
    (ROOT / (label + '.log')).write_text(process.stdout + process.stderr)
    return records


def offcheck():
    paths = [ROOT / 'rank4-min.nl'] + [CORPUS / (name + '.nl')
                                    for name in ('nvs01', 'nvs02', 'ex4_1_1')]
    records = {}
    for arm in ('baseline', 'off'):
        for repeat in (1, 2):
            label = f'{arm}-{repeat}'
            records[label] = run(label, paths, candidate=arm == 'off')
            print(label, 'complete', flush=True)
    assert all(value == records['baseline-1'] for value in records.values())
    (ROOT / 'offcheck.json').write_text(json.dumps({
        'commit': subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=WORKTREE, text=True).strip(),
        'same_build_repeats_identical': True, 'baseline_candidate_identical': True,
        'settings': {'time_limit': 600, 'max_nodes': 20, 'threads': 1,
                     'deterministic': True, 'all_numerical_threads': 1, 'concurrent_cross': 0},
        'records': records,
    }, indent=2) + '\n')


def activation():
    paths = [ROOT / (name + '.nl') for name in (
        'rank4-min', 'rank4-max', 'rank4-range', 'rank3-fallback', 'rank70', 'rank70-sweep')]
    records = run('activation-records', paths, candidate=True, enabled=True)
    expected = json.loads((ROOT / 'target-expected.json').read_text())
    expected.update({'rank70': -41427, 'rank3-fallback': -3})
    for row in records:
        assert row['feature_solved'] == 1 and row['status'] == 'optimal' and row['nodes'] == 0
        assert row['objective'] == row['bound'] == expected[row['instance']]
    assert next(row for row in records if row['instance'] == 'rank4-min')['chord'] == 1
    assert next(row for row in records if row['instance'] == 'rank3-fallback')['chord'] == 0
    (ROOT / 'activation.json').write_text(json.dumps({
        'commit': subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=WORKTREE, text=True).strip(),
        'cand_opts': 'DISCOPT_CONCAVE_CARDINALITY=1', 'records': records,
        'input_sha256': {path.name: hashlib.sha256(path.read_bytes()).hexdigest() for path in paths},
    }, indent=2) + '\n')
    assert next(row for row in records if row['instance'] == 'rank70-sweep')['chord'] == 0
    print('six actual NL activations PASS', flush=True)


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if mode in ('activation', 'all'):
        activation()
    if mode in ('offcheck', 'all'):
        offcheck()
