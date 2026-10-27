import json
import os
import subprocess
from pathlib import Path

ROOT = Path(__file__).parent
PYTHON = '/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python'
CAND = '/home/sgusev/worktrees/minlp-discopt-finite-fibers/python'
results = {}
for name in ['nvs03', 'nvs04', 'gear']:
    for build in ['base', 'cand']:
        for repeat in range(2):
            target = ROOT / f'off-{name}-{build}-{repeat}.json'
            env = dict(os.environ)
            env.pop('DISCOPT_FINITE_FIBERS', None)
            env.pop('PYTHONPATH', None)
            env['DISCOPT_MILP_CONCURRENT_CROSS'] = '0'
            if build == 'cand':
                env['PYTHONPATH'] = CAND
            subprocess.run([PYTHON, str(ROOT/'check.py'), name, str(target), '3'],
                           env=env, check=True, timeout=180, stdout=subprocess.DEVNULL,
                           stderr=subprocess.PIPE)
            results.setdefault(name, []).append(json.loads(target.read_text()))
    keys = ['status', 'objective', 'bound', 'nodes']
    reference = [results[name][0][k] for k in keys]
    assert all([r[k] for k in keys] == reference for r in results[name]), results[name]
    print(name, 'identical repeated off-check', flush=True)
(ROOT/'off-summary.json').write_text(json.dumps(results, indent=2))
