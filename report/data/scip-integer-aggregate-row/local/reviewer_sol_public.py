import itertools
import json
import os
from pathlib import Path
import re
import subprocess

root = Path(__file__).resolve().parent
binary = '/home/sgusev/build-scip/minlp-campaign-20261027/integer-aggregate-row/bin/scip'
cases = json.loads((root/'targets/references.json').read_text())
results = {}
for name, case in cases.items():
    n, weights = case['n'], case['weights']
    domain = range(-2,4) if case['integer'] else range(2)
    threshold = 1 if case['integer'] else n//3
    if n <= 12:
        best = None
        for point in itertools.product(domain, repeat=n):
            aggregate = sum(w*x for w,x in zip(weights,point))
            if (aggregate-6)**2 > 10 or sum(point) < threshold:
                continue
            cost = (point[0]-1)**2+sum((1+(i*3)%7)*x for i,x in enumerate(point))
            best = cost if best is None else min(best,cost)
    else:
        # Independent multiple-choice state DP; no root formula or recognizer.
        best = None
        for first in domain:
            states = {(weights[0]*first, first): first}
            for i in range(1,n):
                following = {}
                for (aggregate,count),cost in states.items():
                    for value in domain:
                        key = (aggregate+weights[i]*value,count+value)
                        proposed = cost+(1+(i*3)%7)*value
                        following[key] = min(following.get(key,proposed),proposed)
                states = following
            for (aggregate,count),cost in states.items():
                if (aggregate-6)**2 <= 10 and count >= threshold:
                    proposed = cost+(first-1)**2
                    best = proposed if best is None else min(best,proposed)
    assert best == case['expected_objective']
    settings = root/'reviewer-sol-on.set'
    settings.write_text('presolving/integeraggrow/enabled = TRUE\nlp/threads = 1\nparallel/maxnthreads = 1\nlimits/nodes = 100000\nlimits/time = 1000\n')
    result = subprocess.run([binary,'-s',str(settings),'-c',f'read {root/"targets"/(name+".nl")}',
                             '-c','optimize','-c','display statistics','-c','quit'],
                            text=True,capture_output=True,check=True,
                            env=dict(os.environ,OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',BLIS_NUM_THREADS='1'))
    output = result.stdout+result.stderr
    (root/f'reviewer-sol-{name}.log').write_text(output)
    assert 'ERROR:' not in output and '[optimal solution found]' in output
    objective = float(re.search(r'^Primal Bound\s*:\s*(\S+)',output,re.M)[1])
    bound = float(re.search(r'^Dual Bound\s*:\s*(\S+)',output,re.M)[1])
    assert objective == bound == best
    fields = re.search(r'^  integeraggrow\s*:(.*)$',output,re.M)[1].split()
    assert int(fields[9]) > 0
    results[name] = dict(optimum=best,rows_added=int(fields[9]))
stored = json.loads((root/'local-results.json').read_text())['offcheck']
assert len(stored) == 4
for arms in stored.values():
    signatures = [arm['fields'] for arm in arms.values()]
    assert len(signatures) == 4 and all(item == signatures[0] for item in signatures)
print(json.dumps(dict(activation=results,stored_off_records_equal=16),sort_keys=True))
