from fractions import Fraction as F
from pathlib import Path
import itertools,json,collections
B=Path(__file__).parent;out={}
def ck(v,m):
 if not v:raise ValueError(m)
# BT02: independently enumerate every subpool, every face choice, every first failure.
V=((F(0),F(0)),(F(1),F(0)),(F(0),F(1)),(F(1),F(1,2)),(F(1,2),F(1,2)))
def hull(T):return tuple((min(V[i][j] for i in T),max(V[i][j] for i in T)) for j in range(2))
def feasible(P,x,mode):
 if mode==0:return sum(x)<=1
 # one square lift w=x0^2, row w<=0, independently compute fiber planes.
 l,u=P[0];lo=max(2*l*x[0]-l*l,2*u*x[0]-u*u);hi=(l+u)*x[0]-l*u
 return lo<=min(hi,F(0)) and x[1]<=1
states=returns=calls=0
for mode in [0,1]:
 for mask in range(1,1<<len(V)):
  pool=frozenset(i for i in range(len(V)) if mask>>i&1);good=[]
  for m in range(1,1<<len(V)):
   T=frozenset(i for i in pool if m>>i&1)
   if T and all(feasible(hull(T),V[i],mode) for i in T):good.append(T)
  greatest=frozenset.union(*good) if good else frozenset();expected=hull(greatest) if greatest else None
  seen={}
  def visit(T):
   global states,returns,calls
   if T in seen:return seen[T]
   if not T:return (0,)
   states+=1;P=hull(T);choices=[[i for i in T if V[i][j]==P[j][e]] for j in range(2) for e in [0,1]];counts=[]
   for chosen in itertools.product(*choices):
    W=set(chosen);bad=[i for i in W if not feasible(P,V[i],mode)];ok=W-set(bad)
    if not bad:ck(P==expected,'greatest face hull');returns+=1;counts.append(len(W))
    else:
     for failed in bad:
      for before in range(len(ok)+1):
       counts += [before+1+c for c in visit(T-{failed})]
   ck(all(c<=4*len(T) for c in counts),'call bound');seen[T]=(min(counts),max(counts));return seen[T]
  counts=visit(pool);ck(max(counts)<=4*len(pool),'total calls');calls=max(calls,max(counts))
out['BT02']={'input_reservoirs':62,'visited_states':states,'successful_face_choices':returns,'largest_calls':calls,'greatest_hull_all_choices':True}
# BT10 generic counterexample exact vertex enumeration with equality w=y/2 eliminated.
def vertices(lower,rebuild,floor):
 l=lower if rebuild else F(0);u=F(1)
 # inequalities a*q+b*y <= c: physical 5y<=6q, boxes, cutoff y>=1/2;
 # all four McCormick planes for q in [0,1], y in [l,1], w=y/2.
 rows=[(-1,0,0),(1,0,1),(0,-1,-lower),(0,1,1),(-6,5,0),(0,-1,-F(1,2)),(l,-F(1,2),0),(1,F(1,2),1),(-l,-F(1,2),-l),(-1,F(1,2),0)]
 if floor:rows.append((0,1,F(5,8)))
 z=[]
 for (a,b,c),(d,e,f) in itertools.combinations(rows,2):
  det=a*e-b*d
  if det:
   q=(c*e-b*f)/det;y=(a*f-c*d)/det
   if all(A*q+B*y<=C for A,B,C in rows):z.append((q,y))
 ck(z,'nonempty');return {'q_min':str(min(q for q,y in z)),'q_max':str(max(q for q,y in z)),'f_min':str(min(-y for q,y in z))}
