import itertools
import json
import os
from pathlib import Path
import re
import subprocess

root = Path(__file__).resolve().parent
binary = '/home/sgusev/build-scip/minlp-campaign-20261027/scip-constrained-counts/bin/scip'
options = 'presolving/constrainedcounts/enabled=TRUE'
env = dict(os.environ, OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1', BLIS_NUM_THREADS='1')
observed = {}
for name in ('bounded', 'budget', 'signed'):
    optimum = None
    for labels in itertools.product(range(3), repeat=9):
        counts = [labels.count(g) for g in range(3)]
        if name == 'bounded' and not 2 <= counts[0] <= 4:
            continue
        if name != 'bounded' and 2*counts[0]+counts[1] > 5:
            continue
        value = -11 + sum(11*g-g*i for i,g in enumerate(labels))
        value += sum(j-i-15-labels[i] if name == 'signed' else (labels[i]+1)*(j-i)**2+1
                     for i in range(9) for j in range(i+1,9) if labels[i] == labels[j])
        optimum = value if optimum is None else min(optimum, value)
    setting = root/'reviewer-sol-public.set'
    key, value = options.split('=')
    setting.write_text(f'{key} = {value}\nlp/threads = 1\nparallel/maxnthreads = 1\nlimits/nodes = 1\nlimits/time = 1000\n')
    result = subprocess.run([binary, '-s', str(setting), '-c', f'read {root/(name+".nl")}', '-c', 'optimize', '-c', 'quit'],
                            text=True, capture_output=True, env=env, check=True)
    (root/f'reviewer-sol-{name}.log').write_text(result.stdout+result.stderr)
    assert 'ERROR:' not in result.stdout+result.stderr
    assert 'constrainedcounts: certified assignment cost' in result.stdout
    assert '[optimal solution found]' in result.stdout
    primal = float(re.search(r'^Primal Bound\s*:\s*(\S+)', result.stdout, re.M)[1])
    dual = float(re.search(r'^Dual Bound\s*:\s*(\S+)', result.stdout, re.M)[1])
    assert primal == dual == optimum
    observed[name] = optimum
setting = root/'reviewer-sol-no-strong-dual.set'
setting.write_text('presolving/constrainedcounts/enabled = TRUE\nmisc/allowstrongdualreds = FALSE\nlp/threads = 1\nparallel/maxnthreads = 1\nlimits/nodes = 1\nlimits/time = 1000\n')
result = subprocess.run([binary, '-s', str(setting), '-c', f'read {root/"bounded.nl"}', '-c', 'optimize', '-c', 'quit'],
                        text=True, capture_output=True, env=env, check=True)
(root/'reviewer-sol-no-strong-dual.log').write_text(result.stdout+result.stderr)
assert 'ERROR:' not in result.stdout+result.stderr
assert 'constrainedcounts: certified assignment cost' not in result.stdout
local = json.loads((root/'local-results.json').read_text())
assert len(local['offcheck']) == 4
for rows in local['offcheck'].values():
    assert len(rows) == 4 and all(row == rows[0] for row in rows) and not rows[0]['activated']
print(json.dumps(dict(cand_opts=options, independent_nl_optima=observed, no_strong_dual_declined=True, recorded_offcheck_equal=True), sort_keys=True))
