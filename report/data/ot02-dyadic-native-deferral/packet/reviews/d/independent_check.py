"""Reviewer D independent read-only source, arithmetic, custody and native audit."""
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
import json,ast,math,hashlib,struct,subprocess
P=Path(__file__).resolve().parents[2];D=P.parents[1]/'diagnostics/ot02-dyadic-dual-price';B=P.parents[1]
def load(p):return json.loads(p.read_text())
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
manifest=load(P/'payload-manifest.json');assert h(P/'payload-manifest.json')=='ed2aa92572fb230c86ca4ee4f5750255e89050525b99bcc3a084c440b270842d'
for n,r in manifest['files'].items():assert h(P/n)==r['sha256'] and (P/n).stat().st_size==r['bytes']
# Preserve the entire prior reviewed payload, using the explicit preimage map.
snapshot=P/'attempts/pre-review-correction';old=load(snapshot/'payload-manifest-before.json');mapping=load(snapshot/'preimage-map.json')
for n,r in old['files'].items():
 q=P/mapping.get(n,n);assert h(q)==r['sha256'],n
raw=load(D/'raw/original.json');canonical=load(D/'canonical.json');proposal=load(D/'role-proposal.json');expected=load(P/'source-audit.json')
visits=0;scalarcount=0
# Independent expansion using coefficient lists before collecting equal monomials.
def num(x):
 global scalarcount
 scalarcount+=1;y=float.fromhex(x);assert math.isfinite(y);return F(y)
def poly(e):
 global visits
 visits+=1;k=e['type'];ch=e['children']
 if k=='var':assert not ch and 0<=e['index']<len(raw['vars']);return [(tuple([e['index']]),F(1))]
 if k=='val':assert not ch;return [((),num(e['value']))]
 if k=='sum':
  assert len(ch)==len(e['coefs']);out=[((),num(e['constant']))]
  for factor,child in zip(e['coefs'],ch):
   a=num(factor);out.extend((m,a*b) for m,b in poly(child))
  return out
 if k=='prod':
  out=[((),num(e['coef']))]
  for child in ch:
   childpoly=poly(child);out=[(tuple(sorted(a+b)),c*d) for a,c in out for b,d in childpoly]
  assert all(len(a)<=2 for a,c in out);return out
 assert k=='pow' and len(ch)==1 and num(e['exponent'])==2
 a=poly(ch[0]);return [(tuple(sorted(x+y)),c*d) for x,c in a for y,d in a]
def collect(terms):
 result={}
 for term,c in terms:
  key=tuple(sorted(term));result[key]=result.get(key,F(0))+c
 return {k:v for k,v in result.items() if v}
inf=F(float.fromhex(raw['infinity']))
def side(x):
 y=num(x)
 return 'inf' if y>=inf else '-inf' if y<=-inf else y
rows=[];linearrefs=0
for row,prior in zip(raw['rows'],canonical['rows']):
 lo,hi=side(row['lb']),side(row['ub'])
 if 'linear' in row:
  linearrefs+=len(row['linear']);q=collect([((i,),num(c)) for i,c in row['linear']])
 else:q=collect(poly(row['expr']))
 c=q.pop((),F(0));lo=lo-c if isinstance(lo,F) else lo;hi=hi-c if isinstance(hi,F) else hi
 assert {str(k):str(v) for k,v in q.items()}==prior['p']
 assert str(lo)==prior['lb'] and str(hi)==prior['ub'];rows.append((q,lo,hi))
assert visits==4947 and linearrefs==384 and len(rows)==317
for v,prior in zip(raw['vars'],canonical['vars']):assert str(side(v['lb']))==prior['lb'] and str(side(v['ub']))==prior['ub'] and v['type']==prior['type']
assert len(raw['vars'])==len(canonical['vars'])==351
N,T=proposal['N'],proposal['T'];k={ast.literal_eval(i):v for i,v in proposal['k'].items()};phi={ast.literal_eval(i):v for i,v in proposal['phi'].items()};lam={int(i):v for i,v in proposal['lambda'].items()};G={ast.literal_eval(i):F(v) for i,v in proposal['G'].items()};V={int(i):F(v) for i,v in proposal['V'].items()};caps={int(i):F(v) for i,v in proposal['c'].items()};K=F(proposal['K']);burn=F(proposal['a'])
assert set(V)==set(caps)==set(range(N));assert all(0<=i<N and 0<=j<N for i,j in G)
assert raw['sense']==1 and F(float.fromhex(raw['offset']))==0
assert {i:F(float.fromhex(v['obj'])) for i,v in enumerate(raw['vars']) if float.fromhex(v['obj'])}!={}
assert {i:F(float.fromhex(v['obj'])) for i,v in enumerate(raw['vars']) if float.fromhex(v['obj'])}=={lam[T-1]:F(-1)}
phys=[*k.values(),*phi.values(),*lam.values()];assert len(phys)==len(set(phys))
assert all(F(float.fromhex(raw['vars'][i]['lb']))>=0 for i in phys)
assert K>0 and burn>0 and all(x>0 for x in V.values()) and all(x>=0 for x in [*G.values(),*caps.values()])
indices={}
for i,(q,l,u) in enumerate(rows):indices.setdefault((frozenset(q.items()),l,u),[]).append(i)
used={};counts=Counter()
def witness(label,terms,l=F(0),u=F(0)):
 key=(frozenset(collect(terms).items()),l,u);found=indices.get(key,[]);assert len(found)==1,(label,found);i=found[0];assert i not in used;used[i]=label;counts[label]+=1
