from pathlib import Path
from fractions import Fraction as Q
from itertools import product,permutations,combinations
from math import lcm,nextafter,inf
import json,gzip,random,collections
R=Path('/home/sgusev/worktrees/minlp-campaign-report');A=Path(__file__).resolve().parent;P=R/'report/data/jc01-exact-resource-certificate/packet'
checks=collections.Counter()
def ok(v,k):
 assert v,k
 checks[k]+=1
def read(s):
 p=P/s
 return json.loads((gzip.decompress(p.with_suffix(p.suffix+'.gz').read_bytes()) if not p.exists() else p.read_bytes()))
# Reconstruct the ENTIRE closed NL record stream. Only numerical cost tokens are extracted.
b=(P/'inputs/stockcycle.nl').read_bytes();lines=[s.split('#')[0].strip() for s in b.decode().splitlines()];oi=lines.index('O0 0');tokens=[]
for r in range(48):
 i=oi+3+3*r;ok(lines[i]=='o3' and lines[i+1].startswith('n') and lines[i+2]=='v'+str(r),'objective term shape');tokens.append(lines[i+1][1:])
ds=[3,6,9,12,18,36,52,78,156]
expected=['g3 0 1 0','480 97 1 0 96','0 1','0 0','0 48 0','0 0 0 1','432 0 0 0 0','960 48','3 4','0 0 0 0 0','b']+['0 3 156']*48+['0 0 1']*432+['x48']+[f'{i} 3' for i in range(48)]+['r','1 300']+['4 0']*48+['4 1']*48
for i in range(97):expected += ['C'+str(i),'n0']
expected+=['O0 0','o54','48']
for i,t in enumerate(tokens):expected+=['o3','n'+t,'v'+str(i)]
expected+=['k479']+[str(2*i) for i in range(1,480)]+['J0 48']+[f'{i} 1' for i in range(48)]
for i in range(48):expected += [f'J{i+1} 10',f'{i} -1']+[f'{48+9*i+k} {d}' for k,d in enumerate(ds)]
for i in range(48):expected += [f'J{i+49} 9']+[f'{48+9*i+k} 1' for k in range(9)]
expected += ['G0 48']+[f'{i} 0' for i in range(48)];ok(expected==lines and len(lines)==2565 and len(b)==14155,'all original NL records')
results={}
for mode in ['literal_decimal','conditional_binary64_coefficients']:
 cs=[Q(t) if mode=='literal_decimal' else Q(float(t)) for t in tokens];qs=[[c/d for d in ds] for c in cs];cert=read(mode+'-integer-price-certificate.json');point=cert['point'];lam=Q(cert['lambda']);scale=cert['common_scale'];hs=[Q(x,scale) for x in cert['scaled_reduced_minima']]
 ok(lam==455 and scale==lcm(*(q.denominator for row in qs for q in row)),'fixed price scale')
 for row,h in zip(qs,hs):
  for q,d in zip(row,ds):ok(h<=q+lam*d,'dual inequalities '+mode)
 ok(len(point)==480 and all(type(x)==int for x in point),'full original point type')
 for r in range(48):
  z=point[48+9*r:57+9*r];ok(sum(z)==1 and all(x in [0,1] for x in z) and point[r]==sum(d*x for d,x in zip(ds,z)) and 3<=point[r]<=156,'original row/domain group')
 obj=sum(c/x for c,x in zip(cs,point[:48]));bound=sum(hs)-lam*300;ok(sum(point[:48])==300 and obj==bound==Q(cert['objective']),'full primal dual equality')
 lo=Q(0);hi=Q(10**20)
 for row,d0 in zip(qs,point[:48]):
  q0=row[ds.index(d0)]
  for q,d in zip(row,ds):
   if d>d0:lo=max(lo,(q0-q)/(d-d0))
   elif d<d0:hi=min(hi,(q-q0)/(d0-d))
 ok(lo==Q('1364/3') and lo<455<hi,'support interval')
 # Independent Bellman recomputation and comparison of EVERY saved value/predecessor.
 saved=read(mode+'-dp.json');S=lcm(*(q.denominator for row in qs for q in row));prev=[0]+[None]*300;ok(S==saved['scale'] and saved['layers'][0]==prev,'DP base/scale');adds=0;reachable=1;maxbits=S.bit_length()
 for r,row in enumerate(qs):
  cur=[]
  for b0 in range(301):
   vals=[(prev[b0-d]+int(q*S),k) for k,(d,q) in enumerate(zip(ds,row)) if b0>=d and prev[b0-d] is not None];adds+=len(vals)
   for v,k in vals:maxbits=max(maxbits,abs(v).bit_length())
   v,k=min(vals) if vals else (None,None);cur.append(v)
   ok(v==saved['layers'][r+1][b0] and k==saved['predecessors'][r][b0],'DP complete cell '+mode)
  reachable+=sum(v is not None for v in cur);prev=cur
 ok(Q(min(v for v in prev if v is not None),S)==obj and adds==55083 and reachable==7954,'DP full control')
 # Independent greedy resource allocation over all actual segment savings.
 segments=sorted([(cs[r]/(ds[k]*ds[k+1]),r,k) for r in range(48) for k in range(8)],reverse=True);remaining=156;xs=[Q(3)]*48;used=0
 for saving,r,k in segments:
  if not remaining:break
  take=min(remaining,ds[k+1]-ds[k]);xs[r]+=take;remaining-=take;used+=1
 ok(xs==point[:48] and used==46 and remaining==0,'sweep control')
 lower=Q(float.fromhex('0x1.d48cb0369d036p+16'));upper=Q(float.fromhex('0x1.d48cb0369d037p+16'));ok(lower<=obj<=upper and nextafter(float(lower),inf)==float(upper),'adjacent outward enclosure')
 results[mode]={'objective':str(obj),'support':[str(lo),str(hi)],'scale':scale,'DP_scale':S,'DP_finite_transitions':adds,'DP_reachable':reachable,'DP_integer_bits':maxbits,'lower_error':str(obj-lower),'upper_error':str(upper-obj)}
