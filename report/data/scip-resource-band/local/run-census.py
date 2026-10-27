"""Fixed source-only header gate; no optimization and no elapsed-time deadline."""
from pathlib import Path
import json
import subprocess
HERE=Path(__file__).resolve().parent
paths=sorted(Path('/home/sgusev/minlp-bench-data/minlplib/nl').glob('*.nl'))
selected=[]
for path in paths:
    with path.open('rb') as stream:
        stream.readline()
        counts=stream.readline().split(b'#',1)[0].split()
    nvars,nrows=map(int,counts[:2])
    if nvars<=32 and nrows<=63:
        selected.append(path)
(HERE/'census-inputs.txt').write_text(''.join(str(p)+'\n' for p in selected))
with (HERE/'census-output.log').open('w') as output:
    for start in range(0,len(selected),32):
        subprocess.run([str(HERE/'source-census'), *map(str,selected[start:start+32])],stdout=output,stderr=subprocess.STDOUT,check=True)
lines=(HERE/'census-output.log').read_text().splitlines()
record={'commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd='/home/sgusev/worktrees/minlp-scip-resource-band',text=True).strip(),
        'total':len(paths),'header_selected':len(selected),'header_skipped':len(paths)-len(selected),
        'parsed':sum(s.startswith('PARSED\t') for s in lines),'captured':sum(s.startswith('CAPTURED\t') for s in lines),
        'accepted':[s for s in lines if s.startswith('ACCEPT\t')],
        'read_errors':[s for s in lines if s.startswith('READ_ERROR\t')],
        'deadline_censored':0,'scope':'fixed raw NL header nvars<=32 and nrows<=63; bounded full-source capture, first four affine rows and complete <=3-candidate resource certificate and bounded original raw AST witness; no transformation, presolve, optimization, or elapsed deadline'}
(HERE/'census.json').write_text(json.dumps(record,indent=2)+'\n')
(HERE/'affected.txt').write_text(''.join(s.split('\t')[1].rsplit('/',1)[-1].removesuffix('.nl')+'\n' for s in record['accepted']))
print(json.dumps(record,indent=2))
