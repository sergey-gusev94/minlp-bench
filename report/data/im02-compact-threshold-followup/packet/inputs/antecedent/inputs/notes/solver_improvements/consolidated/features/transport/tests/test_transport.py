"""Authored bounded pure tests; NOT EXECUTED in the implementation phase."""
from dataclasses import replace
from fractions import Fraction as F
from itertools import combinations, product
import os
from pathlib import Path
import subprocess
import sys
import time
import types

import pytest
from transport import (Source, Row, Refusal, compile_plan, verify_plan,
                       compile_model, projection, verify_projection, admits,
                       metric, monge, build_scip, build_discopt)
from transport.native import preflight


def source_for(B, unary=None, extra=()):
    r, s = len(B), len(B[0]); n = r+s
    objective = {(i, r+j): F(B[i][j]) for i in range(r) for j in range(s) if B[i][j]}
    for i, value in enumerate(unary or [0]*n):
        if value:
            objective[(i,)] = F(value)
    rows = (Row('==', tuple([((), F(-1))]+[((i,), F(1)) for i in range(r)])),
            Row('==', tuple([((), F(-1))]+[((j,), F(1)) for j in range(r,n)])))
    return Source(tuple('x'+str(i) for i in range(n)), tuple(objective.items()), rows+tuple(extra))


def value(poly, point):
    total = F(0)
    for monomial, coefficient in poly:
        term = coefficient
        for index in monomial:
            term *= point[index]
        total += term
    return total


def solve_square(A, b):
    # Test-only independent rational vertex enumeration, not a project solver.
    n = len(b); a = [list(row)+[rhs] for row,rhs in zip(A,b)]
    for j in range(n):
        pivot = next((i for i in range(j,n) if a[i][j]), None)
        if pivot is None:
            return None
        a[j],a[pivot] = a[pivot],a[j]
        scale = a[j][j]; a[j] = [v/scale for v in a[j]]
        for i in range(n):
            if i != j:
                factor = a[i][j]; a[i] = [v-factor*w for v,w in zip(a[i],a[j])]
    return tuple(row[-1] for row in a)


def coupling_value(B, x, y):
    r,s=len(x),len(y); dimension=r+s-1; best=None
    cells=list(product(range(r),range(s)))
    rhs=tuple(x)+tuple(y[:-1])
    for basis in combinations(cells,dimension):
        matrix=[[F(a==i) for a,b in basis] for i in range(r)]
        matrix += [[F(b==j) for a,b in basis] for j in range(s-1)]
        z=solve_square(matrix,rhs)
        if z is None or any(v<0 for v in z):
            continue
        cost=sum(F(B[i][j])*v for (i,j),v in zip(basis,z))
        best=cost if best is None else min(best,cost)
    if best is None:
        raise AssertionError('coupling vertex missing')
    return best


def lifted_value(model, original):
    n=len(original); k=len(model.names)-n
    if k>4:
        raise AssertionError('test enumeration cap')
    rows=[]
    for row in model.rows:
        co=dict(row.polynomial)
        rhs=-co.get((),F(0))-sum(co.get((i,),F(0))*v for i,v in enumerate(original))
        a=tuple(co.get((n+i,),F(0)) for i in range(k))
        if row.sense in ('<=','=='):rows.append((a,rhs))
        if row.sense in ('>=','=='):rows.append((tuple(-v for v in a),-rhs))
    for j in range(k):
        rows.append((tuple(F(i==j) for i in range(k)),F(1)))
        rows.append((tuple(F(-int(i==j)) for i in range(k)),F(0)))
    if k==0:
        return value(model.objective,original) if all(rhs>=0 for a,rhs in rows) else None
    best=None
    for basis in combinations(rows,k):
        z=solve_square([a for a,b in basis],[b for a,b in basis])
        if z is None or any(sum(a[i]*z[i] for i in range(k))>b for a,b in rows):
            continue
        cost=value(model.objective,tuple(original)+z)
        best=cost if best is None else min(best,cost)
    return best


