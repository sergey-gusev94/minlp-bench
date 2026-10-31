"""Fresh r2 exact reconstruction; no author/retained program imports."""
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict,Counter
from itertools import combinations
import xml.etree.ElementTree as ET
import json,hashlib
HERE=Path(__file__).resolve().parent;NOTES=Path('/home/sgusev/repo/minlp-notes');TOP=NOTES/'research-20261026-bound-tightening';NS='{os.optimizationservices.org}'
d=ET.parse(NOTES/'research-20260922/pooling-multiattribute/code/spp_data/pooling_sppb0pq.osil').getroot().find(NS+'instanceData')
vs=d.find(NS+'variables');cs=d.find(NS+'constraints');N=len(vs)
box=[(F(v.get('lb','0')),F(v.get('ub'))) for v in vs];assert all(v.get('type','C')=='C' for v in vs)
obj=d.find(NS+'objectives');assert len(obj)==1 and obj[0].get('maxOrMin')=='min' and F(obj[0].get('constant','0'))==0
c=defaultdict(F)
for e in obj[0]:c[int(e.get('idx'))]+=F(e.text)
c={j:v for j,v in c.items() if v}
raw=[dict(lin=defaultdict(F),quad=defaultdict(F),lo=None if r.get('lb','-INF')=='-INF' else F(r.get('lb')),hi=None if r.get('ub','INF')=='INF' else F(r.get('ub'))) for r in cs]
assert all(F(r.get('constant','0'))==0 for r in cs)
def expand(e):
 out=[]
 for x in e:out += [F(x.text)+i*F(x.get('incr','0')) for i in range(int(x.get('mult','1')))]
 return out
a=d.find(NS+'linearConstraintCoefficients');st=list(map(int,expand(a.find(NS+'start'))));av=expand(a.find(NS+'value'));bycol=a.find(NS+'rowIdx') is not None;ix=list(map(int,expand(a.find(NS+('rowIdx' if bycol else 'colIdx')))))
assert st[0]==0 and st[-1]==len(av)==len(ix)==int(a.get('numberOfValues')) and len(st)==(N if bycol else len(raw))+1
for o in range(len(st)-1):
 for k in range(st[o],st[o+1]):
  r,j=(ix[k],o) if bycol else (o,ix[k]);raw[r]['lin'][j]+=av[k]
for e in d.find(NS+'quadraticCoefficients'):
 raw[int(e.get('idx'))]['quad'][tuple(sorted((int(e.get('idxOne')),int(e.get('idxTwo')))))]+=F(e.get('coef','1'))
for r in raw:
 for key in ['lin','quad']:r[key]={j:a for j,a in r[key].items() if a}
inputs={j for r in raw for pair in r['quad'] for j in pair};pools=[];qpool={}
for i,r in enumerate(raw):
 if not r['quad'] and r['lo']==r['hi']==1 and set(r['lin'])<=inputs:
  assert set(r['lin'].values())=={F(1)}
  q=sorted(r['lin']);g=len(pools);pools.append(dict(q=q,simplex=i))
  for j in q:assert j not in qpool;qpool[j]=g
qs=set(qpool);products={};columns=defaultdict(dict)
for i,r in enumerate(raw):
 if not r['quad']:continue
 assert len(r['quad'])==len(r['lin'])==1 and r['lo']==r['hi']==0
 (w,k),=r['lin'].items();(pair,v),=r['quad'].items();q,=set(pair)&qs;y,=set(pair)-qs
 assert k==1 and v==-1 and len(set(pair))==2 and w not in pair and w not in products
 products[w]=(q,y);assert q not in columns[y];columns[y][q]=w
for g,p in enumerate(pools):
 paths=sorted(w for w,(q,y) in products.items() if qpool[q]==g);candidates=[(i,r) for i,r in enumerate(raw) if not r['quad'] and set(r['lin'])==set(paths) and set(r['lin'].values())=={F(1)} and r['hi'] is not None]
 assert len(candidates)==1;p['cap_row'],r=candidates[0];p['cap']=r['hi'];p['paths']=paths;assert p['cap']>=0
for y,qw in columns.items():
 groups={qpool[q] for q in qw};assert len(groups)==1;g,=groups;assert set(qw)==set(pools[g]['q'])
assert len(qs)==174 and len(products)==1153 and len(columns)==115 and not(qs&set(products)) and not(set(products)&inputs)
rows=[]
def add(label,a,b,eq=False):
 aa=defaultdict(F)
 for j,v in a:aa[j]+=v
 rows.append(dict(id=label,a={j:v for j,v in aa.items() if v},b=F(b),eq=eq))
for i,r in enumerate(raw):
 if r['quad']:continue
 if r['lo']==r['hi'] and r['lo'] is not None:add(f'raw:{i}:eq',r['lin'].items(),r['hi'],True)
 else:
  if r['hi'] is not None:add(f'raw:{i}:hi',r['lin'].items(),r['hi'])
  if r['lo'] is not None:add(f'raw:{i}:lo',[(j,-a) for j,a in r['lin'].items()],-r['lo'])
