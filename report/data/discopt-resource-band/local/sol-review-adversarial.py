"""Independent reviewer checks; no repository edits."""
import itertools
import json
import math
import random
import sys
import time
from fractions import Fraction as Q
from pathlib import Path

import discopt.modeling as dm
from discopt.modeling.core import BinaryOp, Constant, SumOverExpression
from discopt.solvers import resource_band as band

rng = random.Random(6101027)
counts = {"kernel_cases": 0, "kernel_accepted": 0, "edge_extrema": 0, "original_models": 0, "original_accepted": 0}
window_line = next(i for i, line in enumerate(Path(band.__file__).read_text().splitlines(), 1) if line.strip() == "if hi - lo >= 3:")

def all_values(weights, fees, a, constant, cap):
    values = []
    for mask in range(1 << len(weights)):
        resource = sum(w for i, w in enumerate(weights) if mask >> i & 1)
        if resource <= cap:
            value = constant + a * resource * resource + sum(p for i, p in enumerate(fees) if mask >> i & 1)
            values.append((value, mask, resource))
    return values

for trial in range(3000):
    multiplicities = [rng.randrange(1, 4) for _ in range(rng.randrange(1, 4))]
    base, weights, total = rng.randrange(1, 6), [], 0
    for multiplicity in multiplicities:
        weight = base + total
        weights.extend([weight] * multiplicity)
        total += weight * multiplicity
    weights += [0] * rng.randrange(3)
    rng.shuffle(weights)
    fees = tuple(Q(rng.randrange(-90, 91), 2 ** rng.randrange(4)) for _ in weights)
    a, constant = Q(rng.randrange(1, 40), 2 ** rng.randrange(5)), Q(rng.randrange(-10, 11), 8)
    cap = rng.randrange(total + base + 1)
    values = all_values(weights, fees, a, constant, cap)
    expected = min(values)
    minimizing_resources = {resource // base for value, mask, resource in values if value == expected[0]}
    canonical_fee = {}
    for value, mask, resource in values:
        fee = value - constant - a * resource * resource
        canonical_fee[resource // base] = min(fee, canonical_fee.get(resource // base, fee))
    captured = {"extrema": []}
    def trace(frame, event, arg):
        if frame.f_code.co_filename != band.__file__:
            return None
        if frame.f_code.co_name == "extrema" and event == "return":
            if arg is not None:
                captured["extrema"].append((frame.f_locals["lo"], frame.f_locals["hi"], arg))
        if frame.f_code.co_name == "_band_optimum" and event == "line" and frame.f_lineno == window_line:
            captured["window"] = frame.f_locals["lo"], frame.f_locals["hi"]
        return trace
    sys.settrace(trace)
    try:
        result = band._band_optimum(tuple(weights), cap, a, fees, constant, band._Reader([], math.inf))
    except band._Decline:
        result = None
    finally:
        sys.settrace(None)
    counts["kernel_cases"] += 1
    for lo, hi, actual in captured["extrema"]:
        differences = [canonical_fee[q + 1] - canonical_fee[q] for q in range(lo, hi)]
        assert actual == (min(differences), max(differences)), (trial, lo, hi, actual, differences)
        counts["edge_extrema"] += 1
    if "window" in captured:
        lo, hi = captured["window"]
        assert all(lo <= q <= hi for q in minimizing_resources), (trial, lo, hi, minimizing_resources)
    if result is not None:
        assert result[:2] == expected[:2], (trial, result, expected, weights, fees, a, cap)
        assert result[3] <= 3
        counts["kernel_accepted"] += 1

for trial in range(500):
    multiplicities = [rng.randrange(1, 4) for _ in range(rng.randrange(1, 4))]
    weights, total = [], 0
    for multiplicity in multiplicities:
        weight = 1 + total
        weights.extend([weight] * multiplicity)
        total += weight * multiplicity
    weights += [0] * rng.randrange(2)
    if len(weights) < 2:
        continue
    rng.shuffle(weights)
    fees = [Q(rng.randrange(-32, 33), 4) for _ in weights]
    a, tilt, constant = Q(rng.randrange(1, 80), 8), Q(rng.randrange(-80, 81), 4), Q(3, 8)
    cap = rng.randrange(max(weights), total + 1)
    model = dm.Model()
    x = [model.binary(f"z{i}") if trial % 2 else model.integer(f"z{i}", lb=0, ub=1) for i in range(len(weights))]
    # Square and higher repeated powers must preserve each original binary bit.
    resource = SumOverExpression([float(w) * (v ** 2 if i % 2 else v * v * v) for i, (w, v) in enumerate(zip(weights, x))])
    row_kind = trial % 5
    row_bound = Q(cap) + (Q(1, 2) if row_kind == 4 else 0)
    if row_kind == 0:
        model.subject_to(resource <= float(row_bound))
    elif row_kind == 1:
        model.subject_to(-0.5 * resource >= -float(row_bound) / 2)
    elif row_kind == 2:
        model.subject_to(resource == float(row_bound))
    elif row_kind == 3:
        model.subject_to(-resource == -float(row_bound))
    else:
        model.subject_to(BinaryOp("/", resource, Constant(8)) <= float(row_bound) / 8)
    objective = float(a) * resource ** 2 + float(tilt) * resource + float(constant)
    objective += SumOverExpression([float(p) * v for p, v in zip(fees, x)])
    maximize = trial % 3 == 0
    (model.maximize if maximize else model.minimize)(-objective if maximize else objective)
    values = all_values(weights, [p + tilt * w for p, w in zip(fees, weights)], a, constant, cap)
    if row_kind in (2, 3):
        values = [t for t in values if t[2] == cap]
    # Additional original row challenges attainment, without changing capacity direction.
    forced_zero = None
    if trial % 4 == 0:
        forced_zero = rng.randrange(len(weights))
        model.subject_to(x[forced_zero] == 0)
        values = [t for t in values if not (t[1] >> forced_zero & 1)]
    result = band.solve_resource_band(model, started=time.perf_counter(), deadline=math.inf)
    counts["original_models"] += 1
    if result is not None:
        expected = min(values)
        assert Q(result.objective) == (-expected[0] if maximize else expected[0]), (trial, result.objective, expected)
        mask = sum(int(result.x[v.name]) << i for i, v in enumerate(x))
        assert any((value, candidate) == (expected[0], mask) for value, candidate, _ in values)
        counts["original_accepted"] += 1

print(json.dumps(counts, indent=2))
