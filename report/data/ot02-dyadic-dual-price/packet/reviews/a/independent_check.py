from pathlib import Path
from fractions import Fraction as F
import json,hashlib,math,ast,subprocess,collections
P=Path(__file__).resolve().parents[2]; O=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
res={}
m=json.loads((P/'payload-manifest.json').read_text());assert all(sha(P/f)==z['sha256'] and (P/f).stat().st_size==z['bytes'] for f,z in m['files'].items());res['payload']={'sha256':sha(P/'payload-manifest.json'),'files':len(m['files'])}
# Fixed published objects, actual gate and both independent review acceptances.
release=json.loads((P/'inputs/00-launch-release.json').read_text());gatepath=Path(release['actual_report_gate']['path']);assert sha(gatepath)==release['actual_report_gate']['sha256'];gate=json.loads(gatepath.read_text());reportrepo=gatepath.parents[3]
reviewtexts=[]
for r in gate['two_fresh_whole_actual_reviews']:
 for key in ['receipt.json','review.md']:
  z=r[key];p=reportrepo/z['path'];b=p.read_bytes();assert hashlib.sha256(b).hexdigest()==z['sha256'];assert subprocess.check_output(['git','-C',str(reportrepo),'show',release['published_report_commit']+':'+z['path']])==b
  if key=='review.md':reviewtexts.append(b.decode())
assert all('dual' in x.lower() and 'price' in x.lower() for x in reviewtexts)
res['published_gate']={'conditional_theory':gate['theory_ready']['conditional_OT02_dual_price'],'code':gate['ready_for_code']['OT02_SCIP'],'reviews':2}
# Independent trace interpreter, not importing author code.
def normalize(x):
 n=x.numerator;d=x.denominator;assert d&(d-1)==0;e=1-d.bit_length()
 if not n:return 0,0
 while not n&1:n//=2;e+=1
 return n,e
src=(P/'source.tape').read_text().splitlines();native=(P/'raw/source-native-3.log').read_text().splitlines();shadow=(P/'source.shadow').read_text().splitlines();vals=[];rawmax=0;storemax=0;redmax=0
for ix,line in enumerate(src):
 p=line.split();op=p[0]
 if op=='F':x=F(float.fromhex(p[1]));raw=abs(normalize(x)[0]).bit_length()
 elif op=='N':x=-vals[int(p[1])];raw=0
 else:
  a,b=(vals[int(k)] for k in p[1:]);an,ae=normalize(a);bn,be=normalize(b);e=min(ae,be)
  if op=='A':
   if an and bn:
    aa=an<<(ae-e);bb=bn<<(be-e);assert abs(aa).bit_length()<=120 and abs(bb).bit_length()<=120;raw=max(abs(aa).bit_length(),abs(bb).bit_length(),abs(aa+bb).bit_length())
   else:raw=max(abs(an).bit_length(),abs(bn).bit_length())
   x=a+b
  elif op=='M':assert abs(an).bit_length()+abs(bn).bit_length()<=127;x=a*b;raw=abs(an*bn).bit_length()
  else:
   assert op=='C';x=F((a>b)-(a<b));raw=0
   if an and bn and abs(an).bit_length()+ae==abs(bn).bit_length()+be:raw=max(abs(an<<(ae-e)).bit_length(),abs(bn<<(be-e)).bit_length())
 n,e=normalize(x);assert abs(n).bit_length()<=120 and -4096<=e<=4096;expected=f'{(n>0)-(n<0)} {abs(n)} {e}';assert expected==native[ix]==shadow[ix];vals.append(x);rawmax=max(rawmax,raw);storemax=max(storemax,abs(n).bit_length());redmax=max(redmax,abs(x.numerator).bit_length(),x.denominator.bit_length())
