"""Exact small checks for face-first discovery, not solver integration."""

from fractions import Fraction as Q
from itertools import combinations
from random import Random


def hull(points):
    points = list(points)
    return (tuple(min(p[i] for p in points) for i in range(len(points[0]))),
            tuple(max(p[i] for p in points) for i in range(len(points[0]))))


def contained(p, box):
    lo, hi = box
    return all(a <= x <= b for a, x, b in zip(lo, p, hi))


def subbox(small, large):
    return all(a <= c <= d <= b for a, b, c, d in
               zip(large[0], large[1], small[0], small[1]))


def discover(points, feasible, reverse=False):
    """Simple proof algorithm; sorted-list implementation is not benchmarked."""
    active = set(points)
    calls = 0
    deletions = []
    while active:
        box = hull(active)
        ordered = sorted(active, reverse=reverse)
        faces = []
        for i in range(len(points[0])):
            for bound in (box[0][i], box[1][i]):
                p = next(p for p in ordered if p[i] == bound)
                if p not in faces:
                    faces.append(p)
        for p in faces:
            calls += 1
            if not feasible(box, p):
                active.remove(p)
                deletions.append(p)
                break
        else:
            return box, tuple(faces), active, calls, deletions
    return None, (), active, calls, deletions


def exhaustive(points, feasible):
    greatest = set()
    successes = 0
    for size in range(1, len(points) + 1):
        for subset in combinations(points, size):
            box = hull(subset)
            if all(feasible(box, p) for p in subset):
                greatest.update(subset)
                successes += 1
    if greatest:
        box = hull(greatest)
        assert all(feasible(box, p) for p in greatest)
    return greatest, successes


def verify(points, feasible):
    greatest, successes = exhaustive(points, feasible)
    for reverse in (False, True):
        box, faces, active, calls, deleted = discover(points, feasible, reverse)
        assert calls <= 2 * len(points[0]) * len(points)
        assert len(deleted) <= len(points)
        assert greatest <= active
        if not greatest:
            assert box is None and not active
            continue
        assert box == hull(greatest)
        assert hull(faces) == box
        assert len(faces) <= 2 * len(points[0])
        assert all(feasible(box, p) for p in faces)
        recovered = {p for p in points if contained(p, box) and feasible(box, p)}
        assert recovered == greatest
    return successes


def check_monotone_oracles():
    rng = Random(77431)
    fixtures, successes = 0, 0
    for n in (1, 2, 3):
        grid = [tuple(Q(rng.randrange(-2, 3)) for _ in range(n))
                for _ in range(50)]
        unique = sorted(set(grid))
        for _ in range(100):
            points = tuple(rng.sample(unique, min(len(unique), rng.randrange(1, 8))))
            generators = {}
            for p in points:
                generators[p] = []
                for _ in range(rng.randrange(4)):
                    # All seed boxes contain this point. Feasibility is upward-closed.
                    a = tuple(x - Q(rng.randrange(3)) for x in p)
                    b = tuple(x + Q(rng.randrange(3)) for x in p)
                    generators[p].append((a, b))

            def feasible(box, p):
                return any(subbox(seed, box) for seed in generators[p])

            successes += verify(points, feasible)
            fixtures += 1
    print(f"finite monotone-oracle families: {fixtures} fixtures, {successes} successful subpools PASS")


def lp_min_2(bounds, rows, costs):
    """Independent compact two-dimensional polytope vertex test."""
    if any(a > b for a, b in bounds):
        return None
    data = list(rows)
    for i, (a, b) in enumerate(bounds):
        unit = tuple(Q(int(i == j)) for j in range(2))
        data.append((unit, b))
        data.append((tuple(-x for x in unit), -a))
    best = None
    for (a, ar), (b, br) in combinations(data, 2):
        det = a[0] * b[1] - a[1] * b[0]
        if not det:
            continue
        y = ((ar * b[1] - a[1] * br) / det,
             (a[0] * br - ar * b[0]) / det)
        if all(c[0] * y[0] + c[1] * y[1] <= rhs for c, rhs in data):
            value = costs[0] * y[0] + costs[1] * y[1]
            best = value if best is None else min(best, value)
    return best


def lp_feasible_2(bounds, rows):
    return lp_min_2(bounds, rows, (Q(0), Q(0))) is not None


def square_fibers(box, p):
    lo, hi = box
    return [(max(2 * l * x - l * l, 2 * u * x - u * u, Q(0)),
             (l + u) * x - l * u)
            for l, u, x in zip(lo, hi, p)]


def check_mccormick():
    rng = Random(66109)
    grid = [(Q(i, 2), Q(j, 2)) for i in range(-2, 3) for j in range(-2, 3)]
    successes = 0
    for _ in range(90):
        points = tuple(rng.sample(grid, rng.randrange(1, 7)))
        # Fixed arbitrary-sign product links and a dense objective cutoff.
        rows = [(tuple(Q(rng.randrange(-2, 3)) for _ in range(2)),
                 Q(rng.randrange(-2, 5), 2)) for _ in range(3)]
        affine = [(Q(rng.randrange(-1, 2)), Q(rng.randrange(-1, 2)),
                   Q(rng.randrange(-2, 5), 2))]

        def feasible(box, p):
            if any(a * p[0] + b * p[1] > rhs for a, b, rhs in affine):
                return False
            return lp_feasible_2(square_fibers(box, p), rows)

        successes += verify(points, feasible)
    print(f"actual square-McCormick/linked-row systems: 90 fixtures, {successes} successful subpools PASS")