@pytest.mark.parametrize('form',['transport_full','transport_sparse','ordered_metric','monge'])
def test_metric_assignments_and_fractional_lp_against_coupling_vertices(form):
    t=[0,2,5]; p=[2,-1,3]; q=[0,4,-2]
    B=[[p[i]+q[j]+abs(t[i]-t[j]) for j in range(3)] for i in range(3)]
    source=source_for(B); plan=compile_plan(source,form=form); model=compile_model(source,plan)
    assert plan.status=='applied' and verify_plan(source,plan)
    assert model.rows[:len(source.rows)]==source.rows
    for i,j in product(range(3),repeat=2):
        point=tuple(F(k==i) for k in range(3))+tuple(F(k==j) for k in range(3))
        assert lifted_value(model,point)==source.check_point(point)==B[i][j]
    for x,y in [((F(1,2),F(1,2),F(0)),(F(0),F(1,2),F(1,2))),
                ((F(1,4),F(1,2),F(1,4)),(F(1,2),F(1,4),F(1,4)))]:
        assert lifted_value(model,x+y)==coupling_value(B,x,y)


def test_sparse_rectangular_monge_and_positive_sign_refusal():
    B=[[1,4,2],[-2,-1,-4]]  # mixed differences -2,-1
    source=source_for(B); plan=compile_plan(source,form='monge'); model=compile_model(source,plan)
    assert plan.blocks[0].kind=='monge' and len(plan.blocks[0].curvature)==2
    x=(F(1,2),F(1,2)); y=(F(1,4),F(1,2),F(1,4))
    assert lifted_value(model,x+y)==coupling_value(B,x,y)
    for i,j in product(range(2),range(3)):
        point=tuple(F(k==i) for k in range(2))+tuple(F(k==j) for k in range(3))
        assert lifted_value(model,point)==B[i][j]
    transposed=[list(column) for column in zip(*B)]
    other=source_for(transposed)
    other_model=compile_model(other,compile_plan(other,form='monge'))
    assert lifted_value(other_model,y+x)==coupling_value(transposed,y,x)
    first=plan.blocks[0].curvature[0]
    changed=replace(plan.blocks[0],curvature=((first[0],first[1],first[2]+1),)+plan.blocks[0].curvature[1:])
    with pytest.raises(Refusal):verify_plan(source,replace(plan,blocks=(changed,)))
    with pytest.raises(Refusal,match='positive'):
        monge([[F(0),F(0)],[F(0),F(1)]])
    bad=source_for([[0,0],[0,1]])
    assert compile_plan(bad,form='monge').status=='no_change'
    with pytest.raises(Refusal):
        metric([[F(0),F(-1)],[F(-1),F(0)]])


@pytest.mark.parametrize('form',['center','transport_full','transport_sparse','ordered_metric','monge'])
def test_additive_empty_residual_has_no_lift(form):
    B=[[3,5],[7,9]]; source=source_for(B)
    plan=compile_plan(source,form=form); model=compile_model(source,plan)
    assert plan.status=='applied' and plan.blocks[0].kind=='affine'
    assert model.names==source.names and model.rows==source.rows
    for i,j in product(range(2),repeat=2):
        point=tuple(F(k==i) for k in range(2))+tuple(F(k==j) for k in range(2))
        assert value(model.objective,point)==B[i][j]


def test_hall_adversarial_and_complete_tiny_graph_panel():
    cells=tuple(product(range(2),range(3)))
    masses_a=[(F(i,2),F(2-i,2)) for i in range(3)]
    masses_b=[(F(i,2),F(j,2),F(2-i-j,2)) for i in range(3) for j in range(3-i)]
    for bits in product((0,1),repeat=6):
        E={cell for cell,bit in zip(cells,bits) if bit}; packet=projection(2,3,E)
        assert verify_projection(2,3,E,packet)
        for a,b in product(masses_a,masses_b):
            truth=True
            for subset_bits in product((0,1),repeat=2):
                subset=[i for i,bit in enumerate(subset_bits) if bit]
                neighbors={j for i in subset for j in range(3) if (i,j) not in E}
                truth=truth and sum(a[i] for i in subset)<=sum(b[j] for j in neighbors)
            assert admits(a,b,packet)==truth
    p=projection(2,2,[(0,0)])
    assert not admits((F(1),F(0)),(F(1),F(0)),p)
    with pytest.raises(Refusal):
        verify_projection(2,2,[(0,1)],p)
    with pytest.raises(Refusal,match='cover'):
        projection(12,12,[(i,i) for i in range(12)])


