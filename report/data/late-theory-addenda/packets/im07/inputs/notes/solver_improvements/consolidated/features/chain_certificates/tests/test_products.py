"""Proposed narrow checks. Authored only; do not run without root release.

No test selects a native solver, exports NL, changes sys.path, or loads archived
source files. Run this file in the package's existing pinned modeling context.
"""
from dataclasses import replace
from fractions import Fraction as Q
from itertools import product
import math
from pathlib import Path
import subprocess
import sys
import time

import discopt.modeling as dm
import pytest

from chain_certificates import Refusal, prepare, verify


def fixture(*, n=2, resource=4, cardinality=1, maximize=False, weights=None):
    m = dm.Model()
    z = m.continuous("z", lb=0, ub=1)
    weights = weights or (1,) * n
    blocks, objective = [], 7 - z * z
    for i, weight in enumerate(weights):
        cap = 4 / weight
        x = m.continuous(f"x{i}", lb=0, ub=cap)
        y = m.continuous(f"y{i}", lb=0, ub=cap)
        b = m.binary(f"b{i}")
        m.subject_to(y == x * z)
        m.subject_to(x <= cap * b)
        blocks.append((x, y, b))
        objective = objective + (i + 1) * x ** .5 - i * x + (1 - 3 * i) * y - .5 * i * b
    m.subject_to(sum(b for _, _, b in blocks) <= cardinality)
    m.subject_to(sum(w * x for w, (x, _, _) in zip(weights, blocks)) == resource)
    (m.maximize if maximize else m.minimize)(-objective if maximize else objective)
    return m, z, blocks


def prepared(m, **kwargs):
    return prepare(m, deadline=time.perf_counter() + 5, **kwargs)


@pytest.mark.parametrize("maximize", [False, True])
def test_analytic_monotone_control_and_objective_constant(maximize):
    m, _, _ = fixture(maximize=maximize)
    out = prepared(m)
    # Exactly one activity is on at amount 4. The second activity's state
    # derivative is -8-2z, so its minimum is at z=1. Its value is -5/2.
    assert out.authority == "exact_optimum"
    assert out.bound == (Q(5, 2) if maximize else Q(-5, 2))
    checked = verify(m, out.certificate, deadline=time.perf_counter() + 5)
    assert checked == out and out.point is not None


@pytest.mark.parametrize("resource,cardinality", [(0, 1), (1, 2), (4, 2), (5, 2)])
def test_small_independent_allocation_enumeration(resource, cardinality):
    m, _, _ = fixture(n=3, resource=resource, cardinality=cardinality)
    out = prepared(m)
    assert out.authority == "exact_optimum"
    values = []
    # This reference enumerates actual allocations and binary points, including
    # interior allocations and states, rather than the producer's role grammar.
    for amounts in product(range(5), repeat=3):
        if sum(amounts) != resource:
            continue
        for bits in product((0, 1), repeat=3):
            if sum(bits) > cardinality or any(x > 4 * b for x, b in zip(amounts, bits)):
                continue
            for z in (0, .25, .5, .75, 1):
                values.append(7 - z*z + sum((i+1)*math.sqrt(x)-i*x+(1-3*i)*x*z-.5*i*b
                                           for i, (x, b) in enumerate(zip(amounts, bits))))
    assert math.isclose(float(out.bound), min(values), abs_tol=1e-12)


def test_weighted_capacities_signed_empty_charge_and_fixed_state():
    m, z, _ = fixture(resource=0, weights=(1, 4))
    z.lb = z.ub = 0
    out = prepared(m)
    assert out.authority == "exact_optimum" and out.bound == Q(13, 2)
    # Resource zero still admits an empty on-selector with negative charge.
    assert out.point[-1] == 1
    m, _, _ = fixture(resource=1, weights=(1, 4))
    assert prepared(m).authority == "exact_optimum"


