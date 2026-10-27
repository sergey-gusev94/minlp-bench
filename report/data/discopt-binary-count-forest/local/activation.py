import json
from pathlib import Path
from discopt.modeling import Model,from_nl
from discopt.modeling.core import SumOverExpression

root=Path('/home/sgusev/work/minlp-campaign/binary-count-forest/discopt')
for n in [32,64]:
    model=Model('count-clique-'+str(n))
    x=[model.binary('x'+str(i)) for i in range(n)]
    model.minimize(SumOverExpression([(i-n//2)*v for i,v in enumerate(x)]
                    +[4*x[i]*x[j] for i in range(n) for j in range(i)]))
    model.to_nl(str(root/f'clique{n}.nl'))
paths=[root/'clique32.nl',root/'clique64.nl',Path('/home/sgusev/minlp-bench-data/minlplib/nl/st_test1.nl')]
for path in paths:
    model=from_nl(str(path))
    result=model.solve(time_limit=60,threads=1)
    assert result.status=='optimal' and result.bound_valid and result.gap_certified
    assert result.algorithm_route=='binary-count-forest'
    assert result.solver_stats['binary_count_forest/closed']==1
    print(json.dumps({'instance':path.stem,'cand_opts':'DISCOPT_BINARY_COUNT_FOREST=1',
        'status':result.status,'objective':result.objective,'bound':result.bound,
        'nodes':result.node_count,'bound_valid':result.bound_valid,'bound_source':result.bound_source,
        'gap_certified':result.gap_certified,'route':result.algorithm_route,
        'termination':result.termination,'stats':result.solver_stats,
        'point':{k:float(v) for k,v in result.x.items()}}),flush=True)
