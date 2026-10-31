"""A few bounded fixture batches. Replays saved source; never invokes solver read/solve."""
from pathlib import Path
from fractions import Fraction as F
import json,math,copy,ast,hashlib,subprocess
from check_source import check,dyadic,Refuse,save
from prepare import run,sha
P=Path(__file__).resolve().parent

def native_source():
 data=run([P/'dyadic'],'source-native',stdin=(P/'source.tape').read_bytes())
 expected=(P/'source.shadow').read_bytes()
 assert data.startswith(expected) and data[len(expected):].startswith(b'widths ')
 raw=json.loads((P/'raw/original.json').read_text());old=json.loads((P/'inputs/15-scip-original.json').read_text())
 assert raw==old,'fresh full capture differs from retained original'
 model=json.loads((P/'canonical.json').read_text());oldmodel=json.loads((P/'inputs/14-scip-exact-model.json').read_text())
 for a,b in zip(model['rows'],oldmodel['rows'],strict=True):assert a=={k:b[k] for k in ['p','lb','ub']}
 for a,b in zip(model['vars'],oldmodel['vars'],strict=True):
  assert a['lb']==b['lb'] and a['ub']==b['ub'] and b['binary']==(a['type'] in [0,1] and a['lb']=='0' and a['ub']=='1')
 return dict(operations=len(expected.splitlines()),native_matches_every_Fraction_shadow=True,capture_matches_complete_retained_raw=True,canonical_matches_complete_retained_export=True,native_width_record=data[len(expected):].decode().strip())

def dyadic_fixtures():
 # One bounded tape covering all signs, cancellation, equal/different leading exponents,
 # subnormal/zero decoding, product width, alignment and nonfinite refusal.
 lines=[];shadow=[];vals=[]
 def put(s,expect):lines.append(s);shadow.append(expect);vals.append(expect);return len(vals)-1
 def f(x):return put('F '+x.hex(),F(x))
 zero=f(0.);negzero=put('F -0x0p+0',F(0));tiny=f(math.ulp(0.));big=f(float.fromhex('0x1.fffffffffffffp+1023'))
 xs=[f(x) for x in [-3.,-1.,0.,1.,2.,float.fromhex('0x1.fffffffffffffp+0'),float.fromhex('0x1p-1022')]]
 for i in xs:
  put(f'N {i}',-vals[i])
  for j in xs:
   put(f'C {i} {j}',F((vals[i]>vals[j])-(vals[i]<vals[j])))
   # Dyadic alignment and multiplication are checked before doing any native arithmetic.
   for op in ['A','M']:
    m,e=dyadic(vals[i]);n,g=dyadic(vals[j]);k=min(e,g)
    z=vals[i]+vals[j] if op=='A' else vals[i]*vals[j]
    mm,ee=dyadic(z)
    ok=(not m or not n or (abs(m).bit_length()+e-k<=120 and abs(n).bit_length()+g-k<=120)) if op=='A' else abs(m).bit_length()+abs(n).bit_length()<=127
    ok=ok and abs(mm).bit_length()<=120 and -4096<=ee<=4096
    put(f'{op} {i} {j}',z if ok else None)
 put(f'A {tiny} {big}',None)
 z=put(f'M {xs[5]} {xs[5]}',vals[xs[5]]**2) # 106 bits
 put(f'M {z} {xs[5]}',None) # uncomputed ~159-bit product refuses before wrap
 put('A 999999999999999999999999 0',None);put('M -1 0',None);put('N 99999',None);put('X nonsense',None)
 put('F nan',None);put('F inf',None);put('F -inf',None)
 # 53+53+15 odd bits: product fits128 but exceeds the120-bit storage cap.
 a=f(float.fromhex('0x1.fffffffffffffp+0'));b=put(f'M {a} {a}',vals[a]**2);c=f(32767.)
 put(f'M {b} {c}',None)
 # Repeated squaring moves exponent beyond bounded4096 without a wide mantissa.
 z=f(2.)
 for _ in range(13):
  val=None if vals[z] is None else vals[z]**2
  if val is not None and dyadic(val)[1]>4096:val=None
  z=put(f'M {z} {z}',val)
 inp=('\n'.join(lines)+'\n').encode();(P/'dyadic-fixtures.tape').write_bytes(inp)
 out=run([P/'dyadic'],'dyadic-fixtures',stdin=inp).decode().splitlines()
 for line,v in zip(out,shadow,strict=False):
  if v is None:assert line=='R',line
  else:
   n,e=dyadic(v);assert line==f'{(n>0)-(n<0)} {abs(n)} {e}',(line,v)
 assert len(out)==len(lines)+1
 save('dyadic-fixtures-exact.json',dict(input=lines,expected=[str(x) if x is not None else 'REFUSE' for x in shadow]))
 return dict(operations=len(lines),refusals=sum(x is None for x in shadow),native_record=out[-1],all_pass=True)

