"""Bind full loaded original coefficients and actual readback/cost to this source."""
import json,hashlib,time,os,subprocess
from pathlib import Path
from fractions import Fraction as F
import discopt,discopt._rust
from discopt.modeling import from_nl
from discopt._relax.onehot_floor import _source,_floor,_Budget,add_floor
from discopt._relax.spatial_producer import build_spatial_kernel_spec
D=Path(__file__).resolve().parents[1]
T=Path('/home/sgusev/work/minlp-theory-speed-20261030/theory/onehot-transport-monge')
p=T/'inputs/corpus/crossdock_15x7';raw=json.loads((p/'source.json').read_text())
m=from_nl(str(p/'crossdock_15x7.nl'))
t=time.perf_counter();obj,rows,groups=_source(m,_Budget(None));capture=time.perf_counter()-t
expected_obj={tuple(mon):F(q) for mon,q in raw['objective']}
expected_rows=[]
for r in raw['rows']:
    poly={tuple(mon):F(q) for mon,q in r['polynomial']};rhs=-poly.pop((),F(0));a={mon[0]:q for mon,q in poly.items()}
    if r['sense']=='>=':a,rhs={k:-v for k,v in a.items()},-rhs
    expected_rows.append((r['sense'],a,rhs))
if obj!=expected_obj or rows!=expected_rows:raise ValueError('complete source mismatch')
t=time.perf_counter();base,floor=_floor(obj,rows,groups,_Budget(None));recognize=time.perf_counter()-t
os.environ['DISCOPT_ONEHOT_TRANSPORT_FLOOR']='0';t=time.perf_counter();s=build_spatial_kernel_spec(m);build=time.perf_counter()-t
t=time.perf_counter();out=add_floor(m,s);publish=time.perf_counter()-t
if out.get('meta_onehot_floor')!=13092:raise ValueError('actual native publication failed')
canonical={'domains':raw['domains'],'sense':raw['sense'],'objective':[[list(mon),str(q)] for mon,q in sorted(obj.items())],'rows':[[sense,[[i,str(q)] for i,q in sorted(a.items())],str(rhs)] for sense,a,rhs in rows]}
(D/'results/loaded-source.json').write_text(json.dumps(canonical,indent=2)+'\n')
result={'complete_original_source_match':True,'source_json_sha256':hashlib.sha256((p/'source.json').read_bytes()).hexdigest(),'loaded_source_sha256':hashlib.sha256((D/'results/loaded-source.json').read_bytes()).hexdigest(),'NL_sha256':hashlib.sha256((p/'crossdock_15x7.nl').read_bytes()).hexdigest(),'domains':len(m._variables),'rows':len(rows),'groups':len(groups),'terms':len(obj),'base_floor':str(base),'integer_floor':str(floor),'cost_seconds':{'exact_capture':capture,'floor_after_capture':recognize,'ordinary_spec_build':build,'full_floor_recognition_and_publication':publish},'extra_rows':len(out['fixed_rhs'])-len(s['fixed_rhs']),'extra_nonzeros':len(out['fixed_cols'])-len(s['fixed_cols']),'native_extension':{'path':discopt._rust.__file__,'sha256':hashlib.sha256(Path(discopt._rust.__file__).read_bytes()).hexdigest()},'authority':'Exact loaded source and carrier/readback; local costs are descriptive, not speed evidence.'}
(D/'results/source-consumer-cost.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
