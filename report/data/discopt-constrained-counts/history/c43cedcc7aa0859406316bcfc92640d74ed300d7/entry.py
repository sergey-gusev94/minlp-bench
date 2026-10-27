import json
import time
from pathlib import Path

import discopt.modeling as dm
import discopt.solver


def model(n=12, signed=False):
    m = dm.Model('bounded-count-entry')
    x = [[m.binary(f'x_{i}_{g}') for g in range(3)] for i in range(n)]
    for row in x:
        m.subject_to(sum(row) == 1)
    m.subject_to(sum(row[0] for row in x) >= 2)
    m.subject_to(sum(row[1] for row in x) <= n // 2)
    m.subject_to(sum((g + 1) * row[g] for row in x for g in range(3)) <= 2*n)
    value = sum(-g * (i+1) * x[i][g] for i in range(n) for g in range(3))
    for g in range(3):
        for i in range(n):
            for j in range(i+1, n):
                weight = (j-i) - (2*n if signed else -(g+1))
                value += weight * x[i][g] * x[j][g]
    m.minimize(value)
    return m


if __name__ == '__main__':
    assert 'minlp-discopt-constrained-counts' not in discopt.solver.__file__
    out=[]
    for signed in (False, True):
        m=model(signed=signed)
        r=m.solve(time_limit=600, max_nodes=20, threads=1, deterministic=True)
        out.append(dict(signed=signed,status=r.status,objective=r.objective,bound=r.bound,nodes=r.node_count,route=r.algorithm_route))
        print(json.dumps(out[-1]),flush=True)
    Path('/home/sgusev/work/minlp-campaign/constrained-counts/discopt/entry.json').write_text(json.dumps(out,indent=2)+'\n')
