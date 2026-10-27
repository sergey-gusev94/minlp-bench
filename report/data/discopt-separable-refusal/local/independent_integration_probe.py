import json,os,subprocess
from pathlib import Path
root=Path('/home/sgusev/work/minlp-campaign/separable-refusal')
python='/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python'
code='''import json,os,sys
import numpy as np
import discopt.modeling as dm
from discopt.validation.feasibility import verify_point
name=sys.argv[1]
if name=='nvs03':m=dm.from_nl('/home/sgusev/minlp-bench-data/minlplib/nl/nvs03.nl')
else:
 n=int(name);m=dm.Model('review');x=[m.integer('x'+str(i),lb=-1,ub=1) for i in range(n)];m.minimize(-sum(x)**2)
calls=[]
if os.environ['DISCOPT_SEPARABLE_REFUSAL']=='1':
 import discopt._relax.separable_refusal as ref
 f=ref.futile_separable_expansion
 def checked(*a,**kw):
  answer=f(*a,**kw);calls.append(answer);return answer
 ref.futile_separable_expansion=checked
r=m.solve(time_limit=600,threads=1,deterministic=True,max_nodes=5)
p=np.concatenate([np.asarray(r.x[v.name]).reshape(-1) for v in m._variables])
print('REC='+json.dumps(dict(status=r.status,objective=r.objective,bound=r.bound,nodes=r.node_count,refusals=sum(calls),point_ok=bool(verify_point(m,p).ok))))
'''
records=[]
for name in ['nvs03','64']:
 for mode in ['base1','base2','off1','off2','on']:
  env={**os.environ,'OMP_NUM_THREADS':'1','OPENBLAS_NUM_THREADS':'1','DISCOPT_MILP_CONCURRENT_CROSS':'0','DISCOPT_DETERMINISTIC':'1','DISCOPT_SEPARABLE_REFUSAL':'1' if mode=='on' else '0'}
  args=[python]
  if mode.startswith('base'):
   env.pop('PYTHONPATH',None);args+=['-I']
  else:env['PYTHONPATH']='/home/sgusev/worktrees/minlp-separable-refusal/python'
  p=subprocess.run(args+['-c',code,name],env=env,capture_output=True,text=True,timeout=120)
  assert p.returncode==0,(name,mode,p.stderr)
  r=json.loads(next(s[4:] for s in p.stdout.splitlines() if s.startswith('REC=')))
  assert r['point_ok'],r
  records.append(dict(instance=name,mode=mode,**r))
 group=[r for r in records if r['instance']==name]
 assert len({tuple(r[k] for k in ['status','objective','bound','nodes']) for r in group})==1,group
 if name=='64':assert group[-1]['refusals']>0 and group[-1]['objective']==-4096
root.joinpath('independent_integration_probe.json').write_text(json.dumps(records,indent=2)+'\n')
print('Independent integration:',len(records),'solves; both repeated baseline/off families and enabled results identical; original points verified.')
