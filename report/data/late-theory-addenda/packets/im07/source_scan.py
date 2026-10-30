"""Read-only bounded official source screen; no presolve or optimization."""
from pathlib import Path
from collections import Counter
import hashlib,json,sys,inspect
from fractions import Fraction as Q
from discopt.modeling import from_nl
from discopt.modeling.core import Variable,Constant,BinaryOp,UnaryOp,SumOverExpression,FunctionCall
import discopt
OUT=Path(__file__).resolve().parent
ROOT=Path('/home/sgusev/minlp-bench-data/minlplib/nl')
FULL=OUT/'inputs/harness/sets/full.txt'
names=[x.strip() for x in FULL.read_text().splitlines() if x.strip() and not x.startswith('#')]
names=[Path(x).stem for x in names]
rows=[]
def walk(e,seen,frac):
 if id(e) in seen:return
 seen.add(id(e))
 if len(seen)>100000:raise ValueError('AST visit cap')
 if type(e) is BinaryOp:
  if e.op=='**' and type(e.right) is Constant and 0<float(e.right.value)<1:
   frac.append(dict(exponent=float(e.right.value),base=str(e.left)[:200]))
  walk(e.left,seen,frac);walk(e.right,seen,frac)
 elif type(e) is UnaryOp:
  if e.op=='sqrt':frac.append(dict(exponent=.5,base=str(e.operand)[:200]))
  walk(e.operand,seen,frac)
 elif type(e) is FunctionCall:
  if e.func_name=='sqrt':frac.append(dict(exponent=.5,base=str(e.args[0])[:200]))
  for t in e.args:walk(t,seen,frac)
 elif type(e) is SumOverExpression:
  for t in e.terms:walk(t,seen,frac)
 elif type(e) not in (Variable,Constant):raise ValueError('unknown AST '+type(e).__name__)
for name in names:
 p=ROOT/(name+'.nl');payload=p.read_bytes()
 lines=payload.split(b'\n',10)[:10]
 h=[list(map(int,x.split(b'#')[0].split()))for x in lines[1:]]
 v,m=h[0][:2];n=(v-1)//3
 row=dict(name=name,sha256=hashlib.sha256(payload).hexdigest(),bytes=len(payload),variables=v,constraints=m,discrete_counts=h[5],encoding=chr(payload[0]))
 row['small_shape']=v==3*n+1 and 1<=n<=8 and 2*n+2<=m<=min(32,2*n+10)
 row['small_discrete_shape']=row['small_shape'] and sum(h[5])==n
 if v>200 or len(payload)>2*1024*1024:row['status']='size_gate'
 else:
  try:
   model=from_nl(str(p));fs=[];walk(model._objective.expression,set(),fs)
   row.update(status='read',actual_variables=len(model._variables),actual_rows=len(model._constraints),fractional_objective_atoms=fs)
   # All small potential literal fits receive full original row/domain capture.
   if row['small_discrete_shape'] or fs:
    row['domains']=[dict(name=x.name,kind=str(x.var_type),lb=float(x.lb).hex(),ub=float(x.ub).hex())for x in model._variables]
    row['objective']=str(model._objective.expression)
    row['original_rows']=[dict(index=i,sense=r.sense,body=str(r.body),rhs=float(r.rhs))for i,r in enumerate(model._constraints)]
  except Exception as e:row.update(status='read_or_AST_failure',error=type(e).__name__+': '+str(e)[:300])
 rows.append(row)
mods={}
for path in [Path(discopt.__file__).parent/'modeling/core.py',Path(discopt.__file__).parent/'_rust.abi3.so']:
 mods[str(path)]=hashlib.sha256(path.read_bytes()).hexdigest()
summary=dict(total=len(rows),small_shapes=sum(r['small_shape'] for r in rows),small_discrete_shapes=[r['name']for r in rows if r['small_discrete_shape']],statuses=dict(Counter(r['status'] for r in rows)),fractional_objectives=[dict(name=r['name'],atoms=len(r.get('fractional_objective_atoms',[])))for r in rows if r.get('fractional_objective_atoms')],python=sys.executable,modules=mods,limits='v<=200 and bytes<=2MiB, AST<=100000 identities per objective; no solves/presolve; original complete small-shape only, no transformed fits')
(OUT/'source-scan.json').write_text(json.dumps(dict(summary=summary,rows=rows),indent=2)+'\n')
print(json.dumps(summary,indent=2))
