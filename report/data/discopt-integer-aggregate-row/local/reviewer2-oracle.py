"""Independent source-level exact grid and public solve-state review checks."""
import itertools
import os
import random

import numpy as np

from discopt import Model
from discopt._integer_aggregate_row import derive_rows
from discopt.modeling.core import BinaryOp, Constant
from discopt.solver import solve_model

rng = random.Random(619273)
checked = 0
for trial in range(240):
    m = Model("review-independent")
    scalar = m.integer("x", lb=-3, ub=3)
    array = m.integer("v", shape=(2, 2), lb=-3, ub=3)
    coords = [scalar, array[0, 0], array[-1, -1]]
    weights = [rng.randrange(-6, 7) for _ in coords]
    if not any(weights):
        weights[1] = -3
    offset, linear, bound = rng.randrange(-8, 9), rng.randrange(-7, 8), rng.randrange(-10, 31)
    scale4 = (1, 2, 8)[trial % 3]
    t = 0.5 * offset
    for weight, coordinate in zip(weights, coords):
        t = t + (0.25 * weight) * coordinate
    q = (0.25 * scale4) * t**2 + (0.5 * linear) * t
    if trial % 3 == 0:
        m.subject_to(q <= 0.125 * bound)
    elif trial % 3 == 1:
        m.subject_to(-q >= -0.125 * bound)
    else:
        m.subject_to(q == 0.125 * bound)
    original = tuple(m._constraints)
    cuts, stats = derive_rows(m)
    assert len(cuts) == 1, (trial, stats)
    assert all(a is b for a, b in zip(original, m._constraints))
    cut = cuts[0]
    for point in itertools.product(range(-3, 4), repeat=3):
        values = {(id(scalar), 0): point[0], (id(array), 0): point[1], (id(array), 3): point[2]}
        t4 = sum(weight * value for weight, value in zip(weights, point)) + 2 * offset
        polynomial64 = scale4 * t4**2 + 8 * linear * t4 - 8 * bound
        actual = sum(weight * values[id(var), flat] for (var, flat), weight in zip(cut.coordinates, cut.weights))
        assert (polynomial64 <= 0) == (cut.lower <= actual <= cut.upper), (trial, point, cut)
        checked += 1

# A shared DAG must stop by the bounded visit/depth contract rather than expand
# indefinitely. This exercises supported syntax only, so unsupported operators
# cannot supply an accidental fast refusal.
m = Model("shared-dag")
x = m.integer("x", lb=-2, ub=2)
expr = x
for _ in range(80):
    expr = BinaryOp("+", expr, expr)
m._constraints.append(BinaryOp("**", expr, Constant(2)) <= 1)
assert derive_rows(m)[0] == []

os.environ.update(DISCOPT_INTEGER_AGGREGATE_ROW="1", DISCOPT_MILP_CONCURRENT_CROSS="0")
for direct in (False, True):
    m = Model("actual-retained-equality")
    x = m.integer("x", lb=-2, ub=2)
    z = m.continuous("z", lb=0, ub=10)
    m.subject_to(x**2 == 4)
    m.subject_to(z >= x**2)
    m.minimize(z)
    source = tuple(m._constraints)
    objective = m._objective
    call = solve_model if direct else lambda model, **kw: model.solve(**kw)
    for _ in range(2):
        result = call(m, time_limit=100, deterministic=True, max_nodes=100)
        assert result.status == "optimal" and abs(result.objective - 4) < 1e-6
        assert result.solver_stats["integer_aggregate_row/cuts"] == 1
        assert abs(float(np.asarray(result.x["x"])) ** 2 - 4) < 1e-6
        assert len(m._constraints) == len(source)
        assert all(a is b for a, b in zip(source, m._constraints))
        assert m._objective is objective
        assert result.constraint_duals is None and result.infeasibility_certificate is None
    try:
        call(m, solver="no-such-engine", time_limit=100)
    except ValueError:
        pass
    else:
        raise AssertionError("native selector validation was bypassed")
    assert len(m._constraints) == len(source)
    assert all(a is b for a, b in zip(source, m._constraints))

print(f"PASS: 240 exact signed dyadic source rows, {checked} integer-grid comparisons, shared-DAG refusal, four actual retained-equality solves, both selector-error restoration paths.")
