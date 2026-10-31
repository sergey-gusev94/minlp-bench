"""New independent bounded exact checks; no archived imports/native programs."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json

def witness(intervals, arcs):
    n=len(intervals)
    D=[[None]*n for _ in range(n)]
    for i in range(n):D[i][i]=Q(0)
    for j,i,d in arcs:D[j][i]=d if D[j][i] is None else min(D[j][i],d)
    for k,j,i in product(range(n),repeat=3):
        if D[j][k] is not None and D[k][i] is not None:
            a=D[j][k]+D[k][i]
            D[j][i]=a if D[j][i] is None else min(D[j][i],a)
    if any(D[i][i]<0 for i in range(n)):return None,D
    ok=all(D[j][i] is None or intervals[i][0]<=intervals[j][1]+D[j][i] for j,i in product(range(n),repeat=2))
    if not ok:return None,D
    x=tuple(min(intervals[j][1]+D[j][i] for j in range(n) if D[j][i] is not None) for i in range(n))
    assert all(l<=v<=u for (l,u),v in zip(intervals,x))
    assert all(x[i]<=x[j]+d for j,i,d in arcs)
    return x,D

def check():
    # Distinct state closures share boundaries, including singleton point states.
    states=[[(Q(0),Q(0)),(Q(0),Q(1)),(Q(1),Q(1)),(Q(1),Q(2)),(Q(2),Q(2))]]*2
    counts={'systems':0,'state_tuples':0,'compatible':0,'threshold_tests':0,'submodular_pairs':0}
    for a,b in product([Q(-1),Q(0),Q(1)],repeat=2):
        arcs=[(0,1,a),(1,0,b)]
        _,D=witness([(Q(0),Q(2))]*2,arcs)
        if any(D[i][i]<0 for i in range(2)):continue
        counts['systems']+=1
        feasible=[]
        for s in product(range(5),repeat=2):
            counts['state_tuples']+=1
            x,_=witness([states[i][s[i]] for i in range(2)],arcs)
            implications=[]
            for i,j in product(range(2),repeat=2):
                if D[j][i] is None:continue
                for level in range(5):
                    target=next((t for t in range(5) if states[j][t][1]>=states[i][level][0]-D[j][i]),5)
                    implications.append(s[i]<level or s[j]>=target)
                    counts['threshold_tests']+=1
            assert all(implications)==(x is not None)
            if x is not None:feasible.append(s);counts['compatible']+=1
        for s,t in product(feasible,repeat=2):
            assert tuple(map(min,s,t)) in feasible
            assert tuple(map(max,s,t)) in feasible
    grid=list(product([Q(0),Q(1,2),Q(1)],repeat=2))
    f=lambda x:(x[0]-Q(1,2))**2+(x[1]-Q(1,2))**2+(x[0]-x[1])**2
    for x,y in product(grid,repeat=2):
        assert f(x)+f(y)>=f(tuple(map(min,x,y)))+f(tuple(map(max,x,y)))
        counts['submodular_pairs']+=1
    bad=lambda x:(x[0]+x[1]-1)**2
    assert bad((1,0))+bad((0,1)) < bad((0,0))+bad((1,1))
    assert (0,0) not in [(1,0),(0,1)] # sum=1 fails lattice closure
    # Guard truth is not indicator truth: an available mode need not be selected.
    labels=[('base',Q(0),Q(2),Q(0)),('point',Q(1),Q(1),Q(-1))]
    value=lambda x:min(c for _,l,u,c in labels if l<=x<=u)+(x-Q(3,2))**2
    assert value(Q(1))==Q(-3,4) and value(Q(3,2))==0
    return counts
if __name__=='__main__':
    result={'status':'pass','scope':'bounded independent exact contract checks','counts':check()}
    p=Path(__file__).with_name('contract-check-results.json');p.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
