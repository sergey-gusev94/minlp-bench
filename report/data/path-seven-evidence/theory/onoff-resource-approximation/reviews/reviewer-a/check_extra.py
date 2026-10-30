"""Independent bounded exact controls for Pareto propagation and factor floors.
Not a native algorithm, performance test, or universal proof.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
import importlib.util,random,json,sys
sys.dont_write_bytecode=True
P=Path(__file__).resolve().parents[2]
spec=importlib.util.spec_from_file_location('dc08_author_math',P/'checks/check_math.py');a=importlib.util.module_from_spec(spec);spec.loader.exec_module(a)
rng=random.Random(80126)
fixtures=50;prefix_comparisons=0;removed=0;join_alternatives=0;factor_checks=0;energy_checks=0
for trial in range(fixtures):
 lo=[F(rng.randint(1,4),3) for _ in range(3)];hi=[l+F(1,5) for l in lo]
 edges=[(0,j,F(rng.randint(1,4),5),F(rng.randint(-2,2)),F(rng.randint(-2,2)),F(rng.randint(-2,2),3)) for j in [1,2]]
 m=a.Model([F(rng.randint(1,5),3) for _ in range(3)],[F(rng.randint(-3,6),4) for _ in range(3)],[F(rng.randint(0,4),7) for _ in range(3)],lo,hi,[F(rng.randint(1,5),3) for _ in range(3)],F(rng.randint(1,6)),edges)
 menus=[[F(0),l,u] for l,u in zip(lo,hi)]
 kind,lb=m.initialize()
 S=m.improved_lb(F(0))[1]
 for x in product(*menus):
  cost=m.cost(x);factor_checks+=1;assert S<=cost
  v=[xx-yy for xx,yy in zip(x,m.y)]
  energy=sum(v[i]*m.K[i][j]*v[j] for i in range(3) for j in range(3))
  assert m.cost(x,False)==m.g+energy;energy_checks+=1
  assert all(v[i]**2<=m.B[i][i]*energy for i in range(3))
  if kind not in ['empty','infeasible','forced-off','off-zero','center-zero'] and sum(d*xx for d,xx in zip(m.d,x))<=m.b:assert lb<=cost
 sigma=F(rng.randint(1,5),7);cap=60
 def uc(i,x):return a.ceil((m.a[i]*(x-m.t[i])**2+(m.c[i] if x else 0))/sigma)
 def pc(e,x):
  i,j,w,p,q,r=e;return a.ceil(w*(p*x[i]+q*x[j]-r)**2/sigma)
 tables=[];vertices=[]
 for idx,(typ,bag,ch) in enumerate(a.NODES):
  table={};V=set(bag).union(*(vertices[j] for j in ch));vertices.append(V);forgot=V-set(bag)
  def put(al,c,r):
   if c<=cap:
    key=(al,c)
    if key not in table or r<table[key]:table[key]=r
  if typ=='leaf':put((),0,F(0))
  elif typ=='intro':
   old=a.NODES[ch[0]][1];v=next(iter(set(bag)-set(old)))
   for (al,c),r in tables[ch[0]].items():
    for q in menus[v]:
     x=dict(zip(old,al));x[v]=q;put(tuple(x[j] for j in bag),c,r)
  elif typ=='forget':
   old=a.NODES[ch[0]][1];v=next(iter(set(old)-set(bag)))
   for (al,c),r in tables[ch[0]].items():
    x=dict(zip(old,al));h=uc(v,x[v])+sum(pc(e,x) for e in edges if v in e[:2] and set(e[:2])-{v}<=set(bag))
    put(tuple(x[j] for j in bag),c+h,r+m.d[v]*x[v])
  else:
   for (al,c1),r1 in tables[ch[0]].items():
    for (ar,c2),r2 in tables[ch[1]].items():
     if al==ar:join_alternatives+=1;put(al,c1+c2,r1+r2)
  keep={key:r for key,r in table.items() if not any(al==key[0] and c<=key[1] and rr<=r and (c<key[1] or rr<r) for (al,c),rr in table.items())};removed+=len(table)-len(keep)
  # Completely independent enumeration produces true exact-cost semantics.
  dense={};vs=sorted(V)
  for vals in product(*(menus[j] for j in vs)):
   x=dict(zip(vs,vals));c=sum(uc(j,x[j]) for j in forgot)+sum(pc(e,x) for e in edges if set(e[:2])&forgot)
   if c<=cap:
    key=(tuple(x[j] for j in bag),c);r=sum(m.d[j]*x[j] for j in forgot)
    if key not in dense or r<dense[key]:dense[key]=r
  for al in product(*(menus[j] for j in bag)):
   for budget in range(cap+1):
    lhs=min((r for (al0,c),r in dense.items() if al0==al and c<=budget),default=None)
    rhs=min((r for (al0,c),r in keep.items() if al0==al and c<=budget),default=None)
    assert lhs==rhs,(trial,idx,al,budget);prefix_comparisons+=1
  tables.append(keep)
print(json.dumps({'status':'PASS','seed':80126,'fixtures':fixtures,'interleaved_pareto_budget_prefix_comparisons':prefix_comparisons,'records_removed':removed,'join_alternatives':join_alternatives,'original_factor_floor_checks':factor_checks,'original_energy_identity_checks':energy_checks,'limits':'Finite exact controls on fixed three-coordinate star scopes; no generic algorithm or performance claim.'},indent=2))
