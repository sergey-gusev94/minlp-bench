import math,random,time,json
from itertools import permutations,combinations
from fractions import Fraction as Q
from pathlib import Path
import discopt.modeling as dm
from discopt.solvers.matching_certificate import prove,_Budget,_matching,solve
rng=random.Random(611398);report={}
# Full original 4x4 Boolean masks; no feature grid, seed, bounds, or matching routine.
perms=list(permutations(range(4)))
supports=[sum(1<<(4*i+p[i]) for i in range(4)) for p in perms]
signs=[-1 if sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))%2 else 1 for p in perms]
panels=[]
for K in [3,4,6,7,8,9]:
 panel=[]
 for k in range(K+1):
  for positions in combinations(range(16),k):
   bits=sum(1<<i for i in positions);active=[j for j,s in enumerate(supports) if s&bits==s];panel.append((bits,active))
 panels.append((K,panel))
whole=declined=0
for trial in range(18):
 K,panel=panels[trial%len(panels)];complement=rng.getrandbits(16);carrier=trial%2==0;maximize=trial%3==0
 weights=[Q(signs[j]*(2 if trial%4==0 else 1)) if trial%3==0 else Q(-1 if trial%3==1 else rng.randrange(-4,5)) for j in range(24)]
 # Every support must have a nonzero coefficient in the admitted homogeneous family.
 weights=[v if v else Q(1) for v in weights];offset=Q(trial-9,4)
 exact=min(offset+sum(weights[j] for j in active) for _,active in panel)
 m=dm.Model();creation=list(range(16));rng.shuffle(creation);x={i:m.binary('v'+str(k)) for k,i in enumerate(creation)}
 y={i:1-x[i] if complement>>i&1 else x[i] for i in range(16)}
 m.subject_to(-.5*sum(y.values())>=-.5*K)
 expr=float(offset)+sum(float(w)*math.prod(y[4*i+p[i]] for i in range(4)) for w,p in zip(weights,perms))
 if carrier:
  t=m.continuous('carrier',lb=-1000,ub=1000);m.subject_to(-2*t+expr<=0);obj=2*t
 else:obj=expr
 (m.maximize if maximize else m.minimize)(-obj if maximize else obj)
 a=prove(m,deadline=time.perf_counter()+10)
 if a is None:declined+=1;continue
 assert a[1]==exact,(trial,K,a[1],exact)
 flat=dict(zip((v.name for v in m._variables),a[2]));bits=sum(1<<i for i in range(16) if bool(flat[x[i].name])^bool(complement>>i&1))
 assert bits.bit_count()<=K
 attained=offset+sum(weights[j] for j,s in enumerate(supports) if s&bits==s)
 assert attained==exact
 whole+=1
report['whole_oracle_accepted']=whole;report['safe_search_declines']=declined
# Six-column matching oracle retains resources/parity and uses exhaustive permutations.
r=6;grid=[[1<<(r*i+j) for j in range(r)]for i in range(r)];matches=0
for trial in range(120):
 a=[[rng.randrange(2)for j in range(r)]for i in range(r)];rho=rng.sample(range(r),r);parity=rng.choice([None,0,1]);unary={grid[i][j]:{rng.randrange(2)}for i in range(r)for j in range(r)if rng.randrange(20)==0};res=[]
 for _ in range(2):
  mask=sum(c for row in grid for c in row if rng.randrange(3)==0);h=sum(c for row in grid for c in row if c&mask and rng.randrange(2));lo=rng.randrange(7);res.append((mask,h,lo,lo+rng.randrange(8)))
 def valid(p):
  values={grid[i][j]:a[rho[i]][p[j]]for i in range(r)for j in range(r)}
  return (parity is None or sum(p[i]>p[j]for i in range(r)for j in range(i+1,r))%2==parity) and all(values[c]in allowed for c,allowed in unary.items()) and all(lo<=sum(b^bool(h&c)for c,b in values.items()if mask&c)<=hi for mask,h,lo,hi in res)
 expected=any(valid(p)for p in permutations(range(r)));answer=_matching(a,grid,rho,parity,unary,res,_Budget(math.inf));assert (answer is not None)==expected and(answer is None or valid(answer));matches+=1
report['six_column_resource_parity_cases']=matches
Path('/home/sgusev/work/minlp-campaign/matching-certificate/discopt/reviewer-sol-oracles.json').write_text(json.dumps(report,indent=2)+'\n');print(report)
