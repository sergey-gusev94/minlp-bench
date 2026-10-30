from pathlib import Path
from fractions import Fraction as F
import hashlib,json,math,ast,subprocess,collections
P=Path(__file__).resolve().parents[2];O=P/'reviews/b'
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
def dyad(q):
 q=F(q);m=q.numerator;e=-(q.denominator.bit_length()-1);assert q.denominator==2**(-e)
 if not m:return 0,0
 while m%2==0:m//=2;e+=1
 return m,e
checks={}
manifest=json.loads((P/'payload-manifest.json').read_text())
for f,x in manifest['files'].items():assert sha(P/f)==x['sha256'] and (P/f).stat().st_size==x['bytes']
checks['manifest_files']=len(manifest['files'])
commands=json.loads((P/'commands.json').read_text())
for c in commands:assert sha(P/c['stdout'])==c['sha256']
assert sum(Path(c['argv'][0]).name=='capture' for c in commands)==1
checks['one_original_read']=True
raw=json.loads((P/'raw/original.json').read_text());assert raw==json.loads((P/'inputs/15-scip-original.json').read_text())
# Fresh independent full exact polynomial expansion, no author imports.
vis=0;max_terms=0
f=lambda h:F(float.fromhex(h))
def add(a,b,c=F(1)):
 z=a.copy()
 for k,v in b.items():z[k]=z.get(k,F(0))+c*v
 return {k:v for k,v in z.items() if v}
def mul(a,b):
 z={}
 for k,v in a.items():
  for l,w in b.items():
   t=tuple(sorted(k+l));assert len(t)<=2;z[t]=z.get(t,F(0))+v*w
 return {k:v for k,v in z.items() if v}
def poly(e):
 global vis,max_terms
 vis+=1;kind=e['type']
 if kind=='var':z={(e['index'],):F(1)}
 elif kind=='val':z={():f(e['value'])}
 elif kind=='sum':
  z={():f(e['constant'])}
  for a,k in zip(e['coefs'],e['children'],strict=True):z=add(z,poly(k),f(a))
 elif kind=='prod':
  z={():f(e['coef'])}
  for k in e['children']:z=mul(z,poly(k))
 else:assert kind=='pow' and f(e['exponent'])==2 and len(e['children'])==1;a=poly(e['children'][0]);z=mul(a,a)
 max_terms=max(max_terms,len(z));return {k:v for k,v in z.items() if v}
inf=f(raw['infinity'])
def bound(s):
 a=f(s)
 return 'inf' if a>=inf else '-inf' if a<=-inf else a
rows=[]
for r in raw['rows']:
 if 'linear' in r:
  z={}
  for j,c in r['linear']:z=add(z,{(j,):f(c)})
 else:z=poly(r['expr'])
 c=z.pop((),F(0));lo,hi=bound(r['lb']),bound(r['ub'])
 if isinstance(lo,F):lo-=c
 if isinstance(hi,F):hi-=c
 rows.append((z,lo,hi))
canon=json.loads((P/'canonical.json').read_text())
for a,b in zip(rows,canon['rows'],strict=True):assert a==({ast.literal_eval(t):F(q) for t,q in b['p'].items()},F(b['lb']) if b['lb'] not in ['inf','-inf'] else b['lb'],F(b['ub']) if b['ub'] not in ['inf','-inf'] else b['ub'])
assert vis==4947
m=json.loads((P/'role-proposal.json').read_text());N=m['N'];T=m['T'];K=F(m['K']);burn=F(m['a']);V={int(i):F(v) for i,v in m['V'].items()};c={int(i):F(v) for i,v in m['c'].items()};G={ast.literal_eval(ij):F(v) for ij,v in m['G'].items()}
k={ast.literal_eval(t):j for t,j in m['k'].items()};ph={ast.literal_eval(t):j for t,j in m['phi'].items()};la={int(t):j for t,j in m['lambda'].items()}
assert raw['sense']==1 and f(raw['offset'])==0 and {i:f(v['obj']) for i,v in enumerate(raw['vars']) if f(v['obj'])}=={la[T-1]:F(-1)}
physical=list(k.values())+list(ph.values())+list(la.values());assert len(physical)==len(set(physical))
assert all(isinstance(bound(raw['vars'][j]['lb']),F) and bound(raw['vars'][j]['lb'])>=0 for j in physical)
assert burn>0 and K>0 and all(v>0 for v in V.values()) and all(v>=0 for v in G.values()) and all(v>=0 for v in c.values())
used=set();kinds=collections.Counter()
def witness(p,lo,hi,kind):
 p={tuple(sorted(t)):F(v) for t,v in p.items() if v};matches=[ix for ix,r in enumerate(rows) if r==(p,lo,hi)]
 assert len(matches)==1,(kind,matches);ix=matches[0];assert ix not in used;used.add(ix);kinds[kind]+=1
