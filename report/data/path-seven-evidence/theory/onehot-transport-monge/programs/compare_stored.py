"""Read-only exact stored original-model comparison for one admitted fixture.
Narrow streaming polynomial observer, never a feature or source admission token.
"""
from pathlib import Path
from fractions import Fraction as F
import json,re,sys,hashlib
D=Path(__file__).resolve().parents[1];sys.path.insert(0,str(D/'programs'))
from census import source,sa
import discopt.modeling.core as c

def poly(expression,variables):
 out={};stack=[(expression,F(1))];work=0
 def scalar(v):
  if getattr(v,'shape',None)!=() or str(getattr(v,'dtype',None))!='float64':raise ValueError('unsupported scalar')
  return F(float(v))
 while stack:
  x,scale=stack.pop();work+=1
  if work>100000:raise ValueError('observer cap')
  if type(x) is c.Constant: mon=();scale*=scalar(x.value)
  elif type(x) is c.Variable: mon=(variables[id(x)],)
  elif type(x) is c.SumOverExpression:stack.extend((z,scale) for z in x.terms);continue
  elif type(x) is c.UnaryOp and x.op in ('neg','-'):stack.append((x.operand,-scale));continue
  elif type(x) is c.BinaryOp and x.op in ('+','-'):
   stack.extend(((x.left,scale),(x.right,scale if x.op=='+' else -scale)));continue
  elif type(x) is c.BinaryOp and x.op=='*':
   # Only products of literal constants and variables: no hidden partial domains.
   factors=[x];mon=[]
   while factors:
    z=factors.pop();work+=1
    if type(z) is c.BinaryOp and z.op=='*':factors.extend((z.left,z.right))
    elif type(z) is c.Constant:scale*=scalar(z.value)
    elif type(z) is c.Variable:mon.append(variables[id(z)])
    else:raise ValueError('nonmonomial product')
    if len(mon)>2 or work>100000:raise ValueError('degree/work cap')
   mon=tuple(sorted(mon))
  else:raise ValueError('unsupported operator')
  out[mon]=out.get(mon,F(0))+scale
 return tuple(sorted((mon,v) for mon,v in out.items() if v))
def normalized(s,p):
 return ('<=',tuple((m,-v) for m,v in p)) if s=='>=' else (s,p)
def main():
 name='crossdock_15x7';path=D/'inputs/corpus'/name;raw=json.loads((path/'source.json').read_text())
 expected_obj=tuple((tuple(m),F(v)) for m,v in raw['objective']);expected_rows=tuple(normalized(r['sense'],tuple((tuple(m),F(v)) for m,v in r['polynomial'])) for r in raw['rows'])
 m=c.from_nl(str(path/(name+'.nl')))
 for attr in ('_parameters','_complementarities','_gdp_factory_disjunctions','_gdp_factory_disjuncts','_builder_linear_blocks','_recentre_inner')+c.VALIDATION_GUARD_ATTRS:
  if getattr(m,attr,None):raise ValueError('extra model semantics '+attr)
 if m._num_builder_constraint_rows() or any(getattr(m,a,None) is not None for a in ('_builder','_builder_linear_objective','_builder_quadratic_objective')):raise ValueError('opaque model')
 if len(m._variables)!=len(raw['names']) or len(m._constraints)!=len(raw['rows']):raise ValueError('dimensions')
 variables={id(v):i for i,v in enumerate(m._variables)}
 for i,v in enumerate(m._variables):
  if v.name!='x'+str(i) or v._index!=i or v.model is not m or v.shape!=() or v.var_type.value not in ('integer','binary') or F(float(v.lb))!=0 or F(float(v.ub))!=1:raise ValueError('ordinal/domain')
 if m._objective.sense!=c.ObjectiveSense.MINIMIZE:raise ValueError('sense')
 actual_obj=poly(m._objective.expression,variables)
 actual_rows=tuple(normalized(r.sense,poly(r.body,variables)) for r in m._constraints)
 if any(r.rhs!=0 for r in m._constraints) or actual_obj!=expected_obj or actual_rows!=expected_rows:raise ValueError('Discopt full comparison mismatch')
 # Strictly parse the COMPLETE baseline SCIP original CIP serialization.
 cip=(D/'results'/(name+'-original.cip')).read_text().splitlines();domains=[];rows=[];obj=None
 for line in cip:
  if line.startswith('  [integer]'):
   z=re.fullmatch(r'  \[integer\] <i(\d+)>: obj=0, original bounds=\[0,1\]',line)
   if not z:raise ValueError('SCIP integer domain')
   domains.append(int(z[1]))
  elif line.startswith('  [continuous]'):
   if line!='  [continuous] <nlobjvar>: obj=1, original bounds=[-inf,+inf]':raise ValueError('carrier')
  elif line.startswith('  [nonlinear]'):
   prefix='  [nonlinear] <objcons>: ';suffix='-<nlobjvar> <= 0;'
   if obj is not None or not line.startswith(prefix) or not line.endswith(suffix):raise ValueError('objective carrier form')
   body=line[len(prefix):-len(suffix)];matches=list(re.finditer(r'\((\d+)\*<i(\d+)>\)\*<i(\d+)>',body))
   if '+'.join(z[0] for z in matches)!=body:raise ValueError('unparsed objective text')
   obj=tuple(sorted((tuple(sorted((int(z[2]),int(z[3])))),F(z[1])) for z in matches))
  elif line.startswith('  [linear]'):
   z=re.fullmatch(r'  \[linear\] <lc(\d+)>: (.*) (==|<=) (\d+);',line)
   if not z or int(z[1])!=len(rows):raise ValueError('row identity/sense')
   body=z[2].replace(' ','');terms=list(re.finditer(r'([+]?)(\d*)<i(\d+)>\[I\]',body))
   if ''.join(v[0] for v in terms)!=body:raise ValueError('unparsed row text')
   p=tuple(sorted([((),-F(z[4]))]+[((int(t[3]),),F(t[2] or 1)) for t in terms]));rows.append((z[3],p))
  elif line.startswith('  ['):raise ValueError('unparsed native variable/constraint')
 if '  Sense            : minimize' not in cip or sum(line.startswith('  [continuous]') for line in cip)!=1:raise ValueError('objective/carrier envelope')
 if domains!=list(range(len(raw['names']))) or obj!=expected_obj or tuple(rows)!=expected_rows:raise ValueError('SCIP full source comparison mismatch')
 out=dict(scope='ONE original raw fixture; exact integer coefficients/serialization, not general importer or modified-model qualification',discopt_complete_match=True,scip_original_cip_complete_match=True,n=len(domains),original_rows=len(rows),objective_terms=len(obj),source_sha256=hashlib.sha256((path/(name+'.nl')).read_bytes()).hexdigest())
 (D/'results/stored-comparison.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
if __name__=='__main__':main()
