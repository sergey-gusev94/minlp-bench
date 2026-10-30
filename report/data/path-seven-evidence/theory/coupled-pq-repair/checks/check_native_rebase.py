"""Exact post-observation replay; no solver imports or native mutation.
Rebase two retained terminal bases to each captured binary64 row family.
All arithmetic interprets floats as exact dyadic rationals.
"""
from pathlib import Path
from fractions import Fraction as F
import json,time
O=Path(__file__).resolve().parents[1]
A=O/'antecedents/notes/research-20261026-bound-tightening/directions/retained-certificate-acquisition/acquisition.json'
a=json.loads(A.read_text());trace=json.loads((O/'source-gate/pooling_adhya2pq-baseline-trace.json').read_text())
def dot(a,b):return sum((x*y for x,y in zip(a,b)),F(0))
def solve(a,b):
 m=[list(r)+[v] for r,v in zip(a,b)];n=len(b)
 for j in range(n):
  k=next(k for k in range(j,n) if m[k][j]);m[j],m[k]=m[k],m[j]
  t=m[j][j];m[j]=[v/t for v in m[j]]
  for k in range(n):
   if k!=j:
    t=m[k][j];m[k]=[v-t*w for v,w in zip(m[k],m[j])]
 return [r[-1] for r in m]
def bad(z,lp):
 rows=[];bounds=[]
 for i,(row,rhs) in enumerate(zip(lp['A_ub'],lp['b_ub'])):
  d=sum((F(c)*z[j] for j,c in enumerate(row) if c),F(0))-F(rhs)
  if d>0:rows.append({'row':i,'excess':str(d)})
 for i,(lo,hi) in enumerate(lp['bounds']):
  if not F(lo)<=z[i]<=F(hi):bounds.append(i)
 return {'rows':rows,'bounds':bounds}
