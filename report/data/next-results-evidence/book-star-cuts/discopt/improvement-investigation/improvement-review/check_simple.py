"""Independent pure-rational scalar closure diagnostic. Never imports discopt."""
from pathlib import Path
from fractions import Fraction as Q
import importlib.util, json, hashlib

HERE=Path(__file__).resolve().parent
BASE=HERE.parent
CAP=BASE.parent/'release-87540072/diagnostic-points/nvs13-default.json'
SOURCE=BASE/'source/python/discopt/_relax/book_cuts.py'
spec=importlib.util.spec_from_file_location('frozen_pure_book',SOURCE)
b=importlib.util.module_from_spec(spec);spec.loader.exec_module(b)
record=json.loads(CAP.read_text());call=record['calls'][0];s=call['spec_and_options'];o=call['observations'][0]
assert o['id']==1 and o['status']=='optimal'
assert s['cut_rounds_root']==30 and s['n_orig']==5 and s['n_cols']==20
point=list(map(Q,o['x'][:s['n_cols']]))
squares={int(i):int(out) for kind,i,out,p in zip(s['term_kind'],s['term_i'],s['term_out'],s['term_p']) if kind==1 and p==2}
lo=list(map(Q,s['global_lo']));hi=list(map(Q,s['global_hi']))
ranges={i:(lo[i],hi[i]) for i in range(s['n_orig'])}
for i,j in squares.items():ranges[j]=(Q(0) if lo[i]<=0<=hi[i] else min(lo[i]**2,hi[i]**2),max(lo[i]**2,hi[i]**2))
res=[]
for i,out in squares.items():
 t=point[i];raw={out:Q(1),i:-2*t,-1:t*t}
 value=point[out]-t*t
 r=b._export(raw,point,ranges,set(squares.values())) if value<0 else None
 row={'original':i,'square':out,'exact_scalar_residual':str(value),'residual_float':float(value),'exported':r is not None}
 if r is not None:
  cols,coefs,rhs=r
  activity=1+sum(abs(Q(a)*point[k]) for k,a in zip(cols,coefs))
  reserve=sum(Q(a)*point[k] for k,a in zip(cols,coefs))-Q(rhs)
  row.update(cols=cols,coeffs=coefs,rhs=rhs,relative_reserve=str(reserve/activity),relative_reserve_float=float(reserve/activity))
  # Independently verify coefficient-conversion correction on finite graph box.
  scale=max(abs(z) for z in raw.values());rr={k:v/scale for k,v in raw.items()}
  exact_rhs=-rr[-1]
  directed=exact_rhs+sum(min((Q(-a)-rr[k])*x for x in ranges[k]) for k,a in zip(cols,coefs))
  assert Q(-rhs)<=directed
  # Tangent validity is polynomial identity; check binary64 row at source box
  # endpoints, query abscissa, and a huge upward square slack exactly.
  for x in [lo[i],hi[i],t]:
   for slack in [Q(0),Q(10**100)]:
    z={i:x,out:x*x+slack}
    assert sum(Q(a)*z[k] for k,a in zip(cols,coefs))<=Q(rhs)
 res.append(row)
result={'scope':'one diagnostic nvs13 post-convex-cut query; scalar closure control, no solver efficacy or production proposal','capture_sha256':hashlib.sha256(CAP.read_bytes()).hexdigest(),'source_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),'rows':res}
(HERE/'simple-results.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