for t in range(T):
 for i in range(N):
  eq={(ph[j,t],k[j,t]):g for (ii,j),g in G.items() if ii==i};eq[la[t],ph[i,t]]=F(-1);witness(eq,0,0,'eigen')
  witness({(ph[i,t],k[i,t]):1},'-inf',c[i],'peaking')
  if t<T-1:witness({(k[i,t+1],):1,(k[i,t],):-1,(ph[i,t],k[i,t]):burn},0,0,'burn')
 witness({(ph[i,t],k[i,t]):V[i] for i in range(N)},1,1,'normalization')
groups={ty:{int(y):F(co) for y,co in ys.items()} for ty,ys in m['type_selectors'].items()};roles=m['type_role'];pred=m['predecessor_types'];y_at={}
all_y=[y for ys in groups.values() for y in ys];kap=[r for r in roles.values() if r!='fresh'];assert len(set(all_y))==len(all_y) and len(set(kap))==len(kap)
assert not set(all_y)&(set(physical)|set(kap)) and not set(kap)&set(physical)
for y in all_y:assert raw['vars'][y]['type'] in [0,1] and bound(raw['vars'][y]['lb'])==0 and bound(raw['vars'][y]['ub'])==1
for i in range(N):
 rr=rows[int(m['reload_rows'][str(i)])][0]
 eq={(k[i,0],):1}
 for ty,ys in groups.items():
  role=roles[ty];found=[y for y in ys if ((y,) if role=='fresh' else tuple(sorted((y,role)))) in rr];assert len(found)==1;y_at[i,ty]=found[0]
  y=found[0];assert ys[y]==V[i];eq[(y,) if role=='fresh' else tuple(sorted((y,role)))]=-K if role=='fresh' else -1
 witness(eq,0,0,'reload');witness({(y_at[i,ty],):1 for ty in groups},1,1,'node')
for ty,ys in groups.items():
 witness({(y,):co for y,co in ys.items()},1,1,'type')
 if roles[ty]!='fresh':
  eq={(roles[ty],):1};eq.update({(y_at[i,pred[ty]],k[i,T-1]):-V[i] for i in range(N)});witness(eq,0,0,'average')
 seen=set();cur=ty
 while roles[cur]!='fresh':assert cur not in seen;seen.add(cur);cur=pred[cur]
