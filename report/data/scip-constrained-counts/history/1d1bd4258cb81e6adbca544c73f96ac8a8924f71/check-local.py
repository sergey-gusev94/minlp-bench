"""Activation and deterministic source-off checks; this script makes no timing claim."""
from pathlib import Path
import itertools
import json
import os
import re
import subprocess

ROOT = Path(__file__).resolve().parent
BASE = Path('/home/sgusev/build-scip/fix-244-245/release/build/bin/scip')
CAND = Path('/home/sgusev/build-scip/minlp-campaign-20261027/scip-constrained-counts/bin/scip')
NL = Path('/home/sgusev/minlp-bench-data/minlplib/nl')
CAND_OPTS = 'presolving/constrainedcounts/enabled=TRUE'
ENV = dict(os.environ, OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1',
           BLIS_NUM_THREADS='1', LC_ALL='C')


def solve(binary, path, label, enabled=False):
    parameters = {'lp/threads': '1', 'parallel/maxnthreads': '1', 'limits/nodes': '1',
                  'limits/time': '1000'}
    if enabled:
        for option in CAND_OPTS.split():
            key, value = option.split('=', 1)
            parameters[key] = value
    setting = ROOT / (label + '.set')
    setting.write_text(''.join(f'{k} = {v}\n' for k, v in parameters.items()))
    run = subprocess.run([str(binary), '-s', str(setting), '-c', f'read {path}',
                          '-c', 'optimize', '-c', 'display statistics', '-c', 'quit'],
                         text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                         timeout=180, env=ENV, cwd=ROOT)
    (ROOT / (label + '.log')).write_text(run.stdout)
    assert run.returncode == 0 and 'ERROR:' not in run.stdout and 'not available' not in run.stdout, label
    def numeric(title):
        match = re.search(rf'^{title}\s*:\s*(\S+)', run.stdout, re.M)
        assert match, (label, title)
        return match[1]
    return {
        'status': re.search(r'^SCIP Status\s*:\s*.*\[(.*)\]', run.stdout, re.M)[1],
        'objective': numeric('Primal Bound'), 'bound': numeric('Dual Bound'),
        'nodes': numeric('Solving Nodes'),
        'lp_iterations': dict(re.findall(
            r'^\s*(primal LP|dual LP|lex dual LP|barrier LP|resolve instable|diving/probing LP|strong branching|conflict analysis)'
            r'\s*:\s+\S+\s+\d+\s+(\d+)', run.stdout, re.M)),
        'activated': 'constrainedcounts: certified assignment cost' in run.stdout,
    }


def original_oracle(name):
    best = None
    for labels in itertools.product(range(3), repeat=9):
        counts = [labels.count(g) for g in range(3)]
        if name == 'bounded':
            if not 2 <= counts[0] <= 4:
                continue
        elif 2*counts[0]+counts[1] > 5:
            continue
        value = -11 + sum((11*g-g*i) for i, g in enumerate(labels))
        for i in range(9):
            for j in range(i+1, 9):
                if labels[i] == labels[j]:
                    g = labels[i]
                    value += j-i-15-g if name == 'signed' else (g+1)*(j-i)**2+1
        best = value if best is None else min(best, value)
    return best


result = {'cand_opts': CAND_OPTS, 'activation': {}, 'offcheck': {}}
for name in ('bounded', 'budget', 'signed'):
    actual = solve(CAND, ROOT / (name + '.nl'), name + '.on', True)
    expected = original_oracle(name)
    assert actual['activated'] and actual['status'] == 'optimal solution found', (name, actual)
    assert float(actual['objective']) == expected == float(actual['bound']), (name, expected, actual)
    result['activation'][name] = {'expected_exact': expected, **actual}
    print(name, actual, flush=True)

for name, path in [('bounded', ROOT / 'bounded.nl'),
                   ('nvs01', NL / 'nvs01.nl'), ('nvs02', NL / 'nvs02.nl'),
                   ('ex4_1_1', NL / 'ex4_1_1.nl')]:
    observations = []
    for repetition in range(2):
        observations.append(solve(BASE, path, f'{name}.base{repetition}'))
        observations.append(solve(CAND, path, f'{name}.off{repetition}'))
    assert all(row == observations[0] for row in observations), (name, observations)
    assert not observations[0]['activated']
    result['offcheck'][name] = observations
    print(name, 'baseline/off identical in both repetitions', flush=True)
(ROOT / 'local-results.json').write_text(json.dumps(result, indent=2) + '\n')
