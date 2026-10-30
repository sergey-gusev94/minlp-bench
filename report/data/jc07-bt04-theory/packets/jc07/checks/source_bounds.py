"""Exact concave box-slice checks on the authentic source, all ten rows."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
import json
R=Path(__file__).resolve().parents[1]
models=json.load(open(R/'source/default-read-models.json'));src=next(e for e in models if e['name']=='ex2_1_8');ob=json.load(open(R/'source/discopt-observation.json'))
obj={tuple(k):F(v) for k,v in src['objective_min']};up=list(map(F,ob['box']['ub']));lo=list(map(F,ob['box']['lb']))
def exact_row_min(ids,B,caps):
 best=None;count=0
 for j in ids:
  rest=[i for i in ids if i!=j]
  for bits in product((0,1),repeat=len(rest)):
   pt={i:caps[i]*b for i,b in zip(rest,bits)};pt[j]=B-sum(pt.values())
   if not 0<=pt[j]<=caps[j]:continue
   q=sum(obj.get((i,),F(0))*pt[i]+obj.get((i,i),F(0))*pt[i]**2 for i in ids);count+=1
   if best is None or q<best[0]:best=(q,pt)
 return best,count
out=[]
for ri,row in enumerate(src['rows']):
 rp={tuple(k):F(v) for k,v in row['polynomial']};ids=[k[0] for k in rp if k];assert all(rp[(i,)]==1 for i in ids)
 assert row['sense']=='==' and all(obj.get((i,i),F(0))<0 for i in ids)
 B=-rp[()];rawcaps={i:F(src['variables'][i]['bounds'][1]) for i in ids};caps={i:up[i] for i in ids}
 (rv,rpt),rc=exact_row_min(ids,B,rawcaps);(v,pt),count=exact_row_min(ids,B,caps)
 # Uniform cap profiles among all row variables suffice regardless of center choice.
 default_types={str(j):len({caps[i] for i in ids if i!=j}) for j in ids}
 out.append({'row':ri,'ids':ids,'total':str(B),'raw_support':str(rv),'tight_support':str(v),'attainer':{str(k):str(v) for k,v in pt.items()},'vertices_checked':count,'types_after_default_fbbt_by_center':default_types})
rawsum=sum(F(r['raw_support']) for r in out[:6]);tight=sum(F(r['tight_support']) for r in out[:6]);columns=sum(F(r['tight_support']) for r in out[6:])
res={'rows':out,'complete_objective_raw_row_partition_lower':str(rawsum),'complete_objective_fbbt_row_partition_lower':str(tight),'complete_objective_fbbt_column_partition_lower':str(columns),'observed_baseline_lp':ob['lp_value'],'note':'Each partition uses each objective monomial exactly once. Row and column partition lower bounds may be maximized, not added. Complete objective lower bounds valid despite omitted orthogonal equalities. No original attainer asserted.'}
(R/'checks/source-bounds.json').write_text(json.dumps(res,indent=2)+'\n');print(json.dumps(res,indent=2))
