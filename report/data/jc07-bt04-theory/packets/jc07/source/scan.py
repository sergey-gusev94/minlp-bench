"""Bounded read-only default-reader recognition; no solves or solver changes."""
from pathlib import Path
from fractions import Fraction as F
import csv,json,hashlib,math,inspect
from collections import Counter
from discopt.modeling import from_nl
ROOT=Path(__file__).resolve().parents[1]
CORPUS=Path('/home/sgusev/minlp-bench-data/minlplib/nl')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def add(a,b,scale=F(1)):
 d=dict(a)
 for k,v in b.items():d[k]=d.get(k,F(0))+scale*v
 return {k:v for k,v in d.items() if v}
def mul(a,b):
 d={}
 for k,v in a.items():
  for l,w in b.items():
   t=tuple(sorted(k+l))
   if len(t)>2:raise ValueError('degree > 2')
   d[t]=d.get(t,F(0))+v*w
 return {k:v for k,v in d.items() if v}
def poly(e):
 cls=type(e).__name__
 if cls=='Constant':return {():F(float(e.value))} if float(e.value) else {}
 if cls=='Variable':return {(e._index,):F(1)}
 if cls=='UnaryOp' and e.op in ('neg','-'):return {k:-v for k,v in poly(e.operand).items()}
 if cls=='BinaryOp':
  a,b=poly(e.left),poly(e.right)
  if e.op=='+':return add(a,b)
  if e.op=='-':return add(a,b,-1)
  if e.op=='*':return mul(a,b)
  if e.op=='/' and set(b)=={()}:return {k:v/b[()] for k,v in a.items()}
  if e.op=='**' and set(b)=={()} and b[()]==2:return mul(a,a)
 raise ValueError('unsupported '+cls+':'+str(getattr(e,'op','')))
def enc(p):return [[list(k),str(v)] for k,v in sorted(p.items())]
def bounds(v):
 return [str(F(float(z))) if math.isfinite(float(z)) else str(float(z)) for z in (v._lb,v._ub)]
def interval(p,bs):
 lo=hi=F(0)
 for mon,c in p.items():
  if not mon:a=b=F(1)
  else:
   vs=[[F(bs[i][0]),F(bs[i][1])] for i in mon]
   if len(mon)==2 and mon[0]==mon[1]:
    a=min(x*x for x in vs[0]) if not vs[0][0]<=0<=vs[0][1] else F(0);b=max(x*x for x in vs[0])
   elif len(mon)==2:
    vv=[x*y for x in vs[0] for y in vs[1]];a,b=min(vv),max(vv)
   else:a,b=vs[0]
  lo+=min(c*a,c*b);hi+=max(c*a,c*b)
 return str(lo),str(hi)
def main():
 names=(ROOT/'inputs/harness/sets/full.txt').read_text().split(); meta={r['name']:r for r in csv.DictReader(open(ROOT/'inputs/harness/instancedata.csv'),delimiter=';')}
 assert len(names)==len(set(names))==1609
 census=[]; selected=[]
 for name in names:
  p=CORPUS/(name+'.nl');r=meta[name];pick=(int(r['nvars'])<=60 and r['objtype']=='quadratic') or name.startswith('nvs')
  census.append({'name':name,'sha256':sha(p),'bytes':p.stat().st_size,'nvars':r['nvars'],'objtype':r['objtype'],'selected':pick})
  if pick:selected.append(name)
 results=[];candidates=[]
 for name in selected:
  p=CORPUS/(name+'.nl');entry={'name':name,'sha256':sha(p)}
  try:
   m=from_nl(str(p));bs=[bounds(v) for v in m._variables];obj=poly(m._objective.expression)
   if str(m._objective.sense.value)=='maximize':obj={k:-v for k,v in obj.items()}
   rows=[]
   for c in m._constraints:
    try:cp=add(poly(c.body),{():F(float(c.rhs))},-1); rows.append({'sense':c.sense,'polynomial':enc(cp)})
    except Exception as exc:rows.append({'sense':c.sense,'failure':str(exc)})
   entry.update(variables=[{'index':i,'name':v.name,'type':v.var_type.value,'bounds':bs[i]} for i,v in enumerate(m._variables)],objective_min=enc(obj),original_sense=m._objective.sense.value,rows=rows)
   hits=[]
   for ri,row in enumerate(rows):
    if row['sense']!='==' or 'failure' in row:continue
    rp={tuple(k):F(v) for k,v in row['polynomial']}
    if any(len(k)>1 for k in rp):continue
    support=sorted(k[0] for k in rp if len(k)==1)
    if not 4<=len(support)<=12:continue
    for y in support:
     leaves=[i for i in support if i!=y]
     co=[rp[(i,)] for i in leaves]
     if not (all(v>0 for v in co) or all(v<0 for v in co)):continue
     if any(bs[i][0] in ('-inf','inf') or bs[i][1] in ('-inf','inf') or F(bs[i][0])>=F(bs[i][1]) for i in support):continue
     block={k:v for k,v in obj.items() if k and set(k)<=set(support)}
     if any(len(k)==2 and k[0]!=k[1] and y not in k for k in block):continue
     # Curvature after affine box normalization. Exact equality, no clustering.
     sign=1 if co[0]>0 else -1
     weights={i:sign*rp[(i,)]*(F(bs[i][1])-F(bs[i][0])) for i in leaves}
     nonpos=[i for i in leaves if block.get((i,i),F(0))<=0]
     t=len({weights[i] for i in nonpos})
     residual={k:v for k,v in obj.items() if k not in block}
     try:resbound=interval(residual,bs);failure=None
     except Exception as exc:resbound=None;failure=str(exc)
     hit={'name':name,'row':ri,'center':y,'leaves':leaves,'types_nonpositive':t,'nonpositive':nonpos,'normalized_weights':{str(i):str(v) for i,v in weights.items()},'block_objective':enc(block),'residual_objective':enc(residual),'residual_box_bound':resbound,'residual_failure':failure,'integrality_relaxed':any(v.var_type.value!='continuous' for v in m._variables),'whole_objective_in_block':all(not k or set(k)<=set(support) for k in obj)}
     hits.append(hit);candidates.append(hit)
   entry['hits']=hits
  except Exception as exc:entry['failure']=type(exc).__name__+': '+str(exc)
  results.append(entry)
 (ROOT/'source/census.json').write_text(json.dumps(census,indent=2)+'\n');(ROOT/'source/default-read-models.json').write_text(json.dumps(results,indent=2)+'\n');(ROOT/'source/candidates.json').write_text(json.dumps(candidates,indent=2)+'\n')
 for n in {h['name'] for h in candidates}: (ROOT/'source'/f'{n}.nl').write_bytes((CORPUS/f'{n}.nl').read_bytes())
 summary={'official':len(names),'selected':len(selected),'parsed':sum('failure' not in e for e in results),'failures':[{k:e[k] for k in ['name','failure']} for e in results if 'failure' in e],'candidate_count':len(candidates),'candidate_names':sorted({e['name'] for e in candidates}),'one_type_finite':sum(e['types_nonpositive']<=1 and e['residual_box_bound'] is not None for e in candidates),'selection':'all official metadata quadratic objectives <=60 vars, plus every official nvs prefix; equalities with 4..12 strictly bounded variables; center each variable; all other row coefficients same sign; star objective induced on row; complete residual box lower bound; no outcome filter'}
 (ROOT/'source/summary.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps(summary,indent=2))
 if candidates:print([(h['name'],h['row'],h['center'],h['types_nonpositive'],h['whole_objective_in_block'],h['residual_box_bound']) for h in candidates])
if __name__=='__main__':main()
