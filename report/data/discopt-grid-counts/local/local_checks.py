"""Protocol local activation and deterministic off-checks for grid-counts."""
import json
import os
from pathlib import Path
import subprocess
import sys

PYTHON = Path('/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python')
WORKTREE = Path('/home/sgusev/worktrees/minlp-discopt-grid-counts')
HERE = Path(__file__).parent
WORKER = '''
import json, os, sys
from discopt.modeling.core import from_nl
m=from_nl('/home/sgusev/minlp-bench-data/minlplib/nl/'+sys.argv[1]+'.nl')
r=m.solve(time_limit=600,threads=1,deterministic=True,max_nodes=1)
print('MINLP_CHECK='+json.dumps(dict(name=sys.argv[1],status=r.status,objective=r.objective,bound=r.bound,nodes=r.node_count,route=r.algorithm_route,stats=r.solver_stats),sort_keys=True))
'''

def run(name, arm, enabled=False):
    env = dict(os.environ)
    env.update(OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',DISCOPT_MILP_CONCURRENT_CROSS='0',DISCOPT_DETERMINISTIC='1')
    env.pop('DISCOPT_GRID_COUNTS',None)
    env.pop('PYTHONPATH',None)
    if enabled:
        env['DISCOPT_GRID_COUNTS']='1'
    if arm == 'candidate':
        env['PYTHONPATH']=str(WORKTREE/'python')
    cmd=[str(PYTHON)] + (['-I'] if arm=='baseline' else []) + ['-c',WORKER,name]
    result=subprocess.run(cmd,env=env,capture_output=True,text=True,timeout=180)
    output = result.stdout + result.stderr
    (HERE/f'{name}.{arm}.{len(list(HERE.glob(name+"."+arm+".*.log")))}.log').write_text(output)
    if result.returncode:
        raise RuntimeError(f'{name} {arm} exit {result.returncode}: {output[-2000:]}')
    return json.loads(next(line.split('=',1)[1] for line in result.stdout.splitlines() if line.startswith('MINLP_CHECK=')))

if sys.argv[1]=='activation':
    records=[run(f'graphpart_clique-{n}','candidate',True) for n in (20,30,40,50,60,70)]
    for rec in records:
        assert rec['status']=='optimal' and rec['objective']==rec['bound'] and rec['nodes']==0
        assert rec['stats']['grid_counts/solved']==1
    (HERE/'activation.json').write_text(json.dumps(records,indent=2)+'\n')
    print(json.dumps(records,indent=2))
else:
    names=['nvs03','nvs04','ex3_1_1','graphpart_clique-20']
    records=[]
    fields=['status','objective','bound','nodes']
    for name in names:
        arms={arm:[run(name,arm) for _ in range(2)] for arm in ('baseline','candidate')}
        keys=[{field:r[field] for field in fields} for rows in arms.values() for r in rows]
        same=all(k==keys[0] for k in keys)
        records.append(dict(name=name,identical=same,arms=arms))
        print(name,same,keys,flush=True)
        (HERE/'offcheck.json').write_text(json.dumps(records,indent=2)+'\n')
    assert all(r['identical'] for r in records)
