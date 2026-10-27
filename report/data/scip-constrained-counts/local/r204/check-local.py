"""R204 NL activation and two-repeat deterministic baseline/off comparison.

The record intentionally contains no elapsed-time measurements.
"""
from pathlib import Path
import argparse
import json
import os
import re
import subprocess

HERE = Path(__file__).resolve().parent
BASE = '/home/sgusev/build-scip/fix-244-245/release/build/bin/scip'
CAND = '/home/sgusev/build-scip/minlp-campaign-20261027/scip-constrained-counts/bin/scip'
NL = Path('/home/sgusev/minlp-bench-data/minlplib/nl')
OPTIONS = 'presolving/constrainedcounts/enabled=TRUE'
ENVIRONMENT = dict(os.environ, OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1',
                   MKL_NUM_THREADS='1', BLIS_NUM_THREADS='1', LC_ALL='C')
parser = argparse.ArgumentParser()
parser.add_argument('--activation-only', action='store_true')
args = parser.parse_args()


def run(executable, source, label, enabled=False):
    settings = ['lp/threads = 1', 'parallel/maxnthreads = 1',
                'limits/nodes = 1', 'limits/time = 1000']
    if enabled:
        key, value = OPTIONS.split('=')
        settings.append(f'{key} = {value}')
    settings_path = HERE / (label+'.set')
    settings_path.write_text('\n'.join(settings)+'\n')
    command = [executable, '-s', str(settings_path), '-c', f'read {source}', '-c', 'optimize']
    if enabled:
        command.extend(['-c', f'write solution {HERE / (label+".sol")}'])
    command.extend(['-c', 'display statistics', '-c', 'quit'])
    process = subprocess.run(command, cwd=HERE, env=ENVIRONMENT, text=True,
                             stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=180)
    text = process.stdout
    (HERE / (label+'.log')).write_text(text)
    assert process.returncode == 0 and 'ERROR:' not in text and 'not available' not in text, label
    status = re.search(r'^SCIP Status\s*:\s*.*\[(.*?)\]', text, re.M)
    assert status, label
    def field(name):
        match = re.search('^'+re.escape(name)+r'\s*:\s*(\S+)', text, re.M)
        assert match, (label, name)
        return match[1]
    iterations = dict(re.findall(
        r'^\s*(primal LP|dual LP|lex dual LP|barrier LP|resolve instable|diving/probing LP|strong branching|conflict analysis)'
        r'\s*:\s+\S+\s+\d+\s+(\d+)', text, re.M))
    assert len(iterations) == 8, (label, iterations)
    activation = re.search(r'^constrainedcounts: certified assignment cost .+', text, re.M)
    return {'status': status[1], 'objective': field('Primal Bound'), 'bound': field('Dual Bound'),
            'nodes': field('Solving Nodes'), 'lp_iterations': iterations,
            'activation': activation[0] if activation else None}


def verify_actual_point(name, model):
    n, groups = model['items'], model['groups']
    text = (HERE/(name+'.on.sol')).read_text()
    values = {int(index): float(value) for index, value in
              re.findall(r'^i(\d+)\s+(\S+)', text, re.M)}
    assert all(0 <= index < n*groups and value in (0, 1) for index, value in values.items())
    labels = []
    for i in range(n):
        # Every generated variable occurs nonlinearly in the objective and all
        # variables are integer, so the NL writer retains raw array order.
        selected = [g for g in range(groups)
                    if values.get(((7*i+3) % n)*groups+groups-1-g, 0) == 1]
        assert len(selected) == 1, (name, i, selected)
        labels.append(selected[0])
    counts = [labels.count(g) for g in range(groups)]
    assert all(model['per_group_lower'] <= count <= model['per_group_upper'] for count in counts)
    for r, row in enumerate(model['rows']):
        potentials = [(i+r) % 3-1 for i in range(n)]
        lo, hi = row['lower'], row['upper']
        if row['complement']:
            lo, hi = n-hi, n-lo
        factor = row['factor']
        lhs, rhs = sorted((sum(potentials)+factor*lo, sum(potentials)+factor*hi))
        value = sum(potentials[i]+factor*(int(not row['first'] <= g <= row['last'])
                    if row['complement'] else int(row['first'] <= g <= row['last']))
                    for i, g in enumerate(labels))
        assert lhs <= value <= rhs, (name, r, value, lhs, rhs)
    value = -17+sum(5*g-2*g*i+i % 3-1 for i, g in enumerate(labels))
    for i in range(n):
        for j in range(i+1, n):
            if labels[i] == labels[j]:
                value += j-i-n-groups-3-labels[i]
    assert value == model['expected_exact'], (name, value)
    return {'counts': counts, 'exact_original_value': value, 'labels': labels}


record = (json.loads((HERE/'local-results.json').read_text()) if args.activation_only
          else {'cand_opts': OPTIONS, 'activation': {}, 'offcheck': {}})
for name, model in json.loads((HERE/'models.json').read_text()).items():
    result = run(CAND, HERE/(name+'.nl'), name+'.on', True)
    assert result['activation'] and 'interval' in result['activation'], (name, result)
    assert result['status'] == 'optimal solution found', (name, result)
    assert float(result['objective']) == float(result['bound']) == model['expected_exact'], (name, result)
    record['activation'][name] = {'expected_exact': model['expected_exact'],
                                  'actual_original_point': verify_actual_point(name, model), **result}
    print(name, 'activated interval DP, exact optimum', model['expected_exact'], flush=True)

for name, source in ([] if args.activation_only else [('interval-12x4', HERE/'interval-12x4.nl'),
                     ('nvs01', NL/'nvs01.nl'), ('nvs02', NL/'nvs02.nl'),
                     ('ex4_1_1', NL/'ex4_1_1.nl')]):
    observations = []
    for repetition in range(2):
        observations.extend([run(BASE, source, f'{name}.base{repetition}'),
                             run(CAND, source, f'{name}.off{repetition}')])
    assert all(observation == observations[0] for observation in observations), (name, observations)
    assert observations[0]['activation'] is None
    record['offcheck'][name] = observations
    print(name, 'baseline/off equal on both repetitions', flush=True)
(HERE/'local-results.json').write_text(json.dumps(record, indent=2)+'\n')
