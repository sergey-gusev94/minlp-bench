from fractions import Fraction as Q
from itertools import product,combinations
import random
import pytest
from concave_extensions1076 import IdenticalSqrtCaps,normalized_resource_lower,normalized_cost_certificate,sqrt_pair_feasible,sqrt_projected_domain,solve_simplex_sqrt_linear
from test_concave1074 import independent_root,compositions


def box_vertices(caps,d):
    n=len(caps);out=set()
    for j in range(n):
        others=[i for i in range(n) if i!=j]
        for mask in product((0,1),repeat=n-1):
            z=[Q(0)]*n
            for i,b in zip(others,mask):z[i]=caps[i]*b
            z[j]=d-sum(z)
            if 0<=z[j]<=caps[j]:out.add(tuple(z))
    return out


def sqrt_cost(lam,z):
    values=[independent_root(l*v) for l,v in zip(lam,z)]
    return sum(v[0] for v in values),sum(v[1] for v in values)


@pytest.mark.parametrize('seed',range(240))
def test_heterogeneous_caps_by_exhaustive_vertices(seed):
    rng=random.Random(seed);n=rng.randrange(1,8);caps=tuple(Q(rng.randrange(0,13),rng.randrange(1,6)) for _ in range(n));d=Q(rng.randrange(0,25),rng.randrange(1,7));lam=Q(rng.randrange(1,8),rng.randrange(1,5));B=Q(rng.randrange(-2,20),3)
    out=IdenticalSqrtCaps(caps,lam).minimum(d,B,bits=rng.choice([1,32,96]));vs=box_vertices(caps,d)
    if not vs:assert out.status=='infeasible' and out.minimum is None;return
    values=[sqrt_cost([lam]*n,z) for z in vs];lo=min(v[0] for v in values);hi=min(v[1] for v in values)
    assert out.minimum.lower<=hi and out.minimum.upper>=lo
    assert out.resource_allocation in vs
    al,au=sqrt_cost([lam]*n,out.resource_allocation);assert al<=hi and au>=lo
    if out.status=='infeasible':assert lo>B
    if out.status=='feasible_for_pair':assert hi<=B


@pytest.mark.parametrize('seed',range(180))
def test_cost_normalized_bound_against_original_vertices(seed):
    rng=random.Random(3000+seed);n=rng.randrange(1,7);a=tuple(Q(rng.randrange(1,6),rng.randrange(1,4)) for _ in range(n));r=tuple(Q(rng.randrange(1,6),rng.randrange(1,4)) for _ in range(n));u=tuple(Q(rng.randrange(0,8),rng.randrange(1,4)) for _ in range(n));D=Q(rng.randrange(0,20),rng.randrange(1,5));B=Q(rng.randrange(-1,20),3)
    d=normalized_resource_lower(a,r,u,D);out=normalized_cost_certificate(a,r,u,D,B)
    vertices=box_vertices(tuple(ri*ui for ri,ui in zip(r,u)),D)
    if not vertices:assert d is None and out.status=='infeasible';return
    exact=min(sum(ai*ai*wi/ri for ai,ri,wi in zip(a,r,w)) for w in vertices);assert d==exact
    values=[sqrt_cost(tuple(ai*ai/ri for ai,ri in zip(a,r)),w) for w in vertices];lo=min(v[0] for v in values);hi=min(v[1] for v in values)
    assert out.minimum.lower<=hi and out.resource_allocation is None
    if out.status=='infeasible':assert lo>B
    else:assert out.status=='not_excluded'


@pytest.mark.parametrize('seed',range(240))
def test_algebraic_domain_and_sign_guard_against_original_roots(seed):
    rng=random.Random(4000+seed);left=Q(rng.randrange(1,10),rng.randrange(1,5));right=Q(rng.randrange(1,10),rng.randrange(1,5));d=Q(rng.randrange(1,8),rng.randrange(1,4));B=Q(rng.randrange(-1,16),rng.randrange(1,5));dom=sqrt_projected_domain(left,right,d,B,bits=rng.choice([0,4,32,96]))
    for k in range(65):
        t=d*Q(k,64);lo,hi=sqrt_cost([left,right],[t,d-t]);predicate=sqrt_pair_feasible(left,right,d,B,t)
        if hi<=B:assert predicate
        if lo>B:assert not predicate
        if predicate:assert any(a<=t<=b for a,b in dom.outer)
    for a,b in dom.inner:
        for k in range(9):
            t=a+(b-a)*Q(k,8);assert sqrt_pair_feasible(left,right,d,B,t)
            assert sqrt_cost([left,right],[t,d-t])[0]<=B


