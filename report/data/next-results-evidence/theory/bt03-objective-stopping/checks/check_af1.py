#!/usr/bin/env python3
"""Small exact AF1 fixtures. No solver imports, floating arithmetic or timing claims.

This is a mathematical regression checker, not a native implementation or a
complete certifier. Vertex enumeration independently checks only the listed
small LPs. Fractions validate all constructed points and dual combinations.
"""

from fractions import Fraction as F
from itertools import combinations, product
import json


def dot(a, b):
    return sum((x * y for x, y in zip(a, b)), F(0))


def solve(matrix, rhs):
    n = len(rhs)
    a = [list(row) + [value] for row, value in zip(matrix, rhs)]
    for j in range(n):
        pivot = next((i for i in range(j, n) if a[i][j]), None)
        if pivot is None:
            return None
        a[j], a[pivot] = a[pivot], a[j]
        divisor = a[j][j]
        a[j] = [v / divisor for v in a[j]]
        for i in range(n):
            if i != j:
                multiplier = a[i][j]
                a[i] = [v - multiplier * u for v, u in zip(a[i], a[j])]
    return tuple(row[-1] for row in a)


def feasible(rows, point):
    return all(dot(row, point) <= rhs for row, rhs in rows)


def vertices(rows, dimension):
    found = set()
    for selected in combinations(rows, dimension):
        point = solve([row for row, _ in selected], [rhs for _, rhs in selected])
        if point is not None and feasible(rows, point):
            found.add(point)
    assert found, "fixture must be nonempty with a vertex"
    return found


def optimum(rows, objective, maximize=False):
    values = [dot(objective, point) for point in vertices(rows, len(objective))]
    return (max if maximize else min)(values)


def fiber(box, point, j, k, square_nonnegative=False):
    lj, uj = box[j]
    lk, uk = box[k]
    x, y = point[j], point[k]
    assert lj <= x <= uj and lk <= y <= uk
    lo = max(lj * y + lk * x - lj * lk, uj * y + uk * x - uj * uk)
    hi = min(uj * y + lk * x - uj * lk, lj * y + uk * x - lj * uk)
    if square_nonnegative:
        assert j == k
        lo = max(lo, F(0))
    assert lo <= x * y <= hi
    return lo, hi


def rows_for(box, monomials, affine=(), cutoff=None, nonnegative=()):
    """Direct McCormick family. monomials=(j,k,q); q may be zero."""
    n = len(box)
    dimension = n + len(monomials)
    rows = []

    def add(terms, rhs):
        row = [F(0)] * dimension
        for index, value in terms:
            row[index] += F(value)
        rows.append((tuple(row), F(rhs)))

    for i, (lo, hi) in enumerate(box):
        add([(i, 1)], hi)
        add([(i, -1)], -lo)
    for row, rhs in affine:
        add(list(enumerate(row)), rhs)
    for e, (j, k, _) in enumerate(monomials):
        w = n + e
        lj, uj = box[j]
        lk, uk = box[k]
        add([(j, lk), (k, lj), (w, -1)], lj * lk)
        add([(j, uk), (k, uj), (w, -1)], uj * uk)
        add([(j, -lk), (k, -uj), (w, 1)], -uj * lk)
        add([(j, -uk), (k, -lj), (w, 1)], -lj * uk)
        if e in nonnegative:
            assert j == k
            add([(w, -1)], 0)
    objective = tuple([F(0)] * n + [F(q) for _, _, q in monomials])
    if cutoff is not None:
        rows.append((objective, F(cutoff)))
    return rows, objective


def dual_floor(rows, objective, multipliers):
    assert len(rows) == len(multipliers)
    assert all(value >= 0 for value in multipliers)
    residual = [c + sum((lam * row[j] for (row, _), lam in zip(rows, multipliers)), F(0))
                for j, c in enumerate(objective)]
    assert all(value == 0 for value in residual)
    return -sum((lam * rhs for (_, rhs), lam in zip(rows, multipliers)), F(0))


def signed_hull(points):
    n = len(points[0])
    a = [max(-p[i] for p in points) for i in range(n)]
    a += [max(p[i] for p in points) for i in range(n)]
    return tuple((-a[i], a[n + i]) for i in range(n))


