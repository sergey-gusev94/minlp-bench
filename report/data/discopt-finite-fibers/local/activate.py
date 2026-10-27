"""Check public activation under the exact planned candidate option."""
import json
import os
from pathlib import Path

from discopt.modeling import from_nl

assert os.environ.get('DISCOPT_FINITE_FIBERS') == '1'
root = Path(__file__).parent
records = []
for name in ['nvs03', 'nvs04', 'nvs10', 'nvs11', 'nvs12', 'nvs15', 'nvs16', 'gear', 'gear2', 'gear3']:
    model = from_nl('/home/sgusev/minlp-bench-data/minlplib/nl/' + name + '.nl')
    result = model.solve(time_limit=60, threads=1)
    record = {'name': name, 'status': result.status, 'objective': result.objective,
              'bound': result.bound, 'nodes': result.node_count, 'route': result.algorithm_route,
              'source': result.bound_source, 'stats': result.solver_stats}
    assert (result.solver_stats or {}).get('finite_fibers/activated') == 1, record
    assert result.status == 'optimal' and result.bound_valid and result.gap_certified, record
    assert result.node_count == 0, record
    records.append(record)
(root / 'activation.json').write_text(json.dumps(records, indent=2) + '\n')
print('All ten public target activations passed; no timing claim.')