@pytest.mark.parametrize("maximize", [False, True])
def test_omitted_row_floor_is_separate_from_original_attainment(maximize):
    m, _, blocks = fixture(maximize=maximize)
    m.subject_to(blocks[1][0] <= 0)
    omitted = (len(m._constraints) - 1,)
    out = prepared(m, omitted_indices=omitted)
    assert out.authority == ("upper_bound" if maximize else "lower_bound")
    assert out.point is None and out.certificate.original_point is None
    assert prepared(m).authority == "none"
    forged = replace(out.certificate, authority="exact_optimum", original_point=out.certificate.core_point)
    with pytest.raises(Refusal):
        verify(m, forged, deadline=time.perf_counter() + 5)


def test_redundant_omitted_row_allows_complete_attainment():
    m, _, blocks = fixture()
    m.subject_to(blocks[1][0] <= 4)
    assert prepared(m, omitted_indices=(len(m._constraints) - 1,)).authority == "exact_optimum"


def test_coherent_changed_core_retaining_original_identity_is_rejected():
    m, _, _ = fixture()
    original = prepared(m).certificate
    objective = m._objective
    m.minimize(objective.expression + 1000)
    changed = prepared(m).certificate
    assert changed is not None
    m._objective = objective
    # Both data and floor come from a coherent alternate problem. Reusing the
    # complete original source identity cannot bless that alternate core data.
    forged = replace(changed, source=original.source)
    with pytest.raises(Refusal, match="canonical core data"):
        verify(m, forged, deadline=time.perf_counter() + 5)


def test_coherent_more_expensive_point_is_not_an_exact_lower_bound():
    m, _, _ = fixture()
    proof = prepared(m).certificate
    # A complete feasible point with value 9, and matching forged arithmetic,
    # still cannot replace the independently derived global floor -5/2.
    point = tuple(map(Q, (0, 4, 0, 1, 0, 0, 0)))
    forged = replace(proof, endpoints=((Q(0), Q(9)), (Q(1), Q(9))),
                     normalized_floor=Q(9), core_point=point, original_point=point)
    with pytest.raises(Refusal, match="independent endpoint"):
        verify(m, forged, deadline=time.perf_counter() + 5)


@pytest.mark.parametrize("mutation", ["domain", "row", "constant", "sense", "syntax"])
def test_full_source_replay_rejects_changed_payload(mutation):
    m, _, blocks = fixture()
    proof = prepared(m).certificate
    if mutation == "domain":
        blocks[0][0].ub = 3
    elif mutation == "row":
        m.subject_to(blocks[1][0] <= 0)
    elif mutation == "constant":
        m.minimize(m._objective.expression + 1)
    elif mutation == "sense":
        m.maximize(m._objective.expression)
    else:
        m.minimize(m._objective.expression + 0)
    with pytest.raises(Refusal):
        verify(m, proof, deadline=time.perf_counter() + 5)


@pytest.mark.parametrize("variant", ["hidden", "extra_variable", "extra_row", "product_domain", "irrational", "state_convex", "infinite_domain", "input_cap"])
def test_scope_refusals(variant):
    m, z, blocks = fixture()
    x, y, _ = blocks[0]
    if variant == "hidden":
        m.add_linear_constraints([[1.]], x, "<=", 0.)
    elif variant == "extra_variable":
        m.continuous("extra", lb=0, ub=1)
    elif variant == "extra_row":
        m.subject_to(x <= 0)
    elif variant == "product_domain":
        y.ub = 1
    elif variant == "irrational":
        m._constraints[-1] = sum(xx for xx, _, _ in blocks) == 2
    elif variant == "state_convex":
        m.minimize(m._objective.expression + 2*z*z)
    elif variant == "infinite_domain":
        x.ub = math.inf
    else:
        m, _, _ = fixture(n=9)
    assert prepared(m).authority == "none"


@pytest.mark.parametrize("power", [False, True])
def test_zero_factor_and_zero_exponent_never_erase_restricted_operand(power):
    m, z, _ = fixture()
    z.lb = -1
    restricted = z ** .5
    extra = restricted ** 0 if power else 0 * restricted
    m.minimize(m._objective.expression + extra)
    assert prepared(m).authority == "none"


