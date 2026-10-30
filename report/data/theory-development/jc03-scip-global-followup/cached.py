"""Authenticated cached-query adapter. Research only; never runs a solver."""
from pathlib import Path
from fractions import Fraction as F
import json, hashlib, shutil, sys, math
sys.dont_write_bytecode=True
import diagnostic as dg
P=Path(__file__).resolve().parent
OLD=P.parent/'release-87540072'
SG=OLD/'source-gate'
MENU=((1,2,3,4),(1,2,4,5),(1,2,4,6),(1,3,4,6))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,x):p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
def form(th):
 A,B,C,D=map(F,th)
 if not 0<A<B<C<D:raise ValueError('strict positive interlacing required')
 mu=(B*D-A*C)/(B-A+D-C)
 w=(C-mu)/(C-A);v=(mu-A)/(C-A);s=(D-mu)/(D-B);t=(mu-B)/(D-B)
 return dg.Book((A+C)*mu-A*C,-mu,1,((w,-w*A,w),(v,-v*C,v),(s,s*B,-s),(t,t*D,-t)))
def read_points(path):
 # Retain every unmodified line in the snapshot. Duplicate expression identities
 # select the last printed occurrence, matching the historical saved query.
 # Such a selection is not an assertion of carrier uniqueness.
 out=[];cur=None
 for lineno,line in enumerate(path.read_text().splitlines(),1):
  ts=line.split('\t')
  if ts[0]=='POINT':
   cur={'number':int(ts[1]),'point_record':ts,'vars':{},'squares':{},'edges':{},'duplicates':[]};out.append(cur)
  elif cur is not None and ts[0] in ('VAR','SQUARE','PRODUCT'):
   kind=ts[0]
   if kind=='VAR':
    k=int(ts[1]);v=(ts[2],int(ts[3]),*(F(float.fromhex(s)) for s in ts[4:7]));dest=cur['vars']
   else:
    a,b,q,pos,neg=map(int,ts[1:6]);k=a if kind=='SQUARE' else tuple(sorted((a,b)))
    if kind=='SQUARE' and a!=b:raise ValueError('square endpoints differ')
    v=(q,pos,neg,F(float.fromhex(ts[6])));dest=cur['squares' if kind=='SQUARE' else 'edges']
   if k in dest and dest[k]!=v:
    if kind=='VAR':raise ValueError('ambiguous variable record')
    cur['duplicates'].append({'kind':kind,'key':str(k),'line':lineno,'old':list(map(str,dest[k])),'chosen':list(map(str,v))})
   dest[k]=v
 return out

def queries(pt):
 vs,sq,ed=pt['vars'],pt['squares'],pt['edges']
 def good(i):return abs(vs[i][2])<10**20 and abs(vs[i][3])<10**20 and vs[i][2]<vs[i][3]
 def diag(i):return vs[i][1]==0 or i in sq and sq[i][0]>=0 and sq[i][1]>0
 def moment(i):
  _,typ,l,h,m=vs[i];q=m if typ==0 else sq[i][3];w=h-l
  return (m-l)/w,(q-2*l*m+l*l)/(w*w)
 for c in sorted(vs):
  if not good(c) or not diag(c):continue
  p,u=moment(c);lc,hc=vs[c][2:4];mc=vs[c][4];leaves=[]
  for (a,b),z in sorted(ed.items()):
   if c not in (a,b) or z[0]<0 or z[1]<=0 or z[2]<=0:continue
   i=b if a==c else a
   if i==c or not good(i) or not diag(i):continue
   m,Q=moment(i);li,hi=vs[i][2:4];mi=vs[i][4]
   V=(z[3]-lc*mi-li*mc+lc*li)/((hc-lc)*(hi-li))
   leaves.append((i,m,Q,V))
  if len(leaves)>=4 and not (vs[c][1]==0 and all(vs[i][1]==0 for i,*_ in leaves)):
   yield c,p,u,leaves[:64],len(leaves)

def screen(p,u,leaf):
 _,m,Q,V=leaf
 return {'scalar':min(u-p*p,Q-m*m),'edge':min(V,p-V,m-V,1-p-m+V),'covariance':(u-p*p)*(Q-m*m)-(V-p*m)**2}

