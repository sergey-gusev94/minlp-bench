"""Read-only reconstruction of frozen R1 completion and SGM context."""
import json,csv,math
from pathlib import Path
W=Path(__file__).resolve().parent
B=W.parents[1]/'inputs/home/sgusev/work/minlp-theory-speed-20261030/quadratic-path-cuts/discopt/benchmark-41002436370'
rows=list(csv.DictReader((B/'download/bench-41002436370/instances.csv').open()));finish={'solved','unverified'}
base=[r for r in rows if r['base_class'] in finish];cand=[r for r in rows if r['cand_class'] in finish]
loss=[r['instance'] for r in rows if r['base_class'] in finish and r['cand_class'] not in finish];gain=[r['instance'] for r in rows if r['cand_class'] in finish and r['base_class'] not in finish]
means={arm:math.exp(sum(math.log((float(r[arm+'_time']) if r[arm+'_class'] in finish else 60)+1) for r in rows)/len(rows))-1 for arm in ['base','cand']}
ratio=means['cand']/means['base']
assert len(base)==609 and len(cand)==605 and not gain and set(loss)=={'cvxnonsep_psig20','squfl020-150','squfl040-080','tspn08'}
assert abs(ratio-1.0383383188604651)<1e-14
q=json.loads((B/'data-review-b/paired-limit-adverse.json').read_text());allq=json.loads((B/'data-review-b/paired-limit-all.json').read_text())
assert len(allq)==1000 and len(q)==278
bad={r['name'] for r in allq if r['incumbent_change']=='worse' or r['bound_change']=='worse'}
assert bad=={r['name'] for r in q}
assert sum(r['incumbent_change']=='worse' for r in allq)==66 and sum(r['bound_change']=='worse' for r in allq)==235
# Data schemas are preserved in output for explicit evidence scope, not silently reinterpreted.
out={'status':'PASS','unique_csv_names':len({r['instance'] for r in rows}),'base_finishes':len(base),'candidate_finishes':len(cand),'losses':loss,'gains':gain,'sgm_ratio':ratio,'directional_adverse_names':len(bad),'all_paired_limits':len(allq),'paired_limit_adverse_schema':str(type(q).__name__),'paired_limit_all_schema':str(type(allq).__name__),'historical_data_reviews':'Both full reports and ROOT judgment are preserved; no new causal or global-feasibility claim.'}
(W/'data-context-results.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
