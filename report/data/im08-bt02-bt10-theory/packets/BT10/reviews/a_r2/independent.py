from fractions import Fraction as F
from collections import defaultdict, Counter
from pathlib import Path
from itertools import combinations
import xml.etree.ElementTree as ET
import hashlib,json
P=Path('/home/sgusev/work/minlp-theory-speed-20261030/theory/pooling-floor-event-transfer')
OUT=P/'reviews/a_r2'
N=Path('/home/sgusev/repo/minlp-notes');TOP=N/'research-20261026-bound-tightening'
raw=N/'research-20260922/pooling-multiattribute/code/spp_data/pooling_sppb0pq.osil'
ns='{os.optimizationservices.org}';d=ET.parse(raw).getroot().find(ns+'instanceData');vs=d.find(ns+'variables');cs=d.find(ns+'constraints');n=len(vs)
assert all(v.get('type','C')=='C' for v in vs)
box=[(F(v.get('lb','0')),F(v.get('ub'))) for v in vs]
lin=[defaultdict(F) for _ in cs];quad=[defaultdict(F) for _ in cs]
lo=[None if c.get('lb','-INF')=='-INF' else F(c.get('lb')) for c in cs]
hi=[None if c.get('ub','INF')=='INF' else F(c.get('ub')) for c in cs]
assert all(F(c.get('constant','0'))==0 for c in cs)
obj=d.find(ns+'objectives');assert len(obj)==1 and obj[0].get('maxOrMin')=='min' and F(obj[0].get('constant','0'))==0
cost=defaultdict(F)
for e in obj[0]:cost[int(e.get('idx'))]+=F(e.text)
def exp(e):return [F(t.text)+k*F(t.get('incr','0')) for t in e for k in range(int(t.get('mult','1')))]
a=d.find(ns+'linearConstraintCoefficients');st=list(map(int,exp(a.find(ns+'start'))));val=exp(a.find(ns+'value'));col=a.find(ns+'rowIdx') is not None;idx=list(map(int,exp(a.find(ns+('rowIdx' if col else 'colIdx')))))
assert st[0]==0 and st[-1]==len(val)==len(idx)
for o in range(len(st)-1):
 for k in range(st[o],st[o+1]):
  i,j=(idx[k],o) if col else (o,idx[k]);lin[i][j]+=val[k]
for e in d.find(ns+'quadraticCoefficients'):quad[int(e.get('idx'))][tuple(sorted((int(e.get('idxOne')),int(e.get('idxTwo')))))]+=F(e.get('coef','1'))
lin=[{j:a for j,a in r.items() if a} for r in lin];quad=[{j:a for j,a in r.items() if a} for r in quad]
products={};inputs=set()
for i,r in enumerate(quad):
 if not r:continue
 assert len(r)==len(lin[i])==1 and lo[i]==hi[i]==0
 (w,a),=lin[i].items();(pair,b),=r.items();assert a==1 and b==-1 and len(set(pair))==2 and w not in pair and w not in products
 products[w]=(i,pair);inputs.update(pair)
pools=[];qp={}
for i,r in enumerate(lin):
 if not quad[i] and lo[i]==hi[i]==1 and set(r)<=inputs:
  assert set(r.values())=={1};qq=sorted(r)
  for q in qq:assert q not in qp;qp[q]=len(pools)
  pools.append(dict(q=qq,simplex=i))
Q=set(qp);W=set(products);columns=defaultdict(dict);yp={};by_pool=defaultdict(list)
for w,(i,pair) in sorted(products.items()):
 q,=set(pair)&Q;y,=set(pair)-Q;assert q not in columns[y];columns[y][q]=w
 assert yp.get(y,qp[q])==qp[q];yp[y]=qp[q];by_pool[qp[q]].append(w);products[w]=dict(q=q,y=y,rid=i)
for y,c in columns.items():assert set(c)==set(pools[yp[y]]['q'])
for g,p in enumerate(pools):
 paths=set(by_pool[g]);caps=[i for i,r in enumerate(lin) if not quad[i] and set(r)==paths and set(r.values())=={1} and hi[i] is not None]
 assert len(caps)==1;cap,=caps;p.update(cap=hi[cap],paths=sorted(paths));assert p['cap']>=0
assert len(Q)==174 and len(W)==1153 and len(columns)==115 and len(pools)==17
assert all(box[q]==(0,1) and cost[q]==0 for q in Q)
assert all(l==0 and u>=0 for j,(l,u) in enumerate(box) if j not in Q)
rows=[]
def add(rid,terms,b,eq=False):
 aa=defaultdict(F)
 for j,a in terms:aa[j]+=a
 rows.append(dict(id=rid,a={j:a for j,a in aa.items() if a},b=F(b),eq=eq))
