"""Independent BT10 review arithmetic; imports no producer/retained program."""
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict, Counter
from itertools import combinations
import hashlib,json,xml.etree.ElementTree as ET
HERE=Path(__file__).resolve().parent
NROOT=Path('/home/sgusev/repo/minlp-notes')
T=NROOT/'research-20261026-bound-tightening'
raw=NROOT/'research-20260922/pooling-multiattribute/code/spp_data/pooling_sppb0pq.osil'
ns='{os.optimizationservices.org}'
x=ET.parse(raw).getroot().find(ns+'instanceData');vs=x.find(ns+'variables');cs=x.find(ns+'constraints')
bounds=[(F(v.get('lb','0')),F(v.get('ub'))) for v in vs]
rows=[dict(l=c.get('lb','-INF'),u=c.get('ub','INF'),a=defaultdict(F),q=defaultdict(F)) for c in cs]
assert all(F(c.get('constant','0'))==0 for c in cs)
assert all(v.get('type','C')=='C' for v in vs)
obj=x.find(ns+'objectives');assert len(obj)==1 and obj[0].get('maxOrMin')=='min' and F(obj[0].get('constant','0'))==0
cost=defaultdict(F)
for c in obj[0]:cost[int(c.get('idx'))]+=F(c.text)
def expanded(node):
 vals=[]
 for child in node:
  for i in range(int(child.get('mult','1'))):vals.append(F(child.text)+i*F(child.get('incr','0')))
 return vals
lc=x.find(ns+'linearConstraintCoefficients');starts=expanded(lc.find(ns+'start'));vals=expanded(lc.find(ns+'value'));colmajor=lc.find(ns+'rowIdx') is not None;ind=expanded(lc.find(ns+('rowIdx' if colmajor else 'colIdx')))
assert all(v.denominator==1 for v in starts+ind);starts=list(map(int,starts));ind=list(map(int,ind))
assert starts[0]==0 and starts[-1]==len(vals)==len(ind) and len(starts)==(len(vs) if colmajor else len(cs))+1
for k in range(len(starts)-1):
 for h in range(starts[k],starts[k+1]):
  i,j=(ind[h],k) if colmajor else (k,ind[h]);rows[i]['a'][j]+=vals[h]
for e in x.find(ns+'quadraticCoefficients'):
 rows[int(e.get('idx'))]['q'][tuple(sorted([int(e.get('idxOne')),int(e.get('idxTwo'))]))]+=F(e.get('coef','1'))
for r in rows:
 for key in ['a','q']:r[key]={j:a for j,a in r[key].items() if a}
products={};operands=set()
for i,r in enumerate(rows):
 if r['q']:
  assert len(r['q'])==len(r['a'])==1 and r['l']==r['u']=='0'
  (w,c),=r['a'].items();(pair,k),=r['q'].items();assert c==1 and k==-1 and w not in pair and len(set(pair))==2 and w not in products
  products[w]=dict(pair=pair,definition=i);operands.update(pair)
pools=[];qpool={}
for i,r in enumerate(rows):
 if not r['q'] and r['l']==r['u']=='1' and set(r['a'])<=operands:
  assert set(r['a'].values())=={F(1)};qs=sorted(r['a']);pools.append(dict(q=qs,simplex=i))
  for q in qs:assert q not in qpool;qpool[q]=len(pools)-1
qs=set(qpool);columns=defaultdict(dict)
for w,p in products.items():
 q,=qs.intersection(p['pair']);y,=set(p['pair'])-qs;p.update(q=q,y=y);assert q not in columns[y];columns[y][q]=w
for p in pools:
 ws={w for w,d in products.items() if d['q'] in p['q']};p['w']=ws
 caps=[(i,F(r['u'])) for i,r in enumerate(rows) if not r['q'] and set(r['a'])==ws and set(r['a'].values())=={F(1)} and r['u']!='INF']
 assert len(caps)==1;p['caprow'],p['cap']=caps[0];assert p['cap']>=0
 for y,col in columns.items():
  if set(col).intersection(p['q']):assert set(col)==set(p['q'])
assert (len(vs),len(cs),len(qs),len(products),len(columns),len(pools))==(1537,1957,174,1153,115,17)
assert not(set(products)&operands)
assert all(bounds[q]==(F(0),F(1)) and cost.get(q,0)==0 for q in qs)
assert all(l==0 and u>=0 for j,(l,u) in enumerate(bounds) if j not in qs)
generated=[]
def emit(label,a,b,eq=False):
 sums=defaultdict(F)
 for j,c in a:sums[j]+=c
 generated.append(dict(id=label,eq=eq,b=F(b),a={j:c for j,c in sums.items() if c}))