def addaux(z):return z+z[13:]
results=[]
for bi,b in enumerate(trace['builds']):
 start=time.perf_counter();lp=b['lp'];m=[{j:F(v) for j,v in enumerate(r) if v} for r in lp['A_ub']];rhs=list(map(F,lp['b_ub']));c=list(map(F,lp['c']));n=len(c)
 assert n==53 and len(m)==175 and not lp['build_truncated'] and F(lp['obj_offset'])==0
 # Check source map + all source-side rows against exact float(decimal) values.
 import importlib.util
 parser=O/'antecedents/notes'/a['parser'];spec=importlib.util.spec_from_file_location('raw',parser);raw=importlib.util.module_from_spec(spec);spec.loader.exec_module(raw)
 d=raw.read(O/'antecedents/notes'/a['source'])
 for i in range(35):
  row=d['rows'][i];assert not row['quad'] and row['lo']=='-INF'
  assert m[120+i]=={v:F(float(c)) for v,c in row['lin'].items() if c}
  assert rhs[120+i]==F(float(row['hi']))
 assert c==[F(float(d['obj'].get(v,0))) for v in range(n)]
 assert trace['model']['terms']['bilinear']==[[i,(5 if i<2 else 9)+j] for i in range(5) for j in range(4)]
 assert b['varmap']['bilinear']=={str(tuple(pair)):33+k for k,pair in enumerate(trace['model']['terms']['bilinear'])}
 # Bind the entire 175-row layout, including all selected and unselected products.
 for k,pair in enumerate(trace['model']['terms']['bilinear']):
  q,y=pair;w=33+k;orig=13+k;D=F(lp['bounds'][y][1])
  assert tuple(map(F,lp['bounds'][q]))==(F(0),F(1)) and F(lp['bounds'][y][0])==0
  expected=[({w:-F(1)},F(0)),({q:D,y:F(1),w:-F(1)},D),
            ({q:-D,w:F(1)},F(0)),({y:-F(1),w:F(1)},F(0))]
  # Native order can permute the two upper planes. Match exact coefficient maps.
  actual=[(m[6*k+i],rhs[6*k+i]) for i in range(4)]
  for coeff,side in expected:
   coeff={v:c for v,c in coeff.items() if c}
   matches=[i for i,(r,bound) in enumerate(actual) if r==coeff and bound>=side]
   assert matches;actual.pop(matches[0])
  assert not actual
  assert m[6*k+4]=={orig:F(1),w:-F(1)} and rhs[6*k+4]==0
  assert m[6*k+5]=={orig:-F(1),w:F(1)} and rhs[6*k+5]==0
 for i,qs in enumerate([[0,1],[2,3,4]]):
  for j in range(4):
   r=159+8*i+2*j;y=5+4*i+j
   coeff={33+4*q+j:F(1) for q in qs};coeff[y]=-F(1)
   assert m[r]==coeff and rhs[r]==0
   assert m[r+1]=={v:-c for v,c in coeff.items()} and rhs[r+1]==0
 for r,qs in [(155,[0,1]),(157,[2,3,4])]:
  assert m[r]=={q:F(1) for q in qs} and rhs[r]==1
  assert m[r+1]=={q:-F(1) for q in qs} and rhs[r+1]==-1
 # For each terminal retain its known active-capacity/quality/zero support basis.
 z=[F(0)]*33
 for term,rows,zeros in [(1,[128,138,140],[0,4]),(3,[130,149,154],[0,3])]:
  inds=[13+4*i+term for i in range(5)]
  mat=[[m[r].get(v,F(0)) for v in inds] for r in rows]+[[F(i==j) for i in range(5)] for j in zeros]
  vals=solve(mat,[rhs[r] for r in rows]+[F(0)]*2)
  for v,val in zip(inds,vals):z[v]=val
 for pool,qs in enumerate([[0,1],[2,3,4]]):
  ys=[5+4*pool+j for j in range(4)]
  for j,y in enumerate(ys):z[y]=sum(z[13+4*q+j] for q in qs)
  # Unit q lower/upper interval from canonical planes at these y/W;
  # actual native aux boxes/rows are checked independently below.
  lowers=[];uppers=[]
  for q in qs:
   lo=F(0);hi=F(1)
   for j,y in enumerate(ys):
    w=z[13+4*q+j];D=F(lp['bounds'][y][1]);assert F(lp['bounds'][y][0])==0
    if D:
     lo=max(lo,w/D);hi=min(hi,(w-z[y]+D)/D)
    else:assert w==z[y]==0
   lowers.append(lo);uppers.append(hi)
  assert sum(lowers)<=1<=sum(uppers)
  qv=lowers[:];left=1-sum(qv)
  for k in range(len(qs)):
   inc=min(left,uppers[k]-qv[k]);qv[k]+=inc;left-=inc
  assert left==0
  for q,val in zip(qs,qv):z[q]=val
 full=addaux(z);assert bad(full,lp)=={'rows':[],'bounds':[]}
 # Rebase the supplied nonnegative row multipliers; correct every residual
 # sign with the actual finite column box. No status/dual-vector authority.
 lam=[F(0)]*len(m)
 for r,v in a['lower_certificate']['raw_upper_multipliers'].items():lam[120+int(r)]=F(v)
 assert all(v>=0 for v in lam)
 residual=c[:]
 for i,row in enumerate(m):
  if lam[i]:
   for j,v in row.items():residual[j]+=lam[i]*v
 floor=-dot(lam,rhs)+sum(v*F(lp['bounds'][j][0 if v>=0 else 1]) for j,v in enumerate(residual))
 value=dot(c,full);assert floor<=value
 pools=[]
 for pool,qs in enumerate([[0,1],[2,3,4]]):
  p=z[:];ys=[5+4*pool+j for j in range(4)];T=sum(z[y] for y in ys)
  for q in qs:
   p[q]=sum(z[13+4*q+j] for j in range(4))/T if T else z[q]
   for j,y in enumerate(ys):p[13+4*q+j]=p[q]*z[y]
  fail=bad(addaux(p),lp)
  assert dot(c,addaux(p))==value
  pools.append({'pool':pool,'point':list(map(str,addaux(p))),'violations':fail,'value':str(value),'pass':not fail['rows'] and not fail['bounds']})
 old=list(map(F,a['current_point']));oldP=old[:];oldP[0]=0;oldP[1]=1
 assert pools[0]['pass'] and not pools[1]['pass']
 assert value-floor<F(1,10**10)
 results.append({'build':bi,'old_decimal_primal_violations':bad(addaux(old),lp),'old_decimal_P_violations':bad(addaux(oldP),lp),'rebased_primal':list(map(str,full)),'primal_value':str(value),'valid_floor':str(floor),'gap':str(value-floor),'gap_float':float(value-floor),'residual':list(map(str,residual)),'pools':pools,'seconds_observed':time.perf_counter()-start,'acquisition':'sparse replay; two exact 5x5 primal basis solves + q interval allocation + complete 175-row/53-box replay + residual-corrected supplied dual; external post-observation, not native point capture','future_authority':'none: fixed captured states only; unsupported family changes require new validation'})
print(json.dumps({'status':'PASS','builds':results},indent=2))
