import pathlib,json,re,collections,itertools,math
from fractions import Fraction as F
O=pathlib.Path(__file__).parent;Q=O/'recovered';load=lambda p:json.loads(p.read_text());ff=lambda s:F.from_float(float.fromhex(s));kv=lambda s:dict(re.findall(r'(\w+)=([^\s()]+)',s));counts=collections.Counter();out={}
M=load(Q/'new/P/source-map.json');texts=[(Q/f'new/P/native/observer{i}/observer.txt').read_text() for i in (1,2)]
clean=lambda s:'\n'.join(re.sub(r' name=[^\s]*','',x) for x in s.splitlines() if not x.startswith('OBSERVER_END'))
assert clean(texts[0])==clean(texts[1]);lines=texts[0].splitlines();cols={};cons={};vars={}
for x in lines:
 if x.startswith('COL '):d=kv(x);cols[int(d['id'])]=d
 if x.startswith('VAR '):d=kv(x);vars[int(d['id'])]=d
 if x.startswith('CONS '):d=kv(x);cons[int(d['index'])]=x
assert len(cols)==1468 and len(cons)==1234
for run,txt in enumerate(texts,1):
 vals={int(kv(x)['id']):ff(kv(x)['primal']) for x in txt.splitlines() if x.startswith('COL ')};cnt=collections.Counter()
 for root,tr in M['triples'].items():
  m,v,t=[vals[c] for c in tr['columns']];a,b=map(F,tr['scalar_box']);assert [m,v,t]==list(map(F,tr['query']))
  for s,sl in [('A',t-a*v),('B',b*v-t)]:
   if sl<0:cnt[s]+=1
 out[f'observer{run}_negative_slacks']=dict(cnt);assert cnt=={'A':12,'B':29}
# Reconstruct all original NL polynomial rows and original domains.
def add(a,b):
 d=collections.defaultdict(F,a)
 for k,v in b.items():d[k]+=v
 return {k:v for k,v in d.items() if v}
def mul(a,b):
 d=collections.defaultdict(F)
 for x,v in a.items():
  for y,w in b.items():d[tuple(sorted(x+y))]+=v*w
 return {k:v for k,v in d.items() if v}
L=(Q/'new/P/waterno2_06.nl').read_text().splitlines();pos=10;nl={i:{} for i in range(1234)};bounds=[];sides=[];obj={}
def expr():
 global pos
 x=L[pos];pos+=1
 if x[0]=='n':return {():F(float(x[1:]))}
 if x[0]=='v':return {(int(x[1:]),):F(1)}
 if x=='o2':return mul(expr(),expr())
 if x=='o5':
  a=expr();b=expr();e=b[()];assert e.denominator==1 and 0<=e<=3;r={():F(1)}
  for _ in range(int(e)):r=mul(r,a)
  return r
 raise ValueError(x)
while pos<len(L):
 x=L[pos];pos+=1
 if not x:continue
 if x=='b':bounds=L[pos:pos+996];pos+=996
 elif x=='r':sides=L[pos:pos+1234];pos+=1234
 elif x.startswith('C'):nl[int(x[1:])]=expr()
 elif x.startswith('O'):obj=expr()
 elif x[0] in 'JG':
  h,n=map(int,x[1:].split());d={}
  for s in L[pos:pos+n]:i,v=s.split();d[(int(i),)]=F(float(v))
  pos+=n
  if x[0]=='J':nl[h]=add(nl[h],d)
  else:obj=add(obj,d)
 elif x[0] in 'dxk':pos+=int(x[1:])
 else:raise ValueError(x)