raw_roles=Counter()
for i,r in enumerate(rows):
 if r['q']:continue
 lo=None if r['l']=='-INF' else F(r['l']);hi=None if r['u']=='INF' else F(r['u'])
 if set(r['a'])&qs:
  assert set(r['a'])<=qs and lo==hi==1 and set(r['a'].values())=={F(1)};raw_roles['q_simplex']+=1
 else:assert (lo is None or lo<=0) and (hi is None or hi>=0);raw_roles['zero_flow']+=1
 if lo is not None and lo==hi:emit(f'raw:{i}:eq',r['a'].items(),hi,True)
 else:
  if hi is not None:emit(f'raw:{i}:hi',r['a'].items(),hi)
  if lo is not None:emit(f'raw:{i}:lo',[(j,-a) for j,a in r['a'].items()],-lo)
for w,p in sorted(products.items()):
 q,y=p['q'],p['y'];l,u=bounds[q];a,b=bounds[y]
 for tag,coeff,rhs in [('ll',[(w,-1),(q,a),(y,l)],l*a),('uu',[(w,-1),(q,b),(y,u)],u*b),('lu',[(w,1),(q,-b),(y,-l)],-l*b),('ul',[(w,1),(q,-a),(y,-u)],-u*a)]:emit(f'mc:{w}:{tag}',coeff,rhs)
for y,col in sorted(columns.items()):emit(f'column:{y}',[(w,1) for w in col.values()]+[(y,-1)],0,True)
last=None
for g,p in enumerate(pools):
 for q in p['q']:
  coeff=[(w,1) for w in sorted(p['w']) if products[w]['q']==q]+[(q,-p['cap'])]
  if q==114:last=(f'rlt:{g}:{q}',coeff,0)
  else:emit(f'rlt:{g}:{q}',coeff,0)
emit(*last)
assert len(generated)==5705 and sum(len(r['a']) for r in generated)==58072
inventory=dict(bounds=[[str(l),str(u)] for l,u in bounds],objective=[[j,str(a)] for j,a in sorted(cost.items())],rows=[dict(id=r['id'],eq=r['eq'],b=str(r['b']),a=[[j,str(a)] for j,a in sorted(r['a'].items())]) for r in generated])
fingerprint=hashlib.sha256(json.dumps(inventory,sort_keys=True,separators=(',',':')).encode()).hexdigest()
assert fingerprint=='85e10fe73f2e82b6dbaa323f4165e3b2d893ae68efd7afe353ceb3c54e6ddfec'
# Independent component reconstruction by connectivity of zero-side rows.
flows=set(range(len(vs)))-qs-set(products);adj={j:set() for j in flows}
def owner(j):return products[j]['y'] if j in products else j
for r in rows:
 if r['q'] or set(r['a'])&qs:continue
 sides=[F(v) for v in [r['l'],r['u']] if 'INF' not in v]
 if sides and all(v==0 for v in sides):
  sy={owner(j) for j in r['a']}
  for j in sy:adj[j].update(sy-{j})
comps=[];todo=set(flows)
while todo:
 seed=min(todo);seen={seed};stack=[seed]
 while stack:
  j=stack.pop()
  for k in adj[j]-seen:seen.add(k);stack.append(k)
 todo-=seen;comps.append(seen)
block={j:min(c) for c in comps for j in c};assert len(comps)==21
classify=Counter()
for r in rows:
 if r['q']:continue
 if set(r['a'])&qs:classify['q']+=1
 elif len({block[owner(j)] for j in r['a']})==1:classify['component']+=1
 else:
  assert r['l']=='-INF' and all(a>=0 for a in r['a'].values());classify['shared']+=1
assert classify==dict(q=17,component=735,shared=52)
beta={y:cost.get(y,F(0))+min([cost.get(w,F(0)) for w in columns[y].values()] if y in columns else [F(0)]) for y in flows}
B=[]
for comp in comps:
 caps=[]
 for i,r in enumerate(rows):
  if r['q'] or r['u']=='INF' or set(r['a'])&qs or set(r['a'].values())!={F(1)}:continue
  co=defaultdict(F,r['a']);valid=True
  for y,col in columns.items():
   prices={co.get(w,F(0)) for w in col.values()}
   if len(prices)!=1:valid=False;break
   v=next(iter(prices))
   for w in col.values():co[w]-=v
   co[y]+=v
  if valid and {j:a for j,a in co.items() if a}=={j:F(1) for j in comp}:caps.append((i,F(r['u'])))
 assert caps;rid,K=min(caps);B.append(K*min([F(0)]+[beta[y] for y in comp]))
assert min(B)==-11310 and sum(sorted(B)[:4])==-38574 and sum(sorted(B)[:5])==-47044
# Tiny exact polygons, with no optimizer or producer imports.
def vertices(inequalities):
 out=set()
 for a,b in combinations(inequalities,2):
  p,q,r=a;u,v,w=b;det=p*v-q*u
  if det:
   X,Y=(r*v-q*w)/det,(p*w-r*u)/det
   if all(i*X+j*Y<=k for i,j,k in inequalities):out.add((X,Y))
 return out