def check_coupled():
    affine = [((F(1), F(1)), F(1)), ((F(-1), F(-1)), F(-1))]
    monomials = [(0, 1, F(-1))]
    b0 = ((F(0), F(1)),) * 2
    b = ((F(1, 5), F(4, 5)),) * 2
    a = ((F(3, 10), F(7, 10)),) * 2
    cutoff = F(-1, 4)
    rows0, objective = rows_for(b0, monomials, affine, cutoff)
    h = tuple((-optimum(rows0, tuple(F(-1 if j == i else 0) for j in range(3)), True),
               optimum(rows0, tuple(F(1 if j == i else 0) for j in range(3)), True))
              for i in range(2))
    assert h == ((F(1, 4), F(3, 4)),) * 2
    rowsb, _ = rows_for(b, monomials, affine, cutoff)
    rowsh, _ = rows_for(h, monomials, affine, cutoff)
    rowsa, _ = rows_for(a, monomials, affine, cutoff)
    current = (F(1, 2), F(1, 2), F(17, 50))
    oldpool = [(F(3, 10), F(7, 10), F(1, 4)),
               (F(7, 10), F(3, 10), F(1, 4))]
    assert all(feasible(rows0, p) for p in oldpool)
    assert signed_hull([p[:2] for p in oldpool] + [current[:2]]) == a
    assert feasible(rowsb, current)
    L = optimum(rowsb, objective)
    assert L == dot(objective, current) == F(-17, 50)
    # The two upper product rows plus x+y<=1 give an exact rational dual.
    multipliers = [F(0)] * len(rowsb)
    multipliers[4] = F(1, 2)  # affine x+y<=1
    multipliers[8] = multipliers[9] = F(1, 2)  # upper McCormick rows
    assert dual_floor(rowsb, objective, multipliers) == L
    repaired = current[:2] + (fiber(a, current, 0, 1)[1],)
    assert feasible(rowsa, repaired)
    V = dot(objective, repaired)
    vh = optimum(rowsh, objective)
    assert V == F(-29, 100) and vh == F(-5, 16)
    assert L <= optimum(rowsb, objective) <= vh <= V
    assert V - L == F(1, 20) and vh - L == F(11, 400)
    assert -current[0] * current[1] - L == F(9, 100)
    assert not feasible(rowsh, current), "outer point must be refibered"
    assert not feasible(rowsa, current), "old lifts can fail tighter envelopes"
    # Tightening the box without changing lifts is not a validated witness.
    rejected_stale = not feasible(rowsa, current)
    # Full cutoff failure is UNKNOWN even though the original midpoint is feasible.
    bad_input = (F(3, 10), F(7, 10), F(1, 4))
    assert feasible(rows0, bad_input)
    singleton = tuple((v, v) for v in bad_input[:2])
    bad_repair = bad_input[:2] + (fiber(singleton, bad_input, 0, 1)[1],)
    bad_rows, _ = rows_for(singleton, monomials, affine, cutoff)
    assert not feasible(bad_rows, bad_repair)
    assert feasible(rows0, (F(1, 2), F(1, 2), F(1, 4)))
    assert dot(objective, bad_repair) == F(-21, 100) > cutoff
    # Second exact frozen round has a larger total gain than the first certificate.
    h2 = tuple((-optimum(rowsh, tuple(F(-1 if j == i else 0) for j in range(3)), True),
                optimum(rowsh, tuple(F(1 if j == i else 0) for j in range(3)), True))
               for i in range(2))
    assert h2 == ((F(3, 8), F(5, 8)),) * 2
    rows2, _ = rows_for(h2, monomials, affine, cutoff)
    v2 = optimum(rows2, objective)
    assert v2 == F(-17, 64) and v2 - L == F(119, 1600) > V - L
    # Cheap extension uses a valid frozen floor, even when old lift fails B(b).
    frozen = (F(1, 2), F(1, 2), F(1, 2))
    assert feasible(rows0, frozen) and not feasible(rowsb, frozen)
    L0 = optimum(rows0, objective)
    assert L0 == F(-1, 2)
    multipliers0 = [F(0)] * len(rows0)
    multipliers0[4] = multipliers0[8] = multipliers0[9] = F(1, 2)
    assert dual_floor(rows0, objective, multipliers0) == L0
    frozen_repair = frozen[:2] + (fiber(a, frozen, 0, 1)[1],)
    assert feasible(rowsa, frozen_repair)
    assert L0 <= L <= vh <= dot(objective, frozen_repair)
    assert dot(objective, frozen_repair) - L0 == F(21, 100)
    return {"L": str(L), "V": str(V), "exact_completed_optimum": str(vh),
            "certified_one_round_gap": str(V - L), "actual_one_round_gain": str(vh - L),
            "second_round_total_gain": str(v2 - L), "stale_lift_rejected": rejected_stale,
            "cutoff_failure_status": "UNKNOWN", "cheap_frozen_floor_gap": "21/100"}


