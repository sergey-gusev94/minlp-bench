from pathlib import Path
from fractions import Fraction as Q
import json,hashlib,statistics,math,numpy as np
from discopt.modeling.core import from_nl,VarType
from local_component2198 import verify
from correlated_component2211 import verify as correlated_verify
from pointwise_component2221 import verify as pointwise_verify
P=Path(__file__).resolve().parent;R=P.parent;x=json.loads((P/'warm2225_results.json').read_text());rows=x['results'];assert len(rows)==264 and x['warmups']==88;cases=x['cases'];models={i:from_nl(c['path'])for i,c in enumerate(cases)};proofs=fixings=0;bad=[];uppers={}
for f,h in x['source'].items():assert hashlib.sha256((P/f).read_bytes()).hexdigest()==h
for cid,m in models.items():
 c=cases[cid];assert hashlib.sha256(Path(c['path']).read_bytes()).hexdigest()==c['sha256'];seed=dict(m._nl_repr.initial_point());obj,cv,bv=m._nl_repr.evaluate_point(np.array([seed[j]for j in range(len(m._variables))]));valid=bool(math.isfinite(obj)and max(cv,bv)<=1e-9);assert valid==c['seed_valid'];uppers[cid]=obj if valid else math.inf
 if valid:assert abs(obj-c['seed_objective'])<=1e-9
for row in rows:
 cid=row['caseid'];case=cases[cid];m=models[cid];assert row['input_sha256']==case['sha256']and row['original_loads']==1 and row['native_called'];p=row.get('proof')
 if row['arm']=='native':assert not row['injected']and not row['fix_zero']and p is None
 elif case['allow_strong']:
  if p['status']!='not_certified':
   check=(pointwise_verify if p['source']=='pointwise_component'else correlated_verify if p['source']=='correlated_component'else verify)(m,p);proofs+=1;fixings+=check['fixings'];assert row['fix_zero']==p['fix_zero']
  expected=case['expected_correlated_fixings'if row['arm']in ['correlated','pointwise']else'expected_base_fixings'];assert len(row['fix_zero'])==expected and row['injected']==bool(expected)
 else:assert not row['injected']and p is None and row['specialist_skipped']=='strong_dual_reductions_disabled'
 invalid=[];point=row['point']
 if point is not None:
  obj,cv,bv=m._nl_repr.evaluate_point(np.array(point));integ=max([abs(point[j]-round(point[j]))for j,v in enumerate(m._variables)if v.var_type in [VarType.BINARY,VarType.INTEGER]]or[0.])
  if not math.isfinite(obj):invalid.append('nonfinite_original_objective')
  elif max(cv,bv,integ)>1e-7:invalid.append('original_point_rejected')
  elif not math.isfinite(row['objective'])or abs(obj-row['objective'])>max(1e-7,1e-6*abs(obj)):invalid.append('objective_mismatch')
  else:uppers[cid]=min(uppers[cid],obj)
 row['audit_invalid']=invalid
for row in rows:
 cid=row['caseid'];lb=row['bound']
 if math.isfinite(lb)and abs(lb)<1e19 and lb>uppers[cid]+max(1e-7,1e-6*abs(uppers[cid])):row['audit_invalid'].append('bound_above_original_feasible_upper')
 if row['audit_invalid']:bad.append(dict(caseid=cid,arm=row['arm'],repeat=row['repeat'],reasons=row['audit_invalid']));row['qualified']=False
out=dict(measured_calls=264,warmups=88,component_certificate_rechecks=proofs,verified_binary_fixings=fixings,invalid_original_results=bad,groups={})
for cid in range(len(cases)):
 for arm in ['native','component','correlated','pointwise']:
  rr=[r for r in rows if r['caseid']==cid and r['arm']==arm];assert len(rr)==6
  out['groups'][f'{cid}_{arm}']=dict(name=cases[cid]['name'],median_ms=1000*statistics.median(r['total_wall']for r in rr),qualified=sum(r['qualified']for r in rr),median_nodes=statistics.median(r['nodes']for r in rr),fixings=sorted({len(r['fix_zero'])for r in rr}),invalid_points=sum(bool(r['audit_invalid'])for r in rr))
frozen=json.loads((P/'frozen_v79_hashes.json').read_text());assert all(hashlib.sha256((R/'frozen/v79'/f).read_bytes()).hexdigest()==h for f,h in frozen.items());out['frozen_unchanged']=len(frozen);(P/'warm2225_review.json').write_text(json.dumps(out,indent=2));print(out)
