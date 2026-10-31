"""Independent reviewer B: raw schema reconstruction and rational boundary checks.
No imports from the BT10 author or retained mathematical programs.
"""
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict
from itertools import combinations
import hashlib, json, xml.etree.ElementTree as ET
HERE=Path(__file__).resolve().parent
N=Path('/home/sgusev/repo/minlp-notes')
T=N/'research-20261026-bound-tightening'
ns='{os.optimizationservices.org}'
raw=N/'research-20260922/pooling-multiattribute/code/spp_data/pooling_sppb0pq.osil'
data=ET.parse(raw).getroot().find(ns+'instanceData')
vs=data.find(ns+'variables');cs=data.find(ns+'constraints')
assert len(vs)==1537 and len(cs)==1957
bounds=[(F(e.get('lb','0')),F(e.get('ub'))) for e in vs]
assert all(e.get('type','C')=='C' for e in vs)
obj=data.find(ns+'objectives');assert len(obj)==1 and obj[0].get('maxOrMin')=='min' and F(obj[0].get('constant','0'))==0
cost=defaultdict(F)
for e in obj[0]:cost[int(e.get('idx'))]+=F(e.text)
lin=[defaultdict(F) for e in cs];quad=[defaultdict(F) for e in cs]
def expand(e):
 a=[]
 for x in e:a.extend(F(x.text)+i*F(x.get('incr','0')) for i in range(int(x.get('mult','1'))))
 return a
sp=data.find(ns+'linearConstraintCoefficients');start=list(map(int,expand(sp.find(ns+'start'))));v=expand(sp.find(ns+'value'));bycol=sp.find(ns+'rowIdx') is not None;ix=list(map(int,expand(sp.find(ns+('rowIdx' if bycol else 'colIdx')))))
assert len(start)==(len(vs) if bycol else len(cs))+1 and start[0]==0 and start[-1]==len(v)==len(ix)==int(sp.get('numberOfValues'))
for j in range(len(start)-1):
 assert start[j]<=start[j+1]
 for k in range(start[j],start[j+1]):
  r,col=(ix[k],j) if bycol else (j,ix[k]);lin[r][col]+=v[k]
for e in data.find(ns+'quadraticCoefficients'):
 r=int(e.get('idx'));pair=tuple(sorted((int(e.get('idxOne')),int(e.get('idxTwo')))));quad[r][pair]+=F(e.get('coef','1'))
lin=[{j:a for j,a in r.items() if a} for r in lin];quad=[{j:a for j,a in r.items() if a} for r in quad]
products={}
for i,q in enumerate(quad):
 if q:
  assert cs[i].get('lb')==cs[i].get('ub')=='0' and len(q)==len(lin[i])==1
  (w,a),=lin[i].items();(pair,b),=q.items();assert a==1 and b==-1 and w not in pair and len(set(pair))==2
  assert w not in products;products[w]=pair
operands=set(j for pair in products.values() for j in pair)
pools=[];qpool={}
for i,r in enumerate(lin):
 if not quad[i] and cs[i].get('lb')==cs[i].get('ub')=='1' and set(r)<=operands:
  assert r and set(r.values())=={F(1)}
  qs=sorted(r)
  for q in qs:assert q not in qpool;qpool[q]=len(pools)
  pools.append(dict(q=qs,simplex=i))
assert len(pools)==17 and len(qpool)==174
assert all(bounds[q]==(0,1) and cost.get(q,0)==0 for q in qpool)
assert all(lo==0 and hi>=0 for j,(lo,hi) in enumerate(bounds) if j not in qpool)
col=defaultdict(dict);paths=defaultdict(list);qp={}
for w,pair in products.items():
 qs=set(pair)&set(qpool);assert len(qs)==1;q=next(iter(qs));y=next(iter(set(pair)-qs));assert y not in products
 assert q not in col[y];col[y][q]=w;paths[qpool[q]].append(w);qp[w]=(q,y)
