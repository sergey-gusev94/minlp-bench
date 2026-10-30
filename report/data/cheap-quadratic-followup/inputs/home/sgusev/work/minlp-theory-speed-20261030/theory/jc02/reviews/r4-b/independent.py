"""Independent exact r4 reference: clipped endpoint rectangle vs Schur signs.
No author imports, solver code, random numerics or timing evidence.
"""
from fractions import Fraction as F
from itertools import product,combinations
import random,json

def solve2(A,P,C,u,v):
 d=A*C-P*P
 return None if d==0 else ((u*C-P*v)/d,(A*v-P*u)/d)

def det(M):
 if not M:return F(1)
 return sum((-1)**j*M[0][j]*det([r[:j]+r[j+1:] for r in M[1:]]) for j in range(len(M)))

def psd(M):
 return all(det([[M[i][j] for j in S] for i in S])>=0 for k in range(1,len(M)+1) for S in combinations(range(len(M)),k))

def check(m,q,p):
 for a,d in zip(m,q):assert psd([[F(1),a],[a,d]]) and d<=a
 for i,P in enumerate(p):
  j=i+1
  assert psd([[F(1),m[i],m[j]],[m[i],q[i],P],[m[j],P,q[j]]])
  assert min(P,m[i]-P,m[j]-P,1-m[i]-m[j]+P)>=0

def reflect(m,q,p,flags):
 t=[1-2*x for x in flags]
 return ([flags[i]+t[i]*m[i] for i in range(4)],
         [flags[i]+2*flags[i]*t[i]*m[i]+q[i] for i in range(4)],
         [flags[i]*flags[i+1]+flags[i]*t[i+1]*m[i+1]+t[i]*flags[i+1]*m[i]+t[i]*t[i+1]*p[i] for i in range(3)])

def evaluate(m,q,p,r):
 a,x,y,e=r
 return 1+q[0]*a*a+q[1]*x*x+q[2]*y*y+q[3]*e*e-2*p[0]*a*x+2*p[1]*x*y-2*p[2]*y*e+2*(m[0]*a-m[1]*x-m[2]*y+m[3]*e)

def halfbound(mv,qv,mi,qi,P):
 if qv==0:return F(0)
 f=lambda t:qv*t*t-2*mv*t-(max(F(0),P*t-mi)**2/qi if qi else 0)
 ts=[F(0),mv/qv]
 if qi and P:
  k=mi/P;ts.append(k);A=qv-P*P/qi;B=-2*mv+2*P*mi/qi
  if A:
   t=-B/(2*A)
   if t>=k:ts.append(t)
  else:assert B==0
 return min((f(t),t) for t in ts)[1]

def exact_rectangle(m,q,p):
 X=halfbound(m[1],q[1],m[0],q[0],p[0]);Y=halfbound(m[2],q[2],m[3],q[3],p[2])
 xs=sorted(set([F(0),X]+([m[0]/p[0]] if q[0] and p[0] and 0<m[0]/p[0]<X else [])))
 ys=sorted(set([F(0),Y]+([m[3]/p[2]] if q[3] and p[2] and 0<m[3]/p[2]<Y else [])))
 cellsx=list(zip(xs,xs[1:])) or [(F(0),F(0))];cellsy=list(zip(ys,ys[1:])) or [(F(0),F(0))]
 values=[]
 for (lo,hi),(L,H) in product(cellsx,cellsy):
  left=bool(q[0] and p[0]*(lo+hi)/2>m[0]);right=bool(q[3] and p[2]*(L+H)/2>m[3])
  A=q[1]-(p[0]**2/q[0] if left else 0);C=q[2]-(p[2]**2/q[3] if right else 0)
  u=-m[1]+(p[0]*m[0]/q[0] if left else 0);v=-m[2]+(p[2]*m[3]/q[3] if right else 0)
  points=list(product([lo,hi],[L,H]))
  for x in [lo,hi]:
   if C>0:
    y=-(v+p[1]*x)/C
    if L<=y<=H:points.append((x,y))
  for y in [L,H]:
   if A>0:
    x=-(u+p[1]*y)/A
    if lo<=x<=hi:points.append((x,y))
  z=solve2(A,p[1],C,-u,-v)
  if z and lo<=z[0]<=hi and L<=z[1]<=H:points.append(z)
  for x,y in points:
   a=max(F(0),p[0]*x-m[0])/q[0] if q[0] else F(0)
   e=max(F(0),p[2]*y-m[3])/q[3] if q[3] else F(0)
   values.append(evaluate(m,q,p,[a,x,y,e]))
 return min(values)

