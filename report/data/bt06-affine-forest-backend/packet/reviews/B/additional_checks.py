"""Reviewer B independent bounded checks. Only loads copied new packet checker."""
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
import json,random,runpy,hashlib
R=Path(__file__).parent;P=R.parent.parent
M=runpy.run_path(str(R/'run/exact_check.py'))

def affine_interval(a,I):
 l,u=I
 if a>0:return (None if l is None else a*l,None if u is None else a*u)
 return (None if u is None else a*u,None if l is None else a*l)
def intersect(A,B):
 l=A[0] if B[0] is None else B[0] if A[0] is None else max(A[0],B[0])
 u=A[1] if B[1] is None else B[1] if A[1] is None else min(A[1],B[1])
 if l is not None and u is not None and l>u:raise ValueError('empty')
 return l,u
def total(Is):
 return (sum((x[0] for x in Is),F(0)) if all(x[0] is not None for x in Is) else None,
         sum((x[1] for x in Is),F(0)) if all(x[1] is not None for x in Is) else None)
def nearzero(I):
 l,u=I
 return l if l is not None and l>0 else u if u is not None and u<0 else F(0)
def interval_forest(bounds,rows):
 n=len(bounds);adj=[[] for _ in range(n+len(rows))]
 for r,(d,s,h) in enumerate(rows):
  if not d:
   if (s=='=' and h!=0) or (s=='<=' and h<0):return None
  for j in d:adj[j].append(n+r);adj[n+r].append(j)
 seen=set();value={};parents={};children={};roots=[];Iv={};plans={}
 try:
  for root in range(n):
   if root in seen:continue
   stack=[root];parents[root]=None;order=[];roots.append(root)
   while stack:
    v=stack.pop();seen.add(v);order.append(v);children[v]=[w for w in adj[v] if w!=parents[v]]
    for w in children[v]:
     assert w not in parents,'cycle in reviewer fixture';parents[w]=v;stack.append(w)
   for v in reversed(order):
    if v<n:
     I=intersect(bounds[v],bounds[v])
     for w in children[v]:I=intersect(I,Iv[w])
    else:
     d,s,h=rows[v-n];cs=children[v];Js=[affine_interval(d[j],Iv[j]) for j in cs];L,U=total(Js)
     if s=='=':I=(None if U is None else h-U,None if L is None else h-L)
     else:I=(None,None if L is None else h-L)
     I=affine_interval(1/d[parents[v]],I);plans[v]=(cs,Js,L,U)
    Iv[v]=I
  for root in roots:
   stack=[(root,nearzero(Iv[root]))]
   while stack:
    v,x=stack.pop()
    if v<n:
     value[v]=x
     stack.extend((w,x) for w in children[v])
    else:
     d,s,h=rows[v-n];cs,Js,L,U=plans[v];demand=h-d[parents[v]]*x
     target=demand if s=='=' else nearzero(intersect((L,U),(None,demand)))
     # Suffix sums avoid infinity subtraction and quadratic residual summation.
     suffix=[(F(0),F(0))]*(len(cs)+1)
     for k in range(len(cs)-1,-1,-1):suffix[k]=total([Js[k],suffix[k+1]])
     for k,j in enumerate(cs):
      sl,su=suffix[k+1];feasible=(None if su is None else target-su,None if sl is None else target-sl)
      z=nearzero(intersect(Js[k],feasible));target-=z;stack.append((j,z/d[j]))
     assert target==0
  out=[value[j] for j in range(n)]
  for x,(l,u) in zip(out,bounds):assert (l is None or l<=x) and (u is None or x<=u)
  for d,s,h in rows:
   a=sum((v*out[j] for j,v in d.items()),F(0));assert a==h if s=='=' else a<=h
  return out
 except ValueError:return None

def raw_eval(m,x):
 n=len(m['bounds']);assert len(x)==n
 for xj,b in zip(x,m['bounds']):assert F(b[0])<=xj<=F(b[1])
 for r in m['rows']:
  a=sum((F(v)*x[j] for j,v in r['terms']),F(0));h=F(r['rhs']);assert a==h if r['sense']=='=' else a<=h
 return F(m.get('constant',0))+sum((F(c)*xj for c,xj in zip(m['cost'],x)),F(0))
def independent_vertex(m):
 n=len(m['bounds']);equations=[]
 for r in m['rows']:
  a=[F(0)]*n
  for j,v in r['terms']:a[j]+=F(v)
  equations.append(a+[F(r['rhs'])])
 for j,(l,u) in enumerate(m['bounds']):
  a=[F(0)]*n;a[j]=F(1);equations.extend([a+[F(l)],a+[F(u)]])
 best=None
 for ix in combinations(range(len(equations)),n):
  A=[equations[i][:] for i in ix];valid=True
  for j in range(n):
   pivot=next((i for i in range(j,n) if A[i][j]!=0),None)
   if pivot is None:valid=False;break
   A[j],A[pivot]=A[pivot],A[j];q=A[j][j];A[j]=[v/q for v in A[j]]
   for i in range(n):
    if i!=j:
     q=A[i][j];A[i]=[v-q*w for v,w in zip(A[i],A[j])]
  if not valid:continue
  x=[A[i][-1] for i in range(n)]
  try:q=raw_eval(m,x)
  except AssertionError:continue
  if best is None or q<best:best=q
 return best

