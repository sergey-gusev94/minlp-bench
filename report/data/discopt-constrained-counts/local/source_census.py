"""Fixed-cap structural census only; this never invokes ordinary optimization."""
import collections
import json
import math
import time
from pathlib import Path

import discopt.modeling as dm
from discopt.solvers.constrained_counts import _Source, _Unsupported, _recognize, solve_constrained_counts

root=Path('/home/sgusev/work/minlp-campaign/constrained-counts/discopt')
instances=sorted(Path('/home/sgusev/minlp-bench-data/minlplib/nl').glob('*.nl'))
assert len(instances)==1609
skipped=[]; accepted=[]; errors=[]; declined=collections.Counter(); checked=0
with (root/'census-records.jsonl').open('w') as records:
    for path in instances:
        with path.open('rb') as stream:
            stream.readline()
            dimensions=stream.readline().split(b'#')[0].split()
        n,m=map(int,dimensions[:2])
        if not (6<=n<=192 and 3<=m<=96):
            skipped.append(path.stem)
            continue
        try:
            model=dm.from_nl(str(path))
        except Exception as exc:
            # A reader error is recorded as unknown, never a structural decline.
            record={'instance':path.stem,'outcome':'reader-error','type':type(exc).__name__,'message':str(exc)}
            errors.append(record)
            records.write(json.dumps(record)+'\n');records.flush()
            continue
        checked+=1
        try:
            _recognize(model,_Source(model._variables,math.inf))
        except _Unsupported as exc:
            declined[str(exc)]+=1
            record={'instance':path.stem,'outcome':'declined','reason':str(exc)}
        else:
            proof=solve_constrained_counts(model,started=time.perf_counter(),deadline=math.inf)
            if proof is None:
                declined['complete-proof/publication limit']+=1
                record={'instance':path.stem,'outcome':'declined','reason':'complete-proof/publication limit'}
            else:
                accepted.append(path.stem)
                record={'instance':path.stem,'outcome':'accepted','objective':proof.objective}
        records.write(json.dumps(record)+'\n');records.flush()
        if checked%50==0:print(json.dumps({'checked':checked,'accepted':len(accepted),'reader-errors':len(errors)}),flush=True)
assert checked+len(skipped)+len(errors)==len(instances)
summary={'total':len(instances),'header_skipped':len(skipped),'parsed':checked,'accepted':accepted,'read_errors':errors,'decline_reasons':dict(declined),'scope':'6..192 NL header columns;3..96 rows;exact original polynomial/source structure+complete count proof/publication,normal source/search work/storage/bit caps,no wallclock cutoff,no ordinary solves'}
(root/'census.json').write_text(json.dumps(summary,indent=2)+'\n')
(root/'affected.txt').write_text(''.join(name+'\n' for name in accepted))
print(json.dumps(summary,indent=2),flush=True)
if errors:raise SystemExit(1)
