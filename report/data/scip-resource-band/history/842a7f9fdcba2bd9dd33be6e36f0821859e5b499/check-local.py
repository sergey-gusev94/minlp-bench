"""Check native NL activation and repeated deterministic feature-off equality.

Elapsed times are deliberately omitted from the recorded comparison.
"""
from pathlib import Path
import argparse
import json
import os
import re
import subprocess

HERE = Path(__file__).resolve().parent
OPTION = 'presolving/resourceband/enabled=TRUE'
DEFAULT_BASE = '/home/sgusev/build-scip/fix-244-245/release/build/bin/scip'
DEFAULT_CANDIDATE = '/home/sgusev/build-scip/minlp-campaign-20261027/scip-resource-band/bin/scip'
LIBRARY = Path('/home/sgusev/minlp-bench-data/minlplib/nl')
parser = argparse.ArgumentParser()
parser.add_argument('--candidate', default=DEFAULT_CANDIDATE)
parser.add_argument('--baseline', default=DEFAULT_BASE)
args = parser.parse_args()
environment = dict(os.environ, OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1',
                   MKL_NUM_THREADS='1', BLIS_NUM_THREADS='1', LC_ALL='C')


def solve(executable, filename, label, enabled):
    settings = ['lp/threads = 1', 'parallel/maxnthreads = 1',
                'limits/nodes = 1', 'limits/time = 1000']
    if enabled:
        name, value = OPTION.split('=')
        settings.append(f'{name} = {value}')
    settings_path = HERE / (label + '.set')
    settings_path.write_text('\n'.join(settings) + '\n')
    command = [str(executable), '-s', str(settings_path), '-c', f'read {filename}',
               '-c', 'optimize', '-c', 'display statistics', '-c', 'quit']
    process = subprocess.run(command, cwd=HERE, env=environment, text=True,
                             stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=180)
    output = process.stdout
    (HERE / (label + '.log')).write_text(output)
    if process.returncode or 'ERROR:' in output or 'not available' in output:
        raise AssertionError((label, process.returncode, output[-2000:]))
    def field(name):
        match = re.search(r'^' + re.escape(name) + r'\s*:\s*(\S+)', output, re.M)
        assert match, (label, name)
        return match[1]
    status = re.search(r'^SCIP Status\s*:\s*.*\[(.*?)\]', output, re.M)
    assert status, label
    lp_rows = re.findall(
        r'^\s*(primal LP|dual LP|lex dual LP|barrier LP|resolve instable|diving/probing LP|strong branching|conflict analysis)'
        r'\s*:\s+\S+\s+\d+\s+(\d+)', output, re.M)
    assert lp_rows, label
    return {'status': status[1], 'objective': field('Primal Bound'),
            'bound': field('Dual Bound'), 'nodes': field('Solving Nodes'),
            'lp_iterations': dict(lp_rows),
            'activated': 'resourceband:' in output}


models = json.loads((HERE / 'local-models.json').read_text())
record = {'cand_opts': OPTION, 'activation': {}, 'offcheck': {}}
for name, model in models.items():
    result = solve(args.candidate, HERE / (name + '.nl'), name + '.on', True)
    assert result['activated'], (name, result)
    assert result['status'] == 'optimal solution found', (name, result)
    assert float(result['objective']) == float(result['bound']) == model['expected_exact'], (name, result)
    record['activation'][name] = {'expected_exact': model['expected_exact'], **result}
    print(name, 'activated with exact optimum', model['expected_exact'], flush=True)

for name, path in [('local-contraction', HERE / 'local-contraction.nl'),
                   ('nvs01', LIBRARY / 'nvs01.nl'), ('nvs02', LIBRARY / 'nvs02.nl'),
                   ('ex4_1_1', LIBRARY / 'ex4_1_1.nl')]:
    observations = []
    for repeat in range(2):
        observations.append(solve(args.baseline, path, f'{name}.base{repeat}', False))
        observations.append(solve(args.candidate, path, f'{name}.off{repeat}', False))
    assert all(item == observations[0] for item in observations), (name, observations)
    assert not observations[0]['activated'], (name, observations)
    record['offcheck'][name] = observations
    print(name, 'baseline and off match in both repeats', flush=True)
(HERE / 'local-results.json').write_text(json.dumps(record, indent=2) + '\n')
