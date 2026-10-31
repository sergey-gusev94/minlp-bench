from fractions import Fraction as Q
from itertools import combinations
import random
import pytest
from concave_shifted1079 import ShiftedSqrtBudget
from test_concave1074 import independent_root,compositions
from test_concave1077 import box_vertices


def actual_cost(a,x):
    vals=[independent_root(ai*ai*xi) for ai,xi in zip(a,x)]
    return sum(v[0] for v in vals),sum(v[1] for v in vals)


@pytest.mark.parametrize('seed',range(300))
def test_shifted_cap_against_whole_vertex_costs(seed):
    rng=random.Random(6000+seed);n=rng.randrange(1,8);a=tuple(Q(rng.randrange(1,7),rng.randrange(1,4)) for _ in range(n));c=tuple(Q(rng.randrange(1,7),rng.randrange(1,4)) for _ in range(n));l=tuple(Q(rng.randrange(0,12),rng.randrange(1,5)) for _ in range(n));delta=Q(rng.randrange(0,9),rng.randrange(1,4));d=max(Q(1,10),sum(ci*li for ci,li in zip(c,l))+delta);M=Q(rng.randrange(0,10),rng.randrange(1,5));B=Q(rng.randrange(0,80),3);m=ShiftedSqrtBudget(a,c,l,d,B);out=m.common_cap(M,bits=rng.choice([0,3,32,96]))
    if m.delta<=0:points=[l]
    else:points=[tuple(li+zi/ci for li,zi,ci in zip(l,z,c)) for z in box_vertices([M]*n,m.delta)]
    if not points:assert out.status=='infeasible' and out.minimum is None;return
    values=[actual_cost(a,x) for x in points];lo=min(v[0] for v in values);hi=min(v[1] for v in values)
    assert out.minimum.lower<=hi and out.minimum.upper>=lo
    x=out.original_point;assert x in points
    # The returned point minimizes the upper surrogate, not necessarily the
    # exact objective. Only its own certified cost must lie below the upper.
    xl,xu=actual_cost(a,x);assert xl<=out.minimum.upper
    if out.status=='infeasible':assert lo>B
    if out.status=='feasible_for_pair':assert xu<=B


@pytest.mark.parametrize('seed',range(150))
def test_shifted_subset_exact_projection(seed):
    rng=random.Random(7000+seed);n=rng.randrange(2,7);a=tuple(Q(rng.randrange(1,6)) for _ in range(n));c=tuple(Q(rng.randrange(1,6)) for _ in range(n));l=tuple(Q(rng.randrange(0,6),3) for _ in range(n));delta=Q(rng.randrange(1,6),2);d=sum(ci*li for ci,li in zip(c,l))+delta;m=ShiftedSqrtBudget(a,c,l,d,20);t=tuple(range(rng.randrange(1,n)));other=tuple(i for i in range(n) if i not in t)
    for share in [Q(0),Q(1,4),Q(1,2),Q(1)]:
        s=delta*share;out=m.subset_value(t,s,bits=rng.choice([0,3,96]));values=[]
        for i in t:
            for j in other:
                x=list(l);x[i]+=s/c[i];x[j]+=(delta-s)/c[j];values.append(actual_cost(a,x))
        assert out.lower<=min(v[1] for v in values) and out.upper>=min(v[0] for v in values)


@pytest.mark.parametrize('seed',range(100))
def test_shifted_dominance_and_affine_gap_rows(seed):
    rng=random.Random(8000+seed);n=rng.randrange(2,5);a=tuple(Q(rng.choice([1,2])) for _ in range(n));c=tuple(Q(rng.choice([1,2])) for _ in range(n));l=tuple(Q(rng.randrange(0,5),2) for _ in range(n));delta=Q(1);d=sum(ci*li for ci,li in zip(c,l))+delta;base=actual_cost(a,l)[0];B=Q(base.numerator//base.denominator)+rng.choice([Q(3,2),Q(2),Q(5,2)]);m=ShiftedSqrtBudget(a,c,l,d,B);u=tuple(li+rng.choice([Q(1,2),Q(1),Q(2)])/ci for li,ci in zip(l,c));dom=m.dominance(u);t=tuple(range(rng.randrange(1,n)));rows=m.subset_gap(t,Q(1,4),Q(3,4))
    for total in [Q(1),Q(3,2)]:
        for parts in compositions(6,n):
            z=tuple(total*Q(v,6) for v in parts);x=tuple(li+zi/ci for li,zi,ci in zip(l,z,c));lo,hi=actual_cost(a,x)
            if hi>B:continue
            if all(xi<=ui for xi,ui in zip(x,u)):
                assert not dom['infeasible']
                if dom['unique_dominant']:
                    anchors=[i for i,v in enumerate(z) if 2*v>total];assert len(anchors)==1 and anchors[0] in dom['anchors']
                    assert any(sum(ai*xi for ai,xi in zip(coef,x))<=rhs for coef,rhs in dom['rows'])
            if rows:assert any(sum(ai*xi for ai,xi in zip(coef,x))<=rhs for coef,rhs in rows)


def test_joint_difference_need_not_bound_increment():
    m=ShiftedSqrtBudget([1],[1],[Q(39,10)],Q(41,10),Q(21,10));base=m._baseline(0)[0];new=m._eval(0,Q(1,5),0);difference=new.lower-base.lower
    true_new=independent_root(Q(41,10));true_old=independent_root(Q(39,10));assert difference>true_new[1]-true_old[0]
    result=m.common_cap(Q(1,5),bits=0);assert result.minimum.lower<=true_new[1] and result.minimum.upper>=true_new[0]


def test_shifted_mandatory_cost_and_zero_residual():
    assert ShiftedSqrtBudget([1,10],[1,1],[0,1],2,Q(21,2)).common_cap(2).status=='infeasible'
    m=ShiftedSqrtBudget([1,1],[1,1],[1,1],1,2);assert m.common_cap(0).status=='feasible_for_pair';assert not m.dominance()['unique_dominant']
    with pytest.raises(ValueError):m.subset_value([0],0)


def test_shifted_invalid_inputs():
    for a,c,l,d in [([],[],[],1),([1],[1],[-1],1),([0],[1],[0],1),([1],[1],[0],0)]:
        with pytest.raises(ValueError):ShiftedSqrtBudget(a,c,l,d,1)
    m=ShiftedSqrtBudget([1,1],[1,1],[0,0],1,1)
    with pytest.raises(ValueError):m.common_cap(-1)
    with pytest.raises(ValueError):m.dominance([-1,1])
    with pytest.raises(ValueError):m.subset_value([0,0],Q(1,2))
    with pytest.raises(TypeError):m.subset_value([True],Q(1,2))
