from discopt.modeling import from_nl
import json,sys
m=from_nl(sys.argv[1]);rows=tuple(m._constraints)
r=m.solve(time_limit=1000,threads=1,deterministic=True,max_nodes=int(sys.argv[2]))
assert len(m._constraints)==len(rows) and all(a is b for a,b in zip(m._constraints,rows))
print("RECORD "+json.dumps({"status":r.status,"objective":r.objective,"bound":r.bound,"nodes":r.node_count,"stats":{k:v for k,v in (r.solver_stats or {}).items() if k.startswith("integer_aggregate_row/")}}))
