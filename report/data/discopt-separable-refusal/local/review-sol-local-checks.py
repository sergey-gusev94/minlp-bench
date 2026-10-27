"""Frozen-baseline/off comparisons and exact-option whole-solve activation."""
import json,os
from pathlib import Path
import subprocess
root=Path('/home/sgusev/work/minlp-campaign/separable-refusal/review-sol-local')
python='/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python'
work='/home/sgusev/worktrees/minlp-separable-refusal'
code='''import json,os,sys
import numpy as np
import discopt.modeling as dm
from discopt.validation.feasibility import verify_point
name=sys.argv[1]
if name.startswith('synthetic'):
 n=80 if name=='synthetic80' else64
 m=dm.Model(name);x=[m.integer('x'+str(i),lb=-1,ub=1) for i in range(n)]
 expr=-sum(x)**2
 if name=='synthetic64half':expr=expr/2
 m.minimize(expr)
else:m=dm.from_nl('/home/sgusev/minlp-bench-data/minlplib/nl/'+name+'.nl')
calls=[]
if os.environ.get('DISCOPT_SEPARABLE_REFUSAL')=='1':
 from discopt._relax import separable_refusal as guard
 original=guard.futile_separable_expansion
 def spy(*a,**kw):
  result=original(*a,**kw);calls.append(result);return result
 guard.futile_separable_expansion=spy
r=m.solve(time_limit=600,threads=1,deterministic=True,max_nodes=5)
point=np.concatenate([np.asarray(r.x[v.name]).reshape(-1) for v in m._variables]) if r.x else None
print('CHECK_RECORD='+json.dumps(dict(status=r.status,objective=r.objective,bound=r.bound,nodes=r.node_count,point_ok=bool(verify_point(m,point).ok) if point is not None else None,calls=len(calls),refusals=sum(calls))))
'''.replace('else64','else 64')
common=dict(os.environ)
common.update(DISCOPT_DETERMINISTIC='1',DISCOPT_MILP_CONCURRENT_CROSS='0',OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1')
records=[]
for name in ['nvs03','nvs08','autocorr_bern20-03','synthetic64']:
 for mode in ['baseline','baseline-repeat','off','off-repeat','on']:
  env=dict(common,DISCOPT_SEPARABLE_REFUSAL='1' if mode=='on' else '0')
  args=[python]
  if mode.startswith('baseline'):
   env.pop('PYTHONPATH',None);args+=['-I']
  else:env['PYTHONPATH']=work+'/python'
  p=subprocess.run(args+['-c',code,name],env=env,text=True,capture_output=True,timeout=120)
  (root/(name+'.'+mode+'.log')).write_text(p.stdout+p.stderr)
  if p.returncode:raise RuntimeError((name,mode,p.stderr))
  record=json.loads(next(s[len('CHECK_RECORD='):] for s in p.stdout.splitlines() if s.startswith('CHECK_RECORD=')))
  records.append(dict(instance=name,mode=mode,**record));print(name,mode,record,flush=True)
for name in ['synthetic80','synthetic64half']:
 env=dict(common,DISCOPT_SEPARABLE_REFUSAL='1',PYTHONPATH=work+'/python')
 p=subprocess.run([python,'-c',code,name],env=env,text=True,capture_output=True,timeout=120)
 (root/(name+'.on.log')).write_text(p.stdout+p.stderr)
 if p.returncode:raise RuntimeError((name,p.stderr))
 record=json.loads(next(s[len('CHECK_RECORD='):] for s in p.stdout.splitlines() if s.startswith('CHECK_RECORD=')))
 records.append(dict(instance=name,mode='on',**record));print(name,'on',record,flush=True)
for name in ['nvs03','nvs08','autocorr_bern20-03','synthetic64']:
 group=[r for r in records if r['instance']==name and r['mode']!='on']
 expected=tuple(group[0][k] for k in ['status','objective','bound','nodes'])
 assert all(tuple(r[k] for k in ['status','objective','bound','nodes'])==expected for r in group),group
for record in records:
 assert record['point_ok'] is not False,record
 if record['instance'].startswith('synthetic') and record['mode']=='on':
  assert record['refusals']>0,record
  expected=-6400 if record['instance']=='synthetic80' else -2048 if record['instance']=='synthetic64half' else -4096
  assert record['status']=='optimal' and abs(record['objective']-expected)<1e-8,record
(root/'local-checks.json').write_text(json.dumps(records,indent=2)+'\n')
print('All repeated baseline/off checks and exact-switch target activations passed.')
