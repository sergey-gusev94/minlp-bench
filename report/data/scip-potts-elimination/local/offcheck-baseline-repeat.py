"""Complete the previously recorded one-baseline/two-candidate off-check.

Preserves existing logs and JSON; runs just the missing second baseline arm.
"""
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess

out = Path(__file__).parent
baseline = Path('/home/sgusev/build-scip/fix-244-245/release/build/bin/scip')
previous = out / 'offcheck-results.json'
archive = out / 'offcheck-results-1base-2candidate.json'
if archive.exists():
    raise SystemExit('Historical JSON archive already exists; refusing to replace evidence')
archive.write_bytes(previous.read_bytes())
expected_settings = 'lp/threads = 1\nparallel/maxnthreads = 1\nlimits/time = 600\nlimits/nodes = 1000\n'
assert (out / 'off.set').read_text() == expected_settings
rows = json.loads(previous.read_text())


def parse(output):
    def field(key):
        match = re.search(r'^\s*' + key + r'\s*:\s*([^\n]+)', output, re.M)
        assert match, key
        return match.group(1)
    section = output.split('LP                 :', 1)[1].split('NLP relaxation', 1)[0]
    counts = [[label, int(values.split()[1]), int(values.split()[2])]
              for label, values in re.findall(
                  r'^\s*(primal LP|dual LP|lex dual LP|barrier LP|resolve instable|diving/probing LP|strong branching|conflict analysis)\s*:\s*([^\n]+)',
                  section, re.M)]
    return {'status': field('SCIP Status'), 'objective': float(field('Primal Bound').split()[0]),
            'bound': float(field('Dual Bound').split()[0]), 'nodes': field('Solving Nodes'), 'lp': counts}


results = []
for row in rows:
    name = row['name']
    target = out / f'{name}.base-2.log'
    if target.exists():
        raise SystemExit(f'Refusing to replace {target}')
    source = Path('/home/sgusev/minlp-bench-data/minlplib/nl') / (name + '.nl')
    run = subprocess.run([str(baseline), '-s', str(out / 'off.set'), '-c', 'read ' + str(source),
                          '-c', 'optimize', '-c', 'display statistics', '-c', 'quit'],
                         capture_output=True, text=True, timeout=90,
                         env={**os.environ, **{key: '1' for key in
                             ['OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS', 'BLIS_NUM_THREADS']}})
    target.write_text(run.stdout + run.stderr)
    assert run.returncode == 0, name
    expected = {key: row[key] for key in ['status', 'objective', 'bound', 'nodes', 'lp']}
    files = [out / f'{name}.{arm}.log' for arm in ['base', 'base-2', 'candidate-1', 'candidate-2']]
    for log in files:
        assert parse(log.read_text()) == expected, (name, log, parse(log.read_text()), expected)
    updated = {**row, 'repetitions': {'baseline': 2, 'candidate': 2},
               'logs': [log.name for log in files],
               'log_sha256': {log.name: hashlib.sha256(log.read_bytes()).hexdigest() for log in files}}
    results.append(updated)
    print(name, 'all four runs identical:', expected)
previous.write_text(json.dumps(results, indent=2) + '\n')
print('Confirmed: 2 baseline + 2 candidate repetitions on all four instances; historical evidence preserved')
