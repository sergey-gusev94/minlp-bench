import argparse
import importlib.util
import itertools
import json
import os
from pathlib import Path

import discopt.modeling as dm
import discopt.solver as solver

ROOT = Path('/home/sgusev/work/minlp-campaign/constrained-counts/discopt')
parser = argparse.ArgumentParser()
parser.add_argument('--prepare', action='store_true')
parser.add_argument('--label', default='check')
parser.add_argument('--source', choices=['baseline','candidate'], default='candidate')
args = parser.parse_args()

if args.prepare:
    spec=importlib.util.spec_from_file_location('entry',ROOT/'entry.py')
    entry=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(entry)
    oracles={}
    for name,n,signed,coupled in [('positive-budget',12,False,True),('signed-budget',8,True,True),('bounded-monge',10,False,False)]:
        model=entry.model(n,signed)
        if not coupled:model._constraints.pop()
        model.to_nl(str(ROOT/f'{name}.nl'))
        best=None;checked=0
        for assignment in itertools.product(range(3), repeat=n):
            counts=[assignment.count(g) for g in range(3)]
            if counts[0]<2 or counts[1]>n//2 or coupled and sum((g+1)*counts[g] for g in range(3))>2*n:continue
            value=sum(-(i+1)*assignment[i] for i in range(n))
            value+=sum((j-i)-(2*n if signed else -(assignment[i]+1)) for i in range(n) for j in range(i+1,n) if assignment[i]==assignment[j])
            checked+=1
            best=value if best is None else min(best,value)
        assert checked>0 and best is not None
        oracles[name]={'optimum':best,'independent_original_assignments':checked}
        print(json.dumps({'name':name,**oracles[name]}),flush=True)
    (ROOT/'oracles.json').write_text(json.dumps(oracles,indent=2)+'\n')
else:
    candidate='minlp-discopt-constrained-counts' in solver.__file__
    assert candidate==(args.source=='candidate'),solver.__file__
    assert ('DISCOPT_CONSTRAINED_COUNTS' in Path(solver.__file__).read_text())==candidate
    oracles=json.loads((ROOT/'oracles.json').read_text())
    records=[]
    paths=[ROOT/f'{name}.nl' for name in oracles]
    paths += [Path('/home/sgusev/minlp-bench-data/minlplib/nl')/f'{name}.nl' for name in ['nvs01','nvs02','ex4_1_1']]
    for path in paths:
        result=dm.from_nl(str(path)).solve(time_limit=600,max_nodes=20,threads=1,deterministic=True)
        if path.stem in oracles and result.algorithm_route.startswith('constrained-counts:'):
            assert result.status=='optimal' and result.objective==result.bound==oracles[path.stem]['optimum']
        record={'instance':path.stem,'status':result.status,'objective':result.objective,'bound':result.bound,'nodes':result.node_count,'route':result.algorithm_route,'count_proof':{k:v for k,v in (result.solver_stats or {}).items() if k.startswith('constrained_counts/')}}
        records.append(record)
        print(json.dumps(record,allow_nan=False),flush=True)
    assert len(records)==6
    (ROOT/f'{args.label}.json').write_text(json.dumps(records,indent=2,allow_nan=False)+'\n')
