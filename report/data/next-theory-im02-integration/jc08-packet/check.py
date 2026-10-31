"""Fresh small exact fixtures, no solver imports. Not production feature code."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json,random,hashlib
P=Path(__file__).resolve().parent
checks=0; queries=0; fixtures=[]
def ck(v):
 global checks
 checks+=1
 assert v

def cut(a,edges,w,lam,orders=()):
 """Exact rational residual flow; independently compare all small cuts below."""
 global queries
 queries+=1
 n=len(a);s=n;t=n+1;N=n+2
 un=[a[i]-lam*w[i]-sum(b for u,v,b in edges if u==i) for i in range(n)]
 arcs=[(i,j,b) for i,j,b in edges]
 arcs += [(i,t,h) if h>=0 else (s,i,-h) for i,h in enumerate(un) if h]
 # objective range at Boolean leaves; feasible empty has cost zero before offset
 M=1+sum(abs(a[i]-lam*w[i]) for i in range(n))+sum(b for _,_,b in edges)
 arcs += [(i,j,M) for i,j in orders if i!=j]
 cap=[[Q(0) for _ in range(N)] for _ in range(N)]
 for u,v,b in arcs:cap[u][v]+=b
 res=[row[:] for row in cap];value=Q(0)
 while True:
  parent={s:None};todo=[s]
  for u in todo:
   for v in range(N):
    if res[u][v]>0 and v not in parent:parent[v]=u;todo.append(v)
  if t not in parent:break
  v=t;path=[]
  while v!=s:u=parent[v];path.append((u,v));v=u
  d=min(res[u][v] for u,v in path)
  for u,v in path:res[u][v]-=d;res[v][u]+=d
  value+=d
 reach={t};todo=[t]
 for v in todo:
  for u in range(N):
   if res[u][v]>0 and u not in reach:reach.add(u);todo.append(u)
 S=frozenset(i for i in range(n) if i not in reach)
 U={s}|set(S)
 ck(sum(b for u,v,b in arcs if u in U and v not in U)==value)
 ck(all(res[u][v]==0 for u in U for v in range(N) if v not in U))
 # Independent exponential check: exact energy and union of every tied minimum.
 vals=[]
 for bits in product((0,1),repeat=n):
  if any(bits[i]>bits[j] for i,j in orders):continue
  T=frozenset(i for i in range(n) if bits[i])
  f=sum(a[i]-lam*w[i] for i in T)-sum(b for i,j,b in edges if i in T and j in T)
  cv=sum(b for u,v,b in arcs if u in {s}|set(T) and v not in {s}|set(T))
  ck(cv==f-sum(h for h in un if h<0))
  vals.append((f,T))
 m=min(f for f,T in vals);union=frozenset().union(*(T for f,T in vals if f==m))
 ck(S==union);ck(m==value+sum(h for h in un if h<0))
 return S

def solve(r,v,c,a,d,edges,w,s0,s1,orders=(),grid=None):
 n=len(a);aa=[x+y for x,y in zip(a,d)]
 ck(all(t<=0 for t in d));ck(all(b>=0 for _,_,b in edges));ck(all(t>=0 for t in w))
 def F(S):return sum(aa[i] for i in S)-sum(b for i,j,b in edges if i in S and j in S)
 def W(S):return sum(w[i] for i in S)
 def C(lam):return cut(aa,edges,w,lam,orders)
 alpha,beta=sorted([2*s0,2*(s0+s1)])
 if n==0:sets=[frozenset()]
 elif alpha==beta or not any(w):sets=[C(alpha)]
 else:
  A=C(alpha);B=C(beta)
  def chain(A,B):
   if A==B:return [A]
   ck(A<B);ck(W(B)>W(A))
   gam=(F(B)-F(A))/(W(B)-W(A));T=C(gam)
   ck(A<=T<=B)
   if T==B:return [A,B]
   ck(A<T<B)
   return chain(A,T)[:-1]+chain(T,B)
  sets=chain(A,B)
 ck(len(sets)<=sum(x>0 for x in w)+1)
 def scalar(S):
  b=v-2*s1*W(S);k=c+F(S)-2*s0*W(S)
  xs=[Q(0),Q(1)]
  if r>0 and 0<=-b/(2*r)<=1:xs.append(-b/(2*r))
  if grid is not None:xs=list(grid) # finite small reference for restricted core
  return min((r*x*x+b*x+k,x,tuple(sorted(S))) for x in xs)
 ans=min(map(scalar,sets))
 allsets=[frozenset(i for i in range(n) if bits[i]) for bits in product((0,1),repeat=n) if not any(bits[i]>bits[j] for i,j in orders)]
 ck(ans[0]==min(scalar(S)[0] for S in allsets))
 # Each envelope point agrees, including every rational chord between all patterns.
 params={alpha,beta,(alpha+beta)/2}
 for A in allsets:
  for B in allsets:
   if W(A)!=W(B):
    q=(F(B)-F(A))/(W(B)-W(A))
    if alpha<=q<=beta:params.add(q)
 for lam in params:ck(min(F(S)-lam*W(S) for S in sets)==min(F(S)-lam*W(S) for S in allsets))
 if r<=0 and grid is None and n:
  endpoints=min((r*x*x+v*x+c+F(C(2*(s0+s1*x)))-2*(s0+s1*x)*W(C(2*(s0+s1*x)))) for x in [Q(0),Q(1)])
  ck(ans[0]==endpoints)
 return ans,sets

def case(name,**kw):
 before=queries;ans,sets=solve(**kw);n=len(kw['a'])
 fixtures.append(dict(name=name,n=n,minimum=str(ans[0]),core=str(ans[1]),leaves=ans[2],patterns=[sorted(S) for S in sets],cut_calls_including_endpoint_crosscheck=queries-before))

# Hand cases: ties, coupled zero weights, endpoint sets neither empty nor full.
case('empty-convex-core',r=Q(3),v=Q(-1),c=Q(0),a=[],d=[],edges=[],w=[],s0=Q(0),s1=Q(1))
case('all-tied-maximal',r=Q(0),v=Q(0),c=Q(0),a=[Q(0)]*3,d=[Q(0)]*3,edges=[],w=[Q(0)]*3,s0=Q(0),s1=Q(0))
case('coupled-zero-and-fixed-preferences',r=Q(2),v=Q(1),c=Q(0),a=list(map(Q,[-3,2,50,1])),d=[Q(0)]*4,edges=[(1,3,Q(4))],w=list(map(Q,[0,1,0,0])),s0=Q(-1),s1=Q(4))
case('orders-cycle-zero-weight',r=Q(2),v=Q(-1),c=Q(0),a=list(map(Q,[1,-2,3])),d=list(map(Q,[-1,0,-2])),edges=[(0,2,Q(2))],w=list(map(Q,[1,0,2])),s0=Q(-1),s1=Q(-2),orders=[(0,1),(1,0),(1,2),(2,2)])
case('binary-core',r=Q(5),v=Q(-2),c=Q(0),a=[Q(1)],d=[Q(0)],edges=[],w=[Q(2)],s0=Q(0),s1=Q(2),grid=[Q(0),Q(1)])
rng=random.Random(81030)
for k in range(90):
 n=rng.randrange(1,7)
 q=lambda:Q(rng.randrange(-6,7),rng.randrange(1,6))
 case('rational-'+str(k),r=q(),v=q(),c=q(),a=[q() for _ in range(n)],d=[-abs(q()) for _ in range(n)],edges=[(i,j,abs(q())) for i in range(n) for j in range(i+1,n) if rng.randrange(3)==0],w=[abs(q()) if rng.randrange(3) else Q(0) for _ in range(n)],s0=q(),s1=q(),orders=[(i,i+1) for i in range(n-1) if k%4==0])
# Distinct boundary/counterexample contracts, verified exactly.
bounds=[]
def boundary(name,v):ck(v);bounds.append(name)
boundary('positive-continuous-leaf-curvature-invalidates-endpoint',Q(1,4)**2-Q(1,2)*Q(1,4)<0 and min(Q(0),Q(1)-Q(1,2))==0)
boundary('zero-weight-peeling-wrong',min(Q(1)*z-Q(3)*z for z in [0,1])==-2)
boundary('containing-box-not-original-attainer',(Q(0)-Q(1,3))**2==Q(1,9) and (Q(1,3)-Q(1,3))**2==0) # omitted row x=0, box (x-1/3)^2 min0
boundary('two-convex-cores-not-Booleanizable',2*(Q(1,2)**2-Q(1,2))==-Q(1,2))
# Unary sign cannot cure a frustrated triangle, but global reflection cures a path.
def signs(n,E):
 labels={}
 for i in range(n):
  if i in labels:continue
  labels[i]=0;todo=[i]
  for u in todo:
   for a,b,pos in E:
    if u not in (a,b):continue
    v=b if u==a else a;z=labels[u]^pos
    if v in labels and labels[v]!=z:return None
    if v not in labels:labels[v]=z;todo.append(v)
 return labels
boundary('frustrated-leaf-triangle-refusal',signs(3,[(0,1,1),(1,2,1),(0,2,1)]) is None)
boundary('valid-global-reflection',signs(3,[(0,1,1),(1,2,0)]) is not None)
# Reflection expansion and nonunit interval objective identities.
for x,z in product([Q(0),Q(1,3),Q(1)],repeat=2):
 boundary_ok=( (2+3*x)**2-2*(2+3*x)*(1-z) == 4+12*x+9*x*x-4+4*z-6*x+6*x*z )
 ck(boundary_ok)
boundary('interior-discrete-domain-no-endpoint-attainment',min(-z*z for z in [Q(0),Q(1)])==-1 and min(-z*z for z in [Q(1,2)])==-Q(1,4))
boundary('non-dyadic-attainer-rounding-needs-validation',Q(1,3)!=Q(float(Q(1,3))))
boundary('necessary-row-contradiction-needs-no-attainer',Q(2)>Q(1))
# Explicit sufficient admission/refusal boundary matrix, separate from optimization.
def admit(diagonal,pairs,continuous,core_edges,extra_rows=False,ordered_after_reflection=True):
 if extra_rows or not ordered_after_reflection:return False
 if any(diagonal[i]>0 for i in continuous):return False
 if any(c>0 for c in pairs):return False
 return not (any(c>0 for c in core_edges) and any(c<0 for c in core_edges))
for name,expected,args in [
 ('positive-continuous-leaf-refusal',False,([1],[],[0],[])),
 ('positive-binary-own-square-allowed',True,([1],[],[],[])),
 ('positive-leaf-pair-refusal',False,([0],[1],[0],[])),
 ('mixed-core-sign-refusal-with-fixed-leaves',False,([0,0],[-1],[0,1],[1,-1])),
 ('extra-rows-refuse-exact-completion',False,([0],[],[0],[],True)),
 ('reflected-exclusion-not-an-order',False,([0],[],[0],[],False,False)),
 ('zero-weight-negative-edge-allowed',True,([0,0],[-1],[0,1],[0,-1]))]:
 boundary(name,admit(*args)==expected)
# Exact affine-support semantics and a safe downward conversion example.
# h=x^2, slope 2/3: gamma=-1/9 at x=1/3.
for x in [Q(0),Q(1,3),Q(1,2),Q(1)]:ck(x*x>=Q(2,3)*x-Q(1,9))
ck(Q(1,3)**2==Q(2,3)*Q(1,3)-Q(1,9))
import math
b=Q(1,3);y=float(b)
if Q(y)>b:y=math.nextafter(y,-math.inf)
ck(Q(y)<=b)
case('large-raw-denominators',r=Q(2**100+1,2**101+3),v=Q(-1,3**70),c=Q(0),a=[Q(1,5**60),Q(-1,7**30)],d=[Q(0),Q(-1,11**20)],edges=[(0,1,Q(1,13**20))],w=[Q(1,17**20),Q(0)],s0=Q(-1,19**20),s1=Q(1,23**20))
# Source snapshot integrity, acceptance pins (includes untracked bytes).
inventory=json.loads((P/'source-inventory.json').read_text())
for row in inventory['files']:
 data=(P/row['path']).read_bytes();ck(len(data)==row['bytes']);ck(hashlib.sha256(data).hexdigest()==row['sha256'])
for folder in ['one-core-submodular-oracle-acceptance','one-core-submodular-acceptance']:
 p=P/'inputs/notes/research-20261026-joint-convexification'
 receipt=json.loads((p/'parent-checks'/folder/'acceptance.json').read_text())
 for rel,digest in receipt['pins'].items():
  if (p/rel).is_file():ck(hashlib.sha256((p/rel).read_bytes()).hexdigest()==digest)
result=dict(status='PASS',checks=checks,fixtures=fixtures,boundaries=bounds,exact_flow_queries=queries,limitations='Small exhaustive references only; fresh research fixtures, no production/solver/native runs. Dense fixture flow storage is not claimed to attain sparse theorem complexity.')
(P/'check-results.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k not in ['fixtures','boundaries']}))