def native_expr(text):
 tok=re.findall(r'\(|\)|[^\s()]+',text);i=0
 def take():
  nonlocal i
  assert tok[i]=='(';i+=1;op=tok[i];i+=1;attrs={}
  while tok[i] not in ['(',')']:
   k,v=tok[i].split('=',1);attrs[k]=v;i+=1
  ch=[]
  while tok[i]=='(':ch.append(take())
  assert tok[i]==')';i+=1
  if op=='var':return {(int(attrs['id']),):F(1)}
  if op=='val':return {():ff(attrs['value'])}
  if op=='pow':
   e=int(ff(attrs['exponent']));z={():F(1)}
   for _ in range(e):z=mul(z,ch[0])
   return z
  if op=='sum':
   z={():ff(attrs['constant'])}
   for c,w in zip(ch,attrs['coefs'].strip(',').split(',')):z=add(z,{k:v*ff(w) for k,v in c.items()})
   return {k:v for k,v in z.items() if v}
  if op=='prod':
   z={():ff(attrs['coefficient'])}
   for c in ch:z=mul(z,c)
   return z
  raise ValueError(op)
 z=take();assert i==len(tok);return z
unit={};graphs={}
for i,line in cons.items():
 d=kv(line)
 assert all(d[k]==v for k,v in [('original','1'),('deleted','0'),('local','0'),('modifiable','0'),('enforced','1'),('checked','1')])
 if d['hdlr']=='nonlinear':poly=native_expr(line[line.index('('):])
 else:poly={(int(k),):ff(v) for k,v in re.findall(r'(\d+):([^\s]+)',line)}
 assert poly==nl[i],i
 side=sides[i].split();typ=int(side[0]);num=list(map(lambda x:F(float(x)),side[1:]));lo=ff(d['lhs']);hi=ff(d['rhs']);inf=F(10**20)
 expected=((num[0],num[1]) if typ==0 else (-inf,num[0]) if typ==1 else (num[0],inf) if typ==2 else (-inf,inf) if typ==3 else (num[0],num[0]));assert (lo,hi)==expected
 if lo==hi==0 and len(poly)==2:
  ks=list(poly)
  if all(len(k)==1 for k in ks) and set(poly.values())=={F(1),F(-1)}:unit[i]=tuple(k[0] for k in ks)
  for k,v in poly.items():
   other=[(a,b) for a,b in poly.items() if a!=k]
   if len(k) in [2,3] and len(set(k))==1 and v==1 and len(other[0][0])==1 and other[0][1]==-1:graphs[(k[0],len(k))]=(other[0][0][0],i)
print('discovered',len(unit),len(graphs),flush=True);assert len(unit)==177;assert sum((int(root),p) in graphs for root in M['triples'] for p in [2,3])==156
for i,s in enumerate(bounds):
 z=s.split();kind=int(z[0]);v=list(map(lambda x:F(float(x)),z[1:]));expect=((v[0],v[-1]) if kind==0 else (-inf,v[0]) if kind==1 else (v[0],inf) if kind==2 else (-inf,inf) if kind==3 else (v[0],v[0]));assert (ff(vars[i]['lborig']),ff(vars[i]['uborig']))==expect
assert obj=={(i,):ff(vs['obj']) for i,vs in vars.items() if i<996 and ff(vs['obj'])}
for i in range(996):assert int(vars[i]['type'])==(1 if 198<=i<252 else 3)
for root,tr in M['triples'].items():
 for power,key in [(2,'square_row'),(3,'cube_row')]:assert graphs[int(root),power][1]==tr[key]
 for owner in tr['owners']:
  reachable={owner['original']}
  for row in owner['unit_rows']:
   u,v=unit[row];assert u in reachable or v in reachable;reachable.update([u,v])
  assert owner['direct_original'] in reachable
  assert int(vars[owner['direct_original']]['trans'])==owner['column'] and vars[owner['column']]['status']=='2' and owner['column'] in cols
