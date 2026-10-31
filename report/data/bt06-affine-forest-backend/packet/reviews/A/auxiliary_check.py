"""Reviewer A's new independent interval/dual recovery check; no archive imports."""
from pathlib import Path
from fractions import Fraction as F
import json
A=Path(__file__).resolve().parent;P=A.parents[1]
def lowmax(x,y):return y if x is None else x if y is None else max(x,y)
def upmin(x,y):return y if x is None else x if y is None else min(x,y)
def meet(x,y):
 z=(lowmax(x[0],y[0]),upmin(x[1],y[1]));assert z[0] is None or z[1] is None or z[0]<=z[1],('empty',z);return z
def near(z):
 l,u=z
 if l is not None and l>0:return l
 if u is not None and u<0:return u
 return F(0)
def scale(z,a):
 v=tuple(None if x is None else x*a for x in z)
 return v if a>0 else v[::-1]
def sums(z):return (None if any(l is None for l,u in z) else sum((l for l,u in z),F(0)),None if any(u is None for l,u in z) else sum((u for l,u in z),F(0)))
def forest_feasible(bounds,rows):
 n=len(bounds);adj=[[] for _ in range(n+len(rows))]
 for r,(d,s,h) in enumerate(rows):
  if not d:assert h==0 if s=='=' else h>=0
  for j in d:adj[j].append(n+r);adj[n+r].append(j)
 seen=set();value=[None]*n;domain={};plan={}
 for root in range(n):
  if root in seen:continue
  par={root:None};order=[];stack=[root]
  while stack:
   v=stack.pop();assert v not in seen;seen.add(v);order.append(v)
   for w in adj[v]:
    if w!=par[v]:par[w]=v;stack.append(w)
  child={v:[w for w in adj[v] if w!=par[v]] for v in order}
  for v in reversed(order):
   if v<n:
    z=bounds[v]
    for w in child[v]:z=meet(z,domain[w])
    domain[v]=z
   else:
    d,s,h=rows[v-n];p=par[v];cs=child[v];zs=[scale(domain[j],d[j]) for j in cs];L,U=sums(zs)
    lo=None if s=='<=' or U is None else h-U;up=None if L is None else h-L
    domain[v]=scale((lo,up),1/d[p]);plan[v]=(p,cs,zs)
  stack=[(root,near(domain[root]))]
  while stack:
   v,t=stack.pop()
   if v<n:
    value[v]=t;stack.extend((w,t) for w in child[v])
   else:
    d,s,h=rows[v-n];p,cs,zs=plan[v];bound=h-d[p]*t
    L,U=sums(zs);target=bound if s=='=' else near(meet((L,U),(None,bound)))
    suffix=[(F(0),F(0))]*(len(cs)+1)
    for k in range(len(cs)-1,-1,-1):suffix[k]=sums([zs[k],suffix[k+1]])
    for k,j in enumerate(cs):
     l,u=suffix[k+1];z=meet(zs[k],(None if u is None else target-u,None if l is None else target-l));y=near(z);target-=y;stack.append((j,y/d[j]))
    assert target==0
 for (l,u),x in zip(bounds,value):assert (l is None or l<=x) and (u is None or x<=u)
 for d,s,h in rows:
  act=sum((a*value[j] for j,a in d.items()),F(0));assert act==h if s=='=' else act<=h
 return value

def raw(m):
 b=[tuple(F(t) for t in z) for z in m['bounds']];c=list(map(F,m['cost']));rows=[]
 for r in m['rows']:
  d={}
  for j,a in r['terms']:d[j]=d.get(j,F(0))+F(a)
  rows.append(({j:a for j,a in d.items() if a},r['sense'],F(r['rhs'])))
 return b,c,rows

def recover(m,x):
 b,c,rows=raw(m);pb=[]
 for d,s,h in rows:
  act=sum((a*x[j] for j,a in d.items()),F(0));assert act==h if s=='=' else act<=h
  pb.append((None,None) if s=='=' else (F(0),None) if act==h else (F(0),F(0)))
 pr=[]
 for j,((l,u),z) in enumerate(zip(b,x)):
  d={r:row[0][j] for r,row in enumerate(rows) if j in row[0]}
  if l==u:continue
  if z==l:pr.append(({r:-a for r,a in d.items()},'<=',c[j]))
  elif z==u:pr.append((d,'<=',-c[j]))
  else:pr.append((d,'=',-c[j]))
 pi=forest_feasible(pb,pr);alpha=[];beta=[]
 for j,(l,u) in enumerate(b):
  residual=c[j]+sum((d.get(j,F(0))*p for (d,s,h),p in zip(rows,pi)),F(0))
  a=max(residual,F(0)) if x[j]==l else F(0);v=max(-residual,F(0)) if x[j]==u else F(0)
  assert residual-a+v==0;alpha.append(a);beta.append(v)
 dual=F(m.get('constant',0))-sum((h*p for (d,s,h),p in zip(rows,pi)),F(0))+sum((l*a-u*v for (l,u),a,v in zip(b,alpha,beta)),F(0))
 primal=F(m.get('constant',0))+sum((a*z for a,z in zip(c,x)),F(0));assert primal==dual
 return dict(value=str(primal),prices=list(map(str,pi)),lower=list(map(str,alpha)),upper=list(map(str,beta)))
models=json.loads((P/'checker/fixtures.json').read_text());results=json.loads((P/'checker/results.json').read_text())['fixtures'];out=[]
for m,r in zip(models,results):
 if r['status']=='optimal':out.append(dict(name=m['name'],**recover(m,list(map(F,r['point'])))))
# Additional non-vertex optimal point, strict inequality, equality, singleton,
# and unbounded-auxiliary domains. Each input is completely retained below.
extra=[
 dict(bounds=[[0,1],[0,1],[2,2]],cost=[1,-1,-3],rows=[dict(terms=[[0,1],[1,-1]],sense='=',rhs=0)],point=['1/2','1/2',2]),
 dict(bounds=[[0,1],[0,1]],cost=[-1,0],rows=[dict(terms=[[0,1],[1,1]],sense='<=',rhs=3)],point=[1,'1/2'])]
for i,m in enumerate(extra):out.append(dict(name='additional-'+str(i),**recover(m,list(map(F,m['point'])))))
(A/'auxiliary-inputs.json').write_text(json.dumps(extra,indent=2)+'\n')
(A/'auxiliary-results.json').write_text(json.dumps(dict(recovered=len(out),results=out),indent=2)+'\n')
print(json.dumps(dict(independently_recovered_dual_pairs=len(out),original=100,additional=2),indent=2))
