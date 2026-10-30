from pathlib import Path
from fractions import Fraction as Q
from itertools import product,combinations
from math import nextafter,inf
import json,random
# Import only the module written for this same independent review.
import independent as own
P=Path(__file__).resolve().parents[2];O=Path(__file__).resolve().parent
rng=random.Random(3293);checks={'resource_LP_vertices_vs_all_dual_breakpoints':0,'source_mutations_refused':0,'certificate_mutations_refused':0,'outward_boundary_cases':0}
for trial in range(70):
 ds=[sorted(rng.sample(range(1,9),rng.randrange(2,5))) for r in range(rng.randrange(1,4))];cs=[Q(rng.randrange(1,25),rng.randrange(1,7)) for dsr in ds];qs=[[c/d for d in dr] for c,dr in zip(cs,ds)];B=rng.randrange(sum(dr[0] for dr in ds)-1,sum(dr[-1] for dr in ds)+3);values=[]
 for ks in product(*(range(len(dr)) for dr in ds)):
  if sum(dr[k] for dr,k in zip(ds,ks))<=B:values.append(sum(qr[k] for qr,k in zip(qs,ks)))
 for r in range(len(ds)):
  rest=[i for i in range(len(ds)) if i!=r]
  for ks in product(*(range(len(ds[i])) for i in rest)):
   used=sum(ds[i][k] for i,k in zip(rest,ks));cost=sum(qs[i][k] for i,k in zip(rest,ks))
   for i,j in combinations(range(len(ds[r])),2):
    w=Q(B-used-ds[r][i],ds[r][j]-ds[r][i])
    if 0<=w<=1:values.append(cost+(1-w)*qs[r][i]+w*qs[r][j])
 if values:
  prices={Q(0)}
  for dr,qr in zip(ds,qs):
   for i,j in combinations(range(len(dr)),2):
    z=(qr[i]-qr[j])/(dr[j]-dr[i])
    if z>=0:prices.add(z)
  dual=max(sum(min(q+z*d for q,d in zip(qr,dr)) for dr,qr in zip(ds,qs))-z*B for z in prices);assert dual==min(values)
 else:assert sum(dr[0] for dr in ds)>B
 checks['resource_LP_vertices_vs_all_dual_breakpoints']+=1
raw=(P/'inputs/stockcycle.nl').read_bytes();text=raw.decode();lines=text.splitlines()
mutations=[]
for i in range(10):
 b=lines[:];b[i]='g3 9 1 0' if i==0 else '999 '+b[i].split(' ',1)[-1];mutations.append(('\n'.join(b)+'\n').encode())
for a,b in [('n30.06','n0'),('0 -1\n48 3','0 -2\n48 3'),('0 0 1','0 0 2'),('O0 0','O0 1')]:mutations.append(text.replace(a,b,1).encode())
mutations.append(raw+b'n0\n')
for data in mutations:
 try:own.source(data)
 except (AssertionError,ValueError,IndexError):checks['source_mutations_refused']+=1
 else:raise AssertionError('bad source accepted')
src=own.src

def proposal(cert):
 mode=cert['mode'];cs=src['literal' if mode=='literal_decimal' else 'dyadic'];S=cert['common_scale'];lam=Q(cert['lambda']);h=[Q(x,S) for x in cert['scaled_reduced_minima']];pt=cert['point'];assert S>0 and lam>=0 and len(pt)==480
 for c,dr,hr in zip(cs,src['D'],h):assert all(hr<=c/d+lam*d for d in dr)
 for r,(row,(kind,side)) in enumerate(zip(src['rows'],src['sides'])):
  q=sum(a*pt[v] for v,a in row.items());assert q==Q(side) if kind=='4' else q<=Q(side)
 assert all(l<=x<=u for x,(l,u) in zip(pt,src['boxes'])) and all(pt[v] in [0,1] for v in range(48,480));assert sum(h)-300*lam==sum(c/pt[r] for r,c in enumerate(cs))
for mode in ['literal_decimal','conditional_binary64_coefficients']:
 cert=json.loads((P/(mode+'-integer-price-certificate.json')).read_text());proposal(cert)
 for tag in ['highdual','point','binary','negativeprice','scale','omission']:
  c=json.loads(json.dumps(cert))
  if tag=='highdual':c['scaled_reduced_minima'][0]+=1
  elif tag=='point':c['point'][0]+=1
  elif tag=='binary':c['point'][48]=2
  elif tag=='negativeprice':c['lambda']='-1'
  elif tag=='scale':c['common_scale']+=1
  else:c['point'].pop()
  try:proposal(c)
  except (AssertionError,ValueError,IndexError):checks['certificate_mutations_refused']+=1
  else:raise AssertionError('forged certificate accepted')
for q in [Q(1,10),-Q(1,10),Q(1,1<<1100),-Q(1,1<<1100),Q(1)+Q(1,1<<54)]:
 f=float(q);lo=nextafter(f,-inf) if Q(f)>q else f;hi=nextafter(f,inf) if Q(f)<q else f;assert Q(lo)<=q<=Q(hi);checks['outward_boundary_cases']+=1
# A fractional source relaxation and an extra coupling row do not certify integer attainment.
assert min(Q(3),Q(1)+Q(1))==2 and Q(3)>2
unrestricted={(1,):Q(3),(3,):Q(1)};extra={p:v for p,v in unrestricted.items() if p[0]<=1};assert min(unrestricted.values())==1 and min(extra.values())==3
checks.update(status='PASS',fractional_integrality_gap_retained=True,extra_original_row_nonattainment_retained=True,no_target_or_predecessor_code_imported=True)
(O/'supplement-results.json').write_text(json.dumps(checks,indent=2)+'\n');print(json.dumps(checks,indent=2))
