"""Reviewer-owned exact two-dimensional LP oracle and boundary probes."""
import importlib.util,itertools,json,math,pathlib,random
from fractions import Fraction as F
import numpy as np
module_path='/home/sgusev/worktrees/minlp-discopt-highs/python/tests/test_highs_spatial_node_lp.py'
spec=importlib.util.spec_from_file_location('highs_author_tests',module_path)
t=importlib.util.module_from_spec(spec);spec.loader.exec_module(t)
from discopt import _rust

def oracle(c,box,rows):
    constraints=[([F(a) for a in row],F(rhs)) for row,rhs in rows]
    constraints += [([F(-1),F(0)],-F(box[0][0])),([F(1),F(0)],F(box[0][1])),([F(0),F(-1)],-F(box[1][0])),([F(0),F(1)],F(box[1][1]))]
    feasible=[]
    for (a,b),(d,e) in itertools.combinations(constraints,2):
        det=a[0]*d[1]-a[1]*d[0]
        if not det:continue
        x=(b*d[1]-a[1]*e)/det;y=(a[0]*e-b*d[0])/det
        if all(v[0]*x+v[1]*y<=rhs for v,rhs in constraints):feasible.append((F(c[0])*x+F(c[1])*y,x,y))
    return min(feasible)

def solve(c,box,rows,**kw):
    lp=t._spec(c,box,rows)
    lp['obbt_candidates']=np.asarray([0,1],dtype=np.int64)
    return _rust.solve_spatial_tree_py(**lp,native_lp='highs',run_propagation=False,run_obbt=True,warm_start_children=True,max_nodes=40,**kw)

rng=random.Random(928371)
cases=[]
for case in range(72):
    c=[rng.randrange(-5,6),rng.randrange(-5,6)]
    if not any(c):c[0]=1
    rows=[([rng.randrange(-4,5),rng.randrange(-4,5)],rng.randrange(0,8)) for _ in range(1+case%5)]
    # The origin always supplies an exact feasible point.
    rows=[r for r in rows if any(r[0])]
    if case%3==0 and rows:rows += [(list(rows[0][0]),rows[0][1])]
    if case%4==0:rows += [([1,1],0),([-1,-1],0)]
    box=[(-2,3),(-2,3)]
    optimum,x,y=oracle(c,box,rows)
    r=solve(c,box,rows)
    assert r['status'] not in ('infeasible','unbounded'),(case,optimum,r)
    if math.isfinite(r['bound']):assert r['bound']<=float(optimum)+1e-8*(1+abs(float(optimum))),(case,optimum,r)
    if r['status']=='optimal':assert abs(r['incumbent']-float(optimum))<=2e-6*(1+abs(float(optimum))),(case,optimum,r)
    assert r['n_highs_lp_solves']>0,(case,r)
    cases.append({'case':case,'status':r['status'],'exact_optimum':str(optimum),'bound':r['bound'],'incumbent':r['incumbent'],'highs_calls':r['n_highs_lp_solves'],'fallbacks':r['n_highs_fallbacks']})

boundaries=[]
for coefficient,upper in [(1e-13,1e13),(1e-12,1e12),(1e15,1e-15),(1e16,1e-16)]:
    # coeff*x+y>=2 and x<=1/coeff have exact source optimum at most (and here exactly) about1.
    c=[0.,1.];box=[(0.,upper),(0.,2.)];rows=[([-coefficient,-1.],-2.)]
    exact,*_=oracle(c,box,rows)
    r=solve(c,box,rows)
    assert r['bound']<=float(exact)+1e-8*(1+abs(float(exact))),(coefficient,exact,r)
    assert r['n_highs_lp_solves']==0,(coefficient,r)
    assert r['n_highs_fallbacks']>0,(coefficient,r)
    boundaries.append({'coefficient':coefficient,'exact_optimum':str(exact),'status':r['status'],'bound':r['bound'],'highs_calls':r['n_highs_lp_solves'],'fallbacks':r['n_highs_fallbacks']})

# Same exact LP with deadlines short enough to expire either before or inside a solve.
deadlines=[]
for seconds in [0.,1e-9,1e-6,1e-4,1e-3,.01]:
    r=solve([1.,1.],[(0.,1.),(0.,1.)],[([-1.,-1.],-1.)],time_limit_s=seconds)
    assert r['status'] in ('optimal','time_limit','node_limit'),r
    assert r['bound']<=1.+1e-8,r
    if r['status']=='optimal':assert abs(r['incumbent']-1.)<=1e-6,r
    deadlines.append({'seconds':seconds,'status':r['status'],'bound':r['bound'],'highs_calls':r['n_highs_lp_solves']})

p=pathlib.Path('/home/sgusev/work/minlp-campaign/discopt-highs/review-independent-checks.json')
p.write_text(json.dumps({'random_exact_LPs':cases,'unsupported_thresholds':boundaries,'deadlines':deadlines},indent=2)+'\n')
print(json.dumps({'random_exact_LPs':len(cases),'optimal':sum(c['status']=='optimal' for c in cases),'unsupported_boundaries':len(boundaries),'deadline_cases':len(deadlines)},indent=2))