def prices(m,x):
 b,c,c0,rows,adj=M['normal'](m);n=len(b);prbounds=[]
 for d,s,h in rows:
  activity=sum((a*x[j] for j,a in d.items()),F(0))
  prbounds.append((None,None) if s=='=' else (F(0),None) if activity==h else (F(0),F(0)))
 rr=[]
 for j,(l,u) in enumerate(b):
  if l==u:continue
  d={r:a[j] for r,(a,s,h) in enumerate(rows) if j in a}
  if x[j]==l:rr.append(({r:-a for r,a in d.items()},'<=',c[j]))
  elif x[j]==u:rr.append((d,'<=',-c[j]))
  else:rr.append((d,'=',-c[j]))
 pi=interval_forest(prbounds,rr);assert pi is not None
 lo=[];up=[]
 for j,(l,u) in enumerate(b):
  r=c[j]+sum((d.get(j,F(0))*p for (d,s,h),p in zip(rows,pi)),F(0))
  lo.append(max(r,F(0)) if x[j]==l else F(0));up.append(max(-r,F(0)) if x[j]==u else F(0))
 assert M['certcheck'](m,pi,lo,up)==raw_eval(m,x)
 return dict(rowprice=list(map(str,pi)),lower=list(map(str,lo)),upper=list(map(str,up)))

rng=random.Random(724771);cases=[]
for k in range(72):
 n=rng.randrange(1,5);bounds=[]
 for j in range(n):
  l=F(rng.randrange(-2,2),rng.randrange(1,4));u=l+F(rng.randrange(0,5),rng.randrange(1,4));bounds.append([str(l),str(u)])
 rows=[];i=1
 while i<n:
  p=rng.randrange(i);q=rng.randrange(1,n-i+1);js=[p]+list(range(i,i+q));i+=q
  terms=[]
  for j in js:
   a=F(rng.choice([-3,-1,1,2]),rng.randrange(1,4));terms.extend([[j,str(a+1)],[j,-1],[j,0]])
  rows.append(dict(terms=terms,sense=rng.choice(['<=','=']),rhs=str(F(rng.randrange(-4,5),rng.randrange(1,4)))))
 if k%3==0:
  rows.append(dict(terms=[[rng.randrange(n),rng.choice([-2,1,3])]],sense=rng.choice(['<=','=']),rhs=rng.randrange(-2,4)))
 cases.append(dict(name='reviewer-B-'+str(k),bounds=bounds,cost=[str(F(rng.randrange(-3,4),rng.randrange(1,4))) for _ in range(n)],constant=str(F(rng.randrange(-3,4),7)),rows=rows))
(R/'additional-fixtures.json').write_text(json.dumps(cases,indent=2)+'\n')
results=[]
for m in cases:
 optimum=independent_vertex(m)
 try:
  q,x,p=M['optimize'](m);assert optimum==q;assert raw_eval(m,x)==q
  cert=prices(m,x);results.append(dict(name=m['name'],status='optimal',value=str(q),point=list(map(str,x)),certificate=cert))
 except M['Empty']:
  assert optimum is None;results.append(dict(name=m['name'],status='infeasible'))
# A point in a flat optimum face, rather than a vertex, still has complementary prices.
flat=dict(bounds=[[0,1],[0,1]],cost=[2,-2],constant=3,rows=[dict(terms=[[0,1],[1,-1]],sense='=',rhs=0)])
flatcert=prices(flat,[F(1,2),F(1,2)])
# Unbounded interval fixtures exercise infinity flags without inf-inf.
unbounded=[
 dict(bounds=[[None,None],[None,None]],rows=[{'d':{'0':'1','1':'-2'},'sense':'=','rhs':'1'}]),
 dict(bounds=[['0',None],[None,'-1']],rows=[{'d':{'0':'-1','1':'2'},'sense':'<=','rhs':'-4'}]),
 dict(bounds=[['0',None]],rows=[{'d':{'0':'1'},'sense':'<=','rhs':'-1'}]),
 dict(bounds=[[None,None]],rows=[]),
]
uout=[]
for m in unbounded:
 b=[tuple(None if v is None else F(v) for v in I) for I in m['bounds']];rr=[({int(j):F(a) for j,a in r['d'].items()},r['sense'],F(r['rhs'])) for r in m['rows']]
 x=interval_forest(b,rr);uout.append(None if x is None else list(map(str,x)))
assert uout[2] is None and all(uout[i] is not None for i in [0,1,3])
(R/'unbounded-fixtures.json').write_text(json.dumps(unbounded,indent=2)+'\n')
# Copied new checker outputs reproduce author bytes exactly.
repro={}
for name in ['fixtures.json','chain-fixtures.json','results.json']:
 a=(P/'checker'/name).read_bytes();b=(R/'run'/name).read_bytes();assert a==b;repro[name]=hashlib.sha256(b).hexdigest()
out=dict(seed=724771,cases=results,flat_face_certificate=flatcert,unbounded_results=uout,reproduced_author_outputs=repro,limits='72 tiny extra fixtures, at most 4 vars; newly written interval prototype checks theory not linear native implementation')
(R/'additional-results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(cases=len(results),optimal=sum(r['status']=='optimal' for r in results),infeasible=sum(r['status']=='infeasible' for r in results),flat_face_certificate=flatcert,unbounded_results=uout,reproduced_author_outputs=repro),indent=2))
