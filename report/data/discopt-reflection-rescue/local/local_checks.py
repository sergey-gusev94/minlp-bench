"""Finite actual-NL activation and deterministic four-process OFF records."""

import argparse
import json
import os
from pathlib import Path

import discopt.modeling as dm
import discopt.solver as solver

EVIDENCE = Path('/home/sgusev/work/minlp-campaign/reflection-rescue/discopt')
NLDIR = Path('/home/sgusev/minlp-bench-data/minlplib/nl')
parser = argparse.ArgumentParser()
parser.add_argument('--label', required=True)
parser.add_argument('--source', choices=['baseline', 'candidate'], required=True)
parser.add_argument('--on', action='store_true')
args = parser.parse_args()
candidate = args.source == 'candidate'
assert ('minlp-discopt-reflection-rescue' in solver.__file__) == candidate
assert ('DISCOPT_REFLECTION_RESCUE' in Path(solver.__file__).read_text()) == candidate
assert os.environ.get('DISCOPT_REFLECTION_RESCUE', '0') == ('1' if args.on else '0')
assert os.environ.get('DISCOPT_DETERMINISTIC') == '1'
assert os.environ.get('DISCOPT_MILP_CONCURRENT_CROSS') == '0'

names = ['autocorr_bern35-26'] if args.on else ['autocorr_bern20-03', 'nvs01', 'nvs03', 'reflection-cycle-25']
records = []
for name in names:
    path = (EVIDENCE if name == 'reflection-cycle-25' else NLDIR) / (name + '.nl')
    model = dm.from_nl(str(path))
    answer = model.solve(time_limit=600, max_nodes=1, threads=1, deterministic=True)
    record = dict(instance=name, status=answer.status, objective=answer.objective,
                  bound=answer.bound, nodes=answer.node_count, route=answer.algorithm_route,
                  valid=answer.bound_valid, certified=answer.gap_certified)
    if args.on:
        assert answer.objective == answer.bound == -55288
        assert answer.node_count == 0 and answer.solver_stats.get('reflection_rescue/solved') == 1
    records.append(record)
    print(json.dumps(record), flush=True)
assert len(records) == len(names) > 0
(EVIDENCE / (args.label + '.json')).write_text(json.dumps(records, indent=2) + '\n')
print('PASS', len(records), 'completed original-NL records; no timing claim', flush=True)
