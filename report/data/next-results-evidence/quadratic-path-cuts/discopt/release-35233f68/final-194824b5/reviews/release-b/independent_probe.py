from pathlib import Path
from fractions import Fraction as F
from itertools import combinations,permutations,product
import json,random,time,runpy
from discopt._relax import path_cuts as pc
ROOT=Path(__file__).parent

def spec(n,edges,nonbinary):
    nc=2*n+len(edges)
    return dict(n_orig=n,n_cols=nc,term_kind=[1]*n,term_i=list(range(n)),term_p=[2]*n,term_out=list(range(n,2*n)),blf_w=list(range(2*n,nc)),blf_a_ptr=list(range(len(edges)+1)),blf_b_ptr=list(range(len(edges)+1)),blf_a_cols=[i for i,j in edges],blf_b_cols=[j for i,j in edges],blf_a_coeffs=[1]*len(edges),blf_b_coeffs=[1]*len(edges),blf_a_const=[0]*len(edges),blf_b_const=[0]*len(edges),global_lo=[0]*nc,global_hi=[1]*nc,integrality=[int(i not in nonbinary) for i in range(n)]+[0]*(nc-n))

def reference(n,edges,nonbinary):
    E=set(edges)
    return {p for p in permutations(range(n),4) if p<p[::-1] and set(p)&nonbinary and all(tuple(sorted((p[k],p[k+1]))) in E for k in range(3))}

oldcap=pc.MAX_PATHS;pc.MAX_PATHS=100000
cases=0
for mask in range(64):
    allpairs=list(combinations(range(4),2));edges=[e for i,e in enumerate(allpairs) if mask>>i&1]
    for bm in range(16):
        nb={i for i in range(4) if bm>>i&1}
        out=pc._source(spec(4,edges,nb));actual=set(out[-1]) if out else set()
        assert actual==reference(4,edges,nb),(mask,bm,actual,reference(4,edges,nb));cases+=1
rng=random.Random(20261030)
for n in [5,6,7]:
    for _ in range(100):
        edges=[p for p in combinations(range(n),2) if rng.random()<.5];nb={i for i in range(n) if rng.random()<.4}
        out=pc._source(spec(n,edges,nb));actual=set(out[-1]) if out else set()
        assert actual==reference(n,edges,nb);cases+=1
pc.MAX_PATHS=oldcap
cost=[]
for role,edges,nb in [('all_binary',list(combinations(range(32),2)),set()),('isolated_continuous',list(combinations(range(31),2)),{31})]:
    s=spec(32,edges,nb);elapsed=[]
    for _ in range(3):
        t=time.perf_counter();out=pc._source(s);elapsed.append(time.perf_counter()-t);assert out is None
    cost.append(dict(role=role,seconds=elapsed,n_cols=s['n_cols']))

# Independent source boxes, orientation transform and atom/recession verification.
tests=runpy.run_path('/home/sgusev/repo/discopt-dev/python/tests/test_path_cuts.py')
base,bx=tests['fixture']();means=list(map(F,bx[:4]));squares=list(map(F,bx[4:8]));products=list(map(F,bx[8:]))
boxes=[((-3,2),(1,4),(-2,3),(0,2)),((-7,-1),(-4,-2),(3,7),(2,8)),((.1,1.3),(-2.2,.7),(1.1,2.5),(-4.1,-.8)),((-1.5,.5),(0,3.5),(-3,4),(2,3)),((0,1),(0,2),(0,3),(0,4)),((-4,4),(-3,3),(-2,2),(-1,1))]
rows=atoms=0
for box in boxes:
    s,_=tests['fixture'](box);source=pc._source(s);lower=[F(a) for a,b in box];width=[F(b)-F(a) for a,b in box]
    for flags in product([0,1],repeat=4):
        c=list(map(F,flags));t=[F(1-2*f) for f in flags]
        mm=[c[i]+t[i]*means[i] for i in range(4)]
        qq=[c[i]*c[i]+2*c[i]*t[i]*means[i]+t[i]*t[i]*squares[i] for i in range(4)]
        pp=[c[i]*c[i+1]+c[i]*t[i+1]*means[i+1]+t[i]*c[i+1]*means[i]+t[i]*t[i+1]*products[i] for i in range(3)]
        query=[lower[i]+width[i]*mm[i] for i in range(4)]
        query += [lower[i]*lower[i]+2*lower[i]*width[i]*mm[i]+width[i]*width[i]*qq[i] for i in range(4)]
        query += [lower[i]*lower[i+1]+lower[i]*width[i+1]*mm[i+1]+width[i]*lower[i+1]*mm[i]+width[i]*width[i+1]*pp[i] for i in range(3)]
        row=pc._export(source,(0,1,2,3),flags,F(10,3),query);assert row is not None
        cols,coefs,rhs=row;rows+=1
        for z in product([F(0),F(3,10),F(1)],repeat=4):
            v=[lower[i]+width[i]*z[i] for i in range(4)]
            point=v+[a*a for a in v]+[v[i]*v[i+1] for i in range(3)]
            assert sum(F(a)*point[col] for col,a in zip(cols,coefs))<=F(rhs)
            for i in range(4,8):point[i]+=10**100
            assert sum(F(a)*point[col] for col,a in zip(cols,coefs))<=F(rhs)
            atoms+=1
result=dict(status='PASS',pruning_graph_type_cases=cases,cost_probes=cost,exported_rational_scale_rows=rows,graph_plus_huge_square_slack_atom_checks=atoms*2,no_speed_claim=True)
(ROOT/'independent-probe.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
