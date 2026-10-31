"""Matched source-preserving binary QP controls and exact pure-cardinality oracle fixing."""
from pathlib import Path
from fractions import Fraction as F
import hashlib,math
from exact_binary_quadratic_nl_r2736 import parse
from exact_text_nl_r511 import Unsupported
from source_star_saturation_r1393 import polynomial
from cardinality_linearization_r2737 import linearize
from weak_sum_core_r2741 import recognize,verify as core_verify
from source_cardinality_core_r2743 import certify,verify

def exact_float(v):
 value=float(v);assert math.isfinite(value)and F(value)==v,'replacement coefficient not exactly binary64-representable';return value

def prepare(source,arm,max_core=3):
 assert arm in ['raw','boolean','linearized','residual','exact_fix'];roots,dom,meta=parse(source);n=len(dom);obj=polynomial(roots[-1]);l=[obj.get((i,),F(0))+obj.get((i,i),F(0))for i in range(n)];pairs={mon:v for mon,v in obj.items()if len(mon)==2 and mon[0]!=mon[1]};constant=obj.get((),F(0));info={'arm':arm,'source_sha256':meta['input_sha256'],'binary_indices':list(range(n)),'reduction_status':'raw','certificate':None};compiled=None
 if arm=='raw':return roots,dom,obj,compiled,info
 try:
  for value in obj.values():exact_float(value)
  if arm=='boolean':compiled=(l,pairs,constant);info.update(reduction_status='applied_boolean_idempotence',certificate={'kind':'binary_square_idempotence','source_sha256':meta['input_sha256']})
  else:
   assert len(roots)==2,'one total cardinality equality required';row=roots[0];p=polynomial(row);coeff=[v for mon,v in p.items()if mon];assert row['sense']=='=='and all(len(mon)<=1 for mon in p)and len(coeff)==n and len(set(coeff))==1;k=(F(row['rhs'])-p.get((),F(0)))/coeff[0];assert k.denominator==1 and 0<=k<=n;k=int(k);info['k']=k
   if arm=='linearized':
    q=linearize(n,k,pairs);assert q['status']=='certified_affine_on_cardinality_slice','not affine on cardinality slice';compiled=([l[i]+F(q['coefficients'][i])for i in range(n)],{},constant+F(q['constant']));info.update(reduction_status='applied_affine_objective',certificate=q)
   elif arm=='residual':
    q=recognize(n,pairs,max_core);assert q['status']=='certified_small_core'and core_verify(n,pairs,q),'no admitted small interaction core';pot=list(map(F,q['potentials']));R={(i,j):F(v)for i,j,v in q['residual_pairs']};compiled=([l[i]+(k-1)*pot[i]for i in range(n)],R,constant);info.update(reduction_status='applied_residual_objective',certificate=q)
   else:
    q=certify(source,'literal',max_core=max_core);assert q['status']=='certified_optimal'and verify(source,q),'no exact source optimum';info.update(reduction_status='applied_optimal_fixing',certificate=q)
  if compiled:
   for value in compiled[0]+list(compiled[1].values())+[compiled[2]]:exact_float(value)
 except (AssertionError,ValueError,TypeError,KeyError,IndexError,OverflowError)as e:compiled=None;info.update(reduction_status='declined',decline_reason=type(e).__name__+': '+str(e),certificate=None)
 return roots,dom,obj,compiled,info

def build_scip(source,arm,max_core=3,policy='normal'):
 from pyscipopt import Model
 from native_binary_qp_audit_r2745 import audit
 m=Model();m.hideOutput();m.readProblem(source);names=Path(source).with_suffix('.col').read_text().splitlines()
 if arm=='raw':return m,{'arm':arm,'source_sha256':hashlib.sha256(Path(source).read_bytes()).hexdigest(),'binary_indices':list(range(len(names))),'reduction_status':'raw','certificate':None}
 try:roots,dom,obj,compiled,info=prepare(source,arm,max_core)
 except (Unsupported,AssertionError,ValueError,TypeError,KeyError,IndexError,OverflowError,OSError)as e:return m,{'arm':arm,'source_sha256':hashlib.sha256(Path(source).read_bytes()).hexdigest(),'reduction_status':'declined','decline_reason':type(e).__name__+': '+str(e),'certificate':None}
 if policy=='counting':m.setBoolParam('constraints/countsols/active',True)
 elif policy=='no_strong_dual':m.setBoolParam('misc/allowstrongdualreds',False)
 if info['reduction_status']=='declined':return m,info
 try:
  assert not m.getParam('constraints/countsols/active'),'counting not supported by this optimization adapter'
  if arm=='exact_fix':assert m.getParam('misc/allowstrongdualreds'),'optimal-point fixing policy disabled'
  x,z,epi,checked_roots,checked_dom,meta=audit(m,source);assert checked_dom==dom and meta['input_sha256']==info['source_sha256'];existing={c.name for c in m.getConss(transformed=False)}|{v.name for v in m.getVars(transformed=False)};assert '_cardinality_residual_objective'not in existing
 except (AssertionError,ValueError,TypeError,KeyError,IndexError,OverflowError)as e:info.update(reduction_status='declined',decline_reason=type(e).__name__+': '+str(e),certificate=None);return m,info
 if arm=='exact_fix':
  selected=set(info['certificate']['selected'])
  for i,v in x.items():value=float(i in selected);m.chgVarLb(v,value);m.chgVarUb(v,value)
 else:
  linear,pairs,constant=compiled;m.delCons(epi);expression=sum(exact_float(c)*x[i]for i,c in enumerate(linear))+exact_float(constant)
  if pairs:m.addCons(sum(exact_float(c)*x[i]*x[j]for(i,j),c in pairs.items())<=z,name='_cardinality_residual_objective');m.setObjective(expression+z)
  else:m.setObjective(expression);m.chgVarLb(z,0);m.chgVarUb(z,0)
 info['scope']='Literal-source/native objective audited exactly before mutation. Boolean/affine/residual arms preserve source integer objective values; exact_fix selects one certified optimum and is not counting/all-optima preserving.';return m,info

def build_disc(source,arm,max_core=3):
 import discopt.modeling as dm
 roots,dom,obj,compiled,info=prepare(source,arm,max_core);m=dm.Model('cardinality_quadratic_control');x={i:m.binary('x'+str(i))for i in dom}
 if info['reduction_status']=='applied_optimal_fixing':
  selected=set(info['certificate']['selected'])
  for i,v in x.items():v.lb=v.ub=float(i in selected)
 def expr(poly):
  value=0
  for mon,c in poly.items():
   term=float(c)
   for i in mon:term*=x[i]
   value+=term
  return value
 for row in roots[:-1]:
  p=polynomial(row);assert all(len(mon)<=1 for mon in p);value=expr(p);rhs=float(F(row['rhs']));m.subject_to(value==rhs if row['sense']=='=='else value<=rhs if row['sense']=='<='else value>=rhs)
 if compiled:
  l,p,c=compiled;m.minimize(sum(exact_float(v)*x[i]for i,v in enumerate(l))+sum(exact_float(v)*x[i]*x[j]for(i,j),v in p.items())+exact_float(c))
 else:m.minimize(expr(obj))
 info['scope']='Fresh Discopt source reconstruction with the same rows and binary domains. Rewrites require exact native coefficients; exact_fix is an ordinary-optimization control selecting one exact source optimum.';return m,info