def check_boundaries():
    points = ((Q(0), Q(0)), (Q(1), Q(1)), (Q(1, 4), Q(3, 4)))
    feasible = lambda box, p: p[0] == p[1]
    box, faces, active, _, _ = discover(points, feasible)
    assert box == ((0, 0), (1, 1))
    assert active == set(points) and len(faces) == 2
    assert not feasible(box, points[2])
    verify(points, feasible)
    for points in [((Q(0),),), ((Q(0),), (Q(1),)),
                   ((Q(0), Q(1)), (Q(0), Q(2))),
                   ((Q(0), Q(0)), (Q(0), Q(1)), (Q(1), Q(0)), (Q(1), Q(1)))]:
        verify(points, lambda box, p: True)
        verify(points, lambda box, p: False)
    print("affine interior exclusion, ties, singleton, zero-width and empty boundaries PASS")


def all_cutoff_boxes(points, value, reverse=False):
    active = set(points)
    level = float("inf")
    records = []
    calls = 0
    while active:
        box = hull(active)
        ordered = sorted(active, reverse=reverse)
        faces = []
        for i in range(len(points[0])):
            for bound in (box[0][i], box[1][i]):
                p = next(p for p in ordered if p[i] == bound)
                if p not in faces:
                    faces.append(p)
        costs = {p: value(box, p) for p in faces}
        calls += len(faces)
        p = max(faces, key=lambda x: costs[x])
        current = costs[p]
        if current < level:
            level = current
            records.append((level, box, tuple(faces)))
        active.remove(p)
    assert calls <= 2 * len(points[0]) * len(points)
    return records


def verify_filtration(points, value):
    all_subsets = [subset for size in range(1, len(points) + 1)
                   for subset in combinations(points, size)]
    attained = set()
    for subset in all_subsets:
        box = hull(subset)
        attained.update(value(box, p) for p in subset)
    finite = sorted(v for v in attained if v != float("inf"))
    thresholds = set(finite)
    thresholds.update((a + b) / 2 for a, b in zip(finite, finite[1:]))
    thresholds.update((finite[0] - 1, finite[-1] + 1) if finite else (Q(-1), Q(1)))
    variants = [all_cutoff_boxes(points, value, reverse) for reverse in (False, True)]
    comparisons = 0
    for cutoff in sorted(thresholds):
        greatest = set()
        for subset in all_subsets:
            box = hull(subset)
            if all(value(box, p) <= cutoff for p in subset):
                greatest.update(subset)
        expected_box = hull(greatest) if greatest else None
        for records in variants:
            chosen = next((r for r in records if r[0] <= cutoff), None)
            assert (chosen[1] if chosen else None) == expected_box
            if chosen:
                _, box, faces = chosen
                assert hull(faces) == box
                assert all(value(box, p) <= cutoff for p in faces)
                recovered = {p for p in points if contained(p, box) and value(box, p) <= cutoff}
                assert recovered == greatest
        comparisons += 1
    return comparisons


def check_filtration():
    rng = Random(90477)
    total = 0
    for _ in range(90):
        n = rng.randrange(1, 4)
        points = tuple(sorted({tuple(Q(rng.randrange(-2, 3)) for _ in range(n))
                               for _ in range(rng.randrange(1, 7))}))
        seeds = {}
        for p in points:
            seeds[p] = [((tuple(x - rng.randrange(3) for x in p),
                          tuple(x + rng.randrange(3) for x in p)),
                         Q(rng.randrange(-3, 4))) for _ in range(rng.randrange(4))]
        cache = {}

        def value(box, p):
            key = box, p
            if key not in cache:
                cache[key] = min((cost for seed, cost in seeds[p] if subbox(seed, box)),
                                 default=float("inf"))
            return cache[key]

        total += verify_filtration(points, value)
    print(f"all-cutoff finite monotone-cost families: 90 fixtures, {total} threshold comparisons PASS")
    total = 0
    grid = [(Q(i, 2), Q(j, 2)) for i in range(-2, 3) for j in range(-2, 3)]
    for _ in range(24):
        points = tuple(rng.sample(grid, rng.randrange(1, 6)))
        rows = [(tuple(Q(rng.randrange(-2, 3)) for _ in range(2)),
                 Q(rng.randrange(-2, 5), 2)) for _ in range(2)]
        objective = tuple(Q(rng.randrange(-2, 3)) for _ in range(2))
        cache = {}

        def value(box, p):
            key = box, p
            if key not in cache:
                minimum = lp_min_2(square_fibers(box, p), rows, objective)
                cache[key] = minimum if minimum is not None else float("inf")
            return cache[key]

        total += verify_filtration(points, value)
    print(f"all-cutoff actual McCormick systems: 24 fixtures, {total} threshold comparisons PASS")
    points = ((Q(0), Q(0)), (Q(1), Q(1)), (Q(1, 4), Q(3, 4)))
    value = lambda box, p: Q(0) if p[0] == p[1] else float("inf")
    verify_filtration(points, value)
    records = all_cutoff_boxes(points, value)
    assert records[0][1] == ((0, 0), (1, 1)) and records[0][0] == 0
    print("box filtration versus infeasible interior point: PASS")


if __name__ == "__main__":
    check_monotone_oracles()
    check_mccormick()
    check_boundaries()
    check_filtration()