for i,r in enumerate(lin):
 if quad[i]:continue
 if lo[i]==hi[i] and lo[i] is not None:add(f'raw:{i}:eq',r.items(),hi[i],True)
 else:
  if hi[i] is not None:add(f'raw:{i}:hi',r.items(),hi[i])
  if lo[i] is not None:add(f'raw:{i}:lo',[(j,-a) for j,a in r.items()],-lo[i])
for w,p in products.items():
 q,y=p['q'],p['y'];l,u=box[q];a,b=box[y]
 for tag,t,rhs in [('ll',[(w,-1),(q,a),(y,l)],l*a),('uu',[(w,-1),(q,b),(y,u)],u*b),('lu',[(w,1),(q,-b),(y,-l)],-l*b),('ul',[(w,1),(q,-a),(y,-u)],-u*a)]:add(f'mc:{w}:{tag}',t,rhs)
for y,c in sorted(columns.items()):add(f'column:{y}',[(w,1) for w in c.values()]+[(y,-1)],0,True)
target=None
for g,p in enumerate(pools):
 for q in p['q']:
  t=[(w,F(1)) for w in p['paths'] if products[w]['q']==q]+[(q,-p['cap'])]
  if q==114:target=dict(id=f'rlt:{g}:{q}',a=dict(t),b=F(0),eq=False)
  else:add(f'rlt:{g}:{q}',t,0)
rows.append(target)
inv=dict(bounds=[[str(l),str(u)] for l,u in box],objective=[[j,str(a)] for j,a in sorted(cost.items()) if a],rows=[dict(id=r['id'],eq=r['eq'],b=str(r['b']),a=[[j,str(a)] for j,a in sorted(r['a'].items())]) for r in rows])
fingerprint=hashlib.sha256(json.dumps(inv,sort_keys=True,separators=(',',':')).encode()).hexdigest();assert fingerprint=='85e10fe73f2e82b6dbaa323f4165e3b2d893ae68efd7afe353ceb3c54e6ddfec'
assert len(rows)==5705 and sum(len(r['a']) for r in rows)==58072
# Independent component partition and complete cap costs.
Y=set(range(n))-Q-W;parent={y:y for y in Y}
def find(y):
 while parent[y]!=y:y=parent[y]
 return y
def owner(j):return products[j]['y'] if j in W else j
for i,r in enumerate(lin):
 if quad[i] or set(r)&Q:continue
 sides=[b for b in [lo[i],hi[i]] if b is not None]
 if sides and all(b==0 for b in sides):
  vals=sorted({owner(j) for j in r})
  for y in vals[1:]:
   a,b=find(vals[0]),find(y)
   if a!=b:parent[max(a,b)]=min(a,b)
components=defaultdict(list)
for y in sorted(Y):components[find(y)].append(y)
role=Counter()
for i,r in enumerate(lin):
 if quad[i]:continue
 if set(r)&Q:assert set(r)<=Q;role['q']+=1
 elif len({find(owner(j)) for j in r})==1:
  assert (lo[i] is None or lo[i]<=0) and (hi[i] is None or hi[i]>=0);role['single']+=1
 else:
  assert (hi[i] is None or all(a>=0 for a in r.values())) and (lo[i] is None or all(a<=0 for a in r.values()));role['shared']+=1
assert role==dict(q=17,single=735,shared=52)
beta={y:cost[y]+(min(cost[w] for w in columns[y].values()) if y in columns else F(0)) for y in Y}
BC=[]
for root,C in sorted(components.items()):
 caps=[]
 for i,r in enumerate(lin):
  if quad[i] or set(r)&Q or hi[i] is None or hi[i]<0 or set(r.values())!={1}:continue
  a=defaultdict(F);valid=True
  for y,c in columns.items():
   vals={r.get(w,F(0)) for w in c.values()}
   if len(vals)!=1:valid=False;break
   a[y]+=next(iter(vals))
  if not valid:continue
  for j,v in r.items():
   if j not in W:a[j]+=v
  if {j:v for j,v in a.items() if v}=={y:F(1) for y in C}:caps.append((i,hi[i]))
 assert caps;rid,K=min(caps);B=K*min([F(0)]+[beta[y] for y in C]);BC.append(B)
assert len(components)==21 and min(BC)==-11310 and sum(sorted(BC)[:4])==-38574 and sum(sorted(BC)[:5])==-47044
# Full original incumbent, full LP root/zero, nominal lower certificate.
ci=json.loads((TOP/'reviews/inputs/retained-coupled-incumbent-r1/incumbent.json').read_text())
print('incumbent keys',list(ci))
point=ci.get('point') or ci.get('original_point');assert point is not None
inc=list(map(F,point))
def replay(x,original=False):
 assert len(x)==n and all(l<=x[j]<=u for j,(l,u) in enumerate(box))
 for r in rows:
  z=sum((a*x[j] for j,a in r['a'].items()),F(0));assert z==r['b'] if r['eq'] else z<=r['b']
 if original:
  for i,r in enumerate(lin):
   z=sum((a*x[j] for j,a in r.items()),F(0))+sum((a*x[j]*x[k] for (j,k),a in quad[i].items()),F(0));assert (lo[i] is None or lo[i]<=z) and (hi[i] is None or z<=hi[i])
