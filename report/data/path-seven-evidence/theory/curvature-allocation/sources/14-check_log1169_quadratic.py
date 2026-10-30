"""Independent interval subdivision for n=3, not the R5 pattern theorem."""
from fractions import Fraction as Q
import heapq,itertools,time,json
from pathlib import Path
from test_concave1077 import box_vertices
from test_power1087 import independent_power
from test_reciprocal1102 import independent_value
from curvature_log1167 import minimum as power_minimum
OBJECTIVE_POWER=2
def minimum(n,L,U,d,B,bits):return power_minimum(n,L,U,d,B,exponent=OBJECTIVE_POWER,bits=bits)
def independent_convex_cost(l,u,d):
    from itertools import product
    vals=[]
    for states in product(range(3),repeat=len(l)):
        fixed=sum(li if st==0 else ui if st==2 else 0 for li,ui,st in zip(l,u,states));count=sum(st==1 for st in states)
        if not count:
            if fixed==d:vals.append(sum((li if st==0 else ui)**OBJECTIVE_POWER for li,ui,st in zip(l,u,states)))
            continue
        tau=(d-fixed)/count;y=[li if st==0 else ui if st==2 else tau for li,ui,st in zip(l,u,states)]
        if all(li<=yi<=ui for li,yi,ui in zip(l,y,u)):vals.append(sum(yi**OBJECTIVE_POWER for yi in y))
    assert vals
    return min(vals)



def verify_case(L,U,d,B,tolerance=Q(1,1000),maxnodes=50000):
    result=minimum(3,L,U,d,B,128)
    if result.value is None:return dict(status='not_checked_empty_prediction')
    target=result.value.upper-tolerance;serial=itertools.count();queue=[];seen=0;start=time.perf_counter();best=result.value.upper
    def add(l,u):
        nonlocal seen,best
        seen+=1;l=list(l);u=list(u)
        for _ in range(3):
            for i in range(3):
                l[i]=max(l[i],d-sum(u[j] for j in range(3) if j!=i));u[i]=min(u[i],d-sum(l[j] for j in range(3) if j!=i))
            if any(a>b for a,b in zip(l,u)):return
        if sum(l)>d or sum(u)<d:return
        lower=independent_convex_cost(l,u,d)
        if lower>=target:return
        # Concave minimum attained at a vertex. Independent kth-root enclosures.
        vertices=box_vertices([b-a for a,b in zip(l,u)],d-sum(l));costs=[]
        for z0 in vertices:
            z=tuple(a+t for a,t in zip(l,z0));ints=[independent_power(t,Q(1,2),100) for t in z];costs.append(sum(v[0] for v in ints))
            if sum(v[1] for v in ints)<=B:
                value=sum(t**OBJECTIVE_POWER for t in z);best=min(best,value)
                if value<result.value.lower:raise AssertionError(('R5 counterexample',z,value,result))
        if not costs or min(costs)>B:return
        heapq.heappush(queue,(lower,next(serial),tuple(l),tuple(u)))
    add([L]*3,[U]*3)
    while queue and seen<maxnodes:
        low,_,l,u=heapq.heappop(queue);i=max(range(3),key=lambda i:u[i]-l[i]);mid=(l[i]+u[i])/2
        ul=list(u);ul[i]=mid;lr=list(l);lr[i]=mid;add(l,ul);add(lr,u)
    return dict(status='certified_to_tolerance' if not queue else 'unresolved',nodes=seen,seconds=time.perf_counter()-start,target=str(target),candidate_interval=[str(result.value.lower),str(result.value.upper)],candidate_float=float(result.value.upper),remaining=len(queue),independent_frontier_lower=str(queue[0][0]) if queue else str(target))

if __name__=='__main__':
    cases=[(Q(1,100),Q(1),Q(1),Q(8,5)),(Q(1,16),Q(1),Q(3,2),Q(2)),(Q(1,4),Q(4),Q(4),Q(3)),(Q(1,100),Q(1),Q(1),Q(17,10))]
    rows=[]
    for c in cases:
        out=verify_case(*c);out['case']=list(map(str,c));rows.append(out);print(out,flush=True)
    (Path(__file__).resolve().parent/'log1169_quadratic_validation.json').write_text(json.dumps(rows,indent=2))
