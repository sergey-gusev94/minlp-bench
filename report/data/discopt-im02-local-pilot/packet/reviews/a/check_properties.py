"""Independent finite validity and permutation checks on small admitted models."""
import itertools,random,os,json,sys
from pathlib import Path
from fractions import Fraction as F
import discopt.modeling as dm
from discopt._relax.onehot_floor import _Budget,_source,_floor,_Refuse,add_floor
from discopt._relax.spatial_producer import build_spatial_kernel_spec
HERE=Path(__file__).resolve().parent
rng=random.Random(902)
checked=0;admitted=0;native_cases=[]
for nlabels in (2,3,4):
 for groups in (2,3,4):
  for trial in range(6):
   keys=list(itertools.product(range(groups),range(nlabels)));rng.shuffle(keys)
   m=dm.Model('independent-'+str(trial));x={k:m.integer('var'+str(j),lb=0,ub=1) for j,k in enumerate(keys)}
   for g in rng.sample(range(groups),groups):m.subject_to(sum(x[g,a] for a in range(nlabels))==1)
   cap=rng.choice(range(1,groups+1))
   for a in rng.sample(range(nlabels),nlabels):m.subject_to(sum(x[g,a] for g in range(groups))<=cap)
   edges=[]
   for g in range(groups):
    for h in range(g+1,groups):
     # Include a spanning path and independently optional other edges.
     if h==g+1 or rng.random()<.4:edges.append((g,h,rng.randrange(1,5),rng.choice((-10,10))))
   m.minimize(sum((base+w*abs(a-b))*x[g,a]*x[h,b] for g,h,w,base in edges for a in range(nlabels) for b in range(nlabels)))
   try:o,rows,gg=_source(m,_Budget(None));base,floor=_floor(o,rows,gg,_Budget(None))
   except _Refuse:continue
   feasible=[labels for labels in itertools.product(range(nlabels),repeat=groups) if all(labels.count(a)<=cap for a in range(nlabels))]
   if not feasible:raise ValueError('infeasible family was admitted')
   values=[sum(b+w*abs(labels[g]-labels[h]) for g,h,w,b in edges) for labels in feasible]
   if floor>min(values):raise ValueError((nlabels,groups,edges,cap,floor,min(values)))
   checked+=len(values);admitted+=1
   if trial==0 and groups==3:
    os.environ['DISCOPT_ONEHOT_TRANSPORT_FLOOR']='0';s=build_spatial_kernel_spec(m)
    if s is None:raise ValueError('native decline for elementary test')
    out=add_floor(m,s)
    if out is s or F(out['meta_onehot_floor'])>min(values):raise ValueError('native publication')
    native_cases.append({'labels':nlabels,'floor':out['meta_onehot_floor'],'exact_min':min(values)})
result={'independent_admitted_sources':admitted,'all_original_feasible_labelings_checked':checked,'native_cases':native_cases,'authority':'finite supplements only; no unrestricted completeness or speed claim'}
(HERE/'properties.json').write_text(json.dumps(result,indent=2)+'\n');print(result)