for y,c in col.items():
 g=qpool[next(iter(c))];assert set(c)==set(pools[g]['q'])
 assert all(qpool[q]==g for q in c)
for g,p in enumerate(pools):
 caps=[i for i,r in enumerate(lin) if not quad[i] and set(r)==set(paths[g]) and set(r.values())=={F(1)} and cs[i].get('ub','INF')!='INF']
 assert len(caps)==1;p['caprow']=caps[0];p['cap']=F(cs[caps[0]].get('ub'));assert p['cap']>=0
rows=[]
def add(label,a,b,eq=False):
 aa=defaultdict(F)
 for j,k in a:aa[j]+=F(k)
 rows.append(dict(id=label,eq=eq,b=F(b),a={j:a for j,a in aa.items() if a}))
flows=simp=0
for i,e in enumerate(cs):
 assert F(e.get('constant','0'))==0
 if quad[i]:continue
 lo=e.get('lb','-INF');hi=e.get('ub','INF');qs=set(lin[i])&set(qpool)
 if qs:assert qs==set(lin[i]) and lo==hi=='1';simp+=1
 else:assert (lo=='-INF' or F(lo)<=0) and (hi=='INF' or F(hi)>=0);flows+=1
 if lo==hi and lo not in ['INF','-INF']:add(f'raw:{i}:eq',lin[i].items(),F(hi),True)
 else:
  if hi!='INF':add(f'raw:{i}:hi',lin[i].items(),F(hi))
  if lo!='-INF':add(f'raw:{i}:lo',[(j,-a) for j,a in lin[i].items()],-F(lo))
for w,(q,y) in sorted(qp.items()):
 l,u=bounds[q];a,b=bounds[y]
 for tag,terms,rhs in [('ll',[(w,-1),(q,a),(y,l)],l*a),('uu',[(w,-1),(q,b),(y,u)],u*b),('lu',[(w,1),(q,-b),(y,-l)],-l*b),('ul',[(w,1),(q,-a),(y,-u)],-u*a)]:add(f'mc:{w}:{tag}',terms,rhs)
for y,c in sorted(col.items()):add(f'column:{y}',[(w,1) for w in c.values()]+[(y,-1)],0,True)
# Full constructor restores the omitted target rlt:0:114 last.
late=None
for g,p in enumerate(pools):
 for q in p['q']:
  terms=[(w,1) for w in paths[g] if qp[w][0]==q]+[(q,-p['cap'])]
  if q==114:late=(f'rlt:{g}:{q}',terms,0)
  else:add(f'rlt:{g}:{q}',terms,0)
add(*late)
assert (simp,flows,len(products),len(col),len(rows))==(17,787,1153,115,5705)
inv=dict(bounds=[[str(l),str(u)] for l,u in bounds],objective=[[j,str(a)] for j,a in sorted(cost.items())],rows=[dict(id=r['id'],eq=r['eq'],b=str(r['b']),a=[[j,str(a)] for j,a in sorted(r['a'].items())]) for r in rows])
fingerprint=hashlib.sha256(json.dumps(inv,sort_keys=True,separators=(',',':')).encode()).hexdigest()
assert fingerprint=='85e10fe73f2e82b6dbaa323f4165e3b2d893ae68efd7afe353ceb3c54e6ddfec'
root=list(map(F,json.loads((T/'reviews/inputs/retained-coupled-economic-data-r1/artifacts/primal-certificate.json').read_text())['point']))
assert len(root)==len(bounds)
for zero in [False,True]:
 x=[F(0) if zero and j not in qpool else v for j,v in enumerate(root)]
 assert all(lo<=v<=hi for v,(lo,hi) in zip(x,bounds))
 for r in rows:
  val=sum(a*x[j] for j,a in r['a'].items());assert val==r['b'] if r['eq'] else val<=r['b']
 if zero:
  for i,e in enumerate(cs):
   val=sum(a*x[j] for j,a in lin[i].items())+sum(a*x[j]*x[k] for (j,k),a in quad[i].items())
   assert (e.get('lb','-INF')=='-INF' or F(e.get('lb'))<=val) and (e.get('ub','INF')=='INF' or val<=F(e.get('ub')))