@pytest.mark.parametrize("bulk", [False, True])
def test_known_infeasible_first_control_branch_is_never_certified(bulk):
    # Complete corrected-recognizer half-power template, then c0<=0 although
    # c0>=1. This port deliberately refuses growth chains, including this
    # historical unsafe-ordinary-row-extractor branch.
    m = dm.Model()
    k = [m.continuous(f"k{i}", lb=1, ub=64) for i in range(3)]
    c = [m.continuous(f"c{i}", lb=1, ub=63) for i in range(2)]
    y = [m.continuous("y0", lb=8, ub=8), m.continuous("y1", lb=1, ub=16),
         m.continuous("y2", lb=6, ub=8)]
    b = m.binary("b")
    theta = m.continuous("theta", lb=-200, ub=0)
    for i in range(3):
        m.subject_to(y[i] == 2*k[i]**.5)
    for i in range(2):
        m.subject_to(k[i+1]+c[i] == .75*k[i]+y[i])
    m.subject_to(k[-1]+7*b == 16)
    m.subject_to(-sum(v**.5 for v in c) <= theta)
    m.subject_to(b <= 1)
    m.subject_to(c[0] <= 4)
    m.minimize(theta)
    if bulk:
        m.add_linear_constraints([[1.]], c[0], "<=", 0.)
    else:
        m.subject_to(c[0] <= 0)
    assert prepared(m).authority == "none"


def test_deadline_and_refused_preparation_have_no_bound_or_point():
    m, _, _ = fixture()
    expired = prepare(m, deadline=time.perf_counter() - 1)
    assert expired.authority == "none" and expired.bound is None and expired.point is None
    proof = prepared(m).certificate
    with pytest.raises(Refusal):
        verify(m, proof, deadline=time.perf_counter() - 1)


def test_interrupted_complete_category_scan_cannot_issue_a_partial_floor():
    # There are 4^8 role tuples at each endpoint and 4480 feasible role tuples
    # each requiring eight additions. Two endpoints exceed the fixed 200000
    # operation cap even before source capture and replay overhead.
    m, _, _ = fixture(n=8, resource=13, cardinality=8)
    out = prepared(m)
    assert out.authority == "none" and out.bound is None and out.certificate is None
    assert "work or deadline" in out.reason


def test_exact_arithmetic_bit_refusal_keeps_no_authority():
    m, _, _ = fixture()
    expression = m._objective.expression
    smallest = float.fromhex("0x0.0000000000001p-1022")
    for _ in range(8):
        expression = expression * smallest
    m.minimize(expression)
    out = prepared(m)
    assert out.authority == "none" and out.bound is None and out.certificate is None
    assert "bit limit" in out.reason


def test_coherent_corruption_also_fails_under_optimized_python():
    # This subprocess uses only the inherited package/runtime environment.
    # No PYTHONPATH, source loader or sys.path edit is introduced.
    script = """
from dataclasses import replace
import time
from chain_certificates import Refusal, prepare, verify
from chain_certificates.tests.test_products import fixture
from chain_certificates.tests.test_steady_chain import chain
from chain_certificates import prepare_steady_chain, verify_steady_chain
m, _, _ = fixture()
original = prepare(m, deadline=time.perf_counter()+5).certificate
if original is None: raise RuntimeError('fixture did not prepare')
objective = m._objective
m.minimize(objective.expression + 1000)
changed = prepare(m, deadline=time.perf_counter()+5).certificate
if changed is None: raise RuntimeError('alternate fixture did not prepare')
m._objective = objective
try:
    verify(m, replace(changed, source=original.source), deadline=time.perf_counter()+5)
except Refusal:
    pass
else:
    raise RuntimeError('coherent altered core accepted')
m, _ = chain()
original = prepare_steady_chain(m, deadline=time.perf_counter()+5).certificate
if original is None: raise RuntimeError('chain fixture did not prepare')
changed = replace(original, data=replace(original.data, constant=original.data.constant+1000),
                  normalized_floor=original.normalized_floor+1000)
try:
    verify_steady_chain(m, changed, deadline=time.perf_counter()+5)
except Refusal:
    pass
else:
    raise RuntimeError('coherent altered chain accepted')
"""
    completed = subprocess.run([sys.executable, "-O", "-c", script], check=False,
                               capture_output=True, text=True, timeout=20, cwd=Path.cwd())
    assert completed.returncode == 0, completed.stderr
