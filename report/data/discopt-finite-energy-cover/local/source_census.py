import gc
import json
import time
from pathlib import Path
from discopt.modeling import from_nl
from discopt._relax.finite_energy_cover import solve_finite_energy_cover

root=Path('/home/sgusev/work/minlp-campaign/finite-energy-cover/discopt')
names=Path('/home/sgusev/repo/minlp-bench/sets/full.txt').read_text().split()
nl=Path('/home/sgusev/minlp-bench-data/minlplib/nl')
report={'feature_commit':'a6a7e1078063bbf381527bbad86020be07c19d14','method':'Read source only, no Model.solve calls. Header excludes inputs outside fixed 256-scalar-variable/128-row capture caps. Nonbinding 60 s per recognizer call retains all fixed term/work/bit limits. This census is structural eligibility, not a timing claim or a held-out evaluation.','checked':0,'header_skips':0,'matches':{},'errors':{}}
for name in names:
    path=nl/(name+'.nl')
    with path.open('rb') as f:
        next(f); fields=next(f).decode('ascii').split('#')[0].split()
    n,m=int(fields[0]),int(fields[1])
    if n>256 or m>128:
        report['header_skips']+=1
        continue
    try:
        model=from_nl(str(path))
        proof=solve_finite_energy_cover(model,time.perf_counter()+60)
        report['checked']+=1
        if proof is not None:
            report['matches'][name]={'objective':proof.objective,'method':proof.method,'work_units':proof.operations}
            print('MATCH',name,report['matches'][name],flush=True)
        del model
        gc.collect()
    except Exception as exc:
        report['errors'][name]=repr(exc)
(root/'source-census.json').write_text(json.dumps(report,indent=2)+'\n')
print('checked',report['checked'],'header_skips',report['header_skips'],'matches',len(report['matches']),'errors',len(report['errors']),flush=True)