# Independently enumerate exact 2-D envelope vertices after w=y/2.
polygons=[]
for c,lo,label in [(F(0),F(0),'nominal'),(F(0),F(1,2),'bound_only'),(F(1,2),F(1,2),'rebuilt')]:
 for floor in [False,True]:
  # all bounds, cap, cutoff and all four ordinary planes; exact <= form in q,y.
  constraints=[(-1,0,0),(1,0,1),(0,-1,-lo),(0,1,1),(0,-F(1,2),0),(0,F(1,2),1),(-6,5,0),(0,-1,F(-1,2)),(c,-F(1,2),0),(1,F(1,2),1),(-1,F(1,2),0),(-c,-F(1,2),-c)]
  if floor:constraints.append((0,1,F(5,8)))
  verts=set()
  for a,b in combinations(constraints,2):
   det=a[0]*b[1]-a[1]*b[0]
   if det:
    q=F(a[2]*b[1]-a[1]*b[2])/det;y=F(a[0]*b[2]-a[2]*b[0])/det
    if all(u*q+v*y<=rhs for u,v,rhs in constraints):verts.add((q,y))
  assert verts
  qlo=min(q for q,y in verts);qhi=max(q for q,y in verts);fmin=-max(y for q,y in verts)
  expected=(F(5,12),F(3,4)) if c==0 else (F(5,11),F(5,8) if floor else F(2,3))
  assert (qlo,qhi)==expected and fmin==(-F(5,8) if floor else -F(3,4))
  polygons.append(dict(state=label+('_floor' if floor else ''),vertices=[[str(q),str(y)] for q,y in sorted(verts)],q=[str(qlo),str(qhi)],economic_min=str(fmin)))
assert F(2,3)/2-F(5,16)==F(1,48) and F(2,3)-F(5,8)==F(1,24)
# Actual strict-margin price-drop family, recomputed from raw signs.
precision=[]
for eta in [F(0),F(2,5),F(1)]:
 r=(eta-1,F(0));L=-F(3,2)*eta+sum(min(0,x) for x in r)
 r0=(F(-1),-eta);L0=sum(min(0,x) for x in r0);delta=-1-L;loss=max(0,L-L0)
 assert delta==loss==eta/2 and eta==delta/F(1,2)
 precision.append(dict(eta=str(eta),L=str(L),L0=str(L0),loss=str(loss)))
