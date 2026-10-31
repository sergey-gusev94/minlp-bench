"""Reviewer A: new exact bounded checks, no imports of packet/archive programs."""
from fractions import Fraction as F
from itertools import product,permutations,combinations
from pathlib import Path
import json,hashlib
OUT=Path(__file__).resolve().parent;ROOT=OUT.parents[1]
c={}
def tick(k,n=1):c[k]=c.get(k,0)+n
def dot(a,b):return sum((x*y for x,y in zip(a,b)),F(0))
def scc_checks():
 n=3;edges=[(i,j) for i in range(n) for j in range(n) if i!=j]
 for bits in product([0,1],repeat=len(edges)):
  es=[e for e,b in zip(edges,bits) if b];reach=[[i==j or (i,j) in es for j in range(n)] for i in range(n)]
  for k in range(n):
   for i in range(n):
    for j in range(n):reach[i][j]|=reach[i][k] and reach[k][j]
  classes=[];seen=set()
  for i in range(n):
   if i not in seen:
    cl={j for j in range(n) if reach[i][j] and reach[j][i]};classes.append(cl);seen|=cl
  for force in product([-1,0,1],repeat=n):
   true={j for i,v in enumerate(force) if v==1 for j in range(n) if reach[i][j]}
   false={i for j,v in enumerate(force) if v==0 for i in range(n) if reach[i][j]}
   brute=set()
   for v in product([0,1],repeat=n):
    if any(t!=-1 and v[i]!=t for i,t in enumerate(force)):continue
    if all(not v[i] or v[j] for i,j in es):brute.add(v)
   if true&false:assert not brute;tick('forced_contradictions');continue
   free=[cl for cl in classes if not cl&true and not cl&false];decoded=set()
   for choose in product([0,1],repeat=len(free)):
    selected=set(true)
    for cl,b in zip(free,choose):
     if b:selected|=cl
    if all(j in selected for i in selected for j in range(n) if reach[i][j]):decoded.add(tuple(int(i in selected) for i in range(n)))
   assert decoded==brute;tick('SCC_forced_ideal_bijections')
   for a,b in product(brute,repeat=2):
    assert tuple(x&y for x,y in zip(a,b)) in brute and tuple(x|y for x,y in zip(a,b)) in brute;tick('domain_lattice_pairs')
def greedy_checks():
 n=3;sets=range(1<<n);orders=list(permutations(range(n)))
 for vals in product([-1,0,1],repeat=1<<n):
  if any(vals[a]+vals[b]<vals[a&b]+vals[a|b] for a,b in product(sets,repeat=2)):continue
  tick('submodular_tables')
  ws=[]
  for order in orders:
   w=[0]*n;s=0
   for i in order:t=s|(1<<i);w[i]=vals[t]-vals[s];s=t
   ws.append(w)
   for s in sets:assert sum(w[i] for i in range(n) if s>>i&1)<=vals[s]-vals[0];tick('greedy_bounds')
  for rho in product([F(0),F(1,2),F(1)],repeat=n):
   pi=sorted(range(n),key=lambda i:(-rho[i],i));last=F(1);s=0;integral=F(0)
   for i in pi:integral+=(last-rho[i])*vals[s];s|=1<<i;last=rho[i]
   integral+=last*vals[s]
   assert integral==vals[0]+max(dot(w,rho) for w in ws);tick('coarea_max_equalities')
 # Constrained ideal domains, including non-monotone unary contributions.
 for es in [[],[(0,1)],[(0,1),(1,2)],[(0,1),(0,2)]]:
  ideals=[s for s in sets if all(not(s>>i&1) or s>>j&1 for i,j in es)]
  compatible=[pi for pi in orders if all(pi.index(j)<pi.index(i) for i,j in es)]
  for unary in product([-2,0,2],repeat=n):
   vals={s:sum(unary[i] for i in range(n) if s>>i&1)-sum(1 for i,j in combinations(range(n),2) if s>>i&1 and s>>j&1) for s in ideals}
   for pi in compatible:
    w=[0]*n;s=0
    for i in pi:t=s|(1<<i);w[i]=vals[t]-vals[s];s=t
    for s in ideals:assert sum(w[i] for i in range(n) if s>>i&1)<=vals[s]-vals[0];tick('ideal_greedy_bounds')
def original_values():
 models=json.loads((ROOT/'checker/models.json').read_text());got={}
 for m in models:
  n=len(m['bounds']);H=[[F(t) for t in row] for row in m['H']];all_values=[]
  for labels in product(*(menu['labels'] for menu in m['menus'])):
   rows=[];g=list(map(F,m['g']));q=F(m['c'])
   for i,(l,u) in enumerate(m['bounds']):
    a=[F(0)]*n;a[i]=1;rows.extend([(a,F(u)),([-t for t in a],-F(l))])
   for j,i,d in m['arcs']:
    a=[F(0)]*n;a[i]+=1;a[j]-=1;rows.append((a,F(d)))
   for menu,label in zip(m['menus'],labels):
    i=menu['coordinate'];g[i]+=F(label['p']);q+=F(label['r'])
    for aa,bb in label['guard']:
     a=[F(0)]*n;a[i]=F(aa);rows.append((a,-F(bb)))
   candidates=[]
   if n==1:
    for a,b in rows:
     if a[0]:candidates.append((b/a[0],))
    if H[0][0]:candidates.append((-g[0]/H[0][0],))
   else:
    def det(a,b):return a[0]*b[1]-a[1]*b[0]
    for (a,b),(aa,bb) in combinations(rows,2):
     d=det(a,aa)
     if d:candidates.append(((b*aa[1]-a[1]*bb)/d,(a[0]*bb-b*aa[0])/d))
    d=det(H[0],H[1])
    if d:candidates.append(((-g[0]*H[1][1]+H[0][1]*g[1])/d,(-H[0][0]*g[1]+g[0]*H[1][0])/d))
    for a,b in rows:
     if a==[0,0]:continue
     x=(b/a[0],F(0)) if a[0] else (F(0),b/a[1]);direction=(-a[1],a[0]);hd=[dot(row,direction) for row in H];curv=dot(direction,hd)
     if curv:
      grad=[dot(row,x)+v for row,v in zip(H,g)];t=-dot(direction,grad)/curv;candidates.append(tuple(v+t*d for v,d in zip(x,direction)))
   feasible=[x for x in candidates if all(dot(a,x)<=b for a,b in rows)]
   for x in feasible:
    val=q+dot(g,x)+sum(x[i]*H[i][j]*x[j]/2 for i in range(n) for j in range(n));all_values.append(val)
   tick('original_label_products')
  got[m['id']]=str(min(all_values));tick('independent_original_optima')
 expected={k:rows[0]['best'] for k,rows in json.loads((ROOT/'checker/results.json').read_text())['models'].items()};assert got==expected
 return got
scc_checks();greedy_checks();values=original_values()
result=dict(status='PASS',script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),models_sha256=hashlib.sha256((ROOT/'checker/models.json').read_bytes()).hexdigest(),counts=c,independent_original_optima=values,limits='New bounded exact checks; exhaustive tiny cases do not implement polynomial SFM/QP or establish native speed.')
(OUT/'independent-results.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