geometric=[]
for lower,envelope in [(F(0),F(0)),(F(1,2),F(0)),(F(1,2),F(1,2))]:
 for floor in [False,True]:
  # Coordinates q,y after w=y/2.
  ineq=[(-F(1),F(0),F(0)),(F(1),F(0),F(1)),(F(0),-F(1),-max(lower,F(1,2))),(F(0),F(1),F(1)),(-F(6),F(5),F(0)),(envelope,-F(1,2),F(0)),(F(1),F(1,2),F(1)),(-F(1),F(1,2),F(0)),(-envelope,-F(1,2),-envelope)]
  if floor:ineq.append((F(0),F(1),F(5,8)))
  vv=vertices(ineq);ext=(min(q for q,y in vv),max(q for q,y in vv),-max(y for q,y in vv));geometric.append(list(map(str,ext)))
assert geometric==[['5/12','3/4','-3/4'],['5/12','3/4','-5/8'],['5/12','3/4','-3/4'],['5/12','3/4','-5/8'],['5/11','2/3','-3/4'],['5/11','5/8','-5/8']]
# Independent box completion includes constants and equality prices.
def complete(h,d0,rs,prices,box):
 residual=list(h);constant=F(d0)
 for (a,b,eq),y in zip(rs,prices):
  assert eq or y<=0;constant+=y*b
  residual=[r-y*v for r,v in zip(residual,a)]
 return constant+sum(min(r*l,r*u) for r,(l,u) in zip(residual,box)),residual
pt=[]
for eta in [F(0),F(2,5),F(1)]:
 rs=[((F(0),F(-1)),F(0),False),((F(1),F(1)),F(3,2),False),((F(-1),F(-1)),F(-1,2),False)]
 L,r=complete((F(-1),F(0)),0,rs,[-eta,-eta,F(0)],[(F(0),F(1))]*2)
 L0,r0=complete((F(-1),F(0)),0,[rs[0],rs[2]],[-eta,F(0)],[(F(0),F(1))]*2)
 assert L==-1-eta/2 and L0==-1-eta and max(F(0),L-L0)==eta/2
 pt.append([str(eta),str(L),str(L0),str(max(F(0),L-L0))])
# Validate the cited original incumbent and the inherited LP witness/dual.
ci=json.loads((T/'reviews/inputs/retained-coupled-incumbent-r1/incumbent.json').read_text());ci_point=list(map(F,ci['original_point']))
root_record=json.loads((T/'reviews/inputs/retained-coupled-economic-data-r1/artifacts/primal-certificate.json').read_text());root_point=list(map(F,root_record['point']))
def replay(point,original):
 assert len(point)==len(bounds) and all(l<=v<=u for v,(l,u) in zip(point,bounds))
 for r in generated:
  v=sum(a*point[j] for j,a in r['a'].items());assert v==r['b'] if r['eq'] else v<=r['b']
 if original:
  for r in rows:
   v=sum((a*point[j] for j,a in r['a'].items()),F(0))+sum((a*point[j]*point[k] for (j,k),a in r['q'].items()),F(0))
   assert (r['l']=='-INF' or F(r['l'])<=v) and (r['u']=='INF' or v<=F(r['u']))
 return sum((a*point[j] for j,a in cost.items()),F(0))
J=replay(ci_point,True);V=replay(root_point,False)
assert J==F(ci['objective']) and V==F(root_record['V']) and all(J<=b for b in B)
zero=[v if j in qs else F(0) for j,v in enumerate(root_point)];assert replay(zero,True)==0
ld=json.loads((T/'reviews/inputs/retained-coupled-economic-data-r1/artifacts/lower-certificate.json').read_text());lookup={r['id']:r for r in generated};residual=[cost.get(j,F(0)) for j in range(len(vs))];rhs=F(0)
for e in ld['prices']:
 r=lookup[e['row']];y=F(e['value']);assert r['eq'] or y<=0;rhs+=y*r['b']
 for j,a in r['a'].items():residual[j]-=y*a
assert residual==list(map(F,ld['all_1537_residuals']))
Lcert=rhs+sum(min(r*l,r*u) for r,(l,u) in zip(residual,bounds));assert Lcert==F(ld['Lcert']) and Lcert<=V and 0<V-Lcert<F(1,10**7)
assert V<Lcert+4<=-40835 and sum(sorted(B)[:5])<J<sum(sorted(B)[:4])
result=dict(status='PASS',author_imports=0,native_imports=0,source_sha256=hashlib.sha256(raw.read_bytes()).hexdigest(),matrix_sha256=fingerprint,fields=len(vs),raw_rows=len(rows),lp_rows=len(generated),row_incidence=58072,raw_roles=dict(raw_roles),component_roles=dict(classify),components=21,min_component=str(min(B)),four_smallest=str(sum(sorted(B)[:4])),five_smallest=str(sum(sorted(B)[:5])),six_envelope_extrema=geometric,precision_records=pt,original_incumbent_checked=True,root_and_zero_replayed=True,all_nominal_residuals_checked=True,J=str(J),Lcert=str(Lcert))
(HERE/'independent.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
print(json.dumps(result))