@pytest.mark.parametrize('form',['transport_full','transport_sparse'])
def test_source_bound_plan_rejects_changed_coefficients_indices_anchors_and_rows(form):
    source=source_for([[1,3,4],[2,8,6],[4,5,9]])
    plan=compile_plan(source,form=form); block=plan.blocks[0]
    edge=block.residual[0]
    altered=replace(block,residual=((edge[0],edge[1],edge[2]+1),)+block.residual[1:])
    with pytest.raises(Refusal):verify_plan(source,replace(plan,blocks=(altered,)))
    with pytest.raises(Refusal):verify_plan(source,replace(plan,blocks=(replace(block,anchor=(99,0)),)))
    with pytest.raises(Refusal):verify_plan(source,replace(plan,blocks=(replace(block,g=block.h),)))
    with pytest.raises(Refusal):verify_plan(replace(source,names=tuple(reversed(source.names))),plan)
    changed_group=replace(plan.groups[0],indices=tuple(reversed(plan.groups[0].indices)))
    with pytest.raises(Refusal):verify_plan(source,replace(plan,groups=(changed_group,)+plan.groups[1:]))
    with pytest.raises(Refusal):verify_plan(replace(source,identity=('other-source',)),plan)
    extra=Row('<=',(((0,),F(1)),((3,),F(1)),((),F(-1))))
    with pytest.raises(Refusal):verify_plan(replace(source,rows=source.rows+(extra,)),plan)
    if block.projection and block.projection.cuts:
        with pytest.raises(Refusal):
            verify_plan(source,replace(plan,blocks=(replace(block,projection=replace(block.projection,cuts=())),)))


def test_unequal_cardinality_no_transport_and_original_rows_retained():
    source=source_for([[1,3],[2,5]])
    first=Row('==',(((0,),F(1)),((1,),F(1)),((),F(-2))))
    source=replace(source,rows=(first,source.rows[1]))
    for form in ('transport_full','transport_sparse','ordered_metric','monge'):
        plan=compile_plan(source,form=form)
        assert plan.status=='no_change' and compile_model(source,plan).objective==source.objective
    centered=compile_model(source,compile_plan(source,form='center'))
    for selected in (2,3):
        point=(F(1),F(1),F(selected==2),F(selected==3))
        assert value(centered.objective,point)==source.check_point(point)
    side=Row('<=',(((0,),F(1)),((2,),F(1)),((),F(-1))))
    supported=source_for([[1,2],[2,1]],extra=(side,))
    target=compile_model(supported,compile_plan(supported,form='ordered_metric'))
    assert target.rows[:3]==supported.rows


@pytest.mark.parametrize('form,unary',[('ordered_metric',2**53),('transport_full',1),('transport_sparse',1)])
def test_nonexportable_derived_coefficient_refuses_before_native_import(monkeypatch,form,unary):
    A=2**53; source=source_for([[0,A],[A,2]],[0,unary,0,0])
    plan=compile_plan(source,form=form)
    with pytest.raises(Refusal,match='representable'):
        preflight(compile_model(source,plan),deadline=time.perf_counter()+10)
    fake=types.ModuleType('scip_runtime')
    def forbidden():raise AssertionError('native construction was attempted')
    fake.new_model=forbidden
    monkeypatch.setitem(sys.modules,'scip_runtime',fake)
    for build in (build_scip,build_discopt):
        result=build(source,form=form,deadline=time.perf_counter()+10)
        assert result.status=='declined' and result.handle is None and 'representable' in result.reason


def test_no_match_identity_and_explicit_guards_under_optimized_python():
    features=Path(__file__).resolve().parents[2]
    code='''from dataclasses import replace
from fractions import Fraction as F
from transport import Source,Row,compile_plan,compile_model,verify_plan,Refusal
from transport.native import exact_float
s=Source(('x','y'),(((0,1),F(1,10)),),())
p=compile_plan(s,form='monge')
if p.status!='no_change' or compile_model(s,p).objective!=s.objective:raise RuntimeError('no-match changed')
try:exact_float(F(2**53+1))
except Refusal:pass
else:raise RuntimeError('rounded export admitted')
try:verify_plan(replace(s,identity=('stale',)),p)
except Refusal:pass
else:raise RuntimeError('stale source admitted')
'''
    environment={**os.environ,'PYTHONDONTWRITEBYTECODE':'1','PYTHONPATH':str(features)}
    # Authored only: this subprocess must wait for root's test release.
    subprocess.run([sys.executable,'-O','-c',code],env=environment,check=True,timeout=10)