def four(m,q,p,only_full=False):
 values=[]
 for l,r in ([(1,1)] if only_full else product(range(2),repeat=2)):
  if l and q[0]==0 or r and q[3]==0:continue
  A=q[1]-(p[0]**2/q[0] if l else 0);C=q[2]-(p[2]**2/q[3] if r else 0)
  u=-m[1]+(p[0]*m[0]/q[0] if l else 0);v=-m[2]+(p[2]*m[3]/q[3] if r else 0)
  z=solve2(A,p[1],C,-u,-v)
  if z:
   x,y=z;a=(p[0]*x-m[0])/q[0] if l else F(0);e=(p[2]*y-m[3])/q[3] if r else F(0)
   if min(a,x,y,e)>=0:values.append(evaluate(m,q,p,[a,x,y,e]))
 return min(values) if values else F(1)

# Parent's boundary fixture, verified independently rather than accepted as output.
m=[F(0),F(2,5),F(2,5),F(1,10)];q=[F(0),F(1,5),F(1,5),F(3,50)];p=[F(0),F(3,25),F(21,250)]
check(m,q,p);r=[F(0),F(11,13),F(25,13),F(40,39)]
assert evaluate(m,q,p,r)==-F(1,195)==exact_rectangle(m,q,p)==four(m,q,p)
assert four(m,q,p,True)==1
fixtures=[(m,q,p)]
# Random exact compact node/edge queries with varied nonbinary diagonal caps.
gen=random.Random(392)
for k in range(96):
 m=[gen.choice([F(1,10),F(2,5),F(1,2),F(3,5),F(9,10)]) for _ in range(4)]
 q=[gen.choice([a*a,a*(1+a)/2,a]) for a in m];p=[]
 for i in range(3):
  candidates=[]
  for j in range(-15,16):
   t=m[i]*m[i+1]+F(j,100)
   if min(t,m[i]-t,m[i+1]-t,1-m[i]-m[i+1]+t)>=0 and psd([[F(1),m[i],m[i+1]],[m[i],q[i],t],[m[i+1],t,q[i+1]]]):candidates.append(t)
  assert candidates;p.append(gen.choice(candidates))
 check(m,q,p);fixtures.append((m,q,p))
comparisons=0;negative=0
for m,q,p in fixtures:
 for flags in product(range(2),repeat=4):
  M,Q,P=reflect(m,q,p,flags);check(M,Q,P)
  v=exact_rectangle(M,Q,P);w=four(M,Q,P)
  assert (v<0)==(w<0)
  if v<0:assert v==w;negative+=1
  comparisons+=1
# Graph walks with repeated roles always induce connected <=3-vertex sets;
# all potentially used mixed coordinates are retained graph edges.
edges=list(combinations(range(4),2));walks=0
for bits in product(range(2),repeat=6):
 E={e for e,b in zip(edges,bits) if b};N={i:{j for e in E if i in e for j in e if j!=i} for i in range(4)}
 for b,d in [(u,v) for e in E for u,v in [e,e[::-1]]]:
  for i,j in product(N[b]|{b},N[d]|{d}):
   S={i,b,d,j}
   if len(S)>3:continue
   reached={b}
   while True:
    more=reached|{v for u in reached for v in N[u]&S}
    if more==reached:break
    reached=more
   assert reached==S
   for u,v in [(i,b),(b,d),(d,j)]:assert u==v or tuple(sorted((u,v))) in E
   walks+=1
# One-system sign theorem on the explicit all-triple strong query.
M=[F(999,1000)*v+F(1,2000) for v in [F(21,200),F(69,250),F(69,250),F(21,200)]]
Q=[F(999,1000)*v+F(1,4000) for v in [F(3,50),F(181,1000),F(181,1000),F(3,50)]]
P=[F(999,1000)*v+F(1,4000) for v in [F(19,200),F(0),F(19,200)]]
triple_comparisons=0
for flags in product(range(2),repeat=4):
 m,q,p=reflect(M,Q,P,flags);check(m,q,p)
 v=exact_rectangle(m,q,p);w=four(m,q,p,True)
 assert (v<0)==(w<0)
 if v<0:assert v==w
 triple_comparisons+=1
print(json.dumps({'status':'PASS','exact_compact_reflection_comparisons':comparisons,'negative_cases':negative,'one_system_strong_reflections':triple_comparisons,'independent_boundary_gap':'-1/195','connected_repeated_walks':walks,'reference':'independent clipped endpoint rectangle minimization incl all boundaries, not author support oracle','limits':'finite exact checks corroborate full proofs; no native solver/performance'},indent=2))
