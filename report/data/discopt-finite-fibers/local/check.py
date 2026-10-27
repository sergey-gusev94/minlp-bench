import json
import os
import sys
from pathlib import Path
from discopt.modeling import from_nl
name, output, nodes = sys.argv[1:]
m = from_nl('/home/sgusev/minlp-bench-data/minlplib/nl/' + name + '.nl')
r = m.solve(time_limit=600, threads=1, deterministic=True, max_nodes=int(nodes))
Path(output).write_text(json.dumps({'name': name, 'status': str(r.status), 'objective': r.objective, 'bound': r.bound, 'nodes': r.node_count, 'route': r.algorithm_route, 'feature': (r.solver_stats or {}).get('finite_fibers/activated')}))
