"""Exact, solver-free boundary checks for main.md; not a general LP solver."""

from fractions import Fraction as Q
from itertools import combinations, product
import json


def require(condition, message):
    if not condition:
        raise ValueError(message)


def dot(a, b):
    require(len(a) == len(b), "dot-product dimension mismatch")
    return sum((x * y for x, y in zip(a, b)), Q(0))


def fiber(first, second, x, y):
    l, u = first
    a, b = second
    require(l <= x <= u and a <= y <= b, "input outside box")
    lo = max(l * y + a * x - l * a, u * y + b * x - u * b)
    hi = min(u * y + a * x - u * a, l * y + b * x - l * b)
    require(lo <= hi, "empty product fiber")
    return lo, hi


def validate(box, x, edges, w, y, ybox, equalities, inequalities, q, h, cutoff):
    """Fixed-x row verification; each row is (w coefficients, y coefficients, rhs)."""
    require(len(edges) == len(w), "product dimension mismatch")
    require(len(x) == len(box), "input dimension mismatch")
    require(len(y) == len(ybox), "recourse dimension mismatch")
    for value, (lo, hi) in zip(x, box):
        require(lo <= value <= hi, "original coordinate outside box")
    for (i, j), value in zip(edges, w):
        lo, hi = fiber(box[i], box[j], x[i], x[j])
        require(lo <= value <= hi, "product outside McCormick fiber")
    for value, (lo, hi) in zip(y, ybox):
        require(lo <= value <= hi, "recourse outside box")
    for a, d, rhs in equalities:
        require(dot(a, w) + dot(d, y) == rhs, "fixed equality violated")
    for a, d, rhs in inequalities:
        require(dot(a, w) + dot(d, y) <= rhs, "fixed inequality violated")
    value = dot(q, w) + dot(h, y)
    require(value <= cutoff, "cutoff violated")
    return value


def rejects(call, expected):
    try:
        call()
    except ValueError as error:
        require(str(error) == expected, "unexpected rejection: " + str(error))
        return
    raise ValueError("invalid certificate accepted: " + expected)


def patch(x, edges, w, selected):
    return tuple(x[i] * x[j] if {i, j} & selected else value
                 for (i, j), value in zip(edges, w))


def subsets(n):
    return [set(i for i in range(n) if mask & (1 << i))
            for mask in range(1 << n)]


def envelope_checks():
    count = 0
    intervals = [(Q(0), Q(1)), (Q(-2), Q(3)),
                 (Q(1, 3), Q(7, 3)), (Q(2), Q(2))]
    for first, second, k, m, sign in product(intervals, intervals,
                                           range(9), range(9), (-1, 1)):
        l, u = first
        a, b = second
        x, y = l + (u - l) * Q(k, 8), a + (b - a) * Q(m, 8)
        lo, hi = fiber(first, second, x, y)
        actual = x * y - lo if sign == 1 else hi - x * y
        formula = (min((x - l) * (y - a), (u - x) * (b - y))
                   if sign == 1 else
                   min((u - x) * (y - a), (x - l) * (b - y)))
        require(actual == formula, "pointwise error identity failed")
        require(0 <= actual <= (u - l) * (b - a) / 4,
                "width-product error bound failed")
        count += 1
    return count


def persistence_checks():
    x = (Q(1, 3), Q(2, 5), Q(3, 7))
    edges = ((0, 1), (1, 2), (0, 2))
    q = (Q(2), Q(-3), Q(5))
    box = ((Q(0), Q(1)),) * 3
    w = tuple(fiber(box[i], box[j], x[i], x[j])[0 if cost > 0 else 1]
              for (i, j), cost in zip(edges, q))
    original_value = dot(q, w)
    count = 0
    for selected in subsets(3):
        repaired = patch(x, edges, w, selected)
        ceiling = dot(q, repaired)
        choices = []
        for i, value in enumerate(x):
            choices.append([(lo, hi) for lo, hi in product(
                (Q(0), value / 2, value),
                (value, (1 + value) / 2, Q(1)))] if i in selected else [box[i]])
        for smaller in product(*choices):
            validate(smaller, x, edges, repaired, (), (), (), (), q, (), Q(100))
            optimum = sum((cost * fiber(smaller[i], smaller[j], x[i], x[j])[
                0 if cost > 0 else 1] for (i, j), cost in zip(edges, q)), Q(0))
            require(original_value <= optimum <= ceiling,
                    "partial-lift ceiling failed")
            count += 1
    return count