for t in range(T):
 for i in range(N):
  witness('eigen',[((phi[j,t],k[j,t]),v) for (ii,j),v in G.items() if ii==i]+[((lam[t],phi[i,t]),F(-1))])
  witness('peaking',[((phi[i,t],k[i,t]),F(1))],'-inf',caps[i])
  if t+1<T:witness('burn',[((k[i,t+1],),F(1)),((k[i,t],),F(-1)),((phi[i,t],k[i,t]),burn)])
 witness('normalization',[((phi[i,t],k[i,t]),V[i]) for i in range(N)],F(1),F(1))
groups={ty:{int(y):F(c) for y,c in ys.items()} for ty,ys in proposal['type_selectors'].items()};role=proposal['type_role'];pred=proposal['predecessor_types'];allselectors=[y for ys in groups.values() for y in ys]
assert len(allselectors)==len(set(allselectors))
for y in allselectors:assert raw['vars'][y]['type'] in (0,1) and F(float.fromhex(raw['vars'][y]['lb']))==0 and F(float.fromhex(raw['vars'][y]['ub']))==1
at={};selectorused=set()
for i in range(N):
 candidate=[q for q,l,u in rows if l==u==0 and q.get((k[i,0],))==1 and len(q)==len(groups)+1];assert len(candidate)==1;row=candidate[0];terms=[((k[i,0],),F(1))]
 for ty,ys in groups.items():
  isfresh=role[ty]=='fresh';matches=[y for y in ys if ((y,) if isfresh else tuple(sorted((y,role[ty])))) in row];assert len(matches)==1;y=matches[0];assert y not in selectorused;selectorused.add(y);at[i,ty]=y;assert ys[y]==V[i]
  terms.append(((y,) if isfresh else (y,role[ty]),-K if isfresh else F(-1)))
 witness('reload',terms);witness('node type',[((at[i,ty],),F(1)) for ty in groups],F(1),F(1))
assert selectorused==set(allselectors)
for ty,ys in groups.items():
 witness('type weight',[((y,),c) for y,c in ys.items()],F(1),F(1))
 seen=set();cur=ty
 while role[cur]!='fresh':assert cur not in seen;seen.add(cur);cur=pred[cur]
 if role[ty]!='fresh':witness('predecessor average',[((role[ty],),F(1))]+[((at[i,pred[ty]],k[i,T-1]),-V[i]) for i in range(N)])
assert counts==Counter(expected['witnesses']) and set(used)=={int(i) for i in expected['witness_rows']} and len(used)==293
assert set(range(len(rows)))-set(used)==set(expected['extra_rows']) and len(expected['extra_rows'])==24
A={j:sum(V[i]*K*G.get((i,j),F(0)) for i in range(N)) for j in range(N)};beta=F(float(K));eta={i:max(F(0),A[i]-beta*V[i]) for i in range(N)};dual=beta+sum(caps[i]*eta[i] for i in range(N));assert str(dual)==expected['exact_D']
export=float(dual)
if F(export)<dual:export=math.nextafter(export,math.inf)
assert export.hex()==expected['smallest_outward']=='0x1.33b7952d234ecp+0' and F(math.nextafter(export,-math.inf))<dual<=F(export)
# Independent feasible greedy point, and exact weak-duality slack.
p={i:F(0) for i in range(N)};remaining=F(1)
for i in sorted(range(N),key=lambda i:A[i]/V[i],reverse=True):
 p[i]=min(caps[i],remaining/V[i]);remaining-=V[i]*p[i]
assert remaining==0
slack=sum(eta[i]*(caps[i]-p[i])+max(F(0),beta*V[i]-A[i])*p[i] for i in range(N));assert slack==dual-sum(A[i]*p[i] for i in range(N))>=0
upper=float.fromhex('0x1.33b7952d234f3p+0');bits=lambda x:struct.unpack('>Q',struct.pack('>d',x))[0];assert bits(upper)-bits(export)==7
native=(P/'raw/native.log').read_text();assert len((P/'raw/native.log').read_bytes())==4822
r=[dict(item.split('=',1) for item in line.split()[1:]) for line in native.splitlines() if line.startswith('READBACK ')]
assert len(r)==4 and {(a['cycle'],a['point']) for a in r}=={(str(i),s) for i in range(2) for s in ['transformed','presolved']}
assert all(a['active']==a['direct']==a['unit']==a['infinity']=='1' and a['scalar']=='0x1p+0' and a['offset']=='0x0p+0' and a['status']=='0' for a in r)
assert all(a['stage']==('3' if a['point']=='transformed' else '7') for a in r)
commands=load(P/'commands.json');assert len(commands)==3 and all(c['status']=='COMPLETED' and c['exit_code']==0 for c in commands)
objects=[a for a in commands[1]['argv'] if a.endswith('.o')];assert len(objects)==435 and sum(str(P/'source_scan.o')==a for a in objects)==1
assert len(load(P/'build-provenance.json')['build_inputs'])==439
src=(P/'source/source_scan.c').read_text();assert 'SCIPtightenVar' not in src and 'SCIPsolve(' not in src and 'SCIPcaptureVar(s,target)' in src and 'SCIPreleaseVar(s,&target)' in src
text=''.join((P/'report-readback.txt').read_text().split());assert 'nodedicatedbytecap' in text and 'parent’scaptureallocationisoutsidethechildaddress-spacelimit' in text
print(json.dumps({'status':'PASS','payload_files':len(manifest['files']),'old_payload_files_preserved':len(old['files']),'canonical_rows_independently_reconciled':len(rows),'variables':len(raw['vars']),'expression_visits':visits,'witnesses':dict(counts),'extra_rows':24,'exact_D':str(dual),'export':export.hex(),'native_readbacks':4,'stdout_bytes':4822,'baseline_objects':434,'build_inputs':439,'no_native_feature':True,'no_unresolved_findings':True},indent=2))
