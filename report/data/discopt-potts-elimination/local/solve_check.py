import json, pathlib, sys
import discopt.modeling as dm
name=sys.argv[1]
model=dm.from_nl('/home/sgusev/minlp-bench-data/minlplib/nl/'+name+'.nl')
result=model.solve(time_limit=300,max_nodes=2,threads=1,deterministic=True)
record={'instance':name,'status':result.status,'objective':result.objective,'bound':result.bound,'nodes':result.node_count,'activated':(result.solver_stats or {}).get('potts/activated',0),'route':result.algorithm_route}
pathlib.Path(sys.argv[2]).write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record))
