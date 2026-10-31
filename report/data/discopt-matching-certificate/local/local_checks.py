"""Reproducible NL activation and deterministic repeated switch-off checks."""
import json
import os
from pathlib import Path
import subprocess
import sys
from itertools import permutations

import discopt.modeling as dm

ROOT = Path(__file__).parent
FIXTURES = ROOT.parent / 'fixtures'


def construct(r, extra, *, permanent=False, complements=False, resources=False, equality=False):
    m = dm.Model()
    x = [m.binary(f'b{i}') for i in range(r*r)]
    y = [[1-x[i*r+j] if complements and (i+2*j)%3==0 else x[i*r+j] for j in range(r)] for i in range(r)]
    terms = []
    for p in permutations(range(r)):
        parity = sum(p[i]>p[j] for i in range(r) for j in range(i+1,r))%2
        term = 1
        for i in range(r):term *= y[i][p[i]]
        terms.append((-1 if permanent or parity else 1)*term)
    q = 3+dm.sum(terms)
    z = m.continuous('carrier',lb=-100,ub=100)
    m.minimize(z)
    count = dm.sum(v for row in y for v in row)
    m.subject_to(count == r+extra if equality else count <= r+extra)
    m.subject_to(q <= z)
    if resources:
        m.subject_to(y[0][0] == 0)
        m.subject_to(dm.sum(y[1]) == 2)
        m.subject_to(dm.sum(y[2]) >= 1)
    return m


def generate():
    FIXTURES.mkdir(exist_ok=True)
    specs = {
        'det4': (4,3,{}), 'det5-resources':(5,4,dict(complements=True,resources=True,equality=True)),
        'det6':(6,5,{}), 'permanent4':(4,4,dict(permanent=True)),
        'permanent5-complements':(5,4,dict(permanent=True,complements=True,equality=True)),
    }
    for name,(r,e,options) in specs.items():
        construct(r,e,**options).to_nl(str(FIXTURES/(name+'.nl')))


def activation():
    assert os.environ.get('DISCOPT_MATCHING_CERTIFICATE') == '1'
    records=[]
    for path in sorted(FIXTURES.glob('*.nl')):
        m=dm.from_nl(str(path))
        result=m.solve(time_limit=60,threads=1)
        row=dict(name=path.stem,status=result.status,objective=result.objective,bound=result.bound,
                 nodes=result.node_count,route=result.algorithm_route,stats=result.solver_stats)
        assert result.status=='optimal' and result.bound_valid and result.gap_certified,row
        assert (result.solver_stats or {}).get('matching_certificate/activated')==1,row
        records.append(row)
    (ROOT/'activation.json').write_text(json.dumps(records,indent=2)+'\n')
    print('All five freshly constructed NL targets activate; no timing claim.')


def one_off(name,output):
    m=dm.from_nl('/home/sgusev/minlp-bench-data/minlplib/nl/'+name+'.nl')
    r=m.solve(time_limit=600,threads=1,deterministic=True,max_nodes=3)
    Path(output).write_text(json.dumps(dict(name=name,status=str(r.status),objective=r.objective,
                                          bound=r.bound,nodes=r.node_count)))


def offcheck():
    python='/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python'
    candidate='/home/sgusev/worktrees/minlp-discopt-matching-certificate/python'
    results={}
    for name in ('nvs03','nvs04','gear'):
        for build in ('base','candidate'):
            for repeat in range(2):
                target=ROOT/f'off-{name}-{build}-{repeat}.json'
                env=dict(os.environ)
                env.pop('DISCOPT_MATCHING_CERTIFICATE',None)
                env.pop('PYTHONPATH',None)
                env['DISCOPT_MILP_CONCURRENT_CROSS']='0'
                if build=='candidate':env['PYTHONPATH']=candidate
                subprocess.run([python,__file__,'one-off',name,str(target)],env=env,check=True,
                               timeout=180,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
                results.setdefault(name,[]).append(json.loads(target.read_text()))
        keys=('status','objective','bound','nodes')
        ref=[results[name][0][k] for k in keys]
        assert all([row[k] for k in keys]==ref for row in results[name]),results[name]
        print(name,'two baseline + two candidate identical switch-off records',flush=True)
    (ROOT/'off-summary.json').write_text(json.dumps(results,indent=2)+'\n')


if __name__=='__main__':
    if sys.argv[1]=='generate':generate()
    elif sys.argv[1]=='activation':activation()
    elif sys.argv[1]=='offcheck':offcheck()
    elif sys.argv[1]=='one-off':one_off(*sys.argv[2:])