assert len(used)==293
checks['full_source']={'vars':len(raw['vars']),'rows':len(rows),'expression_visits':vis,'witnesses':len(used),'extra_rows':len(rows)-len(used),'kinds':dict(kinds)}
# Independent exact scalar interpreter checks EVERY saved value and pre-product widths.
def replay(tape,log):
 lines=(P/tape).read_text().splitlines();out=(P/log).read_text().splitlines();assert len(out)==len(lines)+1
 vals=[];rawmax=storedmax=0;refused=0
 for ix,(line,answer) in enumerate(zip(lines,out)):
  p=line.split();op=p[0];val=None
  try:
   if op=='F':
    x=float.fromhex(p[1]) if '0x' in p[1].lower() else float(p[1]);val=F(x) if math.isfinite(x) else None
   elif op in ['A','M','C']:
    i,j=map(int,p[1:]);assert 0<=i<ix and 0<=j<ix and vals[i] is not None and vals[j] is not None
    a,b=vals[i],vals[j];m,e=dyad(a);n,g=dyad(b)
    if op=='A':
     k=min(e,g)
     if m and n:
      assert abs(m).bit_length()+e-k<=120 and abs(n).bit_length()+g-k<=120
      rawmax=max(rawmax,abs(m<<(e-k)).bit_length(),abs(n<<(g-k)).bit_length())
     val=a+b
    elif op=='M':assert abs(m).bit_length()+abs(n).bit_length()<=127;val=a*b
    else:
     if m and n and (m>0)==(n>0) and abs(m).bit_length()+e==abs(n).bit_length()+g:
      k=min(e,g);rawmax=max(rawmax,abs(m<<(e-k)).bit_length(),abs(n<<(g-k)).bit_length())
     val=F((a>b)-(a<b))
   elif op=='N':
    i=int(p[1]);assert 0<=i<ix;val=None if vals[i] is None else -vals[i]
   else:val=None
   if val is not None:
    m,e=dyad(val);rawmax=max(rawmax,abs(m).bit_length());assert abs(m).bit_length()<=120 and -4096<=e<=4096;storedmax=max(storedmax,abs(m).bit_length())
  except (AssertionError,ValueError,OverflowError):val=None
  vals.append(val)
  if val is None:assert answer=='R',(ix,line,answer);refused+=1
  else:
   m,e=dyad(val);assert answer==f'{(m>0)-(m<0)} {abs(m)} {e}',(ix,line,answer,val)
 return {'operations':len(lines),'refusals':refused,'max_raw_bits':rawmax,'max_stored_bits':storedmax,'record':out[-1]}
checks['source_scalar_replay']=replay('source.tape','raw/source-native-4.log')
checks['adverse_scalar_replay']=replay('dyadic-fixtures.tape','raw/dyadic-fixtures-3.log')
# Exact general dual certificates, including all seven exports and slack identities.
A=[sum(V[i]*K*g for (i,jj),g in G.items() if jj==j) for j in range(N)];rest=F(1);point=[F(0)]*N
for j in sorted(range(N),key=lambda j:A[j]/V[j],reverse=True):point[j]=min(c[j],rest/V[j]);rest-=V[j]*point[j]
assert rest==0;opt=sum(A[i]*point[i] for i in range(N));prices=json.loads((P/'inputs/05-dual-price-check.json').read_text())['proposals']
for item in prices:
 beta=F(item['beta']);eta=[max(F(0),A[j]-beta*V[j]) for j in range(N)];D=beta+sum(c[j]*eta[j] for j in range(N));slack=sum(eta[j]*(c[j]-point[j])+max(F(0),beta*V[j]-A[j])*point[j] for j in range(N))
 assert list(map(str,eta))==item['eta'] and D==F(item['dual_upper']) and D-opt==slack==F(item['gap_from_exact_LP'])
 up=float(D)
 if F(up)<D:up=math.nextafter(up,math.inf)
 assert up.hex()==item['outward_binary64'] and F(math.nextafter(up,-math.inf))<D<=F(up)