res['source_tape']={'ops':len(vals),'raw_bits':rawmax,'stored_bits':storemax,'reduced_bits':redmax,'native_summary':native[-1]}
# Independent original-source polynomial expansion and complete canonical comparison.
raw=json.loads((P/'raw/original.json').read_text());assert raw==json.loads((P/'inputs/15-scip-original.json').read_text());canon=json.loads((P/'canonical.json').read_text());proposal=json.loads((P/'role-proposal.json').read_text());visits=0
q=lambda h:F(float.fromhex(h))
def plus(a,b):
 c=a.copy()
 for k,v in b.items():c[k]=c.get(k,F(0))+v
 return {k:v for k,v in c.items() if v}
def product(a,b):
 c={}
 for k,v in a.items():
  for l,w in b.items():key=tuple(sorted(k+l));c[key]=c.get(key,F(0))+v*w
 return {k:v for k,v in c.items() if v}
def expand(e):
 global visits
 visits+=1;t=e['type'];kids=e['children']
 if t=='var':return {(e['index'],):F(1)}
 if t=='val':return {():q(e['value'])}
 if t=='sum':
  a={():q(e['constant'])}
  for c,k in zip(e['coefs'],kids,strict=True):a=plus(a,{term:q(c)*v for term,v in expand(k).items()})
  return a
 if t=='prod':
  a={():q(e['coef'])}
  for k in kids:a=product(a,expand(k))
  return a
 assert t=='pow' and q(e['exponent'])==2 and len(kids)==1;a=expand(kids[0]);return product(a,a)
inf=q(raw['infinity'])
def bound(h):
 x=q(h);return 'inf' if x>=inf else '-inf' if x<=-inf else x
rows=[]
for r,c in zip(raw['rows'],canon['rows'],strict=True):
 if 'linear' in r:
  a={}
  for j,h in r['linear']:a=plus(a,{(j,):q(h)})
 else:a=expand(r['expr'])
 const=a.pop((),F(0));lo=bound(r['lb']);hi=bound(r['ub']);lo=lo-const if isinstance(lo,F) else lo;hi=hi-const if isinstance(hi,F) else hi
 assert str(lo)==c['lb'] and str(hi)==c['ub'] and a=={ast.literal_eval(k):F(v) for k,v in c['p'].items()};rows.append((lo,hi,a))
for v,c in zip(raw['vars'],canon['vars'],strict=True):assert str(bound(v['lb']))==c['lb'] and str(bound(v['ub']))==c['ub'] and v['type']==c['type']
assert raw['sense']==1 and q(raw['offset'])==0
assert {j:q(v['obj']) for j,v in enumerate(raw['vars']) if q(v['obj'])}=={proposal['objective']:F(-1)}
N,T=proposal['N'],proposal['T'];k={ast.literal_eval(a):b for a,b in proposal['k'].items()};phi={ast.literal_eval(a):b for a,b in proposal['phi'].items()};lam={int(a):b for a,b in proposal['lambda'].items()};K=F(proposal['K']);a=F(proposal['a']);V={int(i):F(v) for i,v in proposal['V'].items()};c={int(i):F(v) for i,v in proposal['c'].items()};G={ast.literal_eval(ij):F(v) for ij,v in proposal['G'].items()};groups={ty:{int(y):F(v) for y,v in ys.items()} for ty,ys in proposal['type_selectors'].items()};roles=proposal['type_role'];pred=proposal['predecessor_types']
physical=list(k.values())+list(phi.values())+list(lam.values());assert len(physical)==len(set(physical));assert all(isinstance(bound(raw['vars'][j]['lb']),F) and bound(raw['vars'][j]['lb'])>=0 for j in physical)
assert K>0 and a>0 and all(v>0 for v in V.values()) and all(v>=0 for v in G.values()) and all(v>=0 for v in c.values())
selectors=[j for ys in groups.values() for j in ys];assert len(selectors)==len(set(selectors));assert not(set(selectors)&set(physical));assert all(raw['vars'][j]['type'] in [0,1] and bound(raw['vars'][j]['lb'])==0 and bound(raw['vars'][j]['ub'])==1 for j in selectors)
index=collections.defaultdict(list)
for ix,(lo,hi,p) in enumerate(rows):index[(lo,hi,tuple(sorted(p.items())))].append(ix)
used=set();counts=collections.Counter()
def witness(p,lo,hi,kind):
 p={tuple(sorted(term)):v for term,v in p.items() if v};matches=index[lo,hi,tuple(sorted(p.items()))];assert matches;ix=matches[0];assert ix not in used;used.add(ix);counts[kind]+=1
