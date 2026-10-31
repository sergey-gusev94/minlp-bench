"""R144 direct local pointwise reductions, without scalar minimization."""
from fractions import Fraction as Q
import json,math,time
from local_component2198 import project
from single_active_reader2117 import recognize
from full_model_guard2047 import fingerprint
from power_tangent1375 import power_bounds
from audit_zero_shift_power1821 import power_check
from root_difference2209 import generate,verify as difference_verify

def canonical(x):return json.dumps(x,default=str,sort_keys=True)

def construct(model,private_indices,interface_index,seconds=2.):
 start=time.perf_counter()
 try:
  signature=fingerprint(model);local,layout=project(model,private_indices,interface_index);ad=recognize(local,seconds=seconds)
  if ad['status']!='admitted_single_active_core':raise ValueError('local_not_admitted:'+ad.get('reason','unknown'))
  d=ad['data'];R=d['balance']['R']
  if R<=0:raise ValueError('positive_exact_resource_required')
  forced=[i for i,b in enumerate(d['blocks'])if not float(d['bounds'][b['y']][1])<=0<=float(d['bounds'][b['y']][2])]
  records=[]
  for i,b in enumerate(d['blocks']):
   amount=R/d['balance']['weights'][i];upper=float(d['bounds'][b['x']][2]);cap=min(b['activation_upper'],Q.from_float(upper))if math.isfinite(upper)else b['activation_upper'];blocked=any(j!=i for j in forced)or not 0<amount<=cap;L,U=d['L'],d['U'];yl,yu=map(float,d['bounds'][b['y']][1:])
   if math.isfinite(yl):L=max(L,Q.from_float(yl)/amount)
   if math.isfinite(yu):U=min(U,Q.from_float(yu)/amount)
   records.append(dict(active=i,amount=amount,L=L,U=U,infeasible=blocked or L>U))
  feasible=[i for i,r in enumerate(records)if not r['infeasible']]
  if not feasible:raise ValueError('no_feasible_local_pattern')
  facts=[];cache={};ids={};rows=[]
  def fact(value,power):
   key=(value,power)
   if key not in cache:
    lo,up=(Q(0),Q(0))if value==0 else power_bounds(value,power,128);cache[key]=len(facts);facts.append(dict(value=value,power=power,lower=lo,upper=up))
   return cache[key]
  for i in feasible:
   b=d['blocks'][i];r=records[i];off,on=fact(b['shift'],b['power']),fact(b['shift']+r['amount'],b['power']);ids[i]=[off,on];a=b['a'];rows.append(dict(left=r['L'],right=r['U'],slope=b['d']*r['amount'],form=dict(linear=b['c']*r['amount']+b['charge'],terms=[(on,-a),(off,a)])))
  def upper(row):
   f=row['form'];return f['linear']+sum(c*(facts[j]['upper']if c>=0 else facts[j]['lower'])for j,c in f['terms'])
  anchor=min(range(len(rows)),key=lambda j:upper(rows[j])+rows[j]['slope']*(rows[j]['left']+rows[j]['right'])/2);dom=generate(rows,anchor,facts)
  removed={feasible[int(i)]for i in dom['removed']}|{i for i,r in enumerate(records)if r['infeasible']};fixes=sorted(layout['local_to_original'][d['blocks'][i]['binary']]for i in removed)
  return dict(status='unchecked_pointwise_component_reductions',source='pointwise_component',full_signature=signature,layout=layout,admission=ad,candidates=records,root_facts=facts,root_ids=ids,dominance=dom,fix_zero=fixes,wall=time.perf_counter()-start)
 except (ValueError,KeyError,TypeError,AttributeError,OverflowError,AssertionError)as error:return dict(status='not_certified',reason=str(error),wall=time.perf_counter()-start)

def verify(model,out):
 assert out['status']=='unchecked_pointwise_component_reductions'and out['source']=='pointwise_component'and fingerprint(model)==out['full_signature'];local,layout=project(model,out['layout']['private_indices'],out['layout']['interface_index']);assert layout==out['layout'];ad=recognize(local,seconds=3.);assert ad['status']=='admitted_single_active_core'and canonical(ad['data'])==canonical(out['admission']['data'])and ad['signature']==out['admission']['signature'];d=ad['data'];R=d['balance']['R'];assert R>0 and d['K']==1
 assert [r['active']for r in out['candidates']]==list(range(d['n']));forced={i for i,b in enumerate(d['blocks'])if not float(d['bounds'][b['y']][1])<=0<=float(d['bounds'][b['y']][2])};feasible=[];infeasible=[]
 for i,(b,r)in enumerate(zip(d['blocks'],out['candidates'])):
  amount=R/d['balance']['weights'][i];ub=float(d['bounds'][b['x']][2]);cap=b['activation_upper']
  if math.isfinite(ub):cap=min(cap,Q.from_float(ub))
  lows=[d['L']];ups=[d['U']];yl,yu=map(float,d['bounds'][b['y']][1:])
  if math.isfinite(yl):lows.append(Q.from_float(yl)/amount)
  if math.isfinite(yu):ups.append(Q.from_float(yu)/amount)
  L,U=max(lows),min(ups);bad=bool(forced-{i})or amount<=0 or amount>cap or L>U;assert Q(r['amount'])==amount and Q(r['L'])==L and Q(r['U'])==U and r['infeasible']==bad
  (infeasible if bad else feasible).append(i)
 assert feasible;ids={int(i):pair for i,pair in out['root_ids'].items()};assert set(ids)==set(feasible);facts=out['root_facts'];used=set()
 for f in facts:power_check(*map(Q,[f['value'],f['power'],f['lower'],f['upper']]))
 rows=[]
 for i in feasible:
  b=d['blocks'][i];amount=R/d['balance']['weights'][i];off,on=ids[i]
  for index,value in [(off,b['shift']),(on,b['shift']+amount)]:
   assert isinstance(index,int)and 0<=index<len(facts);f=facts[index];assert Q(f['value'])==value and Q(f['power'])==b['power'];used.add(index)
  r=out['candidates'][i];rows.append(dict(left=Q(r['L']),right=Q(r['U']),slope=b['d']*amount,form=dict(linear=b['c']*amount+b['charge'],terms=[(on,-b['a']),(off,b['a'])])))
 assert used==set(range(len(facts)));dc=difference_verify(rows,out['dominance'],facts);removed=set(infeasible)|{feasible[int(i)]for i in out['dominance']['removed']};fixes=sorted(layout['local_to_original'][d['blocks'][i]['binary']]for i in removed);assert out['fix_zero']==fixes
 return dict(valid_dual_reductions=True,fixings=len(fixes),infeasible_patterns=len(infeasible),dominated_patterns=dc['removed'],root_fact_checks=len(facts),preserves_at_least_one_optimum=True,preserves_all_feasible=False,preserves_all_optima=False,no_scalar_minimization=True)
