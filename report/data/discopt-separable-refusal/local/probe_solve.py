import json,logging,sys
import numpy as np
import discopt.modeling as dm
from discopt._relax import separable_refusal as ref
m=dm.Model()
x=[m.integer('x'+str(i),lb=-1,ub=1) for i in range(64)]
if sys.argv[1]=='negative_square':expr=-sum(x)**2
elif sys.argv[1]=='product':expr=sum(x[:32])*sum(x[32:])
elif sys.argv[1]=='sum_product':expr=(sum(x)+1)*(sum(((-1)**i)*v for i,v in enumerate(x))+2)
else:expr=sum(x)**2
m.minimize(expr)
calls=[]; original=ref.futile_separable_expansion
def spy(term,model,**kw):
 answer=original(term,model,**kw);calls.append(bool(answer));return answer
ref.futile_separable_expansion=spy
r=m.solve(time_limit=600,threads=1,deterministic=True,max_nodes=2)
print(json.dumps(dict(status=r.status,objective=r.objective,bound=r.bound,nodes=r.node_count,calls=len(calls),refusals=sum(calls),stats=r.solver_stats)))
