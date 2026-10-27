import itertools,json,math
import discopt as dm
from discopt.modeling import from_nl
records=[]
for weight,scale in [(3,1.),(4,2.**-60)]:
 m=dm.Model();x=[m.integer('x'+str(i),lb=0,ub=1) for i in range(8)]
 s=sum(x)
 m.minimize(s-weight*dm.log(scale*(s-1.5)))
 path='/home/sgusev/work/minlp-campaign/finite-log/discopt/target-'+str(weight)+'.nl'
 m.to_nl(path)
 m=from_nl(path)
 r=m.solve(time_limit=600,max_nodes=1000,threads=1,deterministic=True)
 expected=min(t-weight*math.log(scale*(t-1.5)) for t in range(2,9))
 row={'source_nl':path,'weight':weight,'scale':scale,'status':r.status,'objective':r.objective,'bound':r.bound,'nodes':r.node_count,'route':r.algorithm_route,'tables':r.solver_stats.get('finite_log_images/tables'),'selectors':r.solver_stats.get('finite_log_images/selectors'),'expected':expected}
 assert r.status=='optimal' and abs(r.objective-expected)<1e-10 and r.bound<=expected+1e-10
 assert row['tables']==1 and row['selectors']==7
 records.append(row)
 print(json.dumps(row),flush=True)
open('/home/sgusev/work/minlp-campaign/finite-log/discopt/activation.json','w').write(json.dumps(records,indent=2)+'\n')
