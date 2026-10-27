"""Read-only diagnostic hooks around the frozen public solver call.

No measured source is edited. Observer data explains work and state, never a
local speed claim. Two processes differ only in DISCOPT_NATIVE_LP; fixed node
budget and deterministic mode avoid clock-based stopping where possible.
"""
import argparse
import hashlib
import json
import math
import os
from pathlib import Path

import numpy as np
from discopt import _rust
from discopt.modeling import from_nl

parser = argparse.ArgumentParser()
parser.add_argument('name')
parser.add_argument('output')
parser.add_argument('--nodes', type=int, default=1000)
parser.add_argument('--time-limit', type=float, default=300)
parser.add_argument('--ordinary', action='store_true', help='Use ordinary timing policy, as the decision run')
args = parser.parse_args()
output = Path(args.output)
output.parent.mkdir(parents=True, exist_ok=True)


def safe(v):
    if isinstance(v, np.ndarray):
        return v.tolist()
    if isinstance(v, np.generic):
        return v.item()
    if isinstance(v, dict):
        return {k:safe(x) for k,x in v.items()}
    if isinstance(v, (list,tuple)):
        return [safe(x) for x in v]
    return v


def digest(v):
    return hashlib.sha256(np.ascontiguousarray(v).tobytes()).hexdigest()

real = _rust.solve_spatial_tree_py
calls = []


def observe_tree(**kwargs):
    index = len(calls)
    call = {'index': index, 'native_lp': kwargs.get('native_lp','simplex'),
            'kwargs': {k:safe(v) for k,v in kwargs.items()
                       if not isinstance(v,np.ndarray) and not callable(v)},
            'array_hashes': {k:digest(v) for k,v in kwargs.items()
                             if isinstance(v,np.ndarray)},
            'observations': [], 'priced': [], 'primal_hook_calls': 0}
    calls.append(call)
    arrays = {k:v for k,v in kwargs.items() if isinstance(v,np.ndarray)}
    np.savez_compressed(output.with_name(output.stem+f'.call{index}.npz'),**arrays)
    before = kwargs.get('node_observer')

    def observer(record):
        observation = {k:safe(v) for k,v in record.items() if not isinstance(v,np.ndarray)}
        observation['arrays'] = {k:{'size':int(v.size),'sha256':digest(v)}
                                 for k,v in record.items() if isinstance(v,np.ndarray)}
        # Box differences identify a changed branching trajectory independently
        # of wall time. Original columns include all lifted structural columns.
        call['observations'].append(observation)
        if len(call['observations']) <= 4:
            np.savez_compressed(output.with_name(output.stem+f'.call{index}.node{record["id"]}.npz'),
                                **{k:v for k,v in record.items() if isinstance(v,np.ndarray)})
        if before is not None:
            before(record)
    kwargs['node_observer'] = observer
    price = kwargs.get('incumbent_value')
    if price is not None:
        def priced(x,obj):
            result = price(x,obj)
            call['priced'].append({'lp_obj':obj,'value':safe(result),'x_sha256':digest(x)})
            return result
        kwargs['incumbent_value'] = priced
    hook = kwargs.get('primal_hook')
    if hook is not None:
        def primal_hook(x,inc):
            call['primal_hook_calls'] += 1
            return hook(x,inc)
        kwargs['primal_hook'] = primal_hook
    result = real(**kwargs)
    if len(result.get('incumbent_x', [])):
        call['incumbent_x'] = safe(result['incumbent_x'])
    call['result'] = safe(result)
    return result

_rust.solve_spatial_tree_py = observe_tree
model = from_nl(f'/home/sgusev/minlp-bench-data/minlplib/nl/{args.name}.nl')
result = model.solve(time_limit=args.time_limit,max_nodes=args.nodes,deterministic=not args.ordinary,threads=1)
record = {'name':args.name,'environment':{k:os.environ[k] for k in ['DISCOPT_NATIVE_LP','DISCOPT_MILP_CONCURRENT_CROSS','OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'] if k in os.environ},
          'parameters':vars(args),'result':{k:safe(getattr(result,k,None)) for k in ['status','objective','bound','node_count','algorithm_route','solver_stats','gap_certified','root_bound','root_gap','root_time']},'native_calls':calls}
output.write_text(json.dumps(record,indent=2))
print(json.dumps({'name':args.name,'engine':os.environ.get('DISCOPT_NATIVE_LP','simplex'),'result':record['result'],'native_calls':len(calls)}))