for t in range(T):
 for i in range(N):
  p={tuple(sorted((phi[j,t],k[j,t]))):v for (ii,j),v in G.items() if ii==i};p[tuple(sorted((lam[t],phi[i,t])))]=F(-1);witness(p,F(0),F(0),'eigen')
  witness({(phi[i,t],k[i,t]):F(1)},'-inf',c[i],'peaking')
  if t+1<T:witness({(k[i,t+1],):F(1),(k[i,t],):F(-1),(phi[i,t],k[i,t]):a},F(0),F(0),'burn')
 witness({(phi[i,t],k[i,t]):V[i] for i in range(N)},F(1),F(1),'normalization')
y_at={};at={}
for i in range(N):
 ix=int(proposal['reload_rows'][str(i)]);p=rows[ix][2]
 for ty,ys in groups.items():
  r=roles[ty];ys=[y for y in ys if ((y,) if r=='fresh' else tuple(sorted((y,r)))) in p];assert len(ys)==1;y=ys[0];assert y not in at;at[y]=i;y_at[i,ty]=y
 expected={(k[i,0],):F(1)}
 for ty,r in roles.items():expected[(y_at[i,ty],) if r=='fresh' else tuple(sorted((y_at[i,ty],r)))]=-K if r=='fresh' else F(-1)
 witness(expected,F(0),F(0),'reload');witness({(y_at[i,ty],):F(1) for ty in roles},F(1),F(1),'node type')
for ty,ys in groups.items():
 assert all(v==V[at[y]] for y,v in ys.items());witness({(y,):v for y,v in ys.items()},F(1),F(1),'type weight')
 chain=[];current=ty
 while roles[current]!='fresh':assert current not in chain;chain.append(current);current=pred[current]
 if roles[ty]!='fresh':
  p={(roles[ty],):F(1)}
  for i in range(N):p[tuple(sorted((y_at[i,pred[ty]],k[i,T-1])))]=-V[i]
  witness(p,F(0),F(0),'predecessor average')
assert len(used)==293;res['source']={'variables':len(raw['vars']),'rows':len(rows),'expression_visits':visits,'witnesses':dict(counts),'used_rows':len(used),'extra_rows':len(rows)-len(used)}
# Seven price/slack/export checks from authenticated source coefficients.
A=[sum(V[i]*K*g for (i,jj),g in G.items() if jj==j) for j in range(N)];point=[F(0)]*N;rem=F(1)
for j in sorted(range(N),key=lambda j:A[j]/V[j],reverse=True):point[j]=min(c[j],rem/V[j]);rem-=V[j]*point[j]
assert rem==0;obj=sum(A[j]*point[j] for j in range(N));prices=json.loads((P/'inputs/05-dual-price-check.json').read_text())
for row in prices['proposals']:
 beta=F(row['beta']);eta=[max(F(0),A[j]-beta*V[j]) for j in range(N)];D=beta+sum(c[j]*eta[j] for j in range(N));slack=sum(eta[j]*(c[j]-point[j])+max(F(0),beta*V[j]-A[j])*point[j] for j in range(N));assert D==F(row['dual_upper']) and D-obj==slack==F(row['gap_from_exact_LP']) and eta==list(map(F,row['eta']));up=float(D)
 if F(up)<D:up=math.nextafter(up,math.inf)
 assert up.hex()==row['outward_binary64'] and F(math.nextafter(up,-math.inf))<D<=F(up)
