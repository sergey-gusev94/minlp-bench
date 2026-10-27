import json
from pathlib import Path
from discopt.modeling import from_nl

root = Path(__file__).resolve().parent
results = {}
for name,expected in [('weighted-binary12',8),('weighted-binary30',17),('weighted-integer6',-18)]:
    model = from_nl(str(root.parent/'scip'/'targets'/(name+'.nl')))
    rows = tuple(model._constraints)
    result = model.solve(time_limit=1000,threads=1,deterministic=True,max_nodes=100000)
    assert result.status == 'optimal'
    assert abs(result.objective-expected) < 1e-6 and abs(result.bound-expected) < 1e-6
    assert result.solver_stats['integer_aggregate_row/cuts'] == 1
    assert len(rows) == len(model._constraints) and all(a is b for a,b in zip(rows,model._constraints))
    results[name] = dict(objective=result.objective,bound=result.bound,cuts=1)
stored = json.loads((root/'local-results.json').read_text())['offcheck']
assert len(stored) == 4
for arms in stored.values():
    signatures = [{k:r[k] for k in ('status','objective','bound','nodes')} for r in arms.values()]
    assert len(signatures) == 4 and all(item == signatures[0] for item in signatures)
print(json.dumps(dict(cand_opts='DISCOPT_INTEGER_AGGREGATE_ROW=1',activation=results,stored_off_equal=16),sort_keys=True))
