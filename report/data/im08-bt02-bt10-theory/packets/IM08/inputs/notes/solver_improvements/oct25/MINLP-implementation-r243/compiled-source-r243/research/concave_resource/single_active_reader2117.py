"""Signed-cost shared-product reader with a degree-four common-state polynomial."""
from fractions import Fraction as Q
import math,time,hashlib,json

def count_gate(model):
 v=len(model._variables);n=(v-1)//3
 return n if 1<=n<=128 and v==3*n+1 and len(model._constraints)==2*n+2 else None

def recognize(model,seconds=.5):
 start=time.perf_counter();n=count_gate(model)
 if n is None:return dict(status='not_admitted',reason='count_gate',full_scan=False)
 try:
  from model_guard1548 import require_complete_expression_model
  require_complete_expression_model(model)
  from discopt.modeling.core import Constant,Variable,BinaryOp,UnaryOp,SumOverExpression,VarType
  if not math.isfinite(seconds)or seconds<=0:raise ValueError('budget')
  deadline=start+seconds;vs=model._variables;index={id(v):j for j,v in enumerate(vs)}
  if any(math.isnan(float(v.lb))or math.isnan(float(v.ub))or float(v.lb)>float(v.ub)for v in vs):raise ValueError('invalid_bounds')
  if any(v.shape!=()or v.var_type not in [VarType.CONTINUOUS,VarType.BINARY,VarType.INTEGER]for v in vs):raise ValueError('scalar_types')
  if any(v.var_type==VarType.INTEGER and(float(v.lb)!=0 or float(v.ub)!=1)for v in vs):raise ValueError('nonbinary_integer_scope')
  if model._objective is None or not str(model._objective.sense).lower().endswith('minimize'):raise ValueError('objective_sense')
  binaries={j for j,v in enumerate(vs)if v.var_type in [VarType.BINARY,VarType.INTEGER]}
  if len(binaries)!=n or any(float(vs[j].lb)!=0 or float(vs[j].ub)!=1 for j in binaries):raise ValueError('binary_bounds')
  def add(a,b,scale=Q(1)):
   out=dict(a)
   for k,v in b.items():out[k]=out.get(k,Q(0))+scale*v
   return {k:v for k,v in out.items()if v}
  def mul(a,b):
   out={}
   for k,v in a.items():
    for l,w in b.items():
     key=tuple(sorted(k+l))
     if len(key)>4:raise ValueError('polynomial_degree')
     out[key]=out.get(key,Q(0))+v*w
   if len(out)>4096:raise ValueError('polynomial_size')
   return {k:v for k,v in out.items()if v}
  def parse(e):
   if time.perf_counter()>deadline:raise ValueError('budget')
   if isinstance(e,Constant)and e.value.size==1 and math.isfinite(float(e.value)):return {():Q.from_float(float(e.value))},{}
   if isinstance(e,Variable):return {(index[id(e)],):Q(1)},{}
   if isinstance(e,UnaryOp)and e.op in ['neg','-']:
    p,r=parse(e.operand);return {k:-v for k,v in p.items()},{k:-v for k,v in r.items()}
   if isinstance(e,SumOverExpression):
    p={};r={}
    for term in e.terms:
     a,b=parse(term);p=add(p,a);r=add(r,b)
    return p,r
   if isinstance(e,BinaryOp):
    p,r=parse(e.left);a,b=parse(e.right)
    if e.op in ['+','-']:sgn=1 if e.op=='+'else-1;return add(p,a,sgn),add(r,b,sgn)
    if e.op=='/'and not b and set(a)<={()}and a.get((),0):q=a[()];return {k:v/q for k,v in p.items()},{k:v/q for k,v in r.items()}
    if e.op=='*':
     if not r and set(p)<={()}:q=p.get((),0);return {k:q*v for k,v in a.items()},{k:q*v for k,v in b.items()}
     if not b and set(a)<={()}:q=a.get((),0);return {k:q*v for k,v in p.items()},{k:q*v for k,v in r.items()}
     if not r and not b:return mul(p,a),{}
    if e.op=='**'and not b and set(a)<={()}:
     exponent=a.get((),Q(0))
     if not r and exponent.denominator==1 and 0<=exponent<=4:
      result={():Q(1)}
      for _ in range(int(exponent)):result=mul(result,p)
      return result,{}
     if not r and 0<exponent<1:
      linear=[(k,v)for k,v in p.items()if k];shift=p.get((),Q(0))
      if len(linear)==1 and len(linear[0][0])==1 and linear[0][1]==1 and shift>=0:return {},{(linear[0][0][0],shift,exponent):Q(1)}
   raise ValueError('unsupported_expression')
  poly,roots=parse(model._objective.expr if hasattr(model._objective,'expr')else model._objective.expression)
  if len(roots)!=n:raise ValueError('root_coverage')
  xdata={}
  for (x,shift,power),coefficient in roots.items():
   if x in binaries or x in xdata or coefficient==0 or float(vs[x].lb)!=0 or float(vs[x].ub)<0:raise ValueError('activity_root')
   if coefficient<=0:raise ValueError('nonconcave_activity_cost')
   xdata[x]=dict(x=x,shift=shift,a=-coefficient,power=power)
  rows=[]
  for row in model._constraints:
   p,r=parse(row.body);sense=row.sense
   if r:raise ValueError('nonpolynomial_row')
   if sense=='>=':p={k:-v for k,v in p.items()};sense='<='
   if sense not in ['<=','==']:raise ValueError('row_sense')
   rows.append((p,sense))
  used=set();ys=set();states=set()
  for rid,(p,sense)in enumerate(rows):
   if sense!='=='or len(p)!=2:continue
   quad=[k for k in p if len(k)==2];linear=[k for k in p if len(k)==1]
   if len(quad)!=1 or len(linear)!=1:continue
   k=quad[0];y=linear[0][0];xs=[j for j in k if j in xdata]
   if len(xs)!=1 or not p[(y,)]or p[k]!=-p[(y,)]:continue
   x=xs[0];state=k[1]if k[0]==x else k[0]
   if state in binaries or state in xdata or y in binaries or y in xdata or y==state or y in ys or 'y'in xdata[x]:raise ValueError('product_alias')
   xdata[x]['y']=y;ys.add(y);states.add(state);used.add(rid)
  if len(ys)!=n or len(states)!=1:raise ValueError('shared_state_coverage')
  z=next(iter(states))
  if z in ys:raise ValueError('state_product_alias')
  L,U=map(Q.from_float,[float(vs[z].lb),float(vs[z].ub)])
  if L>U:raise ValueError('state_bounds')
  state_coefficients=[poly.pop((),Q(0))]+[poly.pop((z,)*k,Q(0))for k in range(1,5)]
  if any(len(k)!=1 or k[0]not in set(xdata)|ys|binaries for k in poly):raise ValueError('objective_coverage')
  for x,b in xdata.items():b.update(c=poly.get((x,),Q(0)),d=poly.get((b['y'],),Q(0)))
  bs=set()
  for rid,(p,sense)in enumerate(rows):
   if rid in used or sense!='<='or len(p)!=2 or any(len(k)!=1 for k in p):continue
   xx=[k[0]for k in p if k[0]in xdata and p[k]>0];bb=[k[0]for k in p if k[0]in binaries and p[k]<0]
   if len(xx)!=1 or len(bb)!=1:continue
   x,bi=xx[0],bb[0]
   if bi in bs or 'binary'in xdata[x]:raise ValueError('activation_alias')
   xdata[x].update(binary=bi,activation_upper=-p[(bi,)]/p[(x,)],charge=poly.get((bi,),Q(0)));bs.add(bi);used.add(rid)
  if bs!=binaries or set(xdata)|ys|binaries|{z}!=set(range(len(vs))):raise ValueError('variable_coverage')
  rest=set(range(len(rows)))-used
  if len(rest)!=2:raise ValueError('row_coverage')
  card=[];balances=[]
  for rid in rest:
   p,sense=rows[rid];coeffs={p.get((bi,),Q(0))for bi in binaries}
   if sense=='<='and len(coeffs)==1 and next(iter(coeffs))>0 and set(p)-{()}=={(bi,)for bi in binaries}:card.append((p,next(iter(coeffs))))
   elif sense=='=='and set(p)-{()}=={(x,)for x in xdata}:
    weights={x:p[(x,)]for x in xdata}
    if all(w<0 for w in weights.values()):p={k:-v for k,v in p.items()};weights={x:-w for x,w in weights.items()}
    if not all(w>0 for w in weights.values()):raise ValueError('balance_weight_sign')
    balances.append((weights,-p.get((),Q(0))))
   else:raise ValueError('cardinality_or_balance_shape')
  if len(card)!=1 or len(balances)!=1:raise ValueError('balance_coverage')
  p,scale=card[0];K=-p.get((),Q(0))/scale
  if K.denominator!=1 or not 0<=K<=n:raise ValueError('cardinality_value')
  if K!=1:raise ValueError('requires_at_most_one_activation')
  weights,R=balances[0];resource_caps=[]
  for x,block in xdata.items():
   xu=float(vs[x].ub);cap=min(block['activation_upper'],Q.from_float(xu))if math.isfinite(xu)else block['activation_upper'];resource_caps.append(weights[x]*cap)
  if len(set(resource_caps))!=1 or resource_caps[0]<=0:raise ValueError('unequal_weighted_capacities')
  H=resource_caps[0]
  if R<0 or R>K*H:raise ValueError('balance_outside_cardinality_capacity')
  full=int(R//H);residual=R-full*H;balance=dict(weights=[weights[x]for x in sorted(xdata)],R=R,H=H,full=full,residual=residual,partial=int(residual>0))
  data=dict(balance=balance,n=n,z=z,L=L,U=U,state_coefficients=state_coefficients,K=int(K),blocks=[xdata[x]for x in sorted(xdata)],bounds=[(str(v.var_type),float(v.lb),float(v.ub))for v in vs]);signature=hashlib.sha256(json.dumps(data,default=str,sort_keys=True).encode()).hexdigest();return dict(status='admitted_single_active_core',data=data,signature=signature,full_scan=True)
 except (ValueError,KeyError,OverflowError,ZeroDivisionError,AttributeError,RecursionError)as error:return dict(status='not_admitted',reason=str(error),full_scan=True)
