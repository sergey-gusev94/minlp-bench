from pathlib import Path
from fractions import Fraction as F
from itertools import product,combinations
import hashlib,json,struct,subprocess,random
P=Path(__file__).resolve().parents[2];O=Path(__file__).resolve().parent
M=json.loads((P/'FINAL-CONTENT.json').read_text()); manifest_hash=hashlib.sha256((P/'FINAL-CONTENT.json').read_bytes()).hexdigest()
assert manifest_hash=='34bc896b3f6948b4b236de8a96d217ea8cf0cb48faef7ccccfd36a3d0132cba1'
for ent in M['files']:
 data=(P/ent['path']).read_bytes();assert len(data)==ent['bytes'] and hashlib.sha256(data).hexdigest()==ent['sha256']
ims=json.loads((P/'input-manifest.json').read_text())
for ent in ims:
 if 'file' not in ent:continue
 data=(P/ent['file']).read_bytes();assert len(data)==ent['bytes'] and hashlib.sha256(data).hexdigest()==ent['sha256']
 auth=ent['authority']
 if '@' in auth:
  repo,rest=auth.split('@');commit,path=rest.split(':',1)
  assert subprocess.check_output(['git','-C',repo,'show',commit+':'+path])==data
 else:assert Path(auth).read_bytes()==data
# Parse objective tokens independently by section delimiters, then binary64-lattice floor.
lines=(P/'inputs/stockcycle.nl').read_text().splitlines();start=lines.index('O0 0');end=next(i for i in range(start,len(lines)) if lines[i].startswith('k'))
ops=lines[start+3:end];assert lines[start+1:start+3]==['o54','48'] and len(ops)==144
cost=[]
for i in range(48):
 assert ops[3*i]=='o3' and ops[3*i+2]=='v'+str(i)
 cost.append(F(float(ops[3*i+1][1:])))
def val(bits):return F(struct.unpack('>d',struct.pack('>Q',bits))[0])
def floor_lattice(q):
 lo=0;hi=0x7fefffffffffffff
 while lo<hi:
  mid=(lo+hi+1)//2
  if val(mid)<=q:lo=mid
  else:hi=mid-1
 return val(lo)
Ds=[3,6,9,12,18,36,52,78,156];loss=F(0);inexact=0
for c in cost:
 errors=[]
 for d in Ds:
  q=c/d;f=floor_lattice(q);errors.append(q-f);inexact+=f!=q
 loss+=max(errors)
assert loss==F(7276171,351280770934898688) and inexact==306
# Full product-simplex+single-budget vertex enumeration, independent greedy comparator.
def vertices_min(ds,cs,B):
 vals=[];n=len(ds)
 for idx in product(*(range(len(d)) for d in ds)):
  resource=sum(ds[j][idx[j]] for j in range(n))
  if resource<=B:vals.append(sum(cs[j]/ds[j][idx[j]] for j in range(n)))
 for r in range(n):
  oth=[j for j in range(n) if j!=r]
  for idx in product(*(range(len(ds[j])) for j in oth)):
   rest=sum(ds[j][i] for j,i in zip(oth,idx));costrest=sum(cs[j]/ds[j][i] for j,i in zip(oth,idx))
   for a,b in combinations(ds[r],2):
    if a==b:continue
    theta=(B-rest-a)/(b-a)
    if 0<=theta<=1:vals.append(costrest+(1-theta)*cs[r]/a+theta*cs[r]/b)
 return min(vals) if vals else None

def sweep(ds,cs,B):
 used=sum(min(d) for d in ds)
 if used>B:return None,None
 cost0=sum(c/min(d) for d,c in zip(ds,cs));segs=[]
 for d,c in zip(ds,cs):
  sd=sorted(set(d))
  for a,b in zip(sd,sd[1:]):segs.append((c/(a*b),b-a))
 segs.sort(reverse=True);remain=B-used;value=cost0;lam=F(0)
 for saving,length in segs:
  qty=min(remain,length);value-=saving*qty;remain-=qty
  if qty<length:lam=saving;break
 if remain>0:lam=F(0)
 cert=-lam*B+sum(min(c/d+lam*d for d in dd) for c,dd in zip(cs,ds))
 assert cert==value
 return value,cert
R=random.Random(702);sweeps=0
for n in range(1,5):
 for t in range(35):
  ds=[list(map(F,[R.randrange(1,5),R.randrange(5,10),R.randrange(10,15)])) for _ in range(n)]
  cs=[F(R.randrange(0,10)) for _ in range(n)];B=F(R.randrange(n,15*n+2))
  exact=vertices_min(ds,cs,B);fast,_=sweep(ds,cs,B);assert fast==exact,(ds,cs,B,fast,exact);sweeps+=1
# Reconstruct retained six-atom witness and costs.
atoms=[(F(0),(0,3),F(1,6)),(F(0),(0,4),F(1,12)),(F(1,4),(3,4),F(1,3)),(F(1),(1,2),F(1,12)),(F(1),(1,4),F(1,6)),(F(1),(2,4),F(1,6))]
assert sum(a for s,T,a in atoms)==1
q=[sum(a for s,T,a in atoms if i in T) for i in range(5)];v=[sum(a*s for s,T,a in atoms if i in T) for i in range(5)]
assert q==list(map(F,[F(1,4),F(1,4),F(1,4),F(1,2),F(3,4)])) and v==list(map(F,[0,F(1,4),F(1,4),F(1,12),F(5,12)]))
assert sum(a*s*s for s,T,a in atoms)==F(7,16) and sum(a/(1+s) for s,T,a in atoms)==F(29,40)
result={'manifest_sha256':manifest_hash,'all_51_content_files_verified':len(M['files']),'copied_inputs_verified_against_original_authorities':len([x for x in ims if 'file' in x]),'binary64_floor_loss':str(loss),'inexact_coefficients':inexact,'independent_small_sweep_dual_vertex_comparisons':sweeps,'witness_moments_and_costs':True}
(O/'checks.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
