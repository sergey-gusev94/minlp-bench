from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict,Counter
import json,hashlib,math,ast,subprocess
P=Path(__file__).resolve().parents[2];D=P.parents[1]/'diagnostics/ot02-dyadic-dual-price';R=Path('/home/sgusev/repo/scip-dev')
def h(data):return hashlib.sha256(data).hexdigest()
def load(p):return json.loads(p.read_text())
manifest=load(P/'payload-manifest.json')
assert h((P/'payload-manifest.json').read_bytes())=='7df9e9d64ed41ce8dbcb6794accaa9dba7521c18cacd9d759e1f9d7e41aeaa0f'
for n,r in manifest['files'].items():assert h((P/n).read_bytes())==r['sha256'] and (P/n).stat().st_size==r['bytes']
# Independently check antecedent payload bytes rather than trusting just manifest identity.
old=load(D/'payload-manifest.json')
for n,r in old['files'].items():assert h((D/n).read_bytes())==r['sha256'] and (D/n).stat().st_size==r['bytes']
# Independently recompute Git blob names from the immutable build-source bytes.
src=load(P/'source-manifest.json');S=Path('/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-ab5/common/core-ab5d7f0d/source')
for n,r in src['files'].items():
 data=(S/n).read_bytes();assert h(data)==r['sha256'];assert hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==r['git_blob']
raw=load(D/'raw/original.json');m=load(D/'role-proposal.json');out=load(P/'source-audit.json')
visits=0
# Polynomial evaluation through distributed term lists, then independent reduction.
def scalar(s):
 x=float.fromhex(s);assert math.isfinite(x);return F(x)
def terms(e):
 global visits
 visits+=1;k=e['type'];cs=e['children']
 if k=='var':assert not cs;return [((e['index'],),F(1))]
 if k=='val':assert not cs;return [((),scalar(e['value']))]
 if k=='sum':
  ans=[((),scalar(e['constant']))]
  for c,child in zip(e['coefs'],cs):ans.extend((key,v*scalar(c)) for key,v in terms(child))
  return ans
 if k=='prod':
  ans=[((),scalar(e['coef']))]
  for child in cs:
   ts=terms(child);ans=[(tuple(sorted(a+b)),c*d) for a,c in ans for b,d in ts]
  return ans
 assert k=='pow' and scalar(e['exponent'])==2 and len(cs)==1
 ts=terms(cs[0]);return [(tuple(sorted(a+b)),c*d) for a,c in ts for b,d in ts]
def reduce(ts):
 ans=defaultdict(F)
 for key,value in ts:assert len(key)<=2;ans[key]+=value
 return {k:v for k,v in ans.items() if v}
inf=scalar(raw['infinity'])
def side(s):
 a=scalar(s);return 'inf' if a>=inf else '-inf' if a<=-inf else a
rows=[]
for r in raw['rows']:
 poly=reduce([((j,),scalar(c)) for j,c in r['linear']] if 'linear' in r else terms(r['expr']))
 constant=poly.pop((),F(0));s=[side(r[k]) for k in ['lb','ub']]
 rows.append((poly,tuple(a-constant if isinstance(a,F) else a for a in s)))
assert visits==4947
index=defaultdict(list)
for i,(poly,sides) in enumerate(rows):index[(frozenset(poly.items()),sides)].append(i)
used={};counts=Counter()
def witness(kind,p,lo=F(0),hi=F(0)):
 poly=reduce([(tuple(sorted(k)),F(v)) for k,v in p.items()]);hits=index[(frozenset(poly.items()),(lo,hi))]
 assert len(hits)==1;row=hits[0];assert row not in used;used[row]=kind;counts[kind]+=1
