#!/usr/bin/env python3
"""Exact small compiler/QP diagnostics; exhaustive work is test-only."""

from dataclasses import dataclass
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
NOTE = HERE.parents[1] / "directions/structured-guard-decomposition.md"


@dataclass(frozen=True)
class Label:
    lower: F
    upper: F
    slope: F = F(0)
    intercept: F = F(0)

    def available(self, x):
        return self.lower <= x <= self.upper

    def cost(self, x):
        return self.slope * x + self.intercept


@dataclass(frozen=True)
class State:
    lower: F
    upper: F
    point: bool
    choices: tuple
    slope: F
    intercept: F

    def contains_strict_stratum(self, x):
        return x == self.lower if self.point else self.lower < x < self.upper


def compile_states(bounds, clusters):
    compiled = []
    for i, (lower, upper) in enumerate(bounds):
        assigned = tuple(c for c, (coordinate, _) in enumerate(clusters) if coordinate == i)
        points = {lower, upper}
        for c in assigned:
            labels = clusters[c][1]
            for label in labels:
                lo, hi = max(lower, label.lower), min(upper, label.upper)
                if lo <= hi:
                    points.update((lo, hi))
            for a, b in combinations(labels, 2):
                if a.slope != b.slope:
                    crossing = (b.intercept - a.intercept) / (a.slope - b.slope)
                    if lower <= crossing <= upper:
                        points.add(crossing)
        ordered = sorted(points)
        strata = [(x, x, True) for x in ordered]
        strata += [(a, b, False) for a, b in zip(ordered, ordered[1:])]
        states = []
        for lo, hi, point in sorted(strata, key=lambda z: (z[0], not z[2])):
            representative = (lo + hi) / 2
            choices = []
            for c in assigned:
                labels = clusters[c][1]
                available = [a for a, label in enumerate(labels) if label.available(representative)]
                if not available:
                    break
                choice = min(available, key=lambda a: (labels[a].cost(representative), a))
                choices.append((c, choice))
            else:
                slope = sum((clusters[c][1][a].slope for c, a in choices), F(0))
                intercept = sum((clusters[c][1][a].intercept for c, a in choices), F(0))
                states.append(State(lo, hi, point, tuple(choices), slope, intercept))
        assert all(a.upper <= b.lower for a, b in zip(states, states[1:]))
        compiled.append(tuple(states))
    return tuple(compiled)


def linear_solve(matrix, rhs):
    """Small exact diagnostic elimination; free variables set to zero."""
    if not matrix:
        return ()
    size = len(matrix[0])
    augmented = [list(map(F, row)) + [F(value)] for row, value in zip(matrix, rhs)]
    pivot = 0
    columns = []
    for column in range(size):
        found = next((r for r in range(pivot, len(augmented)) if augmented[r][column]), None)
        if found is None:
            continue
        augmented[pivot], augmented[found] = augmented[found], augmented[pivot]
        scale = augmented[pivot][column]
        augmented[pivot] = [v / scale for v in augmented[pivot]]
        for r in range(len(augmented)):
            if r != pivot and augmented[r][column]:
                scale = augmented[r][column]
                augmented[r] = [a - scale * b for a, b in zip(augmented[r], augmented[pivot])]
        columns.append(column)
        pivot += 1
        if pivot == len(augmented):
            break
    if any(not any(row[:size]) and row[-1] for row in augmented):
        return None
    solution = [F(0)] * size
    for r, column in enumerate(columns):
        solution[column] = augmented[r][-1]
    return tuple(solution)


def dot(a, b):
    return sum((x * y for x, y in zip(a, b)), F(0))


def objective(hessian, linear, constant, x):
    return dot(linear, x) + constant + sum((x[i] * hessian[i][j] * x[j]
                                          for i in range(len(x)) for j in range(len(x))), F(0)) / 2