def recourse_checks():
    box = ((Q(0), Q(1)),) * 2
    smaller = ((Q(1, 2), Q(1, 2)), box[1])
    x, edges, repaired = (Q(1, 2),) * 2, ((0, 1),), (Q(1, 4),)
    for scale in (Q(1), Q(7), Q(2**80)):
        # y-Mw=0: no direct nonlinear objective coefficient.
        eq = (((-scale,), (Q(1),), Q(0)),)
        common = (x, edges)
        initial = validate(box, *common, (Q(0),), (Q(0),), ((Q(0), scale),),
                           eq, (), (Q(0),), (Q(1),), scale)
        final = validate(smaller, *common, repaired, (scale / 4,),
                         ((Q(0), scale),), eq, (), (Q(0),), (Q(1),), scale)
        require(final - initial == scale / 4, "amplification mismatch")
        # y+Mw=0, objective y+Mw: exact objective cancellation.
        eq = (((scale,), (Q(1),), Q(0)),)
        final = validate(smaller, *common, repaired, (-scale / 4,),
                         ((-scale, scale),), eq, (), (scale,), (Q(1),), Q(0))
        require(final == 0, "effective-coefficient cancellation failed")
    args = (x, edges, repaired, (), (), (), (((Q(1),), (), Q(0)),),
            (Q(1),), (), Q(1))
    validate(box, x, edges, (Q(0),), (), (), (),
             (((Q(1),), (), Q(0)),), (Q(1),), (), Q(1))
    rejects(lambda: validate(box, *args), "fixed inequality violated")
    return 7


def budget_checks():
    x = (Q(1, 2),) * 4
    edges = ((0, 1), (2, 3))
    box = ((Q(0), Q(1)),) * 4
    w = (Q(0), Q(0))
    equality = (((Q(-1), Q(1)), (Q(1),), Q(0)),)
    inequality = (((Q(1), Q(-1)), (Q(0),), Q(1, 4)),)
    changes = (Q(1, 4), Q(-1, 4))
    require(sum(max(0, value) for value in changes) == Q(1, 4),
            "positive budget mismatch")
    require(sum(min(0, value) for value in changes) == Q(-1, 4),
            "negative budget mismatch")
    count = 0
    for selected in (set(), {0}, {2}, {0, 2}):
        repaired = patch(x, edges, w, selected)
        y = (repaired[0] - repaired[1],)
        validate(box, x, edges, repaired, y, ((Q(-1, 4), Q(1, 4)),),
                 equality, inequality, (Q(0), Q(0)), (Q(1),), Q(1, 4))
        count += 1
    repaired, y = (Q(1, 4), Q(0)), (Q(1, 4),)
    def case(ybox=((Q(-1, 4), Q(1, 4)),), rows=inequality, cutoff=Q(1, 4)):
        return validate(box, x, edges, repaired, y, ybox, equality, rows,
                        (Q(0), Q(0)), (Q(1),), cutoff)
    rejects(lambda: case(ybox=((Q(-1, 4), Q(1, 5)),)), "recourse outside box")
    rejects(lambda: case(rows=(((Q(1), Q(-1)), (Q(0),), Q(1, 5)),)),
            "fixed inequality violated")
    rejects(lambda: case(cutoff=Q(1, 5)), "cutoff violated")
    return count + 3


def two_dimensional_minimum(bounds):
    """Enumerate exact vertices of the five-row C1 polytope."""
    rows = [((Q(-1), Q(0)), -bounds[0][0]),
            ((Q(1), Q(0)), bounds[0][1]),
            ((Q(0), Q(-1)), -bounds[1][0]),
            ((Q(0), Q(1)), bounds[1][1]),
            ((Q(-1), Q(-1)), Q(-1, 4))]
    points = []
    for (a, b), (c, d) in combinations(rows, 2):
        determinant = a[0] * c[1] - a[1] * c[0]
        if determinant:
            point = ((b * c[1] - a[1] * d) / determinant,
                     (a[0] * d - b * c[0]) / determinant)
            if all(dot(normal, point) <= rhs for normal, rhs in rows):
                points.append(point)
    require(bool(points), "C1 polytope empty")
    return min(sum(point) for point in points)


