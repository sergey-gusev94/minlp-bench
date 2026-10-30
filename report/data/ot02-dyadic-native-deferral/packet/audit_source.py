"""Independent exact audit of saved source witnesses; not production discovery.

The untrusted role proposal is an input only here. This program has no SCIP
interface and cannot admit or modify a live problem.
"""
from pathlib import Path
from fractions import Fraction as Q
from collections import Counter
import json,hashlib,math,ast
P=Path(__file__).resolve().parent
D=P.parents[1]/'diagnostics/ot02-dyadic-dual-price'
def number(s):
 x=float.fromhex(s);assert math.isfinite(x);return Q(x)
def add(a,b,scale=Q(1)):
 result=a.copy()
 for key,value in b.items():result[key]=result.get(key,Q(0))+scale*value
 return {key:value for key,value in result.items() if value}
def product(a,b):
 result={}
 for x,c in a.items():
  for y,d in b.items():
   key=tuple(sorted(x+y));assert len(key)<=2
   result[key]=result.get(key,Q(0))+c*d
 return {key:value for key,value in result.items() if value}
def polynomial(e):
 children=e['children'];kind=e['type']
 if kind=='var':assert not children;return {(e['index'],):Q(1)}
 if kind=='val':assert not children;return {():number(e['value'])}
 if kind=='sum':
  assert len(children)==len(e['coefs']);r={():number(e['constant'])}
  for a,b in zip(e['coefs'],children):r=add(r,polynomial(b),number(a))
  return r
 if kind=='prod':
  r={():number(e['coef'])}
  for c in children:r=product(r,polynomial(c))
  return r
 assert kind=='pow' and len(children)==1 and number(e['exponent'])==2
 r=polynomial(children[0]);return product(r,r)
