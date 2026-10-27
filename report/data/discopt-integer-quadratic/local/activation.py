import json
import os
from discopt.modeling import from_nl

for name in ['nvs18','nvs23','nvs24']:
    model=from_nl('/home/sgusev/minlp-bench-data/minlplib/nl/'+name+'.nl')
    result=model.solve(time_limit=60,threads=1)
    assert result.status=='optimal' and result.bound_valid and result.gap_certified
    assert result.algorithm_route=='integer-quadratic'
    assert result.solver_stats['integer_quadratic/closed']==1
    print(json.dumps({'instance':name,'cand_opts':'DISCOPT_INTEGER_QUADRATIC=1',
          'status':result.status,'objective':result.objective,'bound':result.bound,
          'nodes':result.node_count,'bound_valid':result.bound_valid,
          'bound_source':result.bound_source,'gap_certified':result.gap_certified,
          'route':result.algorithm_route,'termination':result.termination,
          'stats':result.solver_stats,'point':{k:float(v) for k,v in result.x.items()}}))