# Exactly approximately feasible raw-row example: only z<=q1 is violated.
eps=F(1,10**9);bad=(F(1,4)-eps,F(3,4)+eps,F(1,4));assert bad[0]+bad[1]==1 and -bad[2]==-F(1,4)>=-F(1,2) and bad[2]-bad[0]==eps
result=dict(status='PASS',raw_sha256=hashlib.sha256(raw.read_bytes()).hexdigest(),matrix_sha256=fingerprint,variables=1537,raw_rows=1957,lp_rows=5705,incidences=sum(len(r['a']) for r in rows),independent_no_author_import=True,envelope_polygons=polygons,precision=precision,small_raw_violation=str(eps))
(HERE/'independent.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
print(json.dumps({k:result[k] for k in ['status','matrix_sha256','lp_rows','incidences','independent_no_author_import']}))
# Source-specific component partition/cost gate, independently reconstructed.
primitives=set(range(1537))-set(qpool)-set(products)
assert len(primitives)==210
parent={j:j for j in primitives}
def find(x):
 while parent[x]!=x:x=parent[x]
 return x
def join(a,b):
 a,b=find(a),find(b)
 if a!=b:parent[max(a,b)]=min(a,b)
homogeneous=0
for i,e in enumerate(cs):
 if quad[i] or set(lin[i])&set(qpool):continue
 sides=[F(e.get(k)) for k in ['lb','ub'] if e.get(k) is not None and 'INF' not in e.get(k)]
 if sides and all(a==0 for a in sides):
  owned={qp[j][1] if j in products else j for j in lin[i]};s=sorted(owned)
  for j in s[1:]:join(s[0],j)
  homogeneous+=1
components=defaultdict(set)
for y in primitives:components[find(y)].add(y)
assert homogeneous==714 and len(components)==21
all_owned={j:find(qp[j][1] if j in products else j) for j in range(1537) if j not in qpool}
role_counts=defaultdict(int)
for i,e in enumerate(cs):
 if quad[i]:continue
 if set(lin[i])&set(qpool):role_counts['q']=role_counts.get('q',0)+1;continue
 comps={all_owned[j] for j in lin[i]}
 if len(comps)==1:role_counts['single']+=1
 else:
  assert e.get('ub','INF')!='INF' and (e.get('lb','-INF')=='-INF' or F(e.get('lb'))<=0) and all(a>=0 for a in lin[i].values())
  role_counts['shared_nonnegative']+=1
assert dict(role_counts)=={'q':17,'single':735,'shared_nonnegative':52}
costs=[]
for C,ys in sorted(components.items()):
 caps=[]
 for i,e in enumerate(cs):
  if quad[i] or e.get('ub','INF')=='INF' or not lin[i] or set(lin[i].values())!={F(1)}:continue
  normalized={};ok=True
  for y in primitives:
   wcoefs={lin[i].get(w,F(0)) for w in col.get(y,{}).values()}
   if len(wcoefs)>1:ok=False;break
   v=lin[i].get(y,F(0))+(next(iter(wcoefs)) if wcoefs else F(0))
   if v:normalized[y]=v
  if ok and normalized=={y:F(1) for y in ys}:caps.append(i)
 assert caps
 cap=min(caps);Kc=F(cs[cap].get('ub'))
 beta={y:cost.get(y,F(0))+(min(cost.get(w,F(0)) for w in col[y].values()) if y in col else F(0)) for y in ys}
 mu=min(F(0),min(beta.values()));Bc=mu*Kc
 costs.append(dict(root=C,raw_cap=cap,K=str(Kc),B=str(Bc),primitives=len(ys),all_fields=sum(c==C for c in all_owned.values())))
assert min(F(x['B']) for x in costs)==-11310
ordered=sorted(F(x['B']) for x in costs)
assert sum(ordered[:4])==-38574 and sum(ordered[:5])==-47044
result['components']=dict(partition=costs,row_roles=dict(role_counts),four_smallest=str(sum(ordered[:4])),five_smallest=str(sum(ordered[:5])))
(HERE/'independent.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
print('PASS 21 source components, all affine deletion roles, every full-cap cost bound, four/five-smallest sums')
inc=json.loads((T/'reviews/inputs/retained-coupled-incumbent-r1/incumbent.json').read_text());x=list(map(F,inc['original_point']));assert len(x)==1537
assert all(lo<=v<=hi for v,(lo,hi) in zip(x,bounds))
for i,e in enumerate(cs):
 val=sum(a*x[j] for j,a in lin[i].items())+sum(a*x[j]*x[k] for (j,k),a in quad[i].items())
 assert (e.get('lb','-INF')=='-INF' or F(e.get('lb'))<=val) and (e.get('ub','INF')=='INF' or val<=F(e.get('ub')))
J=sum(a*x[j] for j,a in cost.items());assert J==F(inc['objective']) and -40836<J<-40835 and J<sum(ordered[:4]) and sum(ordered[:5])<J
V=sum(a*root[j] for j,a in cost.items());assert V/2>J
result['incumbent']=dict(raw_graphs=1153,all_raw_rows=1957,objective=str(J),four_smallest_above_J=True,five_smallest_below_J=True,LI_half_root_floor_above_incumbent=True)
(HERE/'independent.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
print('PASS original incumbent all raw rows/graphs and half-root synthetic-floor warning')