res['price_certificates']=len(prices['proposals'])
# Saved actual endpoint calculations for all four modes, no native execution.
tape=(P/'directed.tape').read_text().splitlines();expected=json.loads((P/'directed-exact-shadow.json').read_text());assert tape==expected['input'];modechecks={}
for mode in ['nearest','down','up','zero']:
 records=json.loads((P/'commands.json').read_text());argv=[] if mode=='nearest' else [mode];record=next(r for r in reversed(records) if Path(r['argv'][0]).name=='directed' and r['argv'][1:]==argv);name=P/record['stdout'];out=name.read_text().splitlines();assert len(out)==len(tape)+1;v=[];checks=0
 for ix,line in enumerate(tape):
  p=line.split();op=p[0];ref=expected['exact_ranges'][ix]
  if ref is None:assert out[ix]=='R';v.append(None);continue
  if op=='F':lo,hi=(F(float.fromhex(x)) for x in p[1:]);r=(lo,hi)
  else:
   aa=v[int(p[1])]
   if op=='P':r=(max(F(0),aa[0]),max(F(0),aa[1]))
   else:
    bb=v[int(p[2])]
    if op=='A':r=(aa[0]+bb[0],aa[1]+bb[1])
    elif op=='S':r=(aa[0]-bb[1],aa[1]-bb[0])
    else:products=[a*b for a in aa for b in bb];r=(min(products),max(products))
  actual=tuple(F(float.fromhex(x)) for x in out[ix].split());assert actual[0]<=r[0]<=r[1]<=actual[1];assert actual[0]<=F(ref[0])<=F(ref[1])<=actual[1];v.append(actual);checks+=1
 assert 'restored=1' in out[-1];modechecks[mode]={'accepted_ops':checks,'refusals':len(tape)-checks,'record':out[-1]}
res['directed']=modechecks
# Custody every recorded command's log, exact binary input tapes, native count and fixed build hashes.
commands=json.loads((P/'commands.json').read_text());assert all(sha(P/r['stdout'])==r['sha256'] for r in commands);assert sum(Path(r['argv'][0]).name=='capture' for r in commands)==1
pr=json.loads((P/'provenance.json').read_text());assert pr['baseline']=='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf';assert all(sha(p)==h for p,h in pr['build_inputs'].items());assert all(sha(p)==h for p,h in pr['libraries'].items());assert all(sha(p)==h for p,h in json.loads((P/'runtime-library-hashes.json').read_text())['libraries'].items())
# Independently bind every immutable source copy to fixed Git blobs.
for path,info in pr['source'].items():
 data=subprocess.check_output(['git','--git-dir=/home/sgusev/repo/scip-dev/.git','show',pr['baseline']+':'+path]);assert hashlib.sha256(data).hexdigest()==info['sha256']
for x in json.loads((P/'input-manifest.json').read_text()):assert sha(x['path'])==sha(P/x['copy'])==x['sha256']
for p,h in json.loads((P/'antecedent-custody.json').read_text())['files'].items():assert sha(p)==h
hashes=json.loads((P/'command-hashes.json').read_text())
byhash={x['sha256'] for x in m['files'].values()}
for r,h in zip(commands,hashes['commands'],strict=True):
 assert hashlib.sha256(json.dumps(r['argv'],ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==h['argv_sha256']
 assert h['stdin_sha256']==r['stdin_sha256'] and h['stdout_sha256']==r['sha256']
 if r['stdin_sha256'] is not None:assert r['stdin_sha256'] in byhash
res['command_hashes']={'all_argv_hashes':len(commands),'all_nonnull_stdin_files_retained':True}
res['provenance']={'source_git_blobs':len(pr['source']),'build_inputs':len(pr['build_inputs']),'recorded_commands':len(commands),'official_reads':1}
(O/'checks.json').write_text(json.dumps(res,indent=2,sort_keys=True)+'\n');print(json.dumps(res,indent=2))
