from fractions import Fraction as Q
import random
import pytest
from curvature_log1167 import minimum
from curvature_sqrt1119 import minimum as quadratic
from test_power1087 import independent_power

@pytest.mark.parametrize('seed',range(1600))
def test_linear_candidate_matches_full_quadratic_pattern_enumeration(seed):
    r=random.Random(seed);n=r.randrange(1,25);L=r.choice([Q(1,100),Q(1,16),Q(1,4),Q(1)]);U=r.choice([Q(1),Q(4),Q(9)]);U=max(L,U);d=n*L+(n*U-n*L)*Q(r.randrange(0,21),20);B=Q(r.randrange(0,5*n+1),2);q=r.choice([-3,-2,-1,2,3,4]);bits=r.choice([8,96,128])
    a=minimum(n,L,U,d,B,q,bits);b=quadratic(n,L,U,d,B,q,bits)
    assert a.status==b.status
    if a.value:
        assert a.value.lower<=b.value.upper and b.value.lower<=a.value.upper
        w=a.witness;assert len(w)==n and sum(w)==d and all(L<=v<=U for v in w)
        assert sum(v**q for v in w)==a.value.upper
        assert sum(independent_power(v,Q(1,2),220)[1] for v in w)<=B+Q(1,2**190)
    assert a.patterns<=1 and a.count_checks<=n.bit_length()


def test_exceptional_zero_coefficient_and_endpoint_cases():
    for n in range(2,12):
        for s in range(n+1):
            L,U=Q(1),Q(4);d=n+3*s;B=n+s
            for q in [-1,2]:
                a=minimum(n,L,U,d,B,q);b=quadratic(n,L,U,d,B,q)
                assert a.value and a.value==b.value and a.value.lower==Q(n-s)+Q(s)*Q(4)**q
    assert minimum(1,1,4,2,1).status=='infeasible'
    assert minimum(1,1,4,2,2).value.lower==Q(1,2)
    with pytest.raises(ValueError):minimum(2,1,4,4,3,1)


def test_compact_large_count_and_orientation_invariance():
    for q in [-3,-2,-1,2,3,4]:
        a=minimum(10**9, Q(1,4), 4, 10**9, Q(9*10**9,10),q,expand=False)
        assert a.value and a.witness is None and a.count_checks<=30 and a.patterns==1
        r,s,k,x,y=a.descriptor
        assert r+s+k==10**9 and r*Q(1,4)+s*4+(k-1)*x+y==10**9
    for B in [Q(13,4),Q(7,2),Q(15,4)]:
        for qs in [(-3,-2,-1),(2,3,4)]:
            results=[minimum(4,Q(1,4),4,4,B,q) for q in qs]
            assert all(z.witness==results[0].witness for z in results)