class Intervals:
 def __init__(self):self.lines=[];self.ranges=[]
 def f(self,x):
  x=float(x);return self.put('F '+x.hex()+' '+x.hex(),(F(x),F(x)))
 def put(self,line,r):self.lines.append(line);self.ranges.append(r);return len(self.lines)-1
 def op(self,op,i,j=None):
  a=self.ranges[i]
  if op=='P':r=(max(F(0),a[0]),max(F(0),a[1]))
  else:
   b=self.ranges[j]
   if op=='A':r=(a[0]+b[0],a[1]+b[1])
   elif op=='S':r=(a[0]-b[1],a[1]-b[0])
   else:products=[x*y for x in a for y in b];r=(min(products),max(products))
  return self.put(f'{op} {i}'+('' if j is None else f' {j}'),r)

def directed():
 m=json.loads((P/'role-proposal.json').read_text());N=m['N'];V=[F(m['V'][str(i)]) for i in range(N)];c=[F(m['c'][str(i)]) for i in range(N)];K=F(m['K']);G={ast.literal_eval(ij):F(v) for ij,v in m['G'].items()}
 proposals=json.loads((P/'inputs/05-dual-price-check.json').read_text())
 # Independently recompute all seven exact published certificates and their slacks.
 Aexact=[sum(V[i]*K*g for (i,jj),g in G.items() if jj==j) for j in range(N)]
 rest=F(1);point=[F(0)]*N
 for j in sorted(range(N),key=lambda j:Aexact[j]/V[j],reverse=True):
  point[j]=min(c[j],rest/V[j]);rest-=V[j]*point[j]
 assert rest==0
 optimum=sum(a*p for a,p in zip(Aexact,point));assert optimum==F(proposals['exact_LP_reference'])
 for item in proposals['proposals']:
  beta=F(item['beta']);eta=[max(F(0),a-beta*v) for a,v in zip(Aexact,V)];D=beta+sum(cc*e for cc,e in zip(c,eta))
  slack=sum(e*(cc-p)+max(F(0),beta*v-a)*p for e,cc,p,v,a in zip(eta,c,point,V,Aexact))
  assert D==F(item['dual_upper']) and list(map(str,eta))==item['eta'] and D-optimum==slack==F(item['gap_from_exact_LP'])
  up=float(D)
  if F(up)<D:up=math.nextafter(up,math.inf)
  assert up.hex()==item['outward_binary64'] and F(math.nextafter(up,-math.inf))<D<=F(up)
 save('seven-exact-price-check.json',dict(status='PASS',certificates=7,all_slack_identities=True,all_smallest_outward_exports=True,greedy_point=list(map(str,point)),optimum=str(optimum)))
 # Native uses only finite binary64 proposals; exact non-binary pivot stays an offline control.
 prices=[F(-1),F(0),F(1),F(float.fromhex('0x1.3333333333333p+0')),F(float.fromhex('0x1.3333333333332p+0')),F(float.fromhex('0x1.3333333333334p+0'))]
 t=Intervals();vk=[t.f(x) for x in V];ck=[t.f(x) for x in c];kk=t.f(K);A=[]
 for j in range(N):
  s=t.f(0)
  for (i,jj),g in sorted(G.items()):
   if jj==j:s=t.op('A',s,t.op('M',t.op('M',vk[i],kk),t.f(g)))
  A.append(s)
 endpoints=[]
 for price in prices:
  beta=t.f(price);s=beta
  for j in range(N):
   eta=t.op('P',t.op('S',A[j],t.op('M',beta,vk[j])))
   s=t.op('A',s,t.op('M',ck[j],eta))
  endpoints.append(s)
 # Independent interval sign tests: each +/- range combination, signedzero,
 # exact cancellation and gradual underflow (including half smallest subnormal).
 for a,b in [((-3.,-1.),(-4.,-2.)),((-3.,1.),(-4.,2.)),((0.,2.),(-3.,-1.)),((-2.,0.),(0.,3.)),((0.,0.),(-2.,3.)),((math.ulp(0.),math.ulp(0.)),(.5,.5)),((-math.ulp(0.),-math.ulp(0.)),(.5,.5))]:
  i=t.put('F '+a[0].hex()+' '+a[1].hex(),tuple(map(F,a)));j=t.put('F '+b[0].hex()+' '+b[1].hex(),tuple(map(F,b)))
  for op in ['A','S','M']:t.op(op,i,j)
  t.op('P',i)
 # Refuse invalid/scip-sentinel/nonfinite/reversed endpoints and oversized results.
 refusals=[]
 for a,b in [('nan','nan'),('inf','inf'),('-inf','0x0p+0'),('0x1p+1','0x1p+0'),(float(1e20).hex(),float(1e20).hex())]:
  refusals.append(len(t.lines));t.lines.append(f'F {a} {b}');t.ranges.append(None)
 z=t.f(1e19);refusals.append(len(t.lines));t.lines.append(f'M {z} {z}');t.ranges.append(None)
 inp=('\n'.join(t.lines)+'\n').encode();(P/'directed.tape').write_bytes(inp)
 results={}
 for mode,args in [('nearest',[]),('down',['down']),('up',['up']),('zero',['zero'])]:
  data=run([P/'directed']+args,'directed-'+mode,stdin=inp).decode().splitlines();actual=[]
  for ix,(line,r) in enumerate(zip(data,t.ranges)):
   if r is None:assert line=='R',(ix,line);actual.append(None);continue
   lo,hi=map(float.fromhex,line.split());assert math.isfinite(lo) and math.isfinite(hi) and F(lo)<=r[0]<=r[1]<=F(hi),(ix,line,r)
   # Also shadow this operation's ACTUAL rounded operand endpoints, rather
   # than only the ideal symbolic expression. This checks each facility call.
   parts=t.lines[ix].split();op=parts[0]
   if op!='F':
    aa=tuple(map(F,actual[int(parts[1])]))
    if op=='P':rr=(max(F(0),aa[0]),max(F(0),aa[1]))
    else:
     bb=tuple(map(F,actual[int(parts[2])]))
     if op=='A':rr=(aa[0]+bb[0],aa[1]+bb[1])
     elif op=='S':rr=(aa[0]-bb[1],aa[1]-bb[0])
     else:
      pr=[a*b for a in aa for b in bb];rr=(min(pr),max(pr))
    assert F(lo)<=rr[0]<=rr[1]<=F(hi),(mode,ix,line,rr)
   actual.append((lo,hi))
  assert len(data)==len(t.lines)+1 and 'restored=1' in data[-1]
  results[mode]=dict(record=data[-1],certificates=[dict(beta=str(b),exact_D=str(t.ranges[ix][0]),interval=[actual[ix][0].hex(),actual[ix][1].hex()],upper=actual[ix][1].hex()) for b,ix in zip(prices,endpoints)])
 save('directed-exact-shadow.json',dict(input=t.lines,exact_ranges=[[str(a),str(b)] if r is not None else None for r in t.ranges for a,b in ([r] if r is not None else [(None,None)])]))
 return dict(status='PASS_BOUNDED_DIRECTED_DIAGNOSTIC',operations=len(t.lines),explicit_refusals=len(refusals),every_operation_Fraction_shadowed=True,modes=results,native_consumer_qualified=False)

