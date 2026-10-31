"""Independent entire-packet arithmetic/source-integrity check; no author or solver imports."""
from fractions import Fraction as Q
from pathlib import Path
import hashlib,json,subprocess,math,csv
O=Path(__file__).resolve().parents[2]
W=Path(__file__).resolve().parent
I=O/'inputs/home/sgusev/work/minlp-theory-speed-20261030'
D=I/'quadratic-path-cuts/discopt/improvement-investigation'
H='2f1a222865e4a2e01a7e5ffcd5263ec1bd06d4c5864113129f20b4c06e173649'
def sha(b):return hashlib.sha256(b).hexdigest()
def load(p):return json.loads(p.read_text())
def git(repo,*a):return subprocess.check_output(['git','-C',repo,*a])
def F(v):return Q(v)
def primitive_pair(a,b,d,normalize=True):
 det=a*d-b*b
 if det<0 and max(a,d)>0:
  # Null the first component in the corresponding triangular square completion.
  raw=(-b,a) if a>=d else (d,-b)
 elif a+d<2*abs(b):raw=(Q(1),Q(-1 if b>=0 else 1))
 else:return None
 return [t/max(map(abs,raw)) for t in raw] if normalize else list(raw)
def own_maps(s):
 sq={};pair={};owners=[]
 for k in range(len(s['term_kind'])):
  i,j,w,p,kind=[s[t][k] for t in ['term_i','term_j','term_out','term_p','term_kind']];owners.append(w)
  if kind==1 and p==2 and 0<=i<s['n_orig']:assert i not in sq;sq[i]=w
  if kind==0 and 0<=i<j<s['n_orig']:pair[i,j]=w
 for t,w in enumerate(s['blf_w']):
  owners.append(w);factors=[]
  for side in ['a','b']:
   ptr=s[f'blf_{side}_ptr'];lo,hi=ptr[t:t+2]
   assert hi-lo==1 and s[f'blf_{side}_coeffs'][lo:hi]==[1.] and s[f'blf_{side}_const'][t]==0.
   factors.append(s[f'blf_{side}_cols'][lo])
  ij=tuple(sorted(factors));assert ij not in pair;pair[ij]=w
 assert len(owners)==len(set(owners));assert all(s['n_orig']<=w<s['n_cols'] for w in owners)
 assert all(i!=j and i in sq and j in sq for i,j in pair)
 return sq,pair

