"""Exact syntactic full-model fingerprint and explicit linear omitted-row parser."""
from fractions import Fraction as Q
import hashlib,json,math
from model_guard1548 import require_complete_expression_model
from discopt.modeling.core import Constant,Variable,UnaryOp,BinaryOp,SumOverExpression

def fingerprint(model):
 require_complete_expression_model(model);vs=model._variables;idx={id(v):i for i,v in enumerate(vs)};memo={}
 def walk(e):
  if id(e)in memo:return memo[id(e)]
  if isinstance(e,Constant):
   if e.value.size!=1 or not math.isfinite(float(e.value)):raise ValueError('fingerprint_constant_scope')
   out=['constant',str(Q.from_float(float(e.value)))]
  elif isinstance(e,Variable):out=['variable',idx[id(e)]]
  elif isinstance(e,UnaryOp)and e.op in ['neg','-']:out=['unary',e.op,walk(e.operand)]
  elif isinstance(e,BinaryOp)and e.op in ['+','-','*','/','**']:out=['binary',e.op,walk(e.left),walk(e.right)]
  elif isinstance(e,SumOverExpression):out=['sum',[walk(t)for t in e.terms]]
  else:raise ValueError('fingerprint_expression_scope')
  memo[id(e)]=out;return out
 if model._objective is None:raise ValueError('missing_objective')
 bounds=[]
 for v in vs:
  if v.shape!=()or math.isnan(float(v.lb))or math.isnan(float(v.ub))or v.lb>v.ub:raise ValueError('fingerprint_variable_scope')
  bounds.append([str(v.var_type),float(v.lb).hex(),float(v.ub).hex()])
 expression=model._objective.expr if hasattr(model._objective,'expr')else model._objective.expression
 data=dict(bounds=bounds,objective=[str(model._objective.sense),walk(expression)],rows=[[r.sense,walk(r.body)]for r in model._constraints])
 return hashlib.sha256(json.dumps(data,sort_keys=True).encode()).hexdigest()

def linear_row(model,index):
 idx={id(v):i for i,v in enumerate(model._variables)}
 def add(a,b,s=Q(1)):
  c={k:v for k,v in a.items()}
  for k,v in b.items():c[k]=c.get(k,Q(0))+s*v
  return {k:v for k,v in c.items()if v}
 def parse(e):
  if isinstance(e,Constant)and e.value.size==1 and math.isfinite(float(e.value)):return {-1:Q.from_float(float(e.value))}
  if isinstance(e,Variable):return {idx[id(e)]:Q(1)}
  if isinstance(e,UnaryOp)and e.op in ['neg','-']:return {k:-v for k,v in parse(e.operand).items()}
  if isinstance(e,SumOverExpression):
   out={}
   for t in e.terms:out=add(out,parse(t))
   return out
  if isinstance(e,BinaryOp):
   a,b=parse(e.left),parse(e.right)
   if e.op in ['+','-']:return add(a,b,Q(1)if e.op=='+'else Q(-1))
   if e.op=='*':
    if set(a)<={-1}:return {k:a.get(-1,Q(0))*v for k,v in b.items()}
    if set(b)<={-1}:return {k:b.get(-1,Q(0))*v for k,v in a.items()}
   if e.op=='/'and set(b)<={-1}and b.get(-1):return {k:v/b[-1]for k,v in a.items()}
  raise ValueError('omitted_row_not_linear')
 row=model._constraints[index]
 if row.sense not in ['<=','>=','==']:raise ValueError('omitted_row_sense')
 data=parse(row.body);return dict(index=index,sense=row.sense,constant=data.pop(-1,Q(0)),coefficients=sorted(data.items()))

def check_rows(rows,witness):
 w=list(map(Q,witness));out=[]
 for row in rows:
  value=Q(row['constant'])+sum(Q(c)*w[j]for j,c in row['coefficients']);sense=row['sense'];feasible=value<=0 if sense=='<='else value>=0 if sense=='>='else value==0
  out.append(dict(index=row['index'],value=value,feasible=feasible))
 return out
