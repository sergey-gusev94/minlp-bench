import json
import logging
import os
import sys
from pathlib import Path

from discopt.modeling import from_nl
import discopt.solver as solver

root = Path('/home/sgusev/work/minlp-campaign/lp-unused-prework')
instances = [root / 'lp-target.nl']
if len(sys.argv) == 1:
    instances += [Path('/home/sgusev/minlp-bench-data/minlplib/nl') / f'{n}.nl'
                  for n in ('nvs01', 'nvs02', 'ex4_1_1')]
counts = {'qubo_gate': 0, 'trivial_gate': 0}
for name, key in [('_qubo_primal_enabled', 'qubo_gate'), ('_trivial_primal_enabled', 'trivial_gate')]:
    old = getattr(solver, name)
    def record(*args, _old=old, _key=key, **kwargs):
        counts[_key] += 1
        return _old(*args, **kwargs)
    setattr(solver, name, record)
records = []
for path in instances:
    before = counts.copy()
    result = from_nl(str(path)).solve(time_limit=600, max_nodes=20, deterministic=True, threads=1)
    records.append({'instance': path.stem, 'status': result.status, 'objective': result.objective,
                    'bound': result.bound, 'nodes': result.node_count,
                    'route': result.algorithm_route,
                    'seed_gate_calls': {k: counts[k]-before[k] for k in counts}})
print(json.dumps(records, allow_nan=False))