def test_extraneous_root_and_singleton():
    dom=sqrt_projected_domain(4,1,1,Q(6,5));assert len(dom.outer)==1 and dom.outer[0][1]<Q(1,10)
    fake=(dom.roots[1].lower+dom.roots[1].upper)/2;assert not sqrt_pair_feasible(4,1,1,Q(6,5),fake)
    single=sqrt_projected_domain(4,1,1,1);assert single.outer==((Q(0),Q(0)),)
    whole=sqrt_projected_domain(2,2,1,2);assert whole.outer==((Q(0),Q(1)),)
    assert sqrt_pair_feasible(1,1,1,Q(7,5),Q(9,25))
    assert sqrt_pair_feasible(1,1,1,Q(7,5),Q(16,25))


@pytest.mark.parametrize('seed',range(100))
def test_global_simplex_solver_independent_level_polytope_check(seed):
    rng=random.Random(5000+seed);n=rng.randrange(2,7);lam=tuple(Q(rng.randrange(1,8),rng.randrange(1,4)) for _ in range(n));obj=tuple(Q(rng.randrange(-5,7),rng.randrange(1,4)) for _ in range(n));d=Q(rng.randrange(1,5));B=Q(rng.randrange(1,14),3);tol=Q(1,10**12)
    out=solve_simplex_sqrt_linear(lam,obj,d,B,tol)
    if out.status=='infeasible':assert all(independent_root(l*d)[0]>B for l in lam);return
    assert out.status=='epsilon_optimal' and out.upper-out.lower<=tol
    z=out.allocation;assert sum(z)==d and all(v>=0 for v in z)
    assert sum(v!=0 for v in z)<=2 and sum(o*v for o,v in zip(obj,z))==out.upper
    active=[i for i,v in enumerate(z) if v]
    if len(active)==1:assert lam[active[0]]*d<=B*B
    else:
        i,j=active;assert sqrt_pair_feasible(lam[i],lam[j],d,B,z[i])
    # Independent lower-bound test: enumerate vertices of the simplex clipped
    # by an objective level BELOW the reported lower bound. No root formula.
    target=out.lower-Q(1,10**20);costs=[]
    for i in range(n):
        if obj[i]*d<=target:costs.append(independent_root(lam[i]*d))
    for i,j in combinations(range(n),2):
        if obj[i]==obj[j]:continue
        t=(target-obj[j]*d)/(obj[i]-obj[j])
        if 0<=t<=d:costs.append(sqrt_cost([lam[i],lam[j]],[t,d-t]))
    assert all(lo>B for lo,hi in costs)


def test_simplex_accuracy_scope_and_refinement():
    out=solve_simplex_sqrt_linear([4,1,2],[0,10**100,2*10**100],1,Q(6,5),Q(1,10**9),bits=8,max_bits=512)
    assert out.status=='epsilon_optimal' and out.bits>8 and out.upper-out.lower<=Q(1,10**9)
    bounded=solve_simplex_sqrt_linear([4,1],[0,1],1,Q(6,5),Q(1,10**50),bits=0,max_bits=0)
    assert bounded.status=='bounded_accuracy_not_reached' and bounded.upper>=bounded.lower
    single=solve_simplex_sqrt_linear([1],[-2],1,1);assert single.lower==single.upper==-2


def test_invalid_extension_inputs():
    for caps,scale in [([],1),([-1],1),([1],0)]:
        with pytest.raises(ValueError):IdenticalSqrtCaps(caps,scale)
    with pytest.raises(ValueError):IdenticalSqrtCaps([1]).minimum(-1,1)
    with pytest.raises(ValueError):sqrt_projected_domain(0,1,1,1)
    with pytest.raises(ValueError):normalized_resource_lower([1],[0],[1],1)
    with pytest.raises(ValueError):solve_simplex_sqrt_linear([1],[1],1,1,tolerance=0)