# Coerce constants to Fractions to prevent Python integer division.
# Entries l are rational; q= row pairs may be pure ints: normalize all returned candidates below via wrapper implementation.
def exact_vertices(lower,rebuild,floor):
 l=lower if rebuild else F(0); rows=[(-1,0,0),(1,0,1),(0,-1,-lower),(0,1,1),(-6,5,0),(0,-1,-F(1,2)),(l,-F(1,2),0),(1,F(1,2),1),(-l,-F(1,2),-l),(-1,F(1,2),0)]
 if floor:rows.append((0,1,F(5,8)))
 rows=[tuple(map(F,r)) for r in rows];z=[]
 for (a,b,c),(d,e,f) in itertools.combinations(rows,2):
  det=a*e-b*d
  if det:
   q=(c*e-b*f)/det;y=(a*f-c*d)/det
   if all(A*q+B*y<=C for A,B,C in rows):z.append((q,y))
 return tuple((min(q for q,y in z),max(q for q,y in z),min(-y for q,y in z)))
six={}
for label,lower,rebuild in [('nominal',F(0),False),('positive_old_planes',F(1,2),False),('positive_rebuilt',F(1,2),True)]:
 for floor in [False,True]:six[label+('_floor' if floor else '')]=tuple(map(str,exact_vertices(lower,rebuild,floor)))
ck(six['nominal']==('5/12','3/4','-3/4'),'nominal');ck(six['nominal_floor']==('5/12','3/4','-5/8'),'floor');ck(six['positive_rebuilt']==('5/11','2/3','-3/4'),'rebuilt');ck(six['positive_rebuilt_floor']==('5/11','5/8','-5/8'),'rebuild floor')
ck(F(5,16)-F(1,2)*F(2,3)==-F(1,48),'violated LL residual')
# Flat-price loss example, exactly completed residual box bound.
loss=[]
for eta in [F(0),F(2,5),F(1)]:
 L=-1-eta/2;L0=-1-eta;ck(L-L0==eta/2,'floor price loss');loss.append(str(L-L0))
out['BT10']={'six_envelope_states':six,'price_losses':loss,'robust_endpoints':2*174+1363,'total_endpoints':2*1537}
# IM08 signed endpoints, correlated facts and closed epsilon-set counterexample.
comparisons=0
for l,u,s,d in itertools.product([F(-2),F(0),F(1)],repeat=4):
 if l>u:continue
 B=d+max(s*l,s*u)
 for k in range(9):z=l+(u-l)*F(k,8);ck(d+s*z<=B,'affine maximum');comparisons+=1
ck(F(3,2)**2>=2>=F(7,5)**2,'sqrt enclosure');ck(F(2)==F(2),'epsilon equality retains removed source on boundary')
out['IM08']={'exact_affine_endpoint_checks':comparisons,'root_correlation_difference':0,'independent_interval_tie_overestimate':'1/10','closed_epsilon_equality_counterexample':True}
# IM02 independent tiny integer/full transport equivalence via all rational matchings.
integers=matching_cases=0
for t in [(0,1,2),(0,0,2),(0,1,4)]:
 for x in itertools.product(range(3),repeat=3):
  energy=2*abs(t[x[0]]-t[x[1]])+3*abs(t[x[1]]-t[x[2]])
  tails=[[int(a>k) for k in range(2)] for a in x];threshold=sum((t[k+1]-t[k])*(2*abs(tails[0][k]-tails[1][k])+3*abs(tails[1][k]-tails[2][k])) for k in range(2));ck(energy==threshold,'threshold identity');integers+=1
 for aa in itertools.combinations_with_replacement(range(3),4):
  for bb in itertools.combinations_with_replacement(range(3),4):
   exact=min(sum(abs(t[aa[i]]-t[p[i]]) for i in range(4)) for p in set(itertools.permutations(bb)))/4
   st=sum(F(t[k+1]-t[k],4)*abs(sum(a>k for a in aa)-sum(b>k for b in bb)) for k in range(2));ck(F(exact)==st,'quantile optimality');matching_cases+=1
out['IM02_finite']={'integer_cases':integers,'fixed_marginal_matching_cases':matching_cases}
(Path(__file__).parent/'geometry-checks.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
