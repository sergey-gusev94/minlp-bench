from pathlib import Path
from fractions import Fraction as F
import hashlib,json,subprocess,itertools,os,random,time
R=Path('/home/sgusev/repo/discopt-dev');D=Path('/home/sgusev/work/minlp-theory-speed-20261030/native-pilots/discopt-im02');B=D/'reviews/b';T=Path('/home/sgusev/work/minlp-theory-speed-20261030/theory/onehot-transport-monge')
def require(p,msg):
 if not p:raise ValueError(msg)
manifest=json.loads((D/'manifest.json').read_text())
for r in manifest['files']:
 b=(D/r['path']).read_bytes();require(len(b)==r['bytes'] and hashlib.sha256(b).hexdigest()==r['sha256'],'pilot hash '+r['path'])
base='8740242d1688072bd9b444cc106a5b2370ccad86';head=subprocess.check_output(['git','-C',str(R),'rev-parse','HEAD'],text=True).strip();require(head=='90d0dd45e64262ca1977cc7a8eaf3004b34b5200','head')
for r in json.loads((T/'content-manifest.json').read_text())['files']:
 b=(T/r['path']).read_bytes();require(hashlib.sha256(b).hexdigest()==r['sha256'] and len(b)==r['bytes'],'theory hash '+r['path'])
for r in json.loads((D/'freeze.json').read_text())['feature_files']:
 require(hashlib.sha256((R/r['path']).read_bytes()).hexdigest()==r['sha256'],'source hash '+r['path'])
raw=json.loads((T/'inputs/corpus/crossdock_15x7/source.json').read_text());loaded=json.loads((D/'results/loaded-source.json').read_text())
objective={tuple(m):F(v) for m,v in raw['objective']};require(objective=={tuple(m):F(v) for m,v in loaded['objective']},'loaded objective')
require(raw['domains']==loaded['domains'],'domains')
rows=[]
for row,lr in zip(raw['rows'],loaded['rows']):
 p={tuple(m):F(v) for m,v in row['polynomial']};rhs=-p.pop((),F(0));a={mon[0]:q for mon,q in p.items()};sense=row['sense']
 if sense=='>=':a,rhs={i:-q for i,q in a.items()},-rhs
 require([sense,[[i,str(v)] for i,v in sorted(a.items())],str(rhs)]==lr,'loaded row');rows.append((sense,a,rhs))
require(len(raw['rows'])==len(loaded['rows'])==44,'rows')
groups=[tuple(sorted(a)) for sense,a,rhs in rows if sense=='==' and rhs==1 and len(a)==7 and set(a.values())=={1}]
require(len(groups)==30 and set().union(*map(set,groups))==set(range(210)),'groups')
owner={v:g for g,G in enumerate(groups) for v in G};blocks={}
for (i,j),q in objective.items():
 g,h=owner[i],owner[j]
 if g>h:g,h,i,j=h,g,j,i
 blocks.setdefault((g,h),{})[i,j]=q
floor=F(0);edges=[]
for (g,h),table in blocks.items():
 G,H=groups[g],groups[h];m=table[G[0],H[0]];w=table[G[0],H[1]]-m
 require(w>0 and len(table)==49 and all(table[i,j]==m+w*abs(a-b) for a,i in enumerate(G) for b,j in enumerate(H)),'actual full table')
 floor+=m;edges.append((w,g,h))