def snapshot():
 files={str(p.relative_to(OLD)):sha(p) for p in sorted(OLD.rglob('*')) if p.is_file()}
 dump(P/'frozen-before.json',files)
 manifest=json.loads((OLD/'final-investigation-manifest.json').read_text())
 for path,h in manifest['files'].items():assert files[path]==h,(path,'manifest mismatch')
 ready=json.loads((OLD/'ready.json').read_text())
 assert sha(OLD/'final-investigation-manifest.json')==ready['exact_source_bindings']['whole_investigation_manifest']['sha256']
 names=json.loads((SG/'strict-native-census.json').read_text())
 census={x['name']:x for x in names['instances']}
 assert names['binary_sha256']==json.loads((SG/'build-strict.json').read_text())['binary_sha256']
 assert sha(SG/'carriers-strict.c')==json.loads((SG/'build-strict.json').read_text())['source_sha256']
 records={mode:json.loads((SG/fn).read_text())['records'] for mode,fn in [('strict','strict-exact-distinct-pricing.json'),('tolerant','strict-distinct-pricing.json')]}
 selected=sorted({r['name'] for rows in records.values() for r in rows})
 for name in selected:
  src=SG/'strict-native'/f'{name}.log';assert sha(src)==census[name]['log_sha256']
  dst=P/'inputs/logs'/src.name;dst.parent.mkdir(exist_ok=True);shutil.copyfile(src,dst)
 for rel in ['ready.json','final-investigation-manifest.json','implementation-draft.md','final-admission-r2-a.json','final-admission-r2-b.json','source-gate/carriers-strict.c','source-gate/price.py','source-gate/closure.py','source-gate/distinct-strict-exact.py','source-gate/distinct-strict.py','source-gate/strict-exact-distinct-pricing.json','source-gate/strict-distinct-pricing.json','source-gate/strict-native-census.json','source-gate/build-strict.json','source-gate/availability.json']:
  dest=P/'inputs'/rel;dest.parent.mkdir(exist_ok=True,parents=True);shutil.copyfile(OLD/rel,dest)
 return records,census

def materialize():
 records,census=snapshot();allq=[]
 for mode,rows in records.items():
  cache={}
  for r in rows:
   name=r['name']
   if name not in cache:cache[name]=read_points(P/'inputs/logs'/f'{name}.log')
   pt=next(pt for pt in cache[name] if pt['number']==r['point'])
   c,p,u,leaves,total=next(q for q in queries(pt) if q[0]==r['center'])
   tol=F(0) if mode=='strict' else F(1,10**8)
   accepted=[leaf for leaf in leaves if all(v>=-tol for v in screen(p,u,leaf).values())]
   assert len(accepted)>=4
   allq.append({'id':len(allq),'mode':mode,'name':name,'point':pt['number'],'center':c,'p':str(p),'u':str(u),'leaves':[[i,*map(str,leaf)] for i,*leaf in accepted], 'available_before_64_cap':total,'before_screen':len(leaves),'after_screen':len(accepted),'screen_tolerance':str(tol),'slacks':[{k:str(v) for k,v in screen(p,u,l).items()} for l in accepted],'log_sha256':census[name]['log_sha256'],'input_nl_sha256':census[name]['input_sha256'],'point_record':pt['point_record'],'carrier_selection_conflicts':pt['duplicates'],'original_record':r})
 dump(P/'queries.json',allq)
 return allq

