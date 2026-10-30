"""Reviewer B bounded exact tests. Standard library only; writes here only."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json,random,hashlib,traceback
HERE=Path(__file__).resolve().parent
CAND=HERE.parent.parent
ns={'__file__':str(HERE/'sandbox/check.py')}
# Load only fresh author fixture definitions; never execute its writer/main fixtures.
text=(HERE/'sandbox/check.py').read_text().split('# Hand cases:')[0]
exec(compile(text,'sandbox/check.py definitions','exec'),ns)
checks=0; stats={'instances':0,'cut_comparisons':0,'threshold_roundings':0,'integer_core_tests':0}
def ck(v,label):
 global checks
 checks+=1
 if not v:raise AssertionError(label)
def fixture(n,a,d,edges,w,s0,s1,r,v,c,orders,binary=()):
 stats['instances']+=1
 masks=[sum(bit<<i for i,bit in enumerate(bits)) for bits in product((0,1),repeat=n) if all(bits[i]<=bits[j] for i,j in orders)]
 def energy(mask):return sum(a[i]+d[i] for i in range(n) if mask>>i&1)-sum(b for i,j,b in edges if mask>>i&1 and mask>>j&1)
 def weight(mask):return sum(w[i] for i in range(n) if mask>>i&1)
 data={m:(energy(m),weight(m)) for m in masks}
 def oracle(lam):
  vals={m:f-lam*t for m,(f,t) in data.items()};best=min(vals.values());u=0
  for m,y in vals.items():
   if y==best:u|=m
  ck(u in masks and vals[u]==best,'maximal union')
  return u
 low,high=sorted((2*s0,2*(s0+s1)))
 A=oracle(low);B=oracle(high);patterns={A,B};calls=2
 pending=[] if A==B else [(low,A,high,B)]
 while pending:
  lo,A,hi,B=pending.pop();fa,wa=data[A];fb,wb=data[B]
  ck(A&B==A and wb>wa,'positive block weight')
  g=(fb-fa)/(wb-wa);ck(lo<g<=hi,'chord bracket')
  T=oracle(g);calls+=1;patterns.add(T)
  ck(A&T==A and T&B==T,'nested chord')
  if T!=B:
   ck(T!=A,'strict intermediate')
   pending.extend([(lo,A,g,T),(g,T,hi,B)])
 p=sum(x>0 for x in w)
 ck(len(patterns)<=p+1,'p+1 patterns')
 if A!=B:ck(calls<=2*p+1,'2p+1 calls')
 params={low,high,(low+high)/2}
 for fa,wa in data.values():
  for fb,wb in data.values():
   if wa!=wb:
    g=(fb-fa)/(wb-wa)
    if low<=g<=high:params.add(g)
 for lam in params:
  ck(min(data[m][0]-lam*data[m][1] for m in patterns)==min(f-lam*t for f,t in data.values()),'full envelope')
 for lam in sorted(params)[:3]+[high]:
  S=ns['cut']([x+y for x,y in zip(a,d)],edges,w,lam,orders)
  mask=sum(1<<i for i in S);ck(mask==oracle(lam),'author maxflow vs exact independent minimizers');stats['cut_comparisons']+=1
  # Check penalty excludes every forbidden pattern, including self/duplicate/cyclic orders.
  C=sum(abs(a[i]+d[i]-lam*w[i]) for i in range(n))+sum(b for _,_,b in edges)
  for bits in product((0,1),repeat=n):
   mask=sum(x<<i for i,x in enumerate(bits));bad=sum(bits[i]>bits[j] for i,j in orders)
   if bad:ck(energy(mask)-lam*weight(mask)+(C+1)*bad>0,'finite penalty strict')
 def scalar(m,integer=False):
  f,t=data[m];bb=v-2*s1*t;cc=c+f-2*s0*t
  if integer:
   candidates=list(map(F,range(-2,4)))
  else:
   candidates=[F(0),F(1)]
   if r>0 and 0<=-bb/(2*r)<=1:candidates.append(-bb/(2*r))
  return min(r*x*x+bb*x+cc for x in candidates)
 ck(min(scalar(m) for m in patterns)==min(scalar(m) for m in masks),'commuted scalar min')
 if r<=0:
  ends=[r*x*x+v*x+c+min(f-2*(s0+s1*x)*t for f,t in data.values()) for x in [F(0),F(1)]]
  ck(min(ends)==min(scalar(m) for m in masks),'concave endpoint shortcut')
 # Nearest integer scalar claim over a nonunit original core interval.
 for m,(f,t) in data.items():
  bb=v-2*s1*t;cc=c+f-2*s0*t;xs=[F(-2),F(3)]
  if r>0:
   z=-bb/(2*r);floor=z.numerator//z.denominator
   xs += [F(max(-2,min(3,k))) for k in [floor,floor+1]]
  ck(min(r*x*x+bb*x+cc for x in xs)==scalar(m,True),'integer nearest candidates');stats['integer_core_tests']+=1
 # Exact common-threshold expectation for mixed leaves and orders.
 z=[F(randomizer.randrange(5),4) if i not in binary else F(randomizer.randrange(2)) for i in range(n)]
 if all(z[i]<=z[j] for i,j in orders):
  x=F(2,5)
  def orig(z):return r*x*x+v*x+c+sum(a[i]*z[i]+d[i]*z[i]**2 for i in range(n))-sum(b*z[i]*z[j] for i,j,b in edges)-2*(s0+s1*x)*sum(w[i]*z[i] for i in range(n))
  ticks=sorted({F(0),F(1),*z});ev=F(0)
  for lo,hi in zip(ticks,ticks[1:]):
   u=(lo+hi)/2;zz=[F(t>=u) for t in z]
   ck(all(zz[i]<=zz[j] for i,j in orders),'round preserves orders')
   ck(all(zz[i]==z[i] for i in binary),'round preserves binary')
   ev+=(hi-lo)*orig(zz)
  ck(ev<=orig(z),'mixed leaf threshold domination');stats['threshold_roundings']+=1
randomizer=random.Random(99271030)
try:
 for k in range(210):
  n=randomizer.randrange(0,6);q=lambda:F(randomizer.randrange(-9,10),randomizer.randrange(1,8))
  binary=[i for i in range(n) if randomizer.randrange(2)]
  orders=[(i,j) for i in range(n) for j in range(n) if randomizer.randrange(8)==0]
  if orders and k%3==0:orders+=orders[:1]
  fixture(n,[q() for _ in range(n)],[q() if i in binary else -abs(q()) for i in range(n)],[(i,j,abs(q())) for i in range(n) for j in range(i+1,n) if randomizer.randrange(2)],[abs(q()) if randomizer.randrange(2) else F(0) for i in range(n)],q(),q(),q(),q(),q(),orders,binary)
 # Force every distinct modular switch and a zero-weight vertex coupled to a switch.
 fixture(6,list(map(F,[1,2,3,4,5,6])),[F(0)]*6,[],[F(1)]*6,F(0),F(4),F(3),F(-1),F(0),[])
 # Carrier direction test for either row side and nonunit signed coefficients.
 for beta,a in product([F(-3,2),F(5,3)],[F(-7,3),F(11,2)]):
  for P in [F(-4,3),F(9,2)]:
   for y in [F(-2),F(0),F(5)]:
    t=(y-P)/a;s=F(-2) if beta/a>0 else F(5)
    ck(beta*t>=beta/a*(s-P),'carrier floor for signed nonunit coefficients')
 # Literal source endpoint certificate reconstructed from the original text by manual transcription.
 a=list(map(F,['-1.5','-1','-1','-2','-1','-2.5'])); b=list(map(F,['10.5','-3.95','3','5','1.5','-1.5']))
 vals=[sum(aa*x*x+bb*x for aa,bb,x in zip(a,b,point)) for point in product([F(0),F(99)],repeat=6)]
 ck(min(vals)==F(-1735371,20),'independent 64-endpoint source optimum')
 ck(sum([99]*6)==594 and 594<=10**10,'sole original row redundant')
 for f in ['check-results.json','source-check-results.json']:
  ck((HERE/'sandbox'/f).read_bytes()==(CAND/f).read_bytes(),'author replay identical '+f)
 result={'status':'PASS','assertions':checks,**stats,'author_fixture_checks_during_independent_calls':ns['checks'],'author_cut_queries_during_independent_calls':ns['queries'],'limitations':'Finite exact evidence only. Proof review supplies arbitrary-size conclusions. No native imports/builds/runs or timing claims.'}
except Exception:
 result={'status':'FAIL','assertions_before_failure':checks,**stats,'traceback':traceback.format_exc()}
(HERE/'independent-results.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
if result['status']!='PASS':raise SystemExit(1)
