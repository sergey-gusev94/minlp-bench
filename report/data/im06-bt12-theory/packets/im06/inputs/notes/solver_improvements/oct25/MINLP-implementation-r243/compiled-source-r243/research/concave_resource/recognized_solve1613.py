"""Guarded original-model association for the recognized half-power template.
Imports the numerical route only after complete model admission.
"""
from fractions import Fraction as Q
import math,time
from block_recognizer1551 import recognize

def solve(model,seconds=5.,abs_tol=Q(1,10**7),rel_tol=Q(1,10**6)):
 start=time.perf_counter()
 if not math.isfinite(seconds)or seconds<=0:return dict(status='not_admitted',reason='budget')
 admitted=recognize(model,seconds=min(.25,seconds/10))
 if admitted['status']!='recognized_complete_half_power_template':return dict(status='not_admitted',reason=admitted['reason'],full_scan=admitted['full_scan'],wall=time.perf_counter()-start,numerical_route_called=False)
 data=admitted['data']
 if data['B']<data['n']:
  repeated=recognize(model,seconds=min(.25,max(.001,seconds-(time.perf_counter()-start))))
  if repeated.get('signature')!=admitted['signature']:return dict(status='not_certified',reason='model_admission_changed',wall=time.perf_counter()-start)
  return dict(status='strict_original_model_infeasibility_certificate',admission=admitted,proof=dict(first_controls=[b['controls'][0]for b in data['blocks']],lower_sum=Q(data['n']),resource_cap=data['B'],positive_contradiction=Q(data['n'])-data['B']),numerical_route_called=False,wall=time.perf_counter()-start)
 remaining=seconds-(time.perf_counter()-start)-min(.25,seconds/10)
 if remaining<=0:return dict(status='not_certified',reason='budget',wall=time.perf_counter()-start)
 from closed_form1586 import solve as formula
 result=formula(data['n'],data['T'],data['B'],data['weights'],data['charges'],data['K'],abs_tol=abs_tol,rel_tol=rel_tol);formula_used=result['status']=='strict_supplied_family_gap_certificate'
 if not formula_used:
  if data['B']-data['n']<=Q(abs_tol)/max(data['weights']):from near_face1581 import solve as core
  else:from resource_saturated1609 import solve as core
  result=core(data['n'],data['T'],data['B'],seconds=remaining,weights=data['weights'],charges=data['charges'],K=data['K'],abs_tol=abs_tol,rel_tol=rel_tol)
 if result['status']!='strict_supplied_family_gap_certificate':return dict(status='not_certified',reason=result.get('reason',result['status']),core=result,wall=time.perf_counter()-start,numerical_route_called=not formula_used,formula_route_called=formula_used)
 # Associate the strict implicit-real witness with every original variable and bound.
 values={};selected=set(result['witness']['selected']);T=data['T']
 for i,(roles,block)in enumerate(zip(data['blocks'],result['witness']['blocks'])):
  witness=block['certificate']['interval_witness']
  for original,conditional in zip(roles['capitals'],range(T+1)):values[original]=witness[conditional]
  for original,conditional in zip(roles['controls'],range(T+1,2*T+1)):values[original]=witness[conditional]
  for original,conditional in zip(roles['production'],range(2*T+1,3*T+2)):values[original]=witness[conditional]
  values[roles['selector']]=(Q(i in selected),Q(i in selected));theta=block['certificate']['unpriced_primal_interval'][1];values[roles['epigraph']]=(theta,theta)
 if set(values)!=set(range(len(model._variables))):return dict(status='not_certified',reason='original_variable_coverage_changed',wall=time.perf_counter()-start)
 for j,v in enumerate(model._variables):
  lo,hi=values[j]
  if lo<Q.from_float(float(v.lb))or(math.isfinite(float(v.ub))and hi>Q.from_float(float(v.ub))):return dict(status='not_certified',reason='original_primal_bound_not_verified',variable=j,wall=time.perf_counter()-start)
 resource=sum(values[b['controls'][0]][1]for b in data['blocks']);objective=sum(w*values[b['epigraph']][1]+c*values[b['selector']][1]for w,c,b in zip(data['weights'],data['charges'],data['blocks']))
 if len(selected)>data['K']or resource>data['B']or objective>result['upper']:return dict(status='not_certified',reason='original_coupling_or_objective_not_verified',wall=time.perf_counter()-start)
 repeated=recognize(model,seconds=min(.25,max(.001,seconds-(time.perf_counter()-start))))
 if repeated.get('signature')!=admitted['signature']:return dict(status='not_certified',reason='model_admission_changed',wall=time.perf_counter()-start)
 point=[float((values[j][0]+values[j][1])/2)for j in range(len(values))]
 for b in data['blocks']:
  j=b['epigraph']
  if Q.from_float(point[j])<values[j][1]:point[j]=math.nextafter(point[j],math.inf)
 return dict(status='strict_original_model_gap_certificate',lower=result['lower'],upper=result['upper'],gap=result['gap'],admission=admitted,core=result,original_interval_witness=values,point=point,point_semantics='floating_proposal_for_verified_implicit_original_witness',wall=time.perf_counter()-start,numerical_route_called=not formula_used,formula_route_called=formula_used)
