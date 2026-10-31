import json,os,csv
import numpy as np
from discopt.modeling import from_nl
from discopt.validation.feasibility import verify_point
refs={r['name']:r for r in csv.DictReader(open('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv'),delimiter=';')}
records=[]
for name in ['autocorr_bern20-10','autocorr_bern25-06','autocorr_bern30-04']:
 model=from_nl('/home/sgusev/minlp-bench-data/minlplib/nl/'+name+'.nl')
 result=model.solve(time_limit=600,threads=1,deterministic=True,max_nodes=10)
 point=np.concatenate([np.asarray(result.x[v.name]).reshape(-1) for v in model._variables]) if result.x else None
 rec=dict(instance=name,status=result.status,objective=result.objective,bound=result.bound,nodes=result.node_count,activated=(result.solver_stats or {}).get('boolean_exact/activated',0),point_ok=bool(verify_point(model,point).ok) if point is not None else None,stats=result.solver_stats)
 print(json.dumps(rec),flush=True);records.append(rec)
 if rec['activated']:
  assert rec['point_ok'] and rec['status']=='optimal' and abs(float(refs[name]['primalbound'])-rec['objective'])<1e-8
open('/home/sgusev/work/minlp-campaign/discopt-boolean/extra-activations.json','w').write(json.dumps(records,indent=2)+'\n')
