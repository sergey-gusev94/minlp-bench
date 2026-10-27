import json,sys
from pathlib import Path
from discopt.modeling import from_nl
names=sys.argv[1:] or ['nvs02','nvs03','nvs09','ex2_1_1']
rows=[]
for name in names:
    for repetition in range(2):
        model=from_nl('/home/sgusev/minlp-bench-data/minlplib/nl/'+name+'.nl')
        r=model.solve(time_limit=600,deterministic=True,max_nodes=3,threads=1)
        rows.append({'instance':name,'repetition':repetition,'status':r.status,'objective':r.objective,'bound':r.bound,'nodes':r.node_count,'wall_time':r.wall_time,'route':r.algorithm_route,'activation':(r.solver_stats or {}).get('diagonal_attainment/variables')})
print(json.dumps({'origin':__import__('discopt').__file__,'rows':rows},indent=2))