k={ast.literal_eval(i):j for i,j in m['k'].items()};phi={ast.literal_eval(i):j for i,j in m['phi'].items()};lam={int(i):j for i,j in m['lambda'].items()};N,T=m['N'],m['T']
G={ast.literal_eval(i):F(j) for i,j in m['G'].items()};V={int(i):F(j) for i,j in m['V'].items()};c={int(i):F(j) for i,j in m['c'].items()};K,a=F(m['K']),F(m['a'])
assert set(k)==set(phi)=={(i,t) for i in range(N) for t in range(T)} and set(lam)==set(range(T));assert set(V)==set(c)==set(range(N));assert all(0<=i<N and 0<=j<N and v>=0 for (i,j),v in G.items());assert K>0 and a>0 and all(v>0 for v in V.values())
physical=[*k.values(),*phi.values(),*lam.values()];assert len(physical)==len(set(physical));assert all(scalar(raw['vars'][j]['lb'])>=0 for j in physical)
assert raw['sense']==1 and scalar(raw['offset'])==0 and {j:scalar(v['obj']) for j,v in enumerate(raw['vars']) if scalar(v['obj'])}=={lam[T-1]:F(-1)}
for t in range(T):
 for i in range(N):
  p={(phi[j,t],k[j,t]):v for (ii,j),v in G.items() if ii==i};p[lam[t],phi[i,t]]=-1;witness('eigen',p)
  witness('peaking',{(phi[i,t],k[i,t]):1},'-inf',c[i])
  if t+1<T:witness('burn',{(k[i,t+1],):1,(k[i,t],):-1,(phi[i,t],k[i,t]):a})
 witness('normalization',{(k[i,t],phi[i,t]):V[i] for i in range(N)},F(1),F(1))
roles=m['type_role'];groups={ty:{int(y):F(v) for y,v in ys.items()} for ty,ys in m['type_selectors'].items()};pred=m['predecessor_types'];incidence={};ys=[y for g in groups.values() for y in g];kappas=[j for j in roles.values() if j!='fresh']
assert len(ys)==len(set(ys)) and len(kappas)==len(set(kappas));assert not(set(ys)&set(physical) or set(ys)&set(kappas) or set(kappas)&set(physical))
for y in ys:assert raw['vars'][y]['type'] in [0,1] and scalar(raw['vars'][y]['lb'])==0 and scalar(raw['vars'][y]['ub'])==1
for ty in groups:
 chain=set();cur=ty
 while roles[cur]!='fresh':assert cur not in chain;chain.add(cur);cur=pred[cur]
for i in range(N):
 # The reviewed mapping's reload-row index is only a proposal: exact row checked below.
 r=rows[int(m['reload_rows'][str(i)])][0];p={(k[i,0],):F(1)}
 for ty,group in groups.items():
  role=roles[ty];candidates=[y for y in group if ((y,) if role=='fresh' else tuple(sorted((y,role)))) in r]
  assert len(candidates)==1;y=candidates[0];incidence[i,ty]=y;assert group[y]==V[i]
  p[(y,) if role=='fresh' else (y,role)]=-K if role=='fresh' else F(-1)
 witness('reload',p);witness('node type',{(incidence[i,ty],):1 for ty in groups},F(1),F(1))
assert len(set(incidence.values()))==len(ys)
for ty,group in groups.items():
 witness('type weight',{(y,):v for y,v in group.items()},F(1),F(1))
 if roles[ty]!='fresh':witness('predecessor average',{(roles[ty],):F(1),**{(incidence[i,pred[ty]],k[i,T-1]):-V[i] for i in range(N)}})
assert {str(i):kind for i,kind in sorted(used.items())}==out['witness_rows'];assert dict(counts)==out['witnesses'];assert len(used)==293 and len(rows)-len(used)==24
A=[sum(V[i]*K*G.get((i,j),F(0)) for i in range(N)) for j in range(N)];beta=F(float(K));D=beta+sum(c[j]*max(F(0),A[j]-beta*V[j]) for j in range(N))
assert str(D)==out['exact_D'];export=float.fromhex(out['smallest_outward']);assert F(export)>=D and F(math.nextafter(export,-math.inf))<D
# Independently optimize the normalization polytope; dual bound need not be optimal.
weight=F(1);p=[F(0)]*N
for j in sorted(range(N),key=lambda j:A[j]/V[j],reverse=True):
 p[j]=min(c[j],weight/V[j]);weight-=V[j]*p[j]
assert weight==0;primal=sum(A[j]*p[j] for j in range(N));assert D>=primal
slack=sum(max(F(0),A[j]-beta*V[j])*(c[j]-p[j])+max(F(0),beta*V[j]-A[j])*p[j] for j in range(N));assert D-primal==slack>=0
print(json.dumps({'payload_files':len(manifest['files']),'antecedent_payload_files':len(old['files']),'recomputed_git_blobs':len(src['files']),'variables':len(raw['vars']),'rows':len(rows),'expression_visits':visits,'witnesses':dict(counts),'required_rows':len(used),'extra_rows':len(rows)-len(used),'exact_D':str(D),'export':export.hex(),'independent_greedy_value':str(primal),'dual_slack':str(slack),'PASS':True},indent=2))
