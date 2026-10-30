"""Global n=3 box certificate. Does not use count/outlier theorem for pruning."""
from fractions import Fraction as Q
from itertools import product
import json
from pathlib import Path
from check_oracle import sqrt_bounds
from oracle import minimum
OUT=Path(__file__).resolve().parents[1]


def vertices(lo,hi,d):
    vals=set()
    for i in range(3):
        other=[j for j in range(3) if j!=i]
        for ends in product([0,1],repeat=2):
            x=[Q(0)]*3
            for j,e in zip(other,ends):x[j]=(lo,hi)[e][j]
            x[i]=d-sum(x)
            if lo[i]<=x[i]<=hi[i]:vals.add(tuple(x))
    return vals


def convex_floor(lo,hi,d,q):
    # KKT for strictly convex common objective on box/total: clipped equal level.
    vals=[]
    for states in product([0,1,2],repeat=3):
        k=states.count(1)
        fixed=sum(lo[i] if z==0 else hi[i] if z==2 else 0 for i,z in enumerate(states))
        if not k:continue
        level=(d-fixed)/k
        x=[lo[i] if z==0 else hi[i] if z==2 else level for i,z in enumerate(states)]
        if all(lo[i]<=x[i]<=hi[i] for i in range(3)):vals.append(sum(t**q for t in x))
    vals.extend(sum(t**q for t in x) for x in vertices(lo,hi,d))
    return min(vals)


def verify(q,tol=Q(1,100)):
    L,U,d,B=Q(1,4),Q(4),Q(4),Q(3)
    res=minimum(3,L,U,d,B,q,100);target=res['upper']-tol
    stack=[((L,)*3,(U,)*3)];seen=0
    while stack:
        lo,hi=map(list,stack.pop());seen+=1
        if seen>100000:raise AssertionError('subdivision exhausted work; unresolved')
        for _ in range(3):
            for i in range(3):
                lo[i]=max(lo[i],d-sum(hi[j] for j in range(3) if j!=i))
                hi[i]=min(hi[i],d-sum(lo[j] for j in range(3) if j!=i))
        if any(lo[i]>hi[i] for i in range(3)):continue
        vv=vertices(lo,hi,d)
        if not vv:continue
        if convex_floor(lo,hi,d,q)>=target:continue
        if min(sum(sqrt_bounds(x,70)[0] for x in v) for v in vv)>B:continue
        i=max(range(3),key=lambda j:hi[j]-lo[j]);mid=(lo[i]+hi[i])/2
        up=hi.copy();up[i]=mid;low=lo.copy();low[i]=mid
        stack.extend([(tuple(lo),tuple(up)),(tuple(low),tuple(hi))])
    return dict(q=q,n=3,L=str(L),U=str(U),d=str(d),B=str(B),status='certified_global_to_absolute_tolerance',tolerance=str(tol),nodes=seen,target=str(target),oracle_lower=str(res['lower']),oracle_upper=str(res['upper']))

if __name__=='__main__':
    rows=[verify(q) for q in [-1,2]]
    (OUT/'evidence/subdivision.json').write_text(json.dumps(rows,indent=2)+'\n')
    print(json.dumps([{k:v for k,v in r.items() if k not in ['oracle_lower','oracle_upper','target']} for r in rows],indent=2))