def qp_by_active_sets(hessian, linear, constant, bounds, arcs):
    """Exhaustive tiny-QP reference, NOT the theorem's production algorithm."""
    n = len(bounds)
    rows, rhs = [], []
    for i, (lower, upper) in enumerate(bounds):
        for sign, value in ((-1, -lower), (1, upper)):
            vector = [F(0)] * n
            vector[i] = F(sign)
            rows.append(tuple(vector))
            rhs.append(value)
    for source, target, offset in arcs:
        vector = [F(0)] * n
        vector[target] += 1
        vector[source] -= 1
        rows.append(tuple(vector))
        rhs.append(offset)
    best = None
    for count in range(n + 1):
        for active in combinations(range(len(rows)), count):
            matrix = [list(hessian[i]) + [rows[a][i] for a in active] for i in range(n)]
            matrix += [list(rows[a]) + [F(0)] * count for a in active]
            solution = linear_solve(matrix, [-v for v in linear] + [rhs[a] for a in active])
            if solution is None:
                continue
            x, dual = solution[:n], solution[n:]
            if any(value < 0 for value in dual) or any(dot(r, x) > b for r, b in zip(rows, rhs)):
                continue
            gradient = tuple(dot(hessian[i], x) + linear[i] for i in range(n))
            assert all(gradient[i] + sum(dual[t] * rows[a][i] for t, a in enumerate(active)) == 0
                       for i in range(n))
            value = objective(hessian, linear, constant, x)
            if best is None or value < best[0]:
                best = (value, x)
    return best


def distances(n, arcs):
    d = [[None] * n for _ in range(n)]
    for i in range(n):
        d[i][i] = F(0)
    for source, target, offset in arcs:
        if d[source][target] is None or offset < d[source][target]:
            d[source][target] = offset
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if d[i][k] is not None and d[k][j] is not None:
                    candidate = d[i][k] + d[k][j]
                    if d[i][j] is None or candidate < d[i][j]:
                        d[i][j] = candidate
    assert all(d[i][i] >= 0 for i in range(n))
    return d


stats = {"fixtures": 0, "compiled_states": 0, "closure_label_checks": 0,
         "state_qp_queries": 0, "feasible_state_qps": 0,
         "value_submodularity_checks": 0, "original_label_tuple_qps": 0,
         "original_value_equalities": 0, "scalar_grid_stratum_checks": 0}

activation_labels = (Label(F(0), F(0)), Label(F(1), F(2), F(0), F(1, 8)))
face_labels = (Label(F(0), F(2)), Label(F(1), F(1), F(0), F(-1)))
overlap_clusters = (
    (0, (Label(F(0), F(2), F(2), F(1)), Label(F(1), F(3), F(-1), F(2)),
         Label(F(3, 2), F(3, 2), F(0), F(-1)), Label(F(3), F(2)))),
    (0, (Label(F(0), F(1)), Label(F(1), F(3), F(0), F(1, 2)))),
    (1, (Label(F(0), F(0)), Label(F(1), F(3), F(-1, 2), F(1, 3)),
         Label(F(0), F(3), F(0), F(3, 4)))),
)
fixtures = [
    ("interior_activation", ((F(0), F(2)),) * 2,
     ((F(4), F(-2)), (F(-2), F(4))), (F(-3), F(-3)), F(9, 2),
     ((1, 0, F(0)), (0, 1, F(1))), ((0, activation_labels), (1, activation_labels))),
    ("point_face", ((F(0), F(2)),), ((F(2),),), (F(-3),), F(9, 4), (),
     ((0, face_labels),)),
    ("overlapping_affine_menus", ((F(0), F(3)),) * 2,
     ((F(4), F(-1)), (F(-1), F(3))), (F(-3), F(1)), F(-1, 7),
     ((1, 0, F(1, 2)), (0, 1, F(1))),
     overlap_clusters),
    ("singular_equality_core", ((F(0), F(2)),) * 2,
     ((F(2), F(-2)), (F(-2), F(2))), (F(1), F(0)), F(0),
     ((0, 1, F(0)), (1, 0, F(0))), ((0, activation_labels), (1, activation_labels))),
]