for w,(q,y) in sorted(products.items()):
 l,u=box[q];a,b=box[y]
 for tag,terms,rhs in [('ll',[(w,-1),(q,a),(y,l)],l*a),('uu',[(w,-1),(q,b),(y,u)],u*b),('lu',[(w,1),(q,-b),(y,-l)],-l*b),('ul',[(w,1),(q,-a),(y,-u)],-u*a)]:add(f'mc:{w}:{tag}',terms,rhs)
for y,qw in sorted(columns.items()):add(f'column:{y}',[(w,1) for w in qw.values()]+[(y,-1)],0,True)
deferred=None
for g,p in enumerate(pools):
 for q in p['q']:
  terms=[(w,F(1)) for w in p['paths'] if products[w][0]==q]+[(q,-p['cap'])]
  if q==114:deferred=(f'rlt:{g}:{q}',terms,F(0))
  else:add(f'rlt:{g}:{q}',terms,0)
add(*deferred)
inv=dict(bounds=[[str(l),str(u)] for l,u in box],objective=[[j,str(v)] for j,v in sorted(c.items())],rows=[dict(id=r['id'],eq=r['eq'],b=str(r['b']),a=[[j,str(v)] for j,v in sorted(r['a'].items())]) for r in rows])
fp=hashlib.sha256(json.dumps(inv,sort_keys=True,separators=(',',':')).encode()).hexdigest();assert fp=='85e10fe73f2e82b6dbaa323f4165e3b2d893ae68efd7afe353ceb3c54e6ddfec'
assert len(rows)==5705 and sum(len(r['a']) for r in rows)==58072
assert all(box[q]==(0,1) for q in qs) and not(qs&set(c)) and all(l==0 and u>=0 for j,(l,u) in enumerate(box) if j not in qs)
flows=set(range(N))-qs-set(products);parent={j:j for j in flows}
def find(j):
 while parent[j]!=j:j=parent[j]
 return j
def owner(j):return products[j][1] if j in products else j
for r in raw:
 if r['quad'] or set(r['lin'])&qs:continue
 sides=[b for b in [r['lo'],r['hi']] if b is not None]
 if sides and all(b==0 for b in sides):
  members=sorted({owner(j) for j in r['lin']})
  for j in members[1:]:
   a,b=find(members[0]),find(j);parent[max(a,b)]=min(a,b)
comps=defaultdict(set)
for j in flows:comps[find(j)].add(j)
assert len(comps)==21
roles=Counter()
for r in raw:
 if r['quad']:continue
 if set(r['lin'])&qs:assert set(r['lin'])<=qs;roles['q']+=1
 elif len({find(owner(j)) for j in r['lin']})==1:roles['single']+=1
 else:
  assert (r['hi'] is None or all(a>=0 for a in r['lin'].values())) and (r['lo'] is None or all(a<=0 for a in r['lin'].values()));roles['cross']+=1
assert roles==dict(q=17,single=735,cross=52)
beta={y:c.get(y,F(0))+(min(c.get(w,F(0)) for w in columns[y].values()) if y in columns else F(0)) for y in flows};costs={}
for root,C in sorted(comps.items()):
 caps=[]
 for rid,r in enumerate(raw):
  if r['quad'] or set(r['lin'])&qs or r['hi'] is None or set(r['lin'].values())!={F(1)}:continue
  co=defaultdict(F);valid=True
  for y,qw in columns.items():
   values={r['lin'].get(w,F(0)) for w in qw.values()}
   if len(values)!=1:valid=False;break
   co[y]+=next(iter(values))
  if not valid:continue
  for j,a in r['lin'].items():
   if j not in products:co[j]+=a
  if {j:a for j,a in co.items() if a}=={j:F(1) for j in C}:caps.append((rid,r['hi']))
 assert caps;rid,K=min(caps);costs[root]=K*min([F(0)]+[beta[y] for y in C])
assert min(costs.values())==-11310 and sum(sorted(costs.values())[:4])==-38574 and sum(sorted(costs.values())[:5])==-47044
# Replay original incumbent and the LP root/zero section independently.
ci=json.loads((TOP/'reviews/inputs/retained-coupled-incumbent-r1/incumbent.json').read_text())
print('CI keys',list(ci))
point=ci['original_point']
if point is None:raise ValueError('inspect original incumbent schema')
inc=list(map(F,point));pr=json.loads((TOP/'reviews/inputs/retained-coupled-economic-data-r1/artifacts/primal-certificate.json').read_text());root=list(map(F,pr['point']))
def dot(a,x):return sum((v*x[j] for j,v in a.items()),F(0))
def replay(x,original):
 assert len(x)==N and all(l<=v<=u for v,(l,u) in zip(x,box))
 for r in rows:
  v=dot(r['a'],x);assert v==r['b'] if r['eq'] else v<=r['b']
 if original:
  for r in raw:
   v=dot(r['lin'],x)+sum((a*x[j]*x[k] for (j,k),a in r['quad'].items()),F(0));assert (r['lo'] is None or r['lo']<=v) and (r['hi'] is None or v<=r['hi'])