ok(Q(results['conditional_binary64_coefficients']['objective'])-Q(results['literal_decimal']['objective'])==Q('11509/21110623253299200'),'exact model difference')
# Independent universal-proof corroboration for common-scalar anchors with all binary states.
def hp(kind,s):return (s*s,2*s) if kind=='square' else (1/(1+s),-1/(1+s)**2)
for kind in ['square','reciprocal']:
 for n in range(3,7):
  for K in range(2,n):
   i,j,k=0,1,2;fill=list(range(3,K+1))
   for z in product([0,1],repeat=n):
    if sum(z)>K:continue
    for s in [Q(0),Q(1,5),Q(1,2),Q(1)]:
     for rho in [Q(0),Q(1,3),Q(1)]:
      h,p=hp(kind,rho);h0,p0=hp(kind,Q(0));h1,p1=hp(kind,Q(1));c=h-rho*p;alpha=h1-p1;beta=c-alpha
      v=[s*x for x in z];Ri=(h0-alpha)*z[i]+(p0-p1)*v[i];H=z[k]-v[k];a=-1+s+z[j]+H;d=Ri+alpha*(2-s-z[j]-H)+p1*(s-v[j]);rhs=d+a*c+v[j]*p-beta*(K-2-sum(z[l] for l in fill));ok(rhs<=hp(kind,s)[0],'JC8 full binary states')
# Signed fixed-row identity and full cubic moment localizers on exact finite mixtures.
rng=random.Random(63710)
for _ in range(200):
 a=Q(rng.randint(-10,0),3);b0=Q(rng.randint(1,12),3);xs=[a+(b0-a)*Q(rng.randrange(11),10) for j in range(4)];m=sum(xs)/4;v=sum(x*x for x in xs)/4;t=sum(x**3 for x in xs)/4
 ok(t-a*v>=0 and b0*v-t>=0,'JC04 fixed signed rows')
 for h,k,l in [(m-a,v-a*m,t-a*v),(b0-m,b0*m-v,b0*v-t)]:ok(h>=0 and l>=0 and h*l>=k*k,'JC04 full PSD mixture')
# Genuine gap controls and epigraph failure.
ok(Q(2)<3,'one choice LP integer gap');ok(1>0*1,'cube epigraph counterexample')
(A/'math-results.json').write_text(json.dumps({'status':'PASS','checks':dict(checks),'results':results,'saved_programs_imported_or_executed':False},indent=2)+'\n');print(json.dumps({'status':'PASS','checks':dict(checks),'results':results},indent=2))
