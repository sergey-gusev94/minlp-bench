from pathlib import Path
from fractions import Fraction as F
from itertools import product,combinations
import json,hashlib,struct,random,re,subprocess
P=Path(__file__).resolve().parents[2]
manifest=(P/'FINAL-CONTENT.json').read_bytes();assert hashlib.sha256(manifest).hexdigest()=='34bc896b3f6948b4b236de8a96d217ea8cf0cb48faef7ccccfd36a3d0132cba1'
m=json.loads(manifest)
for e in m['files']:
 b=(P/e['path']).read_bytes();assert len(b)==e['bytes'] and hashlib.sha256(b).hexdigest()==e['sha256'],e['path']
# Independently verify all captured native Git blobs against their declared immutable authority.
for e in json.loads((P/'input-manifest.json').read_text()):
 if 'file' not in e:continue
 a=e['authority'];data=(P/e['file']).read_bytes()
 if '@' in a:
  repo,blob=a.split('@',1);r=subprocess.run(['git','-C',repo,'show',blob],capture_output=True,check=True);assert data==r.stdout
 else:assert data==Path(a).read_bytes()
# Reconstruct cost literals independently from the objective's 48 numerator records.
l=(P/'inputs/stockcycle.nl').read_text().splitlines();start=l.index('O0 0');costs=[]
for j in range(48):
 k=start+3+3*j;assert l[k]=='o3' and l[k+2]=='v'+str(j);costs.append(F(float(l[k+1][1:])))
D=[3,6,9,12,18,36,52,78,156]
def float_at(bits):return struct.unpack('>d',bits.to_bytes(8,'big'))[0]
def floor_positive(q):
 lo=0;hi=0x7fefffffffffffff
 while lo<hi:
  mid=(lo+hi+1)//2
  if F(float_at(mid))<=q:lo=mid
  else:hi=mid-1
 v=F(float_at(lo));assert v<=q
 assert lo==0x7fefffffffffffff or F(float_at(lo+1))>q
 return v
errs=[[c/d-floor_positive(c/d) for d in D] for c in costs]
loss=sum(max(row) for row in errs)
assert loss==F(7276171,351280770934898688)
assert sum(e>0 for row in errs for e in row)==306
# Compare greedy local-hull resource LP against independent exact vertex enumeration,
# and independently check its Lagrangian certificate. No native source is optimized.
rng=random.Random(1406);nchecks=0
for case in range(100):
 ds=[sorted(set(rng.randrange(1,9) for _ in range(3))) for _ in range(3)]
 cs=[F(rng.randrange(1,12)) for _ in ds]
 B=F(rng.randrange(sum(x[0] for x in ds),sum(x[-1] for x in ds)+1))
 vertices=[]
 for choice in product(*ds):
  if sum(choice)<=B:vertices.append(sum(c/d for c,d in zip(cs,choice)))
 for r in range(3):
  other=[i for i in range(3) if i!=r]
  for fixed in product(*(ds[i] for i in other)):
   target=B-sum(fixed)
   for a,b in combinations(ds[r],2):
    if a<=target<=b:
     t=(target-a)/(b-a);vertices.append(sum(cs[i]/d for i,d in zip(other,fixed))+cs[r]*((1-t)/a+t/b))
 assert vertices
 exact=min(vertices)
 rem=B-sum(d[0] for d in ds);val=sum(c/d[0] for c,d in zip(cs,ds));threshold=F(0)
 segments=sorted([(c/(a*b),F(b-a)) for c,d in zip(cs,ds) for a,b in zip(d,d[1:])],reverse=True)
 for savings,width in segments:
  if rem==0:threshold=savings;break
  used=min(rem,width);rem-=used;val-=used*savings;threshold=savings if rem==0 else F(0)
  if rem==0:break
 if rem>0:threshold=F(0)
 assert val==exact,(case,ds,cs,B,val,exact)
 cert=-threshold*B+sum(min(c/d+threshold*d for d in choices) for c,choices in zip(cs,ds))
 assert cert==val,(case,cert,val)
 nchecks+=1
# Reconstruct the six-atom fiber and costs independently.
atoms=[(F(0),{1,4},F(1,6)),(F(0),{1,5},F(1,12)),(F(1,4),{4,5},F(1,3)),(F(1),{2,3},F(1,12)),(F(1),{2,5},F(1,6)),(F(1),{3,5},F(1,6))]
assert sum(p for s,T,p in atoms)==1
assert sum(s*p for s,T,p in atoms)==F(1,2)
assert [sum(p for s,T,p in atoms if i in T) for i in range(1,6)]==list(map(F,[F(1,4),F(1,4),F(1,4),F(1,2),F(3,4)]))
assert [sum(s*p for s,T,p in atoms if i in T) for i in range(1,6)]==[F(0),F(1,4),F(1,4),F(1,12),F(5,12)]
assert sum(s*s*p for s,T,p in atoms)==F(7,16)
assert sum(p/(1+s) for s,T,p in atoms)==F(29,40)
print(json.dumps({'manifest_files_verified':len(m['files']),'input_authorities_verified':sum('file' in e for e in json.loads((P/'input-manifest.json').read_text())),'exact_export_loss':str(loss),'independent_resource_LP_vertex_and_dual_checks':nchecks,'attaining_law_verified':True},indent=2))