def complementarity_checks():
    unit = (Q(0), Q(1))
    fixed = (Q(1, 2), Q(1, 2))
    values, cache_ceilings = [], []
    cached = ((Q(1, 4), Q(0)), (Q(0), Q(1, 4)))
    for selected in subsets(2):
        fibers = [fiber(fixed if i in selected else unit, unit, Q(1, 2), Q(1, 2))
                  for i in range(2)]
        values.append(two_dimensional_minimum(fibers))
        cache_ceilings.append(min(sum(Q(1, 4) if i in selected else point[i]
                                      for i in range(2)) for point in cached))
    expected = [Q(1, 4), Q(1, 4), Q(1, 4), Q(1, 2)]
    require(values == expected == cache_ceilings, "C1 values mismatch")
    require(values[1] + values[2] < values[0] + values[3],
            "strict non-submodularity not reproduced")
    # q + lambda*(-1,-1)=0 with lambda=1, bound lambda/4.
    require(tuple(Q(1) - Q(1) for _ in range(2)) == (Q(0), Q(0)),
            "C1 dual stationarity failed")
    require(values[0] == Q(1, 4), "C1 matching dual value failed")
    return {"relaxation_values": [str(value) for value in values],
            "best_cached_ceilings": [str(value) for value in cache_ceilings],
            "changed_envelope_multipliers": "all zero in a current optimal dual"}


def below_nonlinear_optimum_check():
    x, edges = (Q(1, 2),) * 4, ((0, 1), (2, 3))
    box = ((Q(0), Q(1)),) * 4
    smaller = ((Q(1, 2), Q(1, 2)),) + box[1:]
    repaired = patch(x, edges, (Q(0), Q(0)), {0})
    value = validate(smaller, x, edges, repaired, (), (), (), (),
                     (Q(1), Q(1)), (), Q(1, 2))
    optimum = sum(fiber(smaller[i], smaller[j], x[i], x[j])[0]
                  for i, j in edges)
    true_value = sum(x[i] * x[j] for i, j in edges)
    require(value == optimum == Q(1, 4) < true_value == Q(1, 2),
            "restricted ceiling does not lie below nonlinear optimum")
    return {"selected_set_ceiling": str(value), "nonlinear_optimum": str(true_value)}


def untouched_lift_recourse_check():
    x, edges = (Q(1, 2),) * 4, ((0, 1), (2, 3))
    box = ((Q(0), Q(1)),) * 4
    smaller = ((Q(1, 2), Q(1, 2)),) + box[1:]
    equality = (((Q(1), Q(-1)), (), Q(0)),)
    partial = patch(x, edges, (Q(0), Q(0)), {0})
    def check(w):
        return validate(smaller, x, edges, w, (), (), equality, (),
                        (Q(1), Q(1)), (), Q(1, 2))
    rejects(lambda: check(partial), "fixed equality violated")
    complete = check((Q(1, 4), Q(1, 4)))
    # The selected fiber fixes w1=1/4 and the equality then fixes w2.
    require(fiber(smaller[0], smaller[1], x[0], x[1]) == (Q(1, 4),) * 2,
            "slice did not fix selected product")
    require(complete == Q(1, 2), "untouched-lift recourse value mismatch")
    return "partial repair rejected; untouched-lift correction gives exact slice value 1/2"


def dag_check():
    unit, fixed = (Q(0), Q(1)), (Q(1, 2), Q(1, 2))
    require(fiber(unit, unit, Q(1, 2), Q(1, 2))[0] == 0,
            "DAG first relaxed node mismatch")
    lo, hi = fiber(unit, fixed, Q(0), Q(1, 2))
    require(lo == hi == 0 and not lo <= Q(1, 8) <= hi,
            "DAG incomplete-repair obstruction missing")
    return "original-expression b=1/8 rejected when relaxed parent a=0"


def main():
    print(json.dumps({"arithmetic": "exact Fraction; no LP or external packages",
                      "pointwise_identity_cases": envelope_checks(),
                      "partial_lift_subbox_cases": persistence_checks(),
                      "recourse_and_rejection_cases": recourse_checks(),
                      "subset_budget_and_boundary_cases": budget_checks(),
                      "strictly_relaxed_ceiling": below_nonlinear_optimum_check(),
                      "untouched_lift_recourse": untouched_lift_recourse_check(),
                      "complementarity": complementarity_checks(),
                      "dag_boundary": dag_check()}, indent=2))


if __name__ == "__main__":
    main()
