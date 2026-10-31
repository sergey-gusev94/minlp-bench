"""New bounded review checks. Imports only the copied newly authored checker."""
from pathlib import Path
from fractions import Fraction as F
import json,hashlib,importlib.util
R=Path(__file__).resolve().parent;P=R.parents[1]
h='b454c8136be9385a957b7f48ebdc06321afd68e7d0cbb88b8b9a703fb6705983'
assert hashlib.sha256((P/'core-manifest.json').read_bytes()).hexdigest()==h
m=json.loads((P/'core-manifest.json').read_text())
for r in m['files']:
 d=(P/r['path']).read_bytes();assert len(d)==r['bytes'] and hashlib.sha256(d).hexdigest()==r['sha256'],r['path']
spec=importlib.util.spec_from_file_location('new_checker_copy',R/'sandbox/checks/exact_screen.py');mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
mod.main()
checks=[]
for root in [F(-1),F(0),F(1)]:
 for prices in [(-3,0,2),(2,2,2),(3,-2,1)]:
  raw=mod.fixture('review-star',{'r':mod.row([-1,1],root=str(root),cost=-2,bias='1/3')},{'a':mod.term('r',[-2,2],prices[0]),'b':mod.term('r',[-1,1],prices[1]),'c':mod.term('r',[-1,2],prices[2])},constant='2/5')
  T=mod.Tree(raw);assert T.feasible
  for k in T.ids:
   lo,hi=T.proj[k]
   for t in {lo,hi,(lo+hi)/2}:
    for K in [1,3,6]:
     exact=T.truth(k,t)
     for U in [exact-F(1,7),exact,exact+F(1,7)]:
      for adaptive in [False,True]:
       q=T.query(k,t,K,U,adaptive)
       assert q['LB']<=exact<=q['UB']
       assert q['status']!='EXCLUSION' or exact>U
       assert q['status']!='EXISTENCE' or exact<=U
       checks.append({'root':str(root),'prices':prices,'id':k,'t':str(t),'K':K,'U':str(U),'adaptive':adaptive,'LB':str(q['LB']),'UB':str(q['UB']),'exact':str(exact),'status':q['status']})
# Independently validate symbol-map counts and full static source construction coverage.
disc=json.loads((P/'checks/discopt-original-model-map.json').read_text());scip=json.loads((P/'checks/scip-original-model-map.json').read_text())
assert len(disc['columns'])==19 and sum(x['kind']=='subject_to' for x in disc['all_model_calls'])==20
assert len(scip['columns'])==88 and len(scip['all_rows'])==68 and len(scip['nodes'])==20 and len(scip['arcs'])==24
assert sum('flowbalance[' in x['id'] for x in scip['all_rows'])==20
assert sum('pressureloss[' in x['id'] for x in scip['all_rows'])==24
out={'core_manifest_sha256':h,'core_files':len(m['files']),'additional_bounded_cases':len(checks),'cases':checks,'all_pass':True}
(R/'independent-results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k!='cases'},indent=2))
