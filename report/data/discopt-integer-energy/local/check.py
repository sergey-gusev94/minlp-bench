import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path('/home/sgusev/work/minlp-campaign/integer-energy/discopt')
PYTHON = '/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python'
SOURCE = '/home/sgusev/worktrees/minlp-discopt-integer-energy/python'
NL = '/home/sgusev/minlp-bench-data/minlplib/nl/'
WORKER = '''
import json, sys
if sys.argv[1] != "baseline": sys.path.insert(0, sys.argv[1])
from discopt.modeling import from_nl
model=from_nl(sys.argv[2])
result=model.solve(time_limit=300, threads=1, deterministic=(sys.argv[3] == "off"), max_nodes=20)
print(json.dumps({"status":result.status,"objective":result.objective,"bound":result.bound,"nodes":result.node_count,"gap_certified":result.gap_certified,"route":result.algorithm_route,"stats":result.solver_stats},default=str))
'''

def run(name, source, switch, mode):
    env = {k: v for k, v in os.environ.items() if not k.startswith('DISCOPT_')}
    env.update(DISCOPT_INTEGER_ENERGY=str(switch), DISCOPT_MILP_CONCURRENT_CROSS='0', OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1')
    if mode == 'off': env['DISCOPT_DETERMINISTIC'] = '1'
    p = subprocess.run([PYTHON, '-I', '-c', WORKER, source, NL + name + '.nl', mode], env=env, cwd='/tmp', text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=350)
    (ROOT / (name + '-' + ('base' if source == 'baseline' else 'cand') + '-' + mode + '.log')).write_text(p.stdout + p.stderr)
    p.check_returncode()
    result=json.loads(p.stdout.strip().splitlines()[-1])
    print(name, source == 'baseline', switch, result['status'], result['objective'], result['bound'], result['nodes'], flush=True)
    return result

records={'activation':{}, 'off':{}}
for name in ['ball_mk3_10','ball_mk3_20','ball_mk3_30','ball_mk4_05','ball_mk4_10','ball_mk4_15']:
    rec=run(name,SOURCE,1,'on')
    assert rec['status']=='infeasible' and rec['objective'] is None and rec['bound'] is None and rec['nodes']==0
    assert rec['route']=='presolve: infeasibility proved by exact integer energy'
    assert 'integer_energy_lower' in rec['stats']
    records['activation'][name]=rec
for name in ['alan','nvs03','prob03']:
    cases=[run(name,source,0,'off') for source in ['baseline','baseline',SOURCE,SOURCE]]
    required=lambda r: tuple(r[k] for k in ('status','objective','bound','nodes'))
    assert len({required(r) for r in cases})==1, cases
    records['off'][name]=cases
(ROOT/'local-checks.json').write_text(json.dumps(records,indent=2)+'\n')
print('all target activations and repeated off-checks passed')