replay(inc,True);replay(root,False);replay([v if j in qs else F(0) for j,v in enumerate(root)],True)
J=dot(c,inc);assert F(-40836)<J<F(-40835) and all(b>=J for b in costs.values());V=dot(c,root);assert V/2>J
# Complete existing lower-certificate replay and four historical endpoint witnesses.
low=json.loads((TOP/'reviews/inputs/retained-coupled-economic-data-r1/artifacts/lower-certificate.json').read_text());lookup={r['id']:r for r in rows};res=[c.get(j,F(0)) for j in range(N)];rhs=F(0)
for e in low['prices']:
 r=lookup[e['row']];y=F(e['value']);assert r['eq'] or y<=0;rhs+=y*r['b']
 for j,a in r['a'].items():res[j]-=y*a
assert res==list(map(F,low['all_1537_residuals']))
Lcert=rhs+sum(min(v*l,v*u) for v,(l,u) in zip(res,box));assert Lcert==F(low['Lcert']) and 0<V-Lcert<F(1,10**7)
ex=json.loads((TOP/'directions/retained-coupled-floor-projection/examples.json').read_text());lower=set();upper=set();T=Lcert+4
assert V<T<=F(-40835)<0 and F(ex['objective_floor'])==T
for e in ex['compact_point_handles']:
 p=root[:]
 for j,v in e['changed_q'].items():assert int(j) in qs;p[int(j)]=F(v)
 replay(p,False);assert dot(c,p)==V
 alpha=T/V;pp=[v if j in qs else alpha*v for j,v in enumerate(p)];replay(pp,False);assert dot(c,pp)==T and alpha==F(e['alpha'])
 for q in qs:
  if p[q]==box[q][0]:lower.add(q)
  if p[q]==box[q][1]:upper.add(q)
assert len(lower)==113 and upper=={59} and len(lower)+len(upper)==114
# Independent reduced polygon enumeration for all six envelope states.
polygons=[]
for label,lb,cplane,floor in [('nominal',F(0),F(0),False),('nominal_floor',F(0),F(0),True),('bound_only',F(1,2),F(0),False),('bound_only_floor',F(1,2),F(0),True),('rebuilt',F(1,2),F(1,2),False),('rebuilt_floor',F(1,2),F(1,2),True)]:
 # Coordinates (q,y), w=y/2; every box/plane/cap/cutoff included.
 rr=[(-1,0,0),(1,0,1),(0,-1,-lb),(0,1,1),(0,F(-1,2),0),(0,F(1,2),1),(-6,5,0),(0,-1,F(-1,2)),(cplane,F(-1,2),0),(1,F(1,2),1),(-1,F(1,2),0),(-cplane,F(-1,2),-cplane)]
 if floor:rr.append((0,1,F(5,8)))
 rr=[tuple(map(F,r)) for r in rr]
 vertices=set()
 for (a,b,s),(c1,e,t) in combinations(rr,2):
  det=a*e-b*c1
  if det==0:continue
  q=(s*e-b*t)/det;y=(a*t-s*c1)/det
  if all(aa*q+bb*y<=cc for aa,bb,cc in rr):vertices.add((F(q),F(y)))
 qlo=min(x[0] for x in vertices);qhi=max(x[0] for x in vertices);emin=-max(x[1] for x in vertices)
 assert [qlo,qhi]==([F(5,12),F(3,4)] if cplane==0 else [F(5,11),F(5,8) if floor else F(2,3)]) and emin==(F(-5,8) if floor else F(-3,4));polygons.append(dict(state=label,vertices=len(vertices),q=[str(qlo),str(qhi)],f=str(emin)))
assert F(2,3)/2-F(5,16)==F(1,48)
# Corrected approximate-feasibility witness, exact residual pattern and kept branch.
eps=F(1,10**9);p=(F(1,4)-eps,F(3,4)+eps,F(1,4));assert sum(p[:2])==1 and all(0<=x<=1 for x in p) and -p[2]<=F(-1,4) and -p[2]>=F(-1,2) and p[2]-p[0]==eps
# PT residuals and actual losses by full box completion.
pt=[]
for eta in [F(0),F(2,5),F(1)]:
 r=(eta-1,F(0));L=eta*F(-3,2)+sum(min(F(0),v) for v in r);r0=(-1,-eta);L0=sum(min(F(0),v) for v in r0);delta=-1-L;loss=max(F(0),L-L0);assert eta<=delta/F(1,2) and loss==eta/2;pt.append([str(eta),str(L),str(L0),str(loss)])
report=dict(status='PASS',raw_fields=N,raw_rows=len(raw),q=len(qs),z=N-len(qs),products=len(products),columns=len(columns),matrix_rows=len(rows),incidences=58072,matrix_sha256=fp,components=len(comps),row_roles=dict(roles),component_min=str(min(costs.values())),four_smallest=str(sum(sorted(costs.values())[:4])),five_smallest=str(sum(sorted(costs.values())[:5])),J=str(J),root_half_floor_above_incumbent=V/2>J,polygons=polygons,precision=pt,corrected_eps=str(eps),historical_q_endpoints=114,lower_prices=len(low['prices']),Lcert=str(Lcert),no_program_imports=True)
(HERE/'independent.json').write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
print(json.dumps(report,sort_keys=True))
