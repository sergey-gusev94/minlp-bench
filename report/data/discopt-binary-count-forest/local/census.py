import csv
import json
import math
import time
from fractions import Fraction
from pathlib import Path
from discopt.modeling import from_nl
from discopt._relax.binary_count_forest import _capture, _Work, _Decline, _types, _forest

root=Path('/home/sgusev/minlp-bench-data/minlplib')
full=set(Path('/home/sgusev/repo/minlp-bench/sets/full.txt').read_text().split())
results=[]
for row in csv.DictReader((root/'instancedata.csv').open(),delimiter=';'):
    if row['name'] not in full or not 1<=int(row['nvars'])<=128:
        continue
    if int(row['ncontvars']) or int(row['nsemi']) or int(row['ncons'])>128:
        continue
    name=row['name']
    try:
        model=from_nl(str(root/'nl'/f'{name}.nl'))
        work=_Work(time.perf_counter()+30,limit=10_000_000)
        descriptor,objective,rows,sign=_capture(model,work)
        n=len(descriptor)
        weights=[[Fraction(0) for _ in range(n)] for _ in range(n)]
        for key,value in objective.items():
            if len(key)==2:
                i,j=key;weights[i][j]=weights[j][i]=value
        try:
            _forest(weights,work);groups=[[i] for i in range(n)]
        except _Decline:
            groups=_types(weights,work)
            quotient=[[Fraction(0) for _ in groups] for _ in groups]
            for g,left in enumerate(groups):
                for h in range(g+1,len(groups)):
                    right=groups[h]
                    expected=weights[left[0]][right[0]]
                    assert all(weights[i][j]==expected for i in left for j in right)
                    quotient[g][h]=quotient[h][g]=expected
            _forest(quotient,work)
        results.append({'name':name,'variables':n,'rows':len(rows),'groups':len(groups)})
    except _Decline:
        pass
print(json.dumps(results,indent=2))
Path('/home/sgusev/work/minlp-campaign/binary-count-forest/discopt/affected.txt').write_text(''.join(r['name']+'\n' for r in results))
