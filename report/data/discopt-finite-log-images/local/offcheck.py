import json
import sys
from discopt.modeling import from_nl
name = sys.argv[1]
m = from_nl('/home/sgusev/minlp-bench-data/minlplib/nl/' + name + '.nl')
r = m.solve(time_limit=600, max_nodes=20, threads=1, deterministic=True)
print(json.dumps({'instance':name,'status':r.status,'objective':r.objective,'bound':r.bound,'nodes':r.node_count},sort_keys=True))
