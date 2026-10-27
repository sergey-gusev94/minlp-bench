import csv
import json
import math
import os
from pathlib import Path
import sys
from discopt.modeling import from_nl

name, out = sys.argv[1:]
model = from_nl(f'/home/sgusev/minlp-bench-data/minlplib/nl/{name}.nl')
r = model.solve(time_limit=300, threads=1, max_nodes=5, deterministic=True)
row = next(x for x in csv.DictReader(open('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv'), delimiter=';') if x['name'] == name)
record = {'instance': name, 'engine': os.environ.get('DISCOPT_NATIVE_LP', 'simplex'), 'status': str(r.status), 'objective': r.objective, 'bound': r.bound, 'nodes': r.node_count, 'route': r.algorithm_route, 'stats': r.solver_stats, 'reference': {'sense': row['objsense'], 'primal': row['primalbound'], 'dual': row['dualbound']}}
Path(out).write_text(json.dumps(record, default=float, indent=2))
print(json.dumps({k: record[k] for k in ['instance', 'engine', 'status', 'objective', 'bound', 'nodes', 'route']}))