def check_squares_and_degeneracy():
    box = ((F(-1), F(1)),)
    point = (F(0),)
    assert fiber(box, point, 0, 0) == (F(-1), F(1))
    assert fiber(box, point, 0, 0, True) == (F(0), F(1))
    for q in (F(-2), F(3)):
        for nonnegative in (False, True):
            lo, hi = fiber(box, point, 0, 0, nonnegative)
            w = lo if q > 0 else hi
            rows, objective = rows_for(box, [(0, 0, q)], nonnegative=[0] if nonnegative else [])
            assert feasible(rows, point + (w,))
            assert dot(objective, point + (w,)) == min(q * lo, q * hi)
    degenerate = ((F(0), F(0)), (F(-3), F(7)))
    for y in (F(-3), F(0), F(7)):
        assert fiber(degenerate, (F(0), y), 0, 1) == (F(0), F(0))
    return {"square_at_zero_raw": ["-1", "1"], "square_nonnegative": ["0", "1"],
            "degenerate_product": "0", "signed_objective_cases": 4}


def check_repeated_products():
    box = ((F(0), F(1)),) * 2
    # Fixing x=y=1/2 leaves each independent lift in [0,1/2].
    affine = [((F(1), F(0)), F(1, 2)), ((F(-1), F(0)), F(-1, 2)),
              ((F(0), F(1)), F(1, 2)), ((F(0), F(-1)), F(-1, 2))]
    rows_split, qsplit = rows_for(box, [(0, 1, F(1)), (0, 1, F(-1))], affine)
    rows_combined, qcombined = rows_for(box, [(0, 1, F(0))], affine)
    split = optimum(rows_split, qsplit)
    combined = optimum(rows_combined, qcombined)
    assert split == F(-1, 2) and combined == 0
    # Same original polynomial, different frozen lifted LP; merging needs refreezing.
    return {"uncombined_frozen_optimum": str(split), "combined_frozen_optimum": str(combined),
            "late_merge_reuses_brackets": False}


def check_weight_grid():
    grid = (F(-1), F(-1, 2), F(0), F(1, 2), F(1))
    intervals = [(l, u) for l in grid for u in grid if l <= u]
    checked = 0
    for big in intervals:
        for small in intervals:
            if not big[0] <= small[0] <= small[1] <= big[1]:
                continue
            for x in grid:
                if not small[0] <= x <= small[1]:
                    continue
                # Square occurrence count doubles the partner width.
                for nonnegative in (False, True):
                    mb, Mb = fiber((big,), (x,), 0, 0, nonnegative)
                    ma, Ma = fiber((small,), (x,), 0, 0, nonnegative)
                    eta = small[0] - big[0] + big[1] - small[1]
                    cap = 2 * (big[1] - big[0]) * eta
                    assert 0 <= ma - mb <= cap and 0 <= Mb - Ma <= cap
                    checked += 1
                # Distinct factor on a second independently nested interval.
                for big2 in intervals:
                    for small2 in intervals:
                        if not big2[0] <= small2[0] <= small2[1] <= big2[1]:
                            continue
                        # Midpoints cover two-fiber behavior without an enormous grid.
                        y = sum(small2, F(0)) / 2
                        mb, Mb = fiber((big, big2), (x, y), 0, 1)
                        ma, Ma = fiber((small, small2), (x, y), 0, 1)
                        eta1 = small[0] - big[0] + big[1] - small[1]
                        eta2 = small2[0] - big2[0] + big2[1] - small2[1]
                        cap = (big2[1] - big2[0]) * eta1 + (big[1] - big[0]) * eta2
                        assert 0 <= ma - mb <= cap and 0 <= Mb - Ma <= cap
                        for q in (F(-3), F(2)):
                            vb = q * (mb if q > 0 else Mb)
                            va = q * (ma if q > 0 else Ma)
                            assert 0 <= va - vb <= abs(q) * cap
                        checked += 1
    # Source fixture: exact construction is much stronger than simple weights.
    assert 2 * F(3, 5) * F(1, 5) == F(6, 25) > F(1, 20)
    return {"exact_nested_fiber_configurations": checked,
            "coupled_weight_allowance": "6/25", "coupled_direct_gap": "1/20"}


