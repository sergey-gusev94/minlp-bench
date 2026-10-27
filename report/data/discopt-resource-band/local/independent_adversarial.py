"""Review-only resource-band oracles; not part of the feature or its test suite."""

import json
import math
import random
import subprocess
import sys
import time
from fractions import Fraction as Q
from pathlib import Path
from unittest.mock import patch

import discopt.modeling as dm
from discopt.modeling.core import BinaryOp, Constant, ObjectiveSense
from discopt.solvers import resource_band as band


rng = random.Random(991733)
review_sha = "828db79b1e0b181e4330ec4697c3dd2e53ff7137"
repo = Path(band.__file__).parents[3]
def current_sha():
    return subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=repo,
                                   text=True).strip()
assert current_sha() == review_sha
counts = {"kernel_models": 0, "accepted": 0, "declined": 0, "mask_points": 0,
          "exact_extrema_checks": 0, "original_mutations_refused": 0}
for case in range(3000):
    multiplicities = [rng.randint(1, 3) for _ in range(rng.randint(1, 4))]
    if sum(multiplicities) > 10:
        continue
    base = rng.randint(1, 7)
    weights, total = [], 0
    for number in multiplicities:
        weights.extend([base + total] * number)
        total += (base + total) * number
    weights.extend([0] * rng.randint(0, 2))
    rng.shuffle(weights)
    tilt = Q(rng.randint(-150, 30), rng.randint(1, 5))
    fees = [Q(rng.randint(-30, 30), rng.choice([1, 2, 3, 5, 7])) + tilt * w
            for w in weights]
    curvature = Q(rng.randint(1, 30), rng.randint(1, 9))
    constant = Q(rng.randint(-10, 10), rng.randint(1, 5))
    capacity = rng.randint(0, total + base)
    denominator = math.lcm(*(v.denominator for v in fees), curvature.denominator,
                           constant.denominator)
    int_fees = [int(v * denominator) for v in fees]
    int_curve, int_constant = int(curvature * denominator), int(constant * denominator)
    best = None
    fee_by_resource = {}
    for mask in range(1 << len(weights)):
        resource = sum(w for i, w in enumerate(weights) if mask >> i & 1)
        fee = sum(p for i, p in enumerate(int_fees) if mask >> i & 1)
        if resource not in fee_by_resource or fee < fee_by_resource[resource]:
            fee_by_resource[resource] = fee
        if resource <= capacity:
            candidate = (int_constant + int_curve * resource * resource + fee, mask)
            best = candidate if best is None else min(best, candidate)
        counts["mask_points"] += 1

    def trace(frame, event, arg):
        if (event == "return" and frame.f_code.co_name == "extrema"
                and frame.f_code.co_filename == band.__file__):
            lo, hi = frame.f_locals["lo"], frame.f_locals["hi"]
            deltas = [Q(fee_by_resource[(q + 1) * base] - fee_by_resource[q * base],
                        denominator) for q in range(lo, hi)]
            assert arg == (min(deltas), max(deltas)), (case, lo, hi, arg, deltas)
            counts["exact_extrema_checks"] += 1
        return trace

    reader = band._Reader([], time.perf_counter() + 10)
    if case < 350:
        sys.settrace(trace)
    try:
        value, mask, passes, candidates = band._band_optimum(
            weights, capacity, curvature, fees, constant, reader)
    except band._Decline:
        counts["declined"] += 1
    else:
        assert (value, mask) == (Q(best[0], denominator), best[1]), (
            case, weights, fees, curvature, constant, capacity, (value, mask), best)
        assert 1 <= candidates <= 3 and 1 <= passes <= 2
        counts["accepted"] += 1
    finally:
        sys.settrace(None)
    counts["kernel_models"] += 1


def model_for_review():
    model = dm.Model()
    x = [model.binary(f"x{i}") for i in range(3)]
    resource = x[0] + 2 * x[1] + 4 * x[2]
    model.subject_to(resource <= 7)
    model.minimize(resource ** 2 - 6 * resource + 5)
    # Payload mutation tests must not alter the modeling layer's interned five.
    model._objective.expression.right = Constant(5)
    return model, x


def solve(model):
    return band.solve_resource_band(model, started=time.perf_counter(),
                                    deadline=time.perf_counter() + 10)


mutations = [
    lambda m, x: setattr(x[0], "lb", 0.5),
    lambda m, x: setattr(x[0], "name", "renamed"),
    lambda m, x: setattr(x[0], "model", dm.Model()),
    lambda m, x: setattr(x[0], "_index", 2),
    lambda m, x: setattr(m._constraints[0], "body", x[0] - 1),
    lambda m, x: setattr(m._constraints[0], "sense", ">="),
    lambda m, x: setattr(m._constraints[0], "rhs", 1),
    lambda m, x: m._constraints.append(x[0] == 0),
    lambda m, x: m._constraints.clear(),
    lambda m, x: m.parameter("new_parameter", value=1),
    lambda m, x: m._builder_linear_blocks.append(object()),
    lambda m, x: setattr(m._objective, "sense", ObjectiveSense.MAXIMIZE),
    lambda m, x: setattr(m._objective.expression, "op", "-"),
    lambda m, x: setattr(m._objective.expression.right, "value", Constant(6).value),
]
for mutate in mutations:
    model, variables = model_for_review()
    original = band._band_optimum

    def change_during_proof(*args):
        answer = original(*args)
        mutate(model, variables)
        return answer

    with patch.object(band, "_band_optimum", side_effect=change_during_proof):
        assert solve(model) is None, mutate
    counts["original_mutations_refused"] += 1

# A shared zero DAG has exponentially many tree occurrences, but only 2,001
# unique extra nodes. Acceptance proves it was neither expanded nor rejected
# just because its tree representation would be enormous.
model, variables = model_for_review()
zero = Constant(0)
for _ in range(2000):
    zero = BinaryOp("+", zero, zero)
model._objective.expression = BinaryOp("+", model._objective.expression, zero)
shared = solve(model)
assert shared is not None and shared.objective == -4
assert shared.solver_stats["resource_band/work"] < 20_000
counts["shared_zero_dag_unique_extra_nodes"] = 2001
counts["shared_zero_dag_work"] = shared.solver_stats["resource_band/work"]

assert current_sha() == review_sha
result = {"sha": review_sha, "seed": 991733,
          "counts": counts, "outcome": "pass"}
Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
