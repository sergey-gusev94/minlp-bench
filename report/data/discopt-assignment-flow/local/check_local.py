"""Targeted NL activations and repeated protocol off-checks; no timing claims."""
import csv
import itertools
import json
import os
from pathlib import Path
import subprocess
import sys

ROOT=Path(__file__).parent
PYTHON=Path('/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python')
WORKTREE=Path('/home/sgusev/worktrees/minlp-discopt-assignment-flow')
NL=Path('/home/sgusev/minlp-bench-data/minlplib/nl')
ENV=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',DISCOPT_DETERMINISTIC='1',DISCOPT_MILP_CONCURRENT_CROSS='0')
WORKER='''
import json,sys,numpy as np
from discopt.modeling import from_nl
from discopt.validation.feasibility import verify_point
m=from_nl(sys.argv[1]);r=m.solve(time_limit=600,threads=1,deterministic=True,max_nodes=1)
p=None if r.x is None else np.array([float(r.x[v.name]) for v in m._variables])
print('RESULT='+json.dumps(dict(name=sys.argv[1],status=r.status,objective=r.objective,bound=r.bound,nodes=r.node_count,activated=(r.solver_stats or {}).get('assignment_flow/solved',0),point_ok=None if p is None else bool(verify_point(m,p).ok),stats=r.solver_stats)))
'''

def run(path,mode):
 env=dict(ENV);env.pop('PYTHONPATH',None);env.pop('DISCOPT_ASSIGNMENT_FLOW',None)
 if mode!='baseline':env['PYTHONPATH']=str(WORKTREE/'python')
 if mode=='on':env['DISCOPT_ASSIGNMENT_FLOW']='1'
 cmd=[str(PYTHON)]+(['-I'] if mode=='baseline' else [])+['-c',WORKER,str(path)]
 out=subprocess.run(cmd,env=env,text=True,capture_output=True,timeout=180)
 (ROOT/(path.stem+'.'+mode+'.log')).write_text(out.stdout+out.stderr)
 if out.returncode:raise RuntimeError((path,mode,out.returncode,out.stderr[-1500:]))
 return json.loads(next(line[7:] for line in out.stdout.splitlines() if line.startswith('RESULT=')))

if sys.argv[1]=='activation':
 sys.path.insert(0,str(WORKTREE/'python/tests'))
 from test_assignment_flow import model_for,enumeration
 cases=[
  ([{0:3,1:-5},{0:-8,2:7},{1:4,2:-3},{0:2,1:-1,2:-2}],[2,4,3]),
  ([{0:-1},{0:4,1:-2},{0:7,1:1,2:-8}],[2,0,0]),
  ([{0:(i*17)%31-14,1:(i*7)%23-11,2:(i*13)%37-18} for i in range(9)],[3,5,2]),
 ]
 records=[]
 for i,(costs,b) in enumerate(cases):
  model,_=model_for(costs,b);path=ROOT/f'assignment-target-{i+1}.nl';model.to_nl(str(path))
  record=run(path,'on');record['independent_optimum']=enumeration(costs,b)
  assert record['activated']==1 and record['status']=='optimal' and record['nodes']==0 and record['point_ok']
  assert record['objective']==record['bound']==record['independent_optimum']
  records.append(record)
 (ROOT/'activation.json').write_text(json.dumps(records,indent=2)+'\n');print(json.dumps(records,indent=2))
else:
 records=[]
 for name in ['nvs03','nvs04','ex3_1_1','graphpart_clique-20']:
  modes={mode:[run(NL/(name+'.nl'),mode) for _ in range(2)] for mode in ['baseline','off']}
  fields=['status','objective','bound','nodes'];keys=[{k:r[k] for k in fields} for rows in modes.values() for r in rows]
  identical=all(k==keys[0] for k in keys)
  assert identical
  records.append(dict(instance=name,identical=identical,records=modes));print(name,keys,flush=True)
  (ROOT/'offcheck.json').write_text(json.dumps(records,indent=2)+'\n')