def main():
 assert sha((O/'review-target.json').read_bytes())==H
 t=load(O/'review-target.json')
 for p,v in t['files'].items():
  b=(O/p).read_bytes();assert sha(b)==v['sha256'] and len(b)==v['bytes'],p
 man=load(O/'input-manifest.json');objects=0
 for p,r in man['inputs'].items():
  b=(O/p).read_bytes();assert b==Path(r['origin']).read_bytes();assert sha(b)==r['sha256']
 for p,r in man['objects'].items():
  b=(O/p).read_bytes();assert git(r['repo'],'show',r['commit']+':'+r['path'])==b
  assert git(r['repo'],'rev-parse',r['commit']+':'+r['path']).decode().strip()==r['blob'];objects+=1
 old=load(D/'input-manifest.json')
 for p,r in old['inputs'].items():
  saved=O/'inputs'/p.lstrip('/');assert sha(saved.read_bytes())==r['sha256'] and saved.stat().st_size==r['bytes']
 oldtarget=load(D/'review-target.json')
 for p,r in oldtarget['files'].items():
  assert sha((D/p).read_bytes())==r['sha256']
 assert sha((D/'completion.json').read_bytes())==load(D/'root-disposition.json')['completion_sha256']
 states=load(O/'results.json')['states'];rows_checked=0;nonexports=0;exports=0;per=[]
 for z in states:
  name=z['label'].split('-')[0];c=load(D/f'native/{name}-default.json');call=c['calls'][0];s=call['spec_and_options'];x=list(map(F,call['observations'][0]['x'][:s['n_cols']]))
  act=load(D/f'native/activation-{name}.json')['path'];assert len(act)==1 and act[0]['admitted'];assert len(act[0]['calls'])==1
  assert list(map(F,act[0]['calls'][0]['query']))==x
  for key in ['term_kind','term_i','term_out','term_p','blf_w','blf_a_ptr','blf_a_cols','blf_a_coeffs','blf_a_const','blf_b_ptr','blf_b_cols','blf_b_coeffs','blf_b_const','global_lo','global_hi']:assert s[key]==act[0]['spec'][key]
  sq,edge=own_maps(s);assert {int(i):w for i,w in z['squares'].items()}==sq;assert {(i,j):w for i,j,w in z['edges']}==edge
  box={i:(F(s['global_lo'][i]),F(s['global_hi'][i])) for i in sq};assert {int(i):tuple(map(F,b)) for i,b in z['bounds'].items()}==box
  ranges=dict(box)
  for i,w in sq.items():
   l,h=box[i];ranges[w]=(Q(0) if l<=0<=h else min(l*l,h*h),max(l*l,h*h))
  for (i,j),w in edge.items():
   prod=[a*b for a in box[i] for b in box[j]];ranges[w]=min(prod),max(prod)
  A={i:x[w]-x[i]**2 for i,w in sq.items()};assert {int(i):F(v) for i,v in z['variances'].items()}==A
  expected=[]
  for i in sorted(sq):expected.append(('physical_unit',[i],[Q(1)]))
  for (i,j),w in sorted(edge.items()):
   a,b,d=A[i],x[w]-x[i]*x[j],A[j];wi,wj=[box[k][1]-box[k][0] for k in [i,j]]
   for sign in [-1,1]:expected.append(('normalized_pm',[i,j],[1/wi,sign/wj]))
   v=primitive_pair(a,b,d);vn=primitive_pair(a/wi**2,b/wi/wj,d/wj**2)
   expected.append(('physical_rational',[i,j],v));expected.append(('normalized_rational',[i,j],None if vn is None else [vn[0]/wi,vn[1]/wj]))
   expected.append(('physical_unscaled_pivot',[i,j],primitive_pair(a,b,d,False)))
   expected.append(('physical_dyadic16',[i,j],None if v is None else [Q(round(t*65536),65536) for t in v]))
  assert len(expected)==len(z['attempts'])
  computed={}
  for record,(family,ids,vs) in zip(z['attempts'],expected,strict=True):
   assert record['family']==family and record['ids']==ids
   if vs is None:assert record['status']=='no_negative_pair_proposal';continue
   v=list(map(F,record['v']));assert v==vs
   center=-sum(a*x[i] for a,i in zip(v,ids));assert center==F(record['center']);raw={}
   def add(k,a):raw[k]=raw.get(k,Q(0))+a
   for i,a in zip(ids,v):add(sq[i],a*a);add(i,2*a*center)
   if len(ids)==2:add(edge[tuple(ids)],2*v[0]*v[1])
   raw={k:a for k,a in raw.items() if a};r=-center*center;m=max([Q(1),abs(r)]+list(map(abs,raw.values())))
   factor=Q(1)
   while factor<m:factor*=2
   assert factor==F(record['scale']);raw={k:a/factor for k,a in raw.items()};r/=factor
   assert raw=={int(i):F(v) for i,v in record['exact_coeff'].items()};assert r==F(record['exact_rhs'])
   binary={k:F(float(a)) for k,a in raw.items()};assert binary=={int(k):F(a) for k,a in record['coeff'].items()}
   correction=sum(min((binary[k]-a)*ranges[k][0],(binary[k]-a)*ranges[k][1]) for k,a in raw.items());assert correction==F(record['reserve'])
   side=F(record['rhs']);assert side<=r+correction
   # Largest representable lower neighbor is not required for validity, but this is what is recorded.
   assert F(math.nextafter(float(side),math.inf))>r+correction
   gap=side-sum(a*x[k] for k,a in binary.items());exact=r-sum(a*x[k] for k,a in raw.items())
   assert gap==F(record['gap']) and exact==F(record['exact_gap'])
   status='exported' if gap>Q(1,10**9)*(1+abs(side)) else ('nonviolated' if exact<=0 else 'insufficient_margin')
   assert status==record['status'];assert all(binary.get(w,0)>=0 for w in sq.values())
   norm=sum(a*a for a in binary.values());eff=gap*gap/norm if gap>0 else 0;assert eff==F(record['efficacy2'])
   computed.setdefault(family,[]).append((status,eff,ids));rows_checked+=1;exports+=status=='exported';nonexports+=status!='exported'
  assert len(z['classify'])==len(edge)
  for pair,r in zip(sorted(edge),z['classify'],strict=True):
   i,j=pair;a,b,d=A[i],x[edge[pair]]-x[i]*x[j],A[j];assert r['ids']==[i,j] and list(map(F,[r['a'],r['b'],r['d']]))==[a,b,d]
   neg=a<0 or d<0 or a*d-b*b<0;assert (r['oracle'] is not None)==neg
   if neg:u,v=map(F,r['oracle']);assert a*u*u+2*b*u*v+d*v*v<0
  sums={}
  for family,rows in computed.items():
   sep=[a for a in rows if a[0]=='exported'];display=math.sqrt(float(max([a[1] for a in sep],default=0)))
   assert z['summary'][family]=={'attempts':len(rows),'exports':len(sep),'best_efficacy':display}
   sums[family]={'attempts':len(rows),'exports':len(sep),'distinct_edges':len({tuple(a[2]) for a in sep}),'best':display}
  per.append({'state':z['label'],'negative_diagonals':sum(a<0 for a in A.values()),'summary':sums})
 for a,b in [(0,1),(2,3)]:
  aa=dict(states[a]);bb=dict(states[b]);aa.pop('label');bb.pop('label');assert aa==bb
 # Domain-specific integer chord remains separate from continuous square certificates.
 fixtures=load(O/'fixture-results.json');chords=[]
 for name in ['nvs13','nvs18']:
  call=load(D/f'native/{name}-default.json')['calls'][0];ss=call['spec_and_options'];xx=list(map(F,call['observations'][0]['x']));sq,_=own_maps(ss)
  for i in sq:
   assert ss['integrality'][i]==1;k=xx[i].numerator//xx[i].denominator;theta=xx[i]-k
   delta=(2*k+1)*xx[i]-k*(k+1)-xx[i]**2
   assert delta==theta*(1-theta) and 0<=delta<=Q(1,4)
   chords.append({'name':name,'original':i,'floor':k,'extra_raw_query_violation':str(delta)})
 assert chords==fixtures['integer_chords']
 # Check coefficient-size reports independently for every retained alternative.
 cost=load(O/'cost-results.json')
 for rr in cost:
  z=next(z for z in states if z['label']==rr['label']);exported=[r for r in z['attempts'] if r['family']==rr['family'] and r['status']=='exported']
  bits=max(max(F(v).numerator.bit_length(),F(v).denominator.bit_length()) for r in exported for key in ['coeff','exact_coeff'] for v in r[key].values())
  assert bits==rr['max_stored_fraction_bits']
 # Final target also binds preserved author revision history and superseded target bytes.
 assert sha((O/'superseded/r1/review-target.json').read_bytes())=='e489db7ce8de40ce0ccb3a0153e2eb595c0b39caf10ca1e4b6ef966f38d41fe0'
 assert sha((O/'superseded/r2/review-target.json').read_bytes())=='caf21fc2c53ed32ce5daa0f5085f3c7f57be05cb00bd11957a9cf0e265d91d8b'
 # Independent denominator-free sign certificate over a larger finite rational grid.
 matrices=0
 for ai in range(-10,11):
  for bi in range(-15,16):
   for di in range(-10,11):
    a,b,d=Q(ai,7),Q(bi,5),Q(di,11);negative=a<0 or d<0 or a*d<b*b
    witness=None
    if a<0:witness=(Q(1),Q(0))
    elif d<0:witness=(Q(0),Q(1))
    elif a*d<b*b:
     witness=(-b,a) if a>0 else ((d,-b) if d>0 else (Q(1),Q(-1 if b>0 else 1)))
    assert (witness is not None)==negative
    if witness:u,v=witness;assert a*u*u+2*b*u*v+d*v*v<0
    matrices+=1
 assert sha((O/'superseded/r3/review-target.json').read_bytes())=='7c88fc9c0e652dd55cd8ded119ec86689752bc7c346e6ae651de964400a5e5b8'
 # DATA context: do not rerun original programs; reconstruct summary directly from captured CSV.
 csvfile=I/'quadratic-path-cuts/discopt/benchmark-41002436370/download/bench-41002436370/instances.csv'
 rows=list(csv.DictReader(csvfile.open()));assert len(rows)==1609
 assert len({r['instance'] for r in rows})==1609
 Path(W/'schema-observation.json').write_text(json.dumps({'csv_columns':list(rows[0])},indent=2)+'\n')
 out={'status':'PASS','target_sha256':H,'target_files':len(t['files']),'captured_input_files':len(man['inputs']),'Git_objects':objects,'old_diagnostic_external_inputs':len(old['inputs']),'row_certificates':rows_checked,'exports':exports,'nonexports':nonexports,'retained_states':4,'distinct_states':2,'independent_rational_grid':matrices,'integer_chords':len(chords),'per_state':per,'native_processes':0,'solver_imports':0,'author_program_imports':0}
 (W/'independent-results.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k!='per_state'}))
if __name__=='__main__':main()
