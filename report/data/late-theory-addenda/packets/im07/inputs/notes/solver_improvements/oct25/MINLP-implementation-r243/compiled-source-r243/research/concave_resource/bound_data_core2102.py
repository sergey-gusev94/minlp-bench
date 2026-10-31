"""R112 explicitly omitted linear rows; lower-only status when the core point violates them."""
from fractions import Fraction as Q
from copy import copy
import time,json
from full_model_guard2047 import fingerprint,linear_row,check_rows
from reuse_endpoint1979 import solve as equality_solve
from heap_monotone_endpoint2036 import solve as interval_solve
from balanced_product1833 import recognize as equality_recognize
from interval_product2009 import recognize as interval_recognize
from audit_monge_state1907 import verify as endpoint_verify
from audit_stable1962 import verify as stable_verify
from audit_monotone_state2027 import verify as interval_verify

def canonical(data):return json.dumps(data,default=str,sort_keys=True)

def view(model,omitted):
 if not 1<=len(omitted)<=8 or len(set(omitted))!=len(omitted)or any(isinstance(i,bool)or not isinstance(i,int)or not 0<=i<len(model._constraints)for i in omitted):raise ValueError('omitted_index_scope')
 out=copy(model);removed=set(omitted);out._constraints=[r for i,r in enumerate(model._constraints)if i not in removed];return out

def core_check(core,kind):
 if kind=='interval':return interval_verify(core,require_closed=False)
 return (stable_verify if core['source']=='stable_category_quartic_certificate'else endpoint_verify)(core,require_closed=False)

def solve(model,omitted_indices,core_type='equality',seconds=1.):
 start=time.perf_counter()
 try:
  if core_type not in ['equality','interval']:raise ValueError('core_type')
  initial=fingerprint(model);omitted=sorted(omitted_indices);core_model=view(model,omitted);rows=[linear_row(model,i)for i in omitted]
  remaining=seconds-(time.perf_counter()-start)
  if remaining<=0:raise ValueError('core_budget')
  core=(equality_solve if core_type=='equality'else interval_solve)(core_model,seconds=remaining)
  if core['status']not in ['strict_original_model_gap_certificate','verified_bounds_open']:raise ValueError('core_not_certified:'+core.get('reason',core['status']))
  rebound=(equality_recognize if core_type=='equality'else interval_recognize)(view(model,omitted),seconds=max(.01,seconds-(time.perf_counter()-start)))
  if rebound.get('signature')!=core['admission']['signature']or canonical(rebound.get('data'))!=canonical(core['admission']['data']):raise ValueError('core_view_or_data_changed')
  check=core_check(core,core_type)
  if fingerprint(model)!=initial:raise ValueError('full_model_changed')
  validation=check_rows(rows,core['rational_witness']);feasible=all(r['feasible']for r in validation)
  status='strict_original_model_gap_certificate'if feasible and check['strict']else'verified_original_bounds_open'if feasible else'verified_original_lower_bound'
  return dict(status=status,source='explicit_linear_row_relaxation_core',full_signature=initial,omitted_indices=omitted,omitted_rows=rows,core_type=core_type,core=core,extra_validation=validation,original_point_feasible=feasible,lower=core['lower'],upper=core['upper']if feasible else None,point=core['point']if feasible else None,rational_witness=core['rational_witness']if feasible else None,wall=time.perf_counter()-start)
 except (ValueError,KeyError,OverflowError,ZeroDivisionError,AttributeError)as error:return dict(status='not_certified',reason=str(error),wall=time.perf_counter()-start)
 except AssertionError:return dict(status='not_certified',reason='core_certificate_verification_failed',wall=time.perf_counter()-start)

def verify(model,result):
 assert result['source']=='explicit_linear_row_relaxation_core'and fingerprint(model)==result['full_signature'];omitted=result['omitted_indices'];core_model=view(model,omitted);rows=[linear_row(model,i)for i in omitted]
 def normalized(row):return(row['index'],row['sense'],Q(row['constant']),[(int(i),Q(c))for i,c in row['coefficients']])
 assert list(map(normalized,rows))==list(map(normalized,result['omitted_rows']))
 kind=result['core_type'];assert kind in ['equality','interval'];core=result['core'];recognizer=equality_recognize if kind=='equality'else interval_recognize;actual=recognizer(core_model,seconds=3.);assert actual['signature']==core['admission']['signature']and canonical(actual['data'])==canonical(core['admission']['data']);checked=core_check(core,kind)
 validation=check_rows(rows,core['rational_witness']);assert [(r['index'],r['value'],r['feasible'])for r in validation]==[(r['index'],Q(r['value']),r['feasible'])for r in result['extra_validation']]
 feasible=all(r['feasible']for r in validation);assert feasible==result['original_point_feasible']and Q(result['lower'])==Q(core['lower'])
 if feasible:
  assert Q(result['upper'])==Q(core['upper'])and list(map(Q,result['rational_witness']))==list(map(Q,core['rational_witness']))and result['point']==core['point']
  assert result['status']==('strict_original_model_gap_certificate'if checked['strict']else'verified_original_bounds_open')
 else:assert result['status']=='verified_original_lower_bound'and result['upper']is None and result['point']is None and result['rational_witness']is None
 return dict(valid_lower=True,original_point_feasible=feasible,strict=feasible and checked['strict'],omitted_row_checks=len(rows))
