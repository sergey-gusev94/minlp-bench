"""Deterministic protocol checks; source selection is fixed before comparisons."""
import csv
import json
import os
from pathlib import Path
import subprocess
import sys

ROOT=Path('/home/sgusev/work/minlp-campaign/discopt-boolean')
BASE=Path('/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python')
WORK=Path('/home/sgusev/worktrees/minlp-discopt-boolean')
NL=Path('/home/sgusev/minlp-bench-data/minlplib/nl')
CODE='''import json,sys
from discopt.modeling import from_nl
from discopt.validation.feasibility import verify_point
import numpy as np
m=from_nl(sys.argv[1])
r=m.solve(time_limit=600,threads=1,deterministic=True,max_nodes=10)
point=np.concatenate([np.asarray(r.x[v.name]).reshape(-1) for v in m._variables]) if r.x else None
print("CHECK_RECORD="+json.dumps(dict(status=r.status,objective=r.objective,bound=r.bound,nodes=r.node_count,activated=(r.solver_stats or {}).get("boolean_exact/activated",0),valid=r.bound_valid,certified=r.gap_certified,point_ok=(bool(verify_point(m,point).ok) if point is not None else None))))
'''
common=dict(os.environ)
common.update(DISCOPT_DETERMINISTIC='1',DISCOPT_MILP_CONCURRENT_CROSS='0',OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1')
records=[]
# Four problem structures; none uses timing as an observable comparison.
names=['autocorr_bern20-03','autocorr_bern20-05','autocorr_bern25-03','nvs03']
for name in names:
 for mode in ['baseline','baseline-repeat','off','off-repeat','on']:
  env=dict(common)
  env['DISCOPT_BOOLEAN_EXACT']='1' if mode=='on' else '0'
  args=[str(BASE)]
  if mode.startswith('baseline'):
   env.pop('PYTHONPATH',None)
   args+=['-I']
  else:
   env['PYTHONPATH']=str(WORK/'python')
  p=subprocess.run(args+['-c',CODE,str(NL/(name+'.nl'))],env=env,text=True,capture_output=True,timeout=120)
  (ROOT/(name+'.'+mode+'.log')).write_text(p.stdout+p.stderr)
  if p.returncode:
   raise RuntimeError((name,mode,p.returncode,p.stderr))
  record=json.loads(next(line.removeprefix('CHECK_RECORD=') for line in p.stdout.splitlines() if line.startswith('CHECK_RECORD=')))
  records.append(dict(instance=name,mode=mode,**record))
  print(name,mode,record,flush=True)
for name in names:
 group=[r for r in records if r['instance']==name and r['mode']!='on']
 expected=tuple(group[0][k] for k in ['status','objective','bound','nodes'])
 assert all(tuple(r[k] for k in ['status','objective','bound','nodes'])==expected for r in group),group
 assert all(r['point_ok'] is not False for r in group),group
 if name.startswith('autocorr'):
  on=next(r for r in records if r['instance']==name and r['mode']=='on')
  assert on['activated']==1 and on['point_ok'] and on['certified'],on
references={r['name']:r for r in csv.DictReader(open(NL.parent/'instancedata.csv'),delimiter=';')}
for r in records:
 if r['mode']=='on' and r['activated']:
  ref=references[r['instance']]
  assert abs(r['objective']-float(ref['primalbound']))<1e-8,(r,ref['primalbound'])
(ROOT/'local-checks.json').write_text(json.dumps(records,indent=2)+'\n')
print('All deterministic off-checks and exact-switch activations passed.')