def audit(raw,m):
 infinity=number(raw['infinity']);n=len(raw['vars'])
 def bound(s):
  a=number(s)
  return '+inf' if a>=infinity else '-inf' if a<=-infinity else a
 def row(r):
  a={}
  if 'linear' in r:
   for j,c in r['linear']:a=add(a,{(j,):number(c)})
  else:a=polynomial(r['expr'])
  constant=a.pop((),Q(0))
  sides=[bound(r[k]) for k in ['lb','ub']]
  return a,tuple(s-constant if isinstance(s,Q) else s for s in sides)
 rows=[row(r) for r in raw['rows']]
 index={}
 for i,(a,s) in enumerate(rows):index.setdefault((frozenset(a.items()),s),[]).append(i)
 witness={};counts=Counter()
 def require(kind,a,lo=Q(0),hi=Q(0)):
  a={tuple(sorted(k)):Q(v) for k,v in a.items() if v};hits=index.get((frozenset(a.items()),(lo,hi)),[])
  assert len(hits)==1,(kind,'absent/ambiguous');i=hits[0];assert i not in witness
  witness[i]=kind;counts[kind]+=1
 k={ast.literal_eval(a):b for a,b in m['k'].items()};f={ast.literal_eval(a):b for a,b in m['phi'].items()};l={int(a):b for a,b in m['lambda'].items()}
 N,T=m['N'],m['T'];K,a=Q(m['K']),Q(m['a']);V={int(i):Q(v) for i,v in m['V'].items()};c={int(i):Q(v) for i,v in m['c'].items()};G={ast.literal_eval(i):Q(v) for i,v in m['G'].items()}
 assert 1<N<=64 and 2<=T<=32 and K>0 and a>0 and all(x>0 for x in V.values()) and all(x>=0 for x in [*G.values(),*c.values()])
 assert set(k)==set(f)=={(i,t) for i in range(N) for t in range(T)} and set(l)==set(range(T))
 physical=[*k.values(),*f.values(),*l.values()];assert len(physical)==len(set(physical));assert all(0<=j<n and number(raw['vars'][j]['lb'])>=0 for j in physical)
 assert raw['sense']==1 and number(raw['offset'])==0
 assert [(j,number(v['obj'])) for j,v in enumerate(raw['vars']) if number(v['obj'])]!=[]
 assert {j:number(v['obj']) for j,v in enumerate(raw['vars']) if number(v['obj'])}=={l[T-1]:Q(-1)}
 for t in range(T):
  for i in range(N):
   e={tuple(sorted((f[j,t],k[j,t]))):v for (ii,j),v in G.items() if ii==i};e[tuple(sorted((l[t],f[i,t])))]=Q(-1);require('eigen',e)
   require('peaking',{(k[i,t],f[i,t]):1},'-inf',c[i])
   if t+1<T:require('burn',{(k[i,t+1],):1,(k[i,t],):-1,(k[i,t],f[i,t]):a})
  require('normalization',{(k[i,t],f[i,t]):V[i] for i in range(N)},Q(1),Q(1))
 groups={ty:{int(y):Q(v) for y,v in ys.items()} for ty,ys in m['type_selectors'].items()};roles=m['type_role'];pred=m['predecessor_types'];assert not m['aliases'];assert set(groups)==set(roles)
 ys=[y for g in groups.values() for y in g];ks=[v for v in roles.values() if v!='fresh'];assert len(set(ys))==len(ys) and len(set(ks))==len(ks)
 assert not (set(ys)&set(physical)|set(ks)&set(physical)|set(ys)&set(ks));assert all(0<=j<n for j in ys+ks)
 for y in ys:
  v=raw['vars'][y];assert v['type'] in (0,1) and number(v['lb'])==0 and number(v['ub'])==1
 assert set(pred)=={ty for ty,v in roles.items() if v!='fresh'};depths={}
 for ty in groups:
  cur=ty;seen=set()
  while roles[cur]!='fresh':assert cur not in seen;seen.add(cur);cur=pred[cur]
  depths[ty]=len(seen)
 incidence={};used_y=set()
 # Independently find reload head rows through original monomial incidence.
 for i in range(N):
  candidates=[r for r,s in rows if s==(Q(0),Q(0)) and r.get((k[i,0],))==1 and len(r)==len(groups)+1]
  assert len(candidates)==1;original=candidates[0];e={(k[i,0],):Q(1)}
  for ty,group in groups.items():
   role=roles[ty]
   hits=[y for y in group if ((y,) if role=='fresh' else tuple(sorted((y,role)))) in original]
   assert len(hits)==1;y=hits[0];assert y not in used_y;used_y.add(y);incidence[i,ty]=y
   e[(y,) if role=='fresh' else (y,role)]=-K if role=='fresh' else Q(-1)
   assert group[y]==V[i]
  require('reload',e);require('node type',{(incidence[i,ty],):1 for ty in groups},Q(1),Q(1))
 assert used_y==set(ys)
 for ty,group in groups.items():
  require('type weight',{(y,):v for y,v in group.items()},Q(1),Q(1))
  if roles[ty]!='fresh':require('predecessor average',{(roles[ty],):Q(1),**{(incidence[i,pred[ty]],k[i,T-1]):-V[i] for i in range(N)}})
 # This is an exact mathematical check only. No cap is passed to SCIP.
 A=[sum(V[i]*K*G.get((i,j),Q(0)) for i in range(N)) for j in range(N)]
 beta=Q(float(K));cap=beta+sum(c[j]*max(Q(0),A[j]-beta*V[j]) for j in range(N))
 export=float(cap)
 if Q(export)<cap:export=math.nextafter(export,math.inf)
 assert Q(export)>=cap and Q(math.nextafter(export,-math.inf))<cap
 return {'status':'PASS_SAVED_SOURCE_ONLY','N':N,'T':T,'variables':n,'rows':len(rows),'witnesses':dict(counts),'witness_rows':{str(i):v for i,v in sorted(witness.items())},'extra_rows':sorted(set(range(len(rows)))-set(witness)),'fresh_types':sum(v=='fresh' for v in roles.values()),'reload_averages':len(ks),'max_age':max(depths.values()),'K':str(K),'beta':float(beta).hex(),'exact_D':str(cap),'smallest_outward':export.hex(),'production_discovery':False,'native_consumer':False}
def main():
 raw=json.loads((D/'raw/original.json').read_text());m=json.loads((D/'role-proposal.json').read_text())
 result=audit(raw,m);assert sum(result['witnesses'].values())==293 and len(result['extra_rows'])==24
 (P/'source-audit.json').write_text(json.dumps(result,indent=2)+'\n');print(result['status'],result['witnesses'])
if __name__=='__main__':main()