counts['loaded_NL_rows']=len(nl);counts['original_domains']=996;counts['graph_equalities']=len(graphs);counts['unit_equalities']=len(unit)
threshold=ff(float(.0001).hex())
for era in ['old','new']:
 data=load(Q/('old/JC04/results.json' if era=='old' else 'new/P/results.json'))
 oldmaps=load(Q/'old/JC04/source-map.json')['maps'] if era=='old' else None;sm={(m['checkpoint'],m['root']):m for m in oldmaps} if oldmaps else None
 stat=collections.Counter();sig=collections.Counter();same=collections.Counter();vertices=0
 for rec in data:
  root=rec['root'];side=rec['side'];method=rec['method'];st=rec['status'];stat[st]+=1
  tr=sm[rec['checkpoint'],root] if era=='old' else M['triples'][str(root)];keys=list(map(str,tr['columns']));query=list(map(F,tr['stored_values'] if era=='old' else tr['query']));m,v,t=query
  a,b=map(F,tr['physical_boxes'][0] if era=='old' else tr['scalar_box']);h,k,l=(m-a,v-a*m,t-a*v) if side=='A' else (b-m,b*m-v,b*v-t);assert list(map(F,rec['matrix']))==[h,k,l]
  samefixed=(t-a*v>=0 and b*v-t>=0);assert samefixed==rec['same_triple_both_fixed_satisfied' if era=='old' else 'same_triple_fixed_satisfied']
  if st.lower().startswith('psd'):assert h>=0 and l>=0 and h*l>=k*k;continue
  if 'refus' in st.lower():assert method in ['finite','float_opt'];continue
  Ckey='final_coefficients_hex' if era=='old' else 'C';Bkey='final_rhs_hex' if era=='old' else 'B';ckey='exact_scaled_coefficients' if era=='old' else 'exact';bkey='exact_scaled_rhs' if era=='old' else 'exact_rhs';boxkey='physical_boxes' if era=='old' else 'boxes';ekey='compensation' if era=='old' else 'E';efkey='efficacy_enclosure' if era=='old' else 'efficacy'
  if rec.get('center') is not None:
   s=F(rec['center']);poly=[-a*s*s,s*s+2*a*s,-a-2*s,F(1)] if side=='A' else [b*s*s,-s*s-2*b*s,b+2*s,F(-1)]
  else:
   u,w=map(F,rec['direction']);poly=[-a*u*u,u*u-2*a*u*w,2*u*w-a*w*w,w*w] if side=='A' else [b*u*u,2*b*u*w-u*u,b*w*w-2*u*w,-w*w]
  assert poly==list(map(F,rec['polynomial']));slack=poly[0]+sum(c*z for c,z in zip(poly[1:],query));assert slack==F(rec['ideal_slack'])
  accum=collections.defaultdict(F)
  for col,c in zip(keys,poly[1:]):accum[col]-=c
  accum={k:v for k,v in accum.items() if v};scale=max(map(abs,accum.values()));c={k:v/scale for k,v in accum.items()};rhs=poly[0]/scale
  assert c=={k:F(v) for k,v in rec[ckey].items()} and rhs==F(rec[bkey]);C={k:ff(v) for k,v in rec[Ckey].items()};B=ff(rec[Bkey]);boxes={k:tuple(map(F,v)) for k,v in rec[boxkey].items()};E=sum(max((C[k]-c[k])*L,(C[k]-c[k])*U) for k,(L,U) in boxes.items() if k in c);assert E==F(rec[ekey]) and B>=rhs+E
  q=dict(zip(keys,query));viol=sum(C[k]*q[k] for k in C)-B;n2=sum(v*v for v in C.values());assert viol==F(rec['violation']) and n2==F(rec['norm2']);el,eh=map(F,rec[efkey]);assert el<=eh
  if viol>=0:assert el*el*n2<=viol*viol<=eh*eh*n2
  else:assert el*el*n2>=viol*viol>=eh*eh*n2
  significant=el>threshold
  assert significant==(rec.get('significant',False) if era=='old' else st=='SIGNIFICANT')
  if significant:sig[str(rec.get('checkpoint','post'))+':'+method]+=1;same[str(rec.get('checkpoint','post'))+':'+method]+=samefixed
  for vertex in itertools.product(*[boxes[k] for k in C]):assert sum((C[k]-c[k])*z for k,z in zip(C,vertex))<=E;vertices+=1
  counts[era+'_exports']+=1
 counts[era+'_cases']=len(data);out[era]={'statuses':dict(stat),'significant':dict(sig),'same_triple_significant':dict(same),'vertices_checked':vertices}
out['counts']=dict(counts);(O/'jc04-exact.json').write_text(json.dumps(out,indent=2)+'\n');print(out)
