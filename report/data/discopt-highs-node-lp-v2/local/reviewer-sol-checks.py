import importlib.util, random, itertools, json
from fractions import Fraction as F
from pathlib import Path
p = '/home/sgusev/worktrees/minlp-discopt-highs/python/tests/test_highs_spatial_node_lp.py'
s = importlib.util.spec_from_file_location('feature_test_helpers', p)
t = importlib.util.module_from_spec(s); s.loader.exec_module(t)
rng = random.Random(628104)
counts = {'cases': 0, 'feasible': 0, 'infeasible': 0, 'highs_runs': 0, 'fallbacks': 0}
for case in range(400):
    rows = []
    for _ in range(rng.randrange(1,8)):
        a,b = rng.randrange(-4,5),rng.randrange(-4,5)
        rows.append(([a,b],rng.randrange(-8,9)))
    c = [rng.randrange(-4,5),rng.randrange(-4,5)]
    constraints = [(a,b,r) for (a,b),r in rows] + [(1,0,3),(-1,0,3),(0,1,3),(0,-1,3)]
    vertices=[]
    for (a,b,r),(d,e,s) in itertools.combinations(constraints,2):
        det=a*e-b*d
        if det:
            x,y=F(r*e-b*s,det),F(a*s-r*d,det)
            if all(aa*x+bb*y<=rr for aa,bb,rr in constraints): vertices.append((x,y))
    out=t._solve(t._spec(c,[(-3.,3.),(-3.,3.)],rows), warm_start_children=True,run_obbt=True,max_nodes=20)
    counts['cases']+=1; counts['highs_runs']+=out['n_highs_lp_solves']; counts['fallbacks']+=out['n_highs_fallbacks']
    if vertices:
        expected=float(min(c[0]*x+c[1]*y for x,y in vertices)); counts['feasible']+=1
        assert out['status']=='optimal', (case,rows,c,expected,out)
        assert abs(out['incumbent']-expected)<2e-6, (case,expected,out)
        assert out['bound'] <= expected+1e-9, (case,expected,out)
        xx,yy=out['incumbent_x']; assert all(a*xx+b*yy<=r+2e-6 for a,b,r in constraints),(case,out)
    else:
        counts['infeasible']+=1
        assert out['status']=='infeasible', (case,rows,c,out)
        assert out['n_highs_fallbacks']>0, (case,out)
# Exercise the pre-run tiny coefficient refusal against an exact known optimum.
a=t._solve(t._spec([0.,1.],[(0.,1e8),(0.,1.)],[([-1e-13,-1.],-1.)]))
assert a['n_highs_lp_solves']==0 and a['n_highs_fallbacks']==1, a
assert abs(a['incumbent']-0.99999)<2e-6 and a['bound']<=0.99999+1e-9,a
counts['tiny_refusal']={'status':a['status'],'objective':a['incumbent'],'bound':a['bound'],'highs_runs':a['n_highs_lp_solves'],'fallbacks':a['n_highs_fallbacks']}
Path('/home/sgusev/work/minlp-campaign/discopt-highs/reviewer-sol-checks.json').write_text(json.dumps(counts,indent=2)+'\n')
print(json.dumps(counts,indent=2))
