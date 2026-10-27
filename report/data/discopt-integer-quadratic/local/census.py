import csv
import json
import time
from fractions import Fraction as F
from pathlib import Path
from discopt.modeling import from_nl
from discopt._relax.integer_quadratic import _capture, _Work, _Decline

root=Path('/home/sgusev/minlp-bench-data/minlplib')
full=set(Path('/home/sgusev/repo/minlp-bench/sets/full.txt').read_text().split())
results=[]
for row in csv.DictReader((root/'instancedata.csv').open(),delimiter=';'):
    if row['name'] not in full or not 1 <= int(row['nvars']) <= 10:
        continue
    if int(row['ncontvars']) or int(row['nsemi']) or int(row['ncons']) > 16:
        continue
    name=row['name']
    try:
        model=from_nl(str(root/'nl'/f'{name}.nl'))
        work=_Work(time.perf_counter()+10)
        descriptor,bounds,p,rows,sign=_capture(model,work)
        n=len(bounds)
        q=[[F(0) for _ in range(n)] for _ in range(n)]
        for key,value in p.items():
            if len(key)==2:
                i,j=key
                if i==j:q[i][i]+=value
                else:q[i][j]+=value/2;q[j][i]+=value/2
        # Independent exact Schur-complement SPD test for the census.
        for i in range(n):
            pivot=q[i][i]
            if pivot<=0:raise _Decline
            for j in range(i+1,n):
                for k in range(i+1,n):
                    q[j][k]-=q[j][i]*q[i][k]/pivot
        results.append({'name':name,'variables':n,'rows':len(rows),'sense':sign})
    except _Decline:
        pass
print(json.dumps(results,indent=2))
Path('/home/sgusev/work/minlp-campaign/integer-quadratic/discopt/affected.txt').write_text(''.join(r['name']+'\n' for r in results))
