"""Focused final-review source and capacity boundaries."""
import math
import time

import discopt.modeling as dm
from discopt.modeling.core import BinaryOp, Constant
from discopt.solvers import resource_band as band

def make(cap=3):
    model = dm.Model()
    x = [model.binary(f"x{i}") for i in range(2)]
    resource = x[0] + 2 * x[1]
    model.subject_to(resource <= cap)
    model.minimize(resource ** 2 - 6 * resource)
    return model, x

def solve(model):
    return band.solve_resource_band(model, started=time.perf_counter(), deadline=math.inf)

model, x = make(2)
model._constraints.insert(0, x[0] + x[1] <= 2)
result = solve(model)
assert result.objective == -8 and [int(result.x[v.name]) for v in x] == [0, 1]
for refusals in (3, 4):
    model, x = make()
    model._constraints[:0] = [x[0] + 3 * x[1] <= 257 for _ in range(refusals)]
    result = solve(model)
    assert (result is not None and result.objective == -9) if refusals == 3 else result is None

model, x = make()
original = band._band_optimum
calls = []
def spend(*args):
    calls.append(1)
    args[-1].work = 200_000
    raise band._Decline("spent")
band._band_optimum = spend
assert solve(model) is None and len(calls) == 1
band._band_optimum = original

changes = ("literal", "erased_literal", "row_body", "row_sense", "variable_name", "variable_index", "variable_owner", "unused_domain", "semantic_store")
for change in changes:
    model = dm.Model()
    x = [model.binary(f"x{i}") for i in range(4)]
    resource = x[0] + 2 * x[1] + 4 * x[2]
    model.subject_to(resource <= 7)
    literal, erased = Constant(17), Constant(3)
    model.minimize(resource ** 2 - 6 * resource + literal + BinaryOp("*", Constant(0), erased))
    def mutate(*args):
        result = original(*args)
        if change == "literal": literal.value[...] = 18
        elif change == "erased_literal": erased.value[...] = 4
        elif change == "row_body": model._constraints[0].body = resource - 2
        elif change == "row_sense": model._constraints[0].sense = "=="
        elif change == "variable_name": x[0].name = "changed"
        elif change == "variable_index": x[0]._index = 2
        elif change == "variable_owner": x[0].model = dm.Model()
        elif change == "unused_domain": x[3].ub = 0
        else: model._piecewise_domains.append(object())
        return result
    band._band_optimum = mutate
    assert solve(model) is None, change
band._band_optimum = original
print("13 capacity, shared-budget, source-payload and ownership boundary checks passed")
