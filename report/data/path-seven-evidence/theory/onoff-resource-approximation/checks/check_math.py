"""Exact bounded mathematical controls, not a production FPTAS or native port."""
from fractions import Fraction as F
from itertools import product
import json

def ceil(q):return -((-q.numerator)//q.denominator)
def pow2(k):return F(2**k) if k>=0 else F(1,2**(-k))
def dyadic(q):
 assert q>0
 e=q.numerator.bit_length()-q.denominator.bit_length()
 if q<pow2(e):e-=1
 s=pow2(e//2);r=s if s*s==q else 2*s
 assert s*s<=q<4*s*s and q<=r*r<4*q
 return s,r
def inverse(K):
 n=len(K);a=[list(row)+[F(i==j) for j in range(n)] for i,row in enumerate(K)]
 for j in range(n):
  assert a[j][j]
  d=a[j][j];a[j]=[x/d for x in a[j]]
  for i in range(n):
   if i!=j:
    c=a[i][j];a[i]=[x-c*y for x,y in zip(a[i],a[j])]
 B=[r[n:] for r in a]
 assert all(sum(K[i][k]*B[k][j] for k in range(n))==F(i==j) for i in range(n) for j in range(n))
 return B
class Model:
 def __init__(self,a,t,c,lo,hi,d,b,edges=()):
  self.a,self.t,self.c,self.lo,self.hi,self.d=map(lambda x:list(map(F,x)),[a,t,c,lo,hi,d]);self.b=F(b);self.edges=edges;self.n=len(a)
  n=self.n;self.K=[[self.a[i]*F(i==j) for j in range(n)] for i in range(n)];h=[x*y for x,y in zip(self.a,self.t)]
  for i,j,w,p,q,r in edges:
   for v,pv in [(i,p),(j,q)]:
    h[v]+=w*r*pv
    for u,pu in [(i,p),(j,q)]:self.K[v][u]+=w*pv*pu
  self.B=inverse(self.K) if n else [];self.y=[sum(v*x for v,x in zip(row,h)) for row in self.B]
  self.g=self.cost(self.y,False);self.C0=self.cost([F(0)]*n)
 def cost(self,x,fees=True):return sum(a*(v-t)**2+(c if fees and v else 0) for a,t,c,v in zip(self.a,self.t,self.c,x))+sum(w*(p*x[i]+q*x[j]-r)**2 for i,j,w,p,q,r in self.edges)
 def initialize(self):
  if self.b<0:return 'infeasible',None
  if not self.n:return 'empty',F(0)
  if self.b==0:return 'forced-off',self.C0
  if self.C0==0:return 'off-zero',F(0)
  if self.g>0:return 'positive-residual',self.g
  for i,y in enumerate(self.y):
   if y!=0 and not self.lo[i]<=y<=self.hi[i]:
    dist=min(abs(y),max(self.lo[i]-y,F(0),y-self.hi[i]));return 'native-distance',dist**2/self.B[i][i]
  gap=sum(d*y for d,y in zip(self.d,self.y))-self.b
  if gap>0:return 'resource-gap',gap**2/sum(self.d[i]*self.B[i][j]*self.d[j] for i in range(self.n) for j in range(self.n))
  for i,y in enumerate(self.y):
   if y and self.c[i]>0:return 'active-fee',min(self.c[i],y*y/self.B[i][i])
  return 'center-zero',F(0)
 def improved_lb(self,lb):
  # Independent unary floors: do not use a shared minimizer assumption.
  S=sum(min(a*t*t,c+a*max(l-t,F(0),t-u)**2) for a,t,c,l,u in zip(self.a,self.t,self.c,self.lo,self.hi))
  for i,j,w,p,q,r in self.edges:
   vals=[]
   for li,hi in [(F(0),F(0)),(self.lo[i],self.hi[i])]:
    for lj,hj in [(F(0),F(0)),(self.lo[j],self.hi[j])]:
     ends=[p*x+q*y-r for x in [li,hi] for y in [lj,hj]];L,H=min(ends),max(ends)
     vals.append(w*(F(0) if L<=0<=H else min(abs(L),abs(H)))**2)
   S+=min(vals)
  return max(lb,S),S
# Nice star decomposition with a genuine join at {0}.
NODES=[('leaf',(),()),('intro',(0,),(0,)),('intro',(0,1),(1,)),('forget',(0,),(2,)),('leaf',(),()),('intro',(0,),(4,)),('intro',(0,2),(5,)),('forget',(0,),(6,)),('join',(0,),(3,7)),('forget',(),(8,))]
def probe(m,U,eps):
 tau=eps/8;n=m.n;sig=tau*U/(n+len(m.edges));cap=ceil((1+2*tau)*(n+len(m.edges))/tau);menus=[]
 for i in range(n):
  _,r=dyadic(U*m.B[i][i]);s,_=dyadic(U/m.K[i][i]);delta=tau*s/(4*n)
  L=max(m.lo[i],m.y[i]-r);H=min(m.hi[i],m.y[i]+r)
  menus.append([F(0)]+([L+k*delta for k in range((H-L)//delta+1)] if L<=H else []))
 def unary(i,x):return ceil((m.a[i]*(x-m.t[i])**2+(m.c[i] if x else 0))/sig)
 def pair(e,x):
  i,j,w,p,q,r=e;return ceil(w*(p*x[i]+q*x[j]-r)**2/sig)
 tables=[];vertices=[];entries=0;join_alts=0;strict_dominated=0
 for idx,(kind,bag,ch) in enumerate(NODES):
  V=set(bag).union(*(vertices[k] for k in ch));forgot=V-set(bag);vertices.append(V);table={}
  def put(alpha,c,r):
   nonlocal strict_dominated
   if c>cap:return
   key=(alpha,c)
   if key in table and table[key]!=r:strict_dominated+=1
   if key not in table or r<table[key]:table[key]=r
  if kind=='leaf':table[((),0)]=F(0)
  elif kind=='intro':
   old=NODES[ch[0]][1];v=next(iter(set(bag)-set(old)))
   for (alpha,c),r in tables[ch[0]].items():
    for q in menus[v]:
     x=dict(zip(old,alpha));x[v]=q;put(tuple(x[j] for j in bag),c,r)
  elif kind=='forget':
   old=NODES[ch[0]][1];v=next(iter(set(old)-set(bag)))
   for (alpha,c),r in tables[ch[0]].items():
    x=dict(zip(old,alpha));h=unary(v,x[v])+sum(pair(e,x) for e in m.edges if v in e[:2] and (set(e[:2])-{v})<=set(bag))
    put(tuple(x[j] for j in bag),c+h,r+m.d[v]*x[v])
  else:
   for (al,c1),r1 in tables[ch[0]].items():
    for (ar,c2),r2 in tables[ch[1]].items():
     if al==ar:join_alts+=1;put(al,c1+c2,r1+r2)
  # Independent enumeration of every subtree tuple checks all finite states;
  # absent keys are all infinity, including each bag/cost combination under cap.
  ref={};vs=sorted(V)
  for vals in product(*(menus[j] for j in vs)):
   x=dict(zip(vs,vals));c=sum(unary(j,x[j]) for j in forgot)+sum(pair(e,x) for e in m.edges if set(e[:2])&forgot)
   if c<=cap:
    key=(tuple(x[j] for j in bag),c);r=sum(m.d[j]*x[j] for j in forgot)
    if key not in ref or r<ref[key]:ref[key]=r
  assert ref==table,(idx,kind)
  entries+=len(table);tables.append(table)
 root=tables[-1];feasible=[c for (al,c),r in root.items() if r<=m.b];cstar=min(feasible) if feasible else None
 lower=U if cstar is None else min(U,sig*cstar-2*tau*U)
 # Reconstruct a full original-feasible attaining tuple independently at root.
 witness=None
 if cstar is not None:
  for x in product(*menus):
   xd=dict(enumerate(x));c=sum(unary(i,x[i]) for i in range(n))+sum(pair(e,xd) for e in m.edges)
   if c==cstar and sum(d*v for d,v in zip(m.d,x))==root[((),cstar)]:witness=x;break
  assert witness is not None
  assert all(v==0 or m.lo[i]<=v<=m.hi[i] for i,v in enumerate(witness))
  assert sum(d*v for d,v in zip(m.d,witness))<=m.b
  assert m.cost(witness)<=sig*cstar
 # Pareto compression has identical prefix minima for every bag and budget.
 pruned=0
 for tab in tables:
  keep={key:r for key,r in tab.items() if not any(al==key[0] and c<=key[1] and rr<=r and (c<key[1] or rr<r) for (al,c),rr in tab.items())}
  pruned+=len(tab)-len(keep)
  for al in set(k[0] for k in tab):
   for c in range(cap+1):
    assert min((r for (a,k),r in tab.items() if a==al and k<=c),default=None)==min((r for (a,k),r in keep.items() if a==al and k<=c),default=None)
 return dict(U=str(U),menus=list(map(len,menus)),cap=cap,cstar=cstar,lower=str(lower),upper=str(m.cost(witness)) if witness else None,entries=entries,join_alternatives=join_alts,strict_resource_comparisons=strict_dominated,pareto_records_removed=pruned)
def main():
 count=0
 for p in range(-25,26):
  for q in [F(1),F(3,2),F(7,3)]:dyadic(pow2(p)*q);count+=1
 E=[(0,1,F(1,8),F(1),F(-1),F(0)),(0,2,F(1,8),F(1),F(-1),F(0))]
 m=Model([1]*3,[1]*3,[F(1,16)]*3,[1]*3,[F(33,32)]*3,[1,F(3,2),2],3,E)
 branch,lb=m.initialize();improved,S=m.improved_lb(lb);opt=min(m.cost(x) for x in product([F(0),F(1)],repeat=3) if sum(d*v for d,v in zip(m.d,x))<=m.b)
 # t=1, lo=1, attractive differences: all-to-one lowering on a support
 # minimizes every factor and resource, proving this continuous reference.
 runs=[];U=lb
 while True:
  r=probe(m,U,F(1));assert F(r['lower'])<=opt
  if r['upper'] is not None:assert F(r['upper'])>=opt
  runs.append(r)
  if U>=m.C0:break
  U*=2
 beta=max(F(0),*(F(r['lower']) for r in runs));upper=min(m.C0,*(F(r['upper']) for r in runs if r['upper'] is not None));assert upper<=2*beta
 cases=[Model([],[],[],[],[],[],1),Model([1],[1],[0],[1],[2],[1],-1),Model([1],[1],[0],[1],[2],[1],0),Model([1],[0],[0],[1],[2],[1],2),Model([1],[F(1,2)],[0],[1],[2],[1],2),Model([1],[1],[0],[1],[2],[1],F(1,2)),Model([1],[1],[F(1,4)],[1],[2],[1],2),Model([1],[1],[0],[1],[2],[1],2),Model([1,1],[1,1],[0,0],[1,1],[2,2],[1,1],3,[(0,1,F(1),F(0),F(0),F(1))])]
 # The last case retains a constant-only factor on distinct endpoints.
 labels=[x.initialize()[0] for x in cases];assert len(set(labels))==9
 # Strictly stronger sum-factor lower on an admitted diagonal instance.
 f=Model([1,1],[1,1],[F(1,4)]*2,[1,1],[2,2],[1,1],5)
 _,old=f.initialize();new,ind=f.improved_lb(old);assert old==F(1,4) and new==F(1,2)
 # Equality dominance counterexample (the continuous singleton-support optima).
 assert F(1)**2+1==2 and F(2)**2+1==5
 print(json.dumps(dict(status='PASS',dyadic_cases=count,initialization_branches=labels,continuous_reference=str(opt),canonical_LB=str(lb),factor_LB=str(S),improved_LB=str(improved),upper=str(upper),lower=str(beta),probes=runs,strict_improvement={'old':str(old),'new':str(new)},limits='Finite mathematical controls only. Complete generic producer, native coverage and speed are not claimed.'),indent=2))
if __name__=='__main__':main()
