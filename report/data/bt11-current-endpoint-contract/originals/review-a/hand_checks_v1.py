#!/usr/bin/env python3
"""Only fixed rational arithmetic from H01-H03,H08-H11,H20; no new scenarios."""
from fractions import Fraction as Q
import hashlib, json, sys, traceback
from pathlib import Path
out=Path(__file__).resolve().parent
receipt={'program':{'path':str(Path(__file__).resolve()),'sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()},'python':sys.version,'argv':sys.argv,'checks':[],'stderr':''}
try:
 # H01-H03: r=x+y=1,V=x,U=1/2 gives x in [0,1/2],y in [1/2,1].
 lower=Q(0); upper=Q(1,2); t=Q(1,4)
 assert lower==0 and 1-lower==1 and t<=upper<1
 receipt['checks'].append({'trace_ids':['H01','H02','H03','H16'],'x_projection':['0','1/2'],'y_projection':['1/2','1'],'interior_target':str(t),'movement_ceilings':[str(t-lower),str(1-t)],'pass':True})
 # H08/H09: x>=1/4 removes y=1; H10: cutoff x<=1/4 removes x=1/2.
 assert 1-Q(1,4)==Q(3,4) and Q(1,2)>Q(1,4)
 receipt['checks'].append({'trace_ids':['H08','H09','H10'],'new_y_upper':'3/4','old_x_endpoint':'1/2','new_x_upper':'1/4','pass':True})
 # H11: the two specified cells have inward endpoint slopes (0,3),(3,3).
 lb=Q(1,2)*0+Q(1,2)*3; ub=Q(1,2)*3+Q(1,2)*3; truth=3*Q(2,3)
 assert (lb,truth,ub)==(Q(3,2),Q(2),Q(3)) and lb<truth<ub
 assert Q(1,3).denominator%2==1  # 1/3 cannot be an endpoint of a finite dyadic grid from 0 to 1.
 receipt['checks'].append({'trace_ids':['H11'],'LB':str(lb),'q_at_1':str(truth),'UB':str(ub),'predicate':'UNRESOLVED at U=2','pass':True})
 # H20 illustrates mathematical rounding only, not SCIP tolerance behavior or occurrence.
 endpoint=Q(1,4); rounded=-(-endpoint.numerator//endpoint.denominator)
 assert rounded==1 and Q(rounded)>endpoint
 receipt['checks'].append({'trace_ids':['H20'],'continuous_endpoint':str(endpoint),'mathematical_ceil':rounded,'native_tolerance_qualification':False,'pass':True})
 receipt['status']=0
except Exception:
 receipt['status']=1; receipt['stderr']=traceback.format_exc()
(out/'hand-checks-v1.result.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({'status':receipt['status'],'fixed_calculation_groups':len(receipt['checks']),'all_pass':all(x['pass'] for x in receipt['checks'])}))
sys.exit(receipt['status'])
