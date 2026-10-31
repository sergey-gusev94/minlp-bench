"""R140 explicit-index component extraction and checked identity-only dual reductions."""
from copy import copy
from fractions import Fraction as Q
import time
from full_model_guard2047 import fingerprint
from model_guard1548 import require_complete_expression_model
from anchor_candidate2141 import construct as local_construct,verify as local_verify

def project(model,private_indices,interface_index):
 require_complete_expression_model(model)
 if model._objective is None or not str(model._objective.sense).lower().endswith('minimize'):raise ValueError('objective_sense')
 vs=model._variables;private=list(private_indices)
 if not private or len(set(private))!=len(private)or any(isinstance(i,bool)or not isinstance(i,int)or not 0<=i<len(vs)for i in private):raise ValueError('private_index_scope')
 if isinstance(interface_index,bool)or not isinstance(interface_index,int)or not 0<=interface_index<len(vs)or interface_index in private:raise ValueError('interface_index_scope')
 private=set(private);allowed=private|{interface_index};index={id(v):i for i,v in enumerate(vs)}
 from discopt.modeling.core import Constant,Variable,BinaryOp,UnaryOp,SumOverExpression
 memo={}
 def support(e):
  if id(e)in memo:return memo[id(e)]
  if isinstance(e,Constant):result=set()
  elif isinstance(e,Variable):result={index[id(e)]}
  elif isinstance(e,UnaryOp)and e.op in ['neg','-']:result=support(e.operand)
  elif isinstance(e,BinaryOp)and e.op in ['+','-','*','/','**']:result=support(e.left)|support(e.right)
  elif isinstance(e,SumOverExpression):result=set().union(*(support(t)for t in e.terms))
  else:raise ValueError('component_expression_scope')
  memo[id(e)]=result;return result
 rows=[]
 for i,row in enumerate(model._constraints):
  variables=support(row.body)
  if variables&private:
   if not variables<=allowed:raise ValueError('private_row_crosses_interface')
   rows.append(i)
 expression=model._objective.expr if hasattr(model._objective,'expr')else model._objective.expression
 terms=[]
 def split(e,sign=1):
  if isinstance(e,BinaryOp)and e.op in ['+','-']:
   split(e.left,sign);split(e.right,sign if e.op=='+'else-sign)
  elif isinstance(e,UnaryOp)and e.op in ['neg','-']:split(e.operand,-sign)
  elif isinstance(e,SumOverExpression):
   for term in e.terms:split(term,sign)
  else:
   variables=support(e)
   if variables&private:
    if not variables<=allowed:raise ValueError('private_objective_crosses_interface')
    terms.append(e if sign==1 else -e)
 split(expression)
 if not terms:raise ValueError('no_private_cost')
 mapping=[interface_index]+sorted(private);out=copy(model);out._variables=[vs[i]for i in mapping];out._constraints=[model._constraints[i]for i in rows];out.minimize(sum(terms))
 return out,dict(private_indices=sorted(private),interface_index=interface_index,local_to_original=mapping,local_row_indices=rows)

def construct(model,private_indices,interface_index,seconds=2.):
 start=time.perf_counter()
 try:
  initial=fingerprint(model);local,layout=project(model,private_indices,interface_index);p=local_construct(local,seconds=seconds)
  if p['status']=='not_certified':raise ValueError('local_candidate:'+p.get('reason','unknown'))
  d=p['admission']['data']
  if d['balance']['R']<=0:raise ValueError('positive_exact_resource_required')
  fixes=[]
  for key in p['dominance']['removed']:
   k=int(key);active=p['candidates'][k]['active']
   if active is None:raise ValueError('no_on_pattern_not_supported')
   fixes.append(layout['local_to_original'][d['blocks'][active]['binary']])
  if fingerprint(model)!=initial:raise ValueError('full_model_changed')
  return dict(status='unchecked_component_dual_reductions',source='identity_component',full_signature=initial,layout=layout,local_proof=p,fix_zero=sorted(fixes),wall=time.perf_counter()-start)
 except (ValueError,KeyError,AttributeError,OverflowError,AssertionError)as error:return dict(status='not_certified',reason=str(error),wall=time.perf_counter()-start)

def verify(model,result):
 assert result['source']=='identity_component'and result['status']=='unchecked_component_dual_reductions'and fingerprint(model)==result['full_signature'];layout=result['layout'];local,actual=project(model,layout['private_indices'],layout['interface_index']);assert actual==layout
 p=result['local_proof'];check=local_verify(local,p);d=p['admission']['data'];assert Q(d['balance']['R'])>0 and p['source']=='anchor_single_active'
 expected=[]
 for key in p['dominance']['removed']:
  active=p['candidates'][int(key)]['active'];assert active is not None
  expected.append(actual['local_to_original'][d['blocks'][active]['binary']])
 assert result['fix_zero']==sorted(expected)and len(expected)==len(set(expected))
 return dict(valid_dual_reductions=True,fixings=len(expected),preserves_at_least_one_optimum=True,preserves_all_feasible=False,preserves_all_optima=False,local_strict=check['strict'])
