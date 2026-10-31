"""Exact bounded regression and original source replay. No solver imports."""
from pathlib import Path
from fractions import Fraction as F
import json,random,sys,types,importlib.util,hashlib
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'checks'));sys.path.insert(0,str(ROOT/'inputs/historical'))
features=types.ModuleType('features');features.__path__=[str(ROOT/'inputs')];sys.modules['features']=features
from features.onoff_star import certify,lower_bound,propose,verify
from research import block_arg,zero_or_saturated,point_interval
spec=importlib.util.spec_from_file_location('reference',ROOT/'inputs/onoff_star/test_kernel.py');mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
from exact_objective_only_nl_r1382 import parse
from source_star_saturation_r1393 import candidates

def require(v,msg):
 if not v:raise RuntimeError(msg)

def model(feeds=((1,0,0,1,1),),sink=(1,-6,0,3),d=0,offset=0,rows=()):return feeds,sink,d,offset,rows
# Zero price repairs an all-on miss; zero sink interval repairs negative stationarity.
repairs=[model(feeds=((1,0,0,2,1),),sink=(1,0,0,1)),model(sink=(1,2,0,2),d=-1),
         model(feeds=((1,-2,0,3,1),),sink=(2,-4,0,3))]
for p in repairs:
 require(propose(p)is None,'historical miss expected')
 cert=zero_or_saturated(p);require(cert is not None and verify(p,cert),'repair certificate')
 require(F(*cert[3])==mod.tiny_reference(p),'repair reference')
# All-active interval is complete for this point, including slack coupling requiring lambda=0.
require(point_interval(repairs[1],((1,1),(0,1)))==(F(2),None),'zero sink unbounded interval')
require(point_interval(repairs[1],((1,1),))is None,'incomplete point interval refusal')
# Main star duality gap: primal=-1/8, best dual=-1/4, not an infeasibility claim.
gap=model(feeds=((1,0,1,1,1),),sink=(1,-3,0,1))
require(mod.tiny_reference(gap)==F(-1,8),'nonzero primal dual gap primal')
require(lower_bound(gap,2)==F(-1,4),'nonzero primal dual gap floor')
# At lambda=2 both (0,0),(1,1) are feed minima, sink uniquely x=1/2;
# any lambda attaining a higher floor impossible via convex-hull witness x=y_feed=1/2.
# Linear curvature extension (the historical kernel refuses h=0).
for b in [(0,2,-3,4),(0,-2,3,4),(1,0,-2,1)]:
 for t in [F(-2),F(0),F(2)]:
  v,_=block_arg(b,t);h,c,f,U=map(F,b)
  require(v==min([F(0),f,f+h*U*U+(c+t)*U]+([f-(c+t)**2/(4*h)]if h and 0<=-(c+t)/(2*h)<=U else [])),'clipped minimum')
# Seeded tiny source-domain tests, no favorable-outcome selection.
rng=random.Random(1010);success=0;interval_checks=0
for j in range(120):
 feeds=tuple((rng.randint(1,3),rng.randint(-5,4),rng.randint(-2,4),rng.randint(1,3),rng.randint(1,2))for _ in range(1+j%2))
 sink=(rng.randint(1,3),rng.randint(-8,4),rng.randint(-2,4),rng.randint(1,4))
 p=model(feeds,sink,rng.randint(0,2),F(j%5,3)) # zero always feasible
 opt=mod.tiny_reference(p)
 for lam in [F(0),F(1,2),F(2),F(7)]:require(lower_bound(p,lam)<=opt,'floor direction')
 cert=zero_or_saturated(p)
 if cert is not None:
  success+=1;require(verify(p,cert)and F(*cert[3])==opt,'improved proposal independent exact optimum')
 # Check complete interval on a bounded grid; choose saturated all-active point if feasible.
 t=F(p[2])+sum((F(b[3])*b[4]for b in feeds),F(0))
 if t<=sink[3]:
  pt=tuple((F(b[3]),1)for b in feeds)+((t,1),);inter=point_interval(p,pt)
  for lam in map(F,range(15)):
   inside=inter is not None and inter[0]<=lam and (inter[1]is None or lam<=inter[1])
   try:c=certify(p,lam,pt);accepted=verify(p,c)
   except ValueError:accepted=False
   require(inside==accepted,'point multiplier interval completeness on grid');interval_checks+=1
# Full original source witness, all six original variables and four rows.
path=ROOT/'inputs/st_miqp4.nl';roots,dom,meta,cc=candidates(path)
require(len(cc)==1,'one mapped star')
c=cc[0];p=(tuple(tuple(F(b[k])for k in ('h','c','f','U','a'))for b in c['model']['feeds']),tuple(F(c['model']['sink'][k])for k in ('h','c','f','U')),F(c['model']['d']),F(c['objective_offset']),())
cert=zero_or_saturated(p);require(verify(p,cert),'mapped kernel cert')
pt={i:F(*pair[0])for i,pair in zip(c['block_variables'],cert[2])};pt.update({i:F(pair[1])for i,pair in zip(c['selectors'],cert[2])})
require(set(pt)==set(dom),'every original coordinate')
for i,(kind,l,u)in dom.items():require(l<=pt[i]<=u and (kind!='binary'or pt[i]in(0,1)),'original domain')
values={}
for row in roots:
 v=sum((F(a)*__import__('math').prod(pt[i]for i in mon)for mon,a in row['terms']),F(0));values[str(row['row'])]=str(v)
 if row['row']>=0:
  rhs=F(row['rhs']);require(v<=rhs if row['sense']=='<='else v>=rhs if row['sense']=='>='else v==rhs,'original row')
require(F(values['-1'])==F(*cert[3])==F(-4574),'complete original objective')
require(mod.tiny_reference(p)==-4574,'full independent 3-block reference')
result={'prior_test_additions':'3 repaired misses; linear-block endpoint cases; genuine main-star duality gap; 120 seeded exact active-face models; original st_miqp4 replay','seed':1010,'random_models':120,'floor_comparisons':480,'improved_certifications':success,'interval_grid_checks':interval_checks,'source':meta,'source_point':{str(k):str(v)for k,v in sorted(pt.items())},'original_row_and_objective_values':values,'multiplier':str(F(*cert[1])),'floor':str(F(*cert[3])),'block_count':3,'dual_gap_fixture':{'primal':'-1/8','dual_max':'-1/4'},'status':'PASS'}
(ROOT/'evidence/math-results.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
