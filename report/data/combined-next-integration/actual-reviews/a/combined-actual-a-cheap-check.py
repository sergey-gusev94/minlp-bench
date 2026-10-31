from fractions import Fraction as F
from pathlib import Path
import hashlib,json,itertools
O=Path('/home/sgusev/work/minlp-theory-speed-20261030/theory/native-cheap-quadratic-strengthening')
r=json.loads((O/'results.json').read_text())
counts={'row_certificates':0,'exports':0,'nonexports':0,'queries':len(r['states'])}
for state in r['states']:
 name=state['label'].split('-')[0]
 src=O/'inputs/home/sgusev/work/minlp-theory-speed-20261030/quadratic-path-cuts/discopt/improvement-investigation/native'/f'{name}-default.json'
 cap=json.loads(src.read_text()); spec=cap['calls'][0]['spec_and_options']; xx=[F(t) for t in cap['calls'][0]['observations'][0]['x']]
 sq={int(i):w for i,w in state['squares'].items()}; ed={(i,j):w for i,j,w in state['edges']}
 ranges={int(i):tuple(map(F,v)) for i,v in state['bounds'].items()}
 assert sq=={i:w for kind,i,w,p in zip(spec['term_kind'],spec['term_i'],spec['term_out'],spec['term_p']) if kind==1 and p==2}
 for i,w in sq.items():
  assert ranges[i]==(F(spec['global_lo'][i]),F(spec['global_hi'][i]))
  lo,hi=ranges[i];ranges[w]=(0 if lo<=0<=hi else min(lo*lo,hi*hi),max(lo*lo,hi*hi))
 for (i,j),w in ed.items():
  ix=spec['blf_w'].index(w);pair=[]
  for side in ('a','b'):
   ptr=spec['blf_'+side+'_ptr'];lo,hi=ptr[ix:ix+2]
   assert hi-lo==1 and spec['blf_'+side+'_coeffs'][lo]==1 and spec['blf_'+side+'_const'][ix]==0
   pair.append(spec['blf_'+side+'_cols'][lo])
  assert sorted(pair)==[i,j]
  p=[a*b for a in ranges[i] for b in ranges[j]];ranges[w]=(min(p),max(p))
 for row in state['attempts']:
  if 'coeff' not in row:continue
  poly={};scale=F(row['scale']);v=list(map(F,row['v']));ids=row['ids'];center=-sum(t*xx[i] for i,t in zip(ids,v))
  assert center==F(row['center']) and scale>0
  def add(k,a):poly[k]=poly.get(k,F(0))+a/scale
  for i,t in zip(ids,v):add(i,2*center*t);add(sq[i],t*t)
  if len(ids)==2:add(ed[tuple(sorted(ids))],2*v[0]*v[1])
  poly={k:a for k,a in poly.items() if a};assert poly=={int(k):F(a) for k,a in row['exact_coeff'].items()}
  a={int(k):F(z) for k,z in row['coeff'].items()};exact_rhs=-center*center/scale
  assert exact_rhs==F(row['exact_rhs'])
  reserve=sum(min((a[k]-z)*ranges[k][0],(a[k]-z)*ranges[k][1]) for k,z in poly.items())
  assert reserve==F(row['reserve']) and F(row['rhs'])<=exact_rhs+reserve
  assert all(a.get(w,0)>=0 for w in sq.values())
  gap=F(row['rhs'])-sum(t*xx[k] for k,t in a.items());assert gap==F(row['gap'])
  exp=gap>F(1,10**9)*(1+abs(F(row['rhs'])))
  assert exp==(row['status']=='exported')
  counts['row_certificates']+=1;counts['exports']+=int(exp);counts['nonexports']+=int(not exp)
# independent whole-grid rational sign construction
matrices=0
for ai,bi,di in itertools.product(range(-6,7),range(-9,10),range(-6,7)):
 a,b,d=F(ai,3),F(bi,4),F(di,3)
 if a<0:u,v=1,0
 elif d<0:u,v=0,1
 elif a*d>=b*b:matrices+=1;continue
 elif a>=d and a>0:u,v=-b,a
 elif d>0:u,v=d,-b
 else:u,v=1,(-1 if b>0 else 1)
 assert a*u*u+2*b*u*v+d*v*v<0
 matrices+=1
out={'status':'PASS','scope':'Reviewer A independent exact saved-row and grid calculations; no scientific checker imported or executed','source_results_sha256':hashlib.sha256((O/'results.json').read_bytes()).hexdigest(),**counts,'sign_matrices':matrices}
Path('/tmp/combined-actual-a-cheap-check.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
