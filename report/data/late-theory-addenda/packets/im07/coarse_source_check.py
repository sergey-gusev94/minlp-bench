"""Ignore raw row counts, which may expand in the actual NL reader."""
from pathlib import Path
from fractions import Fraction as Q
import json,hashlib
from discopt.modeling import from_nl
from discopt.modeling.core import BinaryOp,UnaryOp,SumOverExpression,FunctionCall,Constant,Variable
OUT=Path(__file__).resolve().parent
ROOT=Path('/home/sgusev/minlp-bench-data/minlplib/nl')
screen=json.loads((OUT/'source-scan.json').read_text());records=[]
for row in screen['rows']:
 v=row['variables'];n=(v-1)//3
 if not(1<=n<=8 and v==3*n+1 and sum(row['discrete_counts'])==n):continue
 p=ROOT/(row['name']+'.nl');raw=p.read_bytes()
 if hashlib.sha256(raw).hexdigest()!=row['sha256']:raise ValueError('changed source')
 m=from_nl(str(p));stack=[m._objective.expression];seen=set();roots=0
 while stack:
  e=stack.pop()
  if id(e) in seen:continue
  seen.add(id(e))
  if len(seen)>100000:raise ValueError('visit cap')
  if type(e) is BinaryOp:
   if e.op=='**' and type(e.right) is Constant and Q(float(e.right.value))==Q(1,2):roots+=1
   stack.extend((e.left,e.right))
  elif type(e) is UnaryOp:
   if e.op=='sqrt':roots+=1
   stack.append(e.operand)
  elif type(e) is FunctionCall:
   if e.func_name=='sqrt':roots+=1
   stack.extend(e.args)
  elif type(e) is SumOverExpression:stack.extend(e.terms)
  elif type(e) not in (Constant,Variable):raise ValueError('unsupported syntax')
 if roots:raise ValueError('requires source reconsideration')
 (OUT/'inputs/official'/p.name).write_bytes(raw)
 records.append(dict(name=row['name'],sha256=row['sha256'],raw_variables=v,raw_rows=row['constraints'],actual_variables=len(m._variables),actual_rows=len(m._constraints),sqrt_nodes=roots,domains=[dict(name=x.name,kind=str(x.var_type),lb=float(x.lb).hex(),ub=float(x.ub).hex())for x in m._variables],objective=str(m._objective.expression),rows=[dict(index=i,sense=r.sense,body=str(r.body),rhs=float(r.rhs))for i,r in enumerate(m._constraints)],disposition='No sqrt objective atom: existing literal core impossible regardless of row omissions/expansion.'))
(OUT/'coarse-source-check.json').write_text(json.dumps(dict(rule='Only 3n+1 original coordinates, 1<=n<=8, and n total discrete coordinates; raw row counts ignored.',records=records),indent=2)+'\n')
print(json.dumps(dict(candidates=[r['name'] for r in records],sqrt_counts=[r['sqrt_nodes']for r in records],status='PASS')))