replay(inc,True);J=sum((a*inc[j] for j,a in cost.items()),F(0));assert F(-40836)<J<F(-40835) and all(B>=J for B in BC)
root=json.loads((TOP/'reviews/inputs/retained-coupled-economic-data-r1/artifacts/primal-certificate.json').read_text());x=list(map(F,root['point']));replay(x);zero=[v if j in Q else F(0) for j,v in enumerate(x)];replay(zero,True)
V=sum((a*x[j] for j,a in cost.items()),F(0));assert V/2>J
low=json.loads((TOP/'reviews/inputs/retained-coupled-economic-data-r1/artifacts/lower-certificate.json').read_text());lookup={r['id']:r for r in rows};res=[cost[j] for j in range(n)];rhs=F(0)
for e in low['prices']:
 r=lookup[e['row']];y=F(e['value']);assert r['eq'] or y<=0;rhs+=y*r['b']
 for j,a in r['a'].items():res[j]-=y*a
assert list(map(F,low['all_1537_residuals']))==res
L=rhs+sum(min(v*l,v*u) for v,(l,u) in zip(res,box));assert L==F(low['Lcert']) and 0<V-L<F(1,10**7)
# Generic envelope exact polygon, independently reduced without author imports.
polygons=[]
for name,declared,c,floor in [('nominal',F(0),F(0),False),('nominal_floor',F(0),F(0),True),('bound_only',F(1,2),F(0),False),('bound_only_floor',F(1,2),F(0),True),('rebuilt',F(1,2),F(1,2),False),('rebuilt_floor',F(1,2),F(1,2),True)]:
 rr=[(-1,0,0),(1,0,1),(0,-1,-declared),(0,1,1),(0,F(-1,2),0),(0,F(1,2),1),(-6,5,0),(0,-1,F(-1,2)),(c,F(-1,2),0),(1,F(1,2),1),(-1,F(1,2),0),(-c,F(-1,2),-c)]
 if floor:rr.append((0,1,F(5,8)))
 verts=set()
 for a,b in combinations(rr,2):
  a0,a1,ar=map(F,a);b0,b1,br=map(F,b);det=a0*b1-a1*b0
  if not det:continue
  q=(ar*b1-a1*br)/det;y=(a0*br-ar*b0)/det
  if all(F(r0)*q+F(r1)*y<=F(z) for r0,r1,z in rr):verts.add((q,y))
 qlo=min(v[0] for v in verts);qhi=max(v[0] for v in verts);fmin=-max(v[1] for v in verts)
 expect=(F(5,11),F(5,8) if floor else F(2,3)) if c else (F(5,12),F(3,4))
 assert (qlo,qhi)==expect and fmin==(F(-5,8) if floor else F(-3,4))
 polygons.append(dict(state=name,qlo=str(qlo),qhi=str(qhi),economic_min=str(fmin)))
assert F(2,3)/2-F(5,16)==F(1,48)
# Independently corrected epsilon feasibility, bracket arithmetic, PT exact losses.
eps=F(1,10**9);p=(F(1,4)-eps,F(3,4)+eps,F(1,4));assert all(0<=v<=1 for v in p) and p[0]+p[1]==1 and -p[2]<=F(-1,4) and -p[2]>=F(-1,2) and p[2]-p[0]==eps
precision=[]
for eta in [F(0),F(2,5),F(1)]:
 r=(eta-1,F(0));old=eta*F(-3,2)+min(r[0],0);flat=min(F(-1),0)+min(-eta,0);loss=max(F(0),old-flat);assert old==-1-eta/2 and flat==-1-eta and loss==eta/2
 precision.append(dict(eta=str(eta),L=str(old),L0=str(flat),loss=str(loss)))
result=dict(status='PASS',imports_author_or_retained_programs=False,fields=n,raw_rows=len(cs),LP_rows=len(rows),incidences=58072,matrix_sha256=fingerprint,components=len(components),role_counts=dict(role),minimum_component_bound=str(min(BC)),four_smallest=str(sum(sorted(BC)[:4])),five_smallest=str(sum(sorted(BC)[:5])),J=str(J),Lcert=str(L),V=str(V),envelope=polygons,precision=precision,corrected_epsilon=str(eps),original_zero_section=True,half_root_is_above_incumbent=True)
(OUT/'independent.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
print('PASS independent full raw/matrix/component/original/primal/lower/envelope/precision checks')