def fixed_min(book,query,assignments):
 """Independent rational all-scale oracle; returns global minimum and scales."""
 rr=F(1) if query.constant else 1-2*query.p+query.u
 rs=query.p if query.constant else query.p-query.u
 a,b,c=book.a,book.b,book.c
 base=[a*rr,-2*a*rr+2*b*rs,a*rr-2*b*rs+c*query.u]
 lines=[];knots={F(0),F(1)}
 for (d,e,f),lit in zip(book.roles,assignments):
  if lit is None:lines.append(None);continue
  assert lit.Q>0
  l=e*lit.A;k=f*lit.V-l;lines.append((d,lit.Q,l,k))
  if k and 0<-l/k<1:knots.add(-l/k)
 xs=set(knots);ks=sorted(knots)
 for lo,hi in zip(ks,ks[1:]):
  coeff=base.copy();mid=(lo+hi)/2
  for line in lines:
   if line is None:continue
   d,D,l,k=line
   if l+k*mid<0:
    coeff[0]-=l*l/(d*D);coeff[1]-=2*l*k/(d*D);coeff[2]-=k*k/(d*D)
  if coeff[2]>0:
   x=-coeff[1]/(2*coeff[2])
   if lo<x<hi:xs.add(x)
 best=None
 for x in sorted(xs):
  val=base[0]+base[1]*x+base[2]*x*x;gamma=[]
  for line in lines:
   if line is None:gamma.append(F(0));continue
   d,D,l,k=line;L=l+k*x;g=max(F(0),-L)/(d*D);gamma.append(g);val+=d*D*g*g+2*L*g
  if best is None or val<best[0]:best=(val,x,tuple(gamma))
 return best

def physical(row,qr,pt):
 """Exact affine expansion onto saved columns plus graph-bound rounding probe."""
 c=qr['center'];ids=[l[0] for l in qr['leaves']];vs,sq,ed=pt['vars'],pt['squares'],pt['edges']
 out={};bounds={};values={};square_columns=set()
 def add(k,v):out[k]=out.get(k,F(0))+v
 def variable(i):
  _,typ,l,h,m=vs[i];bounds[i]=(l,h);values[i]=m
  return l,h,h-l
 def square(i):
  l,h,w=variable(i)
  if vs[i][1]==0:return i
  q,_,_,value=sq[i];bounds[q]=(F(0) if l<=0<=h else min(l*l,h*h),max(l*l,h*h));values[q]=value;square_columns.add(q);return q
 def product(i):
  l,h,_=variable(c);a,b,_=variable(i);q,_,_,v=ed[tuple(sorted((c,i)))];corners=[l*a,l*b,h*a,h*b];bounds[q]=(min(corners),max(corners));values[q]=v;return q
 add(None,row.get('constant',0))
 for k,v in row.items():
  if k=='constant' or not v:continue
  if k in ('p','u'):i=c;kind=k
  else:i=ids[int(k[1:])];kind=k[0]
  l,h,w=variable(i)
  if kind in ('p','m'):add(i,v/w);add(None,-v*l/w)
  elif kind in ('u','Q'):add(square(i),v/(w*w));add(i,-2*v*l/(w*w));add(None,v*l*l/(w*w))
  elif kind=='V':
   lc,hc,wc=variable(c);den=wc*w;add(product(i),v/den);add(i,-v*lc/den);add(c,-v*l/den);add(None,v*lc*l/den)
  else:raise ValueError(k)
 out={k:v for k,v in out.items() if v};value=out.get(None,F(0))+sum(v*values[k] for k,v in out.items() if k is not None)
 result={'row':{str(k):str(v) for k,v in out.items()},'value':str(value),'L1':str(sum(abs(v) for v in out.values())),'graph_bounds':{str(k):list(map(str,bounds[k])) for k in out if k is not None},'export_authority':False}
 try:
  coeff={k:F(float(v)) for k,v in out.items() if k is not None}
  assert all(v>=0 for k,v in coeff.items() if k in square_columns)
  delta=sum(min((coeff[k]-v)*bounds[k][0],(coeff[k]-v)*bounds[k][1]) for k,v in out.items() if k is not None)
  target=-out.get(None,F(0))+delta;rhs=float(target)
  if not math.isfinite(rhs):raise OverflowError()
  if F(rhs)>target:rhs=math.nextafter(rhs,-math.inf)
  reserve=F(rhs)-sum(v*values[k] for k,v in coeff.items())
  result['binary64_graph_rounding_probe']={'coefficients':{str(k):float(v).hex() for k,v in coeff.items()},'rhs':rhs.hex(),'delta':str(delta),'reserve':str(reserve),'reserve_float':float(reserve),'solver_tolerance_checked':False,'bound_scope':'saved global variable graph boxes; square coefficient monotonic extension only; no production mapping or publication authority'}
 except (OverflowError,ValueError,AssertionError):result['binary64_graph_rounding_probe']={'status':'REFUSED'}
 return result

if __name__=='__main__':materialize()