def check_diagnostic_authority():
    # Even a zero-loss certificate may delete original optimal solutions if installed.
    rows = [((F(1),), F(1)), ((F(-1),), F(0))]
    objective = (F(0),)
    current = (F(0),)
    diagnostic = signed_hull([current])
    assert diagnostic == ((F(0), F(0)),)
    assert optimum(rows, objective) == 0
    excluded_optimum = (F(1),)
    assert feasible(rows, excluded_optimum) and dot(objective, excluded_optimum) == 0
    assert not diagnostic[0][0] <= excluded_optimum[0] <= diagnostic[0][1]
    return {"certificate_gap": "0", "original_optimum_deleted_if_installed": True,
            "install_diagnostic_bounds": False}


def check_inner_information_completion():
    # Independent primal values can initially define an empty diagnostic box.
    # B0=[0,1] with fixed affine rows 1/4<=x<=3/4. Separate feasible
    # points x=3/4 and x=1/4 give lower support values -3/4 and +1/4.
    a0 = (F(-3, 4), F(1, 4))
    h = (F(-1, 4), F(3, 4))
    b = (F(-1, 8), F(7, 8))  # conservative inexact bounds, clipped to B0
    p0 = (F(0), F(1))
    assert all(outer <= original for outer, original in zip(b, p0))
    assert all(a <= exact <= outer for a, exact, outer in zip(a0, h, b))
    assert -a0[0] > a0[1]
    current = F(1, 2)
    augmented = (max(a0[0], -current), max(a0[1], current))
    assert augmented == (F(-1, 2), F(1, 2))
    assert -augmented[0] <= current <= augmented[1]
    assert all(a <= exact <= outer for a, exact, outer in zip(augmented, h, b))
    return {"initial_diagnostic_box_empty": True,
            "after_validated_input": ["1/2", "1/2"], "endpoint_exactness_required": False}


def check_product_coupling_refusal():
    # An extra product row invalidates the automatic independent-fiber proof.
    # On x=y=1/2, the unit-box LP admits w=0 and the fixed row w<=0.
    # The singleton diagnostic box forces w=1/4, violating that same row.
    box = ((F(0), F(1)),) * 2
    affine = [((F(1), F(0)), F(1, 2)), ((F(-1), F(0)), F(-1, 2)),
              ((F(0), F(1)), F(1, 2)), ((F(0), F(-1)), F(-1, 2))]
    monomials = [(0, 1, F(1))]
    base, _ = rows_for(box, monomials, affine)
    product_row = ((F(0), F(0), F(1)), F(0))
    old_point = (F(1, 2), F(1, 2), F(0))
    assert feasible(base + [product_row], old_point)
    inner = ((F(1, 2), F(1, 2)),) * 2
    rebuilt, _ = rows_for(inner, monomials, affine)
    repair = old_point[:2] + (fiber(inner, old_point, 0, 1)[0],)
    assert repair[-1] == F(1, 4)
    assert feasible(rebuilt, repair) and not feasible(rebuilt + [product_row], repair)
    return {"automatic_source_admission": "REFUSE", "old_fixed_product_row_rhs": "0",
            "independent_repair_product_value": "1/4", "fixed_row_failed": True}


def main():
    results = {"coupled": check_coupled(), "squares_and_degeneracy": check_squares_and_degeneracy(),
               "repeated_products": check_repeated_products(), "AF2_grid": check_weight_grid(),
               "diagnostic_authority": check_diagnostic_authority(),
               "inner_information_completion": check_inner_information_completion(),
               "product_coupling_refusal": check_product_coupling_refusal()}
    print(json.dumps({"status": "PASS", "arithmetic": "fractions.Fraction", "fixtures": results}, indent=2))


if __name__ == "__main__":
    main()