require(floor==12992 and len(edges)==57,'block floor')
occupied=[]
for side in range(2):
 weights=None
 for label in range(7):
  sense,a,cap=rows[30+side*7+label];part=groups[side*15:(side+1)*15]
  require(sense=='<=' and cap==302 and set(a)=={g[label] for g in part},'capacity ownership')
  v=[a[g[label]] for g in part];require(all(q>0 for q in v),'capacity signs')
  require(weights is None or weights==v,'capacity label independence');weights=v
 occupied.append((sum(weights)+301)//302)
require(occupied==[6,6],'occupancy')
# Independent threshold graph connectivity checks establish the bottleneck
# directly, avoiding the author's Kruskal implementation.
def connected(threshold):
 seen={0};todo=[0]
 while todo:
  v=todo.pop()
  for w,g,h in edges:
   if w>=threshold and v in (g,h):
    z=h if v==g else g
    if z not in seen:seen.add(z);todo.append(z)
 return len(seen)==30
lambda_=max(w for w,_,_ in edges if connected(w));require(lambda_==20 and floor+lambda_*5==13092,'integer floor')
import discopt.modeling as dm
from discopt._relax.onehot_floor import _floor,_Budget,_source,add_floor
from discopt._relax.spatial_producer import build_spatial_kernel_spec
# Exhaustive independent small original integer checks, capacity families,
# positive/negative block offsets, and arbitrary coordinate permutations.
rng=random.Random(741);cases=points=0
for trial in range(40):
 n=3 if trial%2 else 4;k=3
 perm=list(range(n*k));rng.shuffle(perm);G=[tuple(perm[g*k:(g+1)*k]) for g in range(n)]
 obj={};ws={};ms={}
 for g in range(n):
  for h in range(g+1,n):
   w=rng.randint(1,7);m=rng.choice([-20,-12,1,6]);ws[g,h]=w;ms[g,h]=m
   for a,i in enumerate(G[g]):
    for b,j in enumerate(G[h]):obj[tuple(sorted((i,j)))]=F(m+w*abs(a-b))
 weights=[rng.randint(1,3) for _ in range(n)];cap=max(max(weights),sum(weights)//2)
 rowdata=[('<=',{G[g][label]:F(weights[g]) for g in range(n)},F(cap)) for label in range(k)]
 low,integer=_floor(obj,rowdata,G,_Budget(None));feasible=0
 for labels in itertools.product(range(k),repeat=n):
  if all(sum(weights[g] for g in range(n) if labels[g]==label)<=cap for label in range(k)):
   feasible+=1;value=sum(ms[g,h]+ws[g,h]*abs(labels[g]-labels[h]) for g,h in ws)
   require(integer<=value,'false small floor');points+=1
 require(feasible>0,'small test empty');cases+=1
# Actual native carrier and stored-row independence on the admitted source.
m=dm.from_nl(str(T/'inputs/corpus/crossdock_15x7/crossdock_15x7.nl'));os.environ['DISCOPT_ONEHOT_TRANSPORT_FLOOR']='0';spec=build_spatial_kernel_spec(m);out=add_floor(m,spec)
require(out is not spec and out['meta_onehot_floor']==13092,'target native')
start=int(out['fixed_row_ptr'][-2]);cols=out['fixed_cols'][start:];co=out['fixed_coeffs'][start:]
require(float(out['fixed_rhs'][-1])==-13092 and all(co==-spec['c'][cols]),'stored native row')
require(len(cols)==2793 and len(out['fixed_rhs'])==len(spec['fixed_rhs'])+1,'native sizes')
# Source mutation stays a mathematically valid line table; only binary64
# aggregation prevents exact native coefficient identity.
z=dm.Model('aggregate');x=[[z.integer(f'v{g}_{a}',lb=0,ub=1) for a in range(3)] for g in range(3)]
for group in x:z.subject_to(sum(group)==1)
z.minimize(sum((2**53)*x[g][a]*x[h][b]+(1+abs(a-b))*x[g][a]*x[h][b] for g in range(3) for h in range(g+1,3) for a in range(3) for b in range(3)))
ob,rs,gs=_source(z,_Budget(None));bc,fc=_floor(ob,rs,gs,_Budget(None));require(bc==3*(2**53+1),'valid aggregate line table')
ns=build_spatial_kernel_spec(z);require(ns is not None and add_floor(z,ns) is ns,'aggregate must refuse at actual native boundary')
result={'head':head,'pilot_manifest_sha256':hashlib.sha256((D/'manifest.json').read_bytes()).hexdigest(),'pilot_files':len(manifest['files']),'theory_files':188,'original_full_source_match':True,'independent_fractional_floor':str(floor),'independent_tree_bottleneck':str(lambda_),'independent_integer_floor':'13092','small_models':cases,'small_original_feasible_labelings':points,'native_row_nonzeros':len(cols),'native_aggregate_line_table_refusal':True}
(B/'independent-final-results.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
