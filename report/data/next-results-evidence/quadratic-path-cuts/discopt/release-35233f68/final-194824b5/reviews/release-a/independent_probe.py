from pathlib import Path
from fractions import Fraction as Q
from itertools import product,permutations
import random,json,time
import discopt._relax.path_cuts as cut
rng=random.Random(35233)

def spec(n,edges,types,bounds):
 return dict(n_orig=n,n_cols=2*n+len(edges),term_kind=[1]*n,term_i=list(range(n)),term_out=list(range(n,2*n)),term_p=[2]*n,blf_w=list(range(2*n,2*n+len(edges))),blf_a_ptr=list(range(len(edges)+1)),blf_b_ptr=list(range(len(edges)+1)),blf_a_cols=[i for i,j in edges],blf_b_cols=[j for i,j in edges],blf_a_coeffs=[1]*len(edges),blf_b_coeffs=[1]*len(edges),blf_a_const=[0]*len(edges),blf_b_const=[0]*len(edges),integrality=types+[0]*(n+len(edges)),global_lo=[a for a,b in bounds]+[0]*(n+len(edges)),global_hi=[b for a,b in bounds]+[10000]*(n+len(edges)))
# Independent enumeration of retained paths including binary-role pruning.
path_checks=0
for g in range(20):
 n=6;edges=[(i,j) for i in range(n) for j in range(i+1,n) if rng.random()<.5];E=set(edges)
 for types in product((0,1),repeat=n):
  s=spec(n,edges,list(types),[(0,1)]*n);source=cut._source(s)
  expected=[]
  for b in range(n):
   for d in range(n):
    for i in range(n):
     for j in range(n):
      p=(i,b,d,j)
      if len(set(p))<4 or p>p[::-1] or all(types[v] for v in p):continue
      if all(tuple(sorted(e)) in E for e in zip(p,p[1:])):expected.append(p)
  assert (None if not expected else expected[:cut.MAX_PATHS])==(None if source is None else source[4])
  path_checks+=1
# Independent shifted/reflected moment formation and exact graph/slack checks.
m0=[Q(21,200),Q(69,250),Q(69,250),Q(21,200)]
q0=[Q(3,50),Q(181,1000),Q(181,1000),Q(3,50)];p0=[Q(19,200),Q(0),Q(19,200)]
m=[Q(999,1000)*v+Q(1,2000) for v in m0]
q=[Q(999,1000)*v+Q(1,4000) for v in q0]
p=[Q(999,1000)*v+Q(1,4000) for v in p0]
rows=0;checks=0
for case in range(12):
 bounds=[]
 for k in range(4):
  a=Q(rng.randrange(-40,30),2**rng.randrange(0,3));b=a+Q(rng.randrange(2,30),2**rng.randrange(0,3));bounds.append((a,b))
 s=spec(4,[(0,1),(1,2),(2,3)],[0]*4,bounds);source=cut._source(s)
 for f in product((0,1),repeat=4):
  # ell=(z or1-z), so reflect physical normalized coordinates to give the
  # same known strict literal witness for each selected reflection.
  means=[1-v if r else v for v,r in zip(m,f)]
  diag=[1-2*v+w if r else w for v,w,r in zip(m,q,f)]
  cross=[]
  for k in range(3):
   if not f[k] and not f[k+1]:v=p[k]
   elif f[k] and not f[k+1]:v=m[k+1]-p[k]
   elif not f[k] and f[k+1]:v=m[k]-p[k]
   else:v=1-m[k]-m[k+1]+p[k]
   cross.append(v)
  widths=[b-a for a,b in bounds];query=[]
  for k in range(4):query.append(bounds[k][0]+widths[k]*means[k])
  for k in range(4):
   a=bounds[k][0];w=widths[k];query.append(a*a+2*a*w*means[k]+w*w*diag[k])
  for k in range(3):
   a=bounds[k][0];b=bounds[k+1][0];v=widths[k];w=widths[k+1]
   query.append(a*b+a*w*means[k+1]+b*v*means[k]+v*w*cross[k])
  row=cut._export(source,(0,1,2,3),f,Q(10,3),list(map(float,query)))
  assert row is not None,(case,f,bounds)
  cols,coef,rhs=row;rows+=1
  for unit in product((Q(0),Q(3,10),Q(1)),repeat=4):
   raw=[bounds[k][0]+widths[k]*unit[k] for k in range(4)]
   true=raw+[v*v for v in raw]+[raw[k]*raw[k+1] for k in range(3)]
   for slack in [Q(0),Q(10**100)]:
    point=true[:]
    for k in range(4,8):point[k]+=slack
    assert sum(Q(a)*point[i] for i,a in zip(cols,coef))<=Q(rhs)
    checks+=1
# Exact pricing versus a dense rational interval grid on arbitrary signed data.
pricing_checks=0
for case in range(100):
 mm=[Q(rng.randrange(-30,40),16) for _ in range(4)]
 qq=[Q(rng.randrange(-30,40),16) for _ in range(4)]
 pp=[Q(rng.randrange(-30,40),16) for _ in range(3)]
 u,value=cut._price(mm,qq,pp)
 A=sum(qq)-2*pp[0]+2*pp[1]-2*pp[2];D=mm[0]-mm[1]-mm[2]+mm[3]
 assert 0<=u<=8 and value==1+A*u*u+2*D*u
 assert all(value<=1+A*t*t+2*D*t for t in [Q(k,16) for k in range(129)])
 pricing_checks+=1
# Reproduce previously expensive redundant source constructions.
cost=[]
for isolated in [False,True]:
 n=32;edges=[(i,j) for i in range(n) for j in range(i+1,n) if not isolated or j<n-1]
 s=spec(n,edges,[1]*(n-1)+[0 if isolated else 1],[(0,1)]*n)
 t=time.perf_counter();assert cut.make_separator(s) is None;elapsed=time.perf_counter()-t
 cost.append({'isolated_continuous':isolated,'n_orig':n,'n_cols':s['n_cols'],'factory_seconds':elapsed,'returned':None})
print(json.dumps({'status':'PASS','source_path_checks':path_checks,'exported_rows':rows,'exact_graph_and_huge_square_slack_checks':checks,'arbitrary_signed_scalar_pricing_checks':pricing_checks,'factory_cost_observations':cost,'cost_is_speed_measurement':False},indent=2))
