"""Independent original mask oracles and exact-option NL activations."""
import json
import os
from pathlib import Path
import re
import subprocess

root = Path(__file__).resolve().parent
binary = '/home/sgusev/build-scip/minlp-campaign-20261027/scip-resource-band/bin/scip'
option = 'presolving/resourceband/enabled=TRUE'
models = json.loads((root/'local-models.json').read_text())
results = {}
total = 0
for name, model in models.items():
    best = None
    bestmask = None
    n = len(model['weights'])
    for mask in range(1 << n):
        total += 1
        resource = sum(w for i,w in enumerate(model['weights']) if mask >> i & 1)
        if resource > model['capacity']:
            continue
        value = resource*resource - 2*model['center']*resource + model['constant']
        value += sum(fee for i,fee in enumerate(model['fees']) if mask >> i & 1)
        if best is None or (value, mask) < (best,bestmask):
            best,bestmask = value,mask
    assert best == model['expected_exact'] and bestmask == model['expected_mask']
    settings = root/'reviewer-sol-public.set'
    key,value = option.split('=')
    settings.write_text(f'{key} = {value}\nlp/threads = 1\nparallel/maxnthreads = 1\nlimits/nodes = 1\nlimits/time = 1000\n')
    process = subprocess.run([binary, '-s', str(settings), '-c', f'read {root/(name+".nl")}',
                              '-c', 'optimize', '-c', 'quit'], text=True, capture_output=True, check=True,
                             env=dict(os.environ, OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1', BLIS_NUM_THREADS='1'))
    (root/f'reviewer-sol-{name}.log').write_text(process.stdout+process.stderr)
    assert 'ERROR:' not in process.stdout+process.stderr
    assert 'resourceband: exact assignment cost' in process.stdout
    assert '[optimal solution found]' in process.stdout
    objective = float(re.search(r'^Primal Bound\s*:\s*(\S+)', process.stdout, re.M)[1])
    bound = float(re.search(r'^Dual Bound\s*:\s*(\S+)', process.stdout, re.M)[1])
    assert objective == bound == best
    results[name] = dict(optimum=best, mask=bestmask)
off = json.loads((root/'local-results.json').read_text())['offcheck']
assert len(off) == 4
for observations in off.values():
    assert len(observations) == 4
    assert all(row == observations[0] for row in observations)
    assert not observations[0]['activated']
print(json.dumps(dict(cand_opts=option, original_masks=total, activations=results, stored_off_records_equal=16),sort_keys=True))
