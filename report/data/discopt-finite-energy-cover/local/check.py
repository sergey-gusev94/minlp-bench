import json
import os
import subprocess
from pathlib import Path

ROOT = Path('/home/sgusev/work/minlp-campaign/finite-energy-cover/discopt')
PYTHON = '/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python'
SOURCE = '/home/sgusev/worktrees/minlp-discopt-low-energy-network/python'
NL = Path('/home/sgusev/minlp-bench-data/minlplib/nl')
WORKER = '''
import json, sys
if sys.argv[1] != 'baseline':sys.path.insert(0,sys.argv[1])
from discopt.modeling import from_nl
m=from_nl(sys.argv[2])
r=m.solve(time_limit=300,threads=1,deterministic=sys.argv[3]=='off',max_nodes=20)
print(json.dumps({k:getattr(r,k) for k in ('status','objective','bound','node_count','gap_certified','algorithm_route','solver_stats','bound_source')},default=str))
'''

def run(path, source, enabled, mode, number):
    env={k:v for k,v in os.environ.items() if not k.startswith('DISCOPT_')}
    env.update(DISCOPT_FINITE_ENERGY_COVER=str(int(enabled)),DISCOPT_MILP_CONCURRENT_CROSS='0',OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1')
    if mode=='off':env['DISCOPT_DETERMINISTIC']='1'
    proc=subprocess.run([PYTHON,'-I','-c',WORKER,source,str(path),mode],cwd='/tmp',env=env,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=350)
    (ROOT/(path.stem+'-'+('base' if source=='baseline' else 'cand')+'-'+str(number)+'.log')).write_text(proc.stdout+proc.stderr)
    proc.check_returncode()
    result=json.loads(proc.stdout.strip().splitlines()[-1])
    print(path.stem, source=='baseline', enabled,result['status'],result['objective'],result['bound'],result['node_count'],result['algorithm_route'],flush=True)
    return result

records={'activation':{},'off':{}}
for name,expected in [('separable-2',-9),('separable-12',-529),('signed-triangle',-3),('ball_mk2_10',0),('ball_mk2_30',0),('midpoint-12',0),('midpoint-24',0)]:
    path=NL/(name+'.nl') if name.startswith('ball_') else ROOT/'models'/(name+'.nl')
    rec=run(path,SOURCE,True,'on',0)
    assert rec['status']=='optimal' and rec['objective']==rec['bound']==expected and rec['node_count']==0
    assert rec['bound_source']=='exact_search' and rec['algorithm_route'].startswith('exact finite energy cover:')
    records['activation'][name]=rec
for name in ['alan','nvs03','prob03']:
    cases=[run(NL/(name+'.nl'),source,False,'off',i) for i,source in enumerate(['baseline','baseline',SOURCE,SOURCE])]
    required=lambda rec:tuple(rec[k] for k in ['status','objective','bound','node_count'])
    assert len({required(rec) for rec in cases})==1,cases
    records['off'][name]=cases
(ROOT/'local-checks.json').write_text(json.dumps(records,indent=2)+'\n')
print('all source-NL activations and repeated off-checks passed')