def mutations():
 raw=json.loads((P/'raw/original.json').read_text());m=json.loads((P/'role-proposal.json').read_text());cases=[]
 def attempt(name,modify,accept=False):
  r=copy.deepcopy(raw);s=copy.deepcopy(m);modify(r,s)
  try:t,res,canon=check(r,s);observed='ACCEPT';detail={'scalar_operations':len(t.lines),'expression_visits':res['expression_visits']}
  except Refuse as e:observed='REFUSE';detail=str(e)
  assert (observed=='ACCEPT')==accept,(name,observed)
  cases.append(dict(name=name,result=observed,detail=detail))
 attempt('complete objective residual',lambda r,s:r['vars'][0].update(obj='0x1p-100'))
 attempt('objective offset',lambda r,s:r.update(offset='0x1p-100'))
 attempt('objective maximize',lambda r,s:r.update(sense=-1))
 attempt('negative physical lower',lambda r,s:r['vars'][s['objective']].update(lb='-0x1p-100'))
 attempt('nonintegral selector',lambda r,s:r['vars'][0].update(type=3))
 attempt('missing normalization',lambda r,s:r['rows'].pop(168))
 for rid,label in [(14,'eigen'),(98,'burn'),(174,'peaking'),(258,'predecessor average'),(267,'weighted type'),(279,'node type')]:
  attempt('missing '+label,lambda r,s,rid=rid:r['rows'].pop(rid))
 attempt('native adjacent fresh coefficient',lambda r,s:s.update(K=str(F(math.nextafter(float(F(s['K'])),math.inf)))))
 attempt('changed normalization side',lambda r,s:r['rows'][168].update(ub='0x1.0000000000001p+0'))
 attempt('nonzero row constant',lambda r,s:r['rows'][0]['expr'].update(constant='0x1p-100'))
 attempt('negative matrix proposal',lambda r,s:s['G'].update({'(0, 0)':'-1'}))
 attempt('predecessor cycle',lambda r,s:s['predecessor_types'].update({'270':'270'}))
 attempt('duplicate physical role',lambda r,s:s['k'].update({'(0, 0)':s['k']['(1, 0)']}))
 attempt('wrong stored fresh K',lambda r,s:s.update(K=str(F(6,5))))
 attempt('unsupported expression',lambda r,s:r['rows'][0]['expr'].update(type='sin'))
 attempt('source size cap',lambda r,s:r['vars'].extend(copy.deepcopy(r['vars'])*3))
 attempt('renamed source',lambda r,s:[v.update(name='renamed_'+str(i)) for i,v in enumerate(r['vars'])],True)
 attempt('extra side row retained',lambda r,s:r['rows'].append(copy.deepcopy(r['rows'][-1])),True)
 def permute(r,s):
  nv=len(r['vars']);nr=len(r['rows']);v=lambda j:nv-1-int(j);rr=lambda j:str(nr-1-int(j))
  r['vars'].reverse();r['rows'].reverse()
  def expr(e):
   if e['type']=='var':e['index']=v(e['index'])
   for kid in e['children']:expr(kid)
  for row in r['rows']:
   if 'linear' in row:row['linear']=[[v(j),co] for j,co in row['linear']]
   else:expr(row['expr'])
  for name in ['k','phi','lambda']:s[name]={key:v(j) for key,j in s[name].items()}
  s['objective']=v(s['objective'])
  s['reload_rows']={i:rr(j) for i,j in s['reload_rows'].items()}
  s['type_selectors']={rr(ty):{str(v(y)):co for y,co in ys.items()} for ty,ys in s['type_selectors'].items()}
  s['type_role']={rr(ty):('fresh' if role=='fresh' else v(role)) for ty,role in s['type_role'].items()}
  s['predecessor_types']={rr(ty):rr(pre) for ty,pre in s['predecessor_types'].items()}
 attempt('full variable and row permutation',permute,True)
 return cases

if __name__=='__main__':
 result=dict(source=native_source(),dyadic=dyadic_fixtures(),directed=directed(),source_fixtures=mutations())
 save('checks.json',result);print('PASS bounded source/dyadic/directed checks')
