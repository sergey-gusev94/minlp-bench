"""Header-bounded structural census; no ordinary solver call or timing claim."""
import collections
import json
import math
import time
from pathlib import Path

import discopt.modeling as dm
from discopt.solvers.resource_band import _Decline, _metadata, solve_resource_band

root=Path('/home/sgusev/work/minlp-campaign/resource-band/discopt')
paths=sorted(Path('/home/sgusev/minlp-bench-data/minlplib/nl').glob('*.nl'))
counts=collections.Counter(); accepted=[]; errors=[]
with (root/'census-records.jsonl').open('w') as output:
    for path in paths:
        with path.open('rb') as stream:
            stream.readline()
            dimensions=stream.readline().split(b'#')[0].split()
        n,m=map(int,dimensions[:2])
        if not (2<=n<=32 and 1<=m<=64):
            counts['header-skip']+=1
            continue
        try:
            model=dm.from_nl(str(path))
        except Exception as exc:
            record={'instance':path.stem,'outcome':'reader-error','type':type(exc).__name__,'message':str(exc)}
            errors.append(record);counts['reader-error']+=1
        else:
            counts['parsed']+=1
            try:
                _metadata(model)
            except _Decline as exc:
                counts['metadata-decline']+=1
                record={'instance':path.stem,'outcome':'metadata-decline','reason':str(exc)}
            else:
                # Existing fixed syntax/work/bit caps remain live. No stage wall
                # budget censors the census, and no ordinary optimization runs.
                proof=solve_resource_band(model,started=time.perf_counter(),deadline=math.inf)
                outcome='accepted' if proof is not None else 'proof-decline'
                counts[outcome]+=1
                record={'instance':path.stem,'outcome':outcome}
                if proof is not None:
                    accepted.append(path.stem);record['objective']=proof.objective
        output.write(json.dumps(record)+'\n');output.flush()
summary={'total':len(paths),'counts':dict(counts),'accepted':accepted,'reader_errors':errors,
         'scope':'2..32 NL-header columns and1..64rows; complete original scalarbinary/source andresourceproof/attainment/publication checks, fixed work/bit/storagecaps, no ordinarysolves or wallcensoring'}
(root/'census.json').write_text(json.dumps(summary,indent=2)+'\n')
(root/'affected.txt').write_text(''.join(v+'\n' for v in accepted))
print(json.dumps(summary,indent=2))