checks['seven_prices']={'all_exact_D_slacks_exports':True,'optimum':str(opt)}
# Independent operation-by-operation interval check on ACTUAL operand endpoints.
tape=(P/'directed.tape').read_text().splitlines();ideal=json.loads((P/'directed-exact-shadow.json').read_text())['exact_ranges'];assert len(tape)==len(ideal)
for mode in ['nearest','down','up','zero']:
 log=(P/f'raw/directed-{mode}-3.log').read_text().splitlines();assert len(log)==len(tape)+1
 actual=[];refusals=0
 for ix,(line,ans) in enumerate(zip(tape,log)):
  parts=line.split();op=parts[0];rr=None
  if op=='F':
   aa,bb=map(float.fromhex,parts[1:]);rr=(F(aa),F(bb)) if math.isfinite(aa) and math.isfinite(bb) and -F(10**20)<F(aa)<=F(bb)<F(10**20) else None
  else:
   i=int(parts[1]);aa=actual[i]
   if aa is not None:
    if op=='P':rr=(max(F(0),aa[0]),max(F(0),aa[1]))
    else:
     j=int(parts[2]);bb=actual[j]
     if bb is not None:
      if op=='A':rr=(aa[0]+bb[0],aa[1]+bb[1])
      elif op=='S':rr=(aa[0]-bb[1],aa[1]-bb[0])
      else:prod=[a*b for a in aa for b in bb];rr=(min(prod),max(prod))
  if ans=='R':
   assert rr is None or rr[0]<=-F(10**20) or rr[1]>=F(10**20),(ix,line,rr);actual.append(None);refusals+=1
  else:
   lo,hi=map(float.fromhex,ans.split());lo,hi=F(lo),F(hi);assert rr is not None and lo<=rr[0]<=rr[1]<=hi,(mode,ix,line,rr,lo,hi)
   ii=ideal[ix];assert ii is not None and lo<=F(ii[0])<=F(ii[1])<=hi
   actual.append((lo,hi))
 assert 'restored=1' in log[-1] and refusals==6
 checks['directed_'+mode]={'operations':len(tape),'explicit_refusals':refusals,'actual_and_symbolic_shadows':True,'record':log[-1]}
# All source blobs fixed-Git and stored AB5 bytes, all named build/library identities.
pr=json.loads((P/'provenance.json').read_text());base=pr['baseline'];B=Path('/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-ab5/common/core-ab5d7f0d');repo='/home/sgusev/repo/scip-dev/.git'
objects=subprocess.check_output(['git','--git-dir='+repo,'ls-tree','-r',base+':src'],text=True)
index={'src/'+line.split('\t',1)[1]:line.split()[2] for line in objects.splitlines()}
for name,z in pr['source'].items():assert index[name]==z['git_blob'] and sha(B/'source'/name)==z['sha256']
# Batch retrieve fixed blob bytes, independent of mutable checkout.
proc=subprocess.run(['git','--git-dir='+repo,'cat-file','--batch'],input=''.join(z['git_blob']+'\n' for z in pr['source'].values()).encode(),stdout=subprocess.PIPE,check=True)
pos=0
for name,z in pr['source'].items():
 end=proc.stdout.index(b'\n',pos);h=proc.stdout[pos:end].split();size=int(h[-1]);data=proc.stdout[end+1:end+1+size];assert hashlib.sha256(data).hexdigest()==z['sha256'];pos=end+size+2
for p,h in pr['build_inputs'].items():assert sha(p)==h
for p,h in pr['libraries'].items():assert sha(p)==h
for p,h in json.loads((P/'runtime-library-hashes.json').read_text())['libraries'].items():assert sha(p)==h
checks['immutable_provenance']={'Git_source_blobs':len(pr['source']),'build_inputs':len(pr['build_inputs']),'direct_libraries':len(pr['libraries'])}
# Published gate and actual reviews independently tied to fixed publication Git blobs.
release=json.loads((P/'inputs/00-launch-release.json').read_text());R=Path('/home/sgusev/worktrees/minlp-campaign-report')
assert sha(release['actual_report_gate']['path'])==release['actual_report_gate']['sha256'];gate=json.loads(Path(release['actual_report_gate']['path']).read_text())
for rv in gate['two_fresh_whole_actual_reviews']:
 for key in ['receipt.json','review.md']:
  z=rv[key];data=(R/z['path']).read_bytes();assert hashlib.sha256(data).hexdigest()==z['sha256'];assert subprocess.check_output(['git','-C',str(R),'show',release['published_report_commit']+':'+z['path']])==data
checks['published_two_reviews']={'fixed_publication':release['published_report_commit'],'same_manifest':gate['manifest']['sha256'],'conditional_price_accepted':True,'native_gate_closed':not gate['ready_for_code']['OT02_SCIP']}
checks['payload_manifest_sha256']=sha(P/'payload-manifest.json')
(O/'checks.json').write_text(json.dumps(checks,indent=2,sort_keys=True)+'\n')
print(json.dumps(checks,indent=2))
