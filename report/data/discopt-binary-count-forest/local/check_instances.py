import json
import sys
from discopt.modeling import from_nl

names = sys.argv[1:]
for name in names:
    records = []
    for repetition in range(2):
        model = from_nl('/home/sgusev/minlp-bench-data/minlplib/nl/' + name + '.nl')
        result = model.solve(time_limit=300, max_nodes=5, deterministic=True, threads=1)
        record = {'status': result.status, 'objective': result.objective,
                  'bound': result.bound, 'nodes': result.node_count}
        records.append(record)
    print(json.dumps({'instance': name, 'repeated_identically': records[0] == records[1],
                      'records': records}), flush=True)