fixture_results = {}
for name, bounds, hessian, linear, constant, arcs, clusters in fixtures:
    states = compile_states(bounds, clusters)
    assert all(states)
    stats["fixtures"] += 1
    stats["compiled_states"] += sum(map(len, states))
    for i, coordinate_states in enumerate(states):
        for state in coordinate_states:
            for x in {state.lower, state.upper, (state.lower + state.upper) / 2}:
                for c, a in state.choices:
                    assert clusters[c][0] == i
                    assert clusters[c][1][a].available(x)
                    stats["closure_label_checks"] += 1
        lo, hi = bounds[i]
        grid = {lo, hi} | {F(a, 8) for a in range(int(8 * lo), int(8 * hi) + 1)}
        for x in grid:
            candidates = [state for state in coordinate_states if state.contains_strict_stratum(x)]
            available_clusters = []
            for coordinate, labels in clusters:
                if coordinate == i:
                    available_clusters.append([label.cost(x) for label in labels if label.available(x)])
            expected_available = all(available_clusters)
            assert bool(candidates) == expected_available
            if candidates:
                assert len(candidates) == 1
                state = candidates[0]
                expected_cost = sum((min(costs) for costs in available_clusters), F(0))
                assert state.slope * x + state.intercept == expected_cost
            stats["scalar_grid_stratum_checks"] += 1

    d = distances(len(bounds), arcs)
    values, optimizers = {}, {}
    for key in product(*(range(len(coordinate_states)) for coordinate_states in states)):
        chosen = tuple(states[i][s] for i, s in enumerate(key))
        local_bounds = tuple((state.lower, state.upper) for state in chosen)
        compatible = all(chosen[i].lower <= chosen[j].upper + d[j][i]
                         for i in range(len(bounds)) for j in range(len(bounds)) if d[j][i] is not None)
        qlinear = tuple(linear[i] + state.slope for i, state in enumerate(chosen))
        qconstant = constant + sum((state.intercept for state in chosen), F(0))
        result = qp_by_active_sets(hessian, qlinear, qconstant, local_bounds, arcs)
        assert bool(result) == compatible
        stats["state_qp_queries"] += 1
        if result is not None:
            values[key], optimizers[key] = result
            stats["feasible_state_qps"] += 1
    for a, b in product(values, repeat=2):
        meet, join = tuple(map(min, a, b)), tuple(map(max, a, b))
        assert meet in values and join in values
        assert values[a] + values[b] >= values[meet] + values[join]
        stats["value_submodularity_checks"] += 1

    original_best = None
    for choices in product(*(range(len(labels)) for _, labels in clusters)):
        local_bounds = list(bounds)
        qlinear = list(linear)
        qconstant = constant
        for (coordinate, labels), choice in zip(clusters, choices):
            label = labels[choice]
            lo, hi = local_bounds[coordinate]
            local_bounds[coordinate] = (max(lo, label.lower), min(hi, label.upper))
            qlinear[coordinate] += label.slope
            qconstant += label.intercept
        result = None
        if all(lo <= hi for lo, hi in local_bounds):
            result = qp_by_active_sets(hessian, tuple(qlinear), qconstant, tuple(local_bounds), arcs)
        if result is not None and (original_best is None or result[0] < original_best):
            original_best = result[0]
        stats["original_label_tuple_qps"] += 1
    compiled_best = min(values.values())
    assert compiled_best == original_best
    stats["original_value_equalities"] += 1
    best_key = min(values, key=values.get)
    fixture_results[name] = {"exact_value": str(compiled_best),
                             "one_optimizer": list(map(str, optimizers[best_key])),
                             "states_per_coordinate": list(map(len, states)),
                             "feasible_state_tuples": len(values)}

assert fixture_results["interior_activation"]["exact_value"] == "1/4"
assert fixture_results["interior_activation"]["one_optimizer"] == ["3/2", "3/2"]
assert fixture_results["point_face"]["exact_value"] == "-3/4"
assert fixture_results["point_face"]["one_optimizer"] == ["1"]

# Scope counterexamples are arithmetic checks, not new hardness results.
bad_value = {(a, b): (a + b - 1)**2 for a, b in product((0, 1), repeat=2)}
assert bad_value[(1, 0)] + bad_value[(0, 1)] < bad_value[(0, 0)] + bad_value[(1, 1)]
nonlattice = {(a, b) for a, b in product((0, 1), repeat=2) if a + b == 1}
assert (0, 0) not in nonlattice and (1, 1) not in nonlattice

result = {"status": "PASS", "scope": "Finite exact AUTHOR diagnostics, not independent review, universal proof or solver performance.",
          "statistics": stats, "fixtures": fixture_results,
          "candidate_sha256": sha256(NOTE.read_bytes()).hexdigest(),
          "diagnostic_sha256": sha256(Path(__file__).read_bytes()).hexdigest()}
(HERE / "results.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
