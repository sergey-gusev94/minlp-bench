#!/usr/bin/env python3
"""Small exact checks of the integer-event draft, without a solver dependency.

The LP oracle enumerates vertices in at most three dimensions using Fractions.
It is deliberately exponential and is not the polynomial LP algorithm assumed
by the draft's bit-complexity discussion. Finite checks are not general proofs.
"""

from fractions import Fraction as Q
from itertools import combinations, product
import json
import random


def dot(a, b):
    return sum((x * y for x, y in zip(a, b)), Q(0))


def solve(matrix, rhs):
    n = len(rhs)
    a = [[Q(x) for x in row] + [Q(value)]
         for row, value in zip(matrix, rhs)]
    for col in range(n):
        pivot = next((i for i in range(col, n) if a[i][col]), None)
        if pivot is None:
            return None
        a[col], a[pivot] = a[pivot], a[col]
        value = a[col][col]
        a[col] = [x / value for x in a[col]]
        for i in range(n):
            if i != col:
                value = a[i][col]
                a[i] = [x - value * y for x, y in zip(a[i], a[col])]
    return tuple(row[-1] for row in a)


def vertices(rows, dimension):
    found = set()
    for active in combinations(rows, dimension):
        point = solve([a for a, _ in active], [b for _, b in active])
        if point is not None and all(dot(a, point) <= b for a, b in rows):
            found.add(point)
    return found


def unit(dimension, coordinate, sign=1):
    return tuple(Q(sign if j == coordinate else 0) for j in range(dimension))


def box_rows(box, dimension):
    return [(unit(dimension, i, sign), Q(sign * bound))
            for i, (lo, hi) in enumerate(box)
            for sign, bound in [(-1, lo), (1, hi)]]


def family(box, objective, extra=(), continuous_bounds=()):
    dimension = len(objective)

    def rows(current):
        bounds = tuple(current) + tuple(continuous_bounds)
        return box_rows(bounds, dimension) + list(extra)

    return dict(box=box, objective=tuple(map(Q, objective)), rows=rows)


def width(box):
    return sum(hi - lo for lo, hi in box)


def shrink(box, values, cutoff, strict):
    def rejected(value):
        return value is None or (value >= cutoff if strict else value > cutoff)

    new = tuple((lo + rejected(values[2 * i]),
                 hi - rejected(values[2 * i + 1]))
                for i, (lo, hi) in enumerate(box))
    return None if any(lo > hi for lo, hi in new) else new


def face_values(model, box):
    dimension = len(model['objective'])
    rows = model['rows'](box)
    values = []
    for i, (lo, hi) in enumerate(box):
        for value in (lo, hi):
            face = rows + [(unit(dimension, i), Q(value)),
                           (unit(dimension, i, -1), Q(-value))]
            points = vertices(face, dimension)
            values.append(min((dot(model['objective'], z) for z in points),
                              default=None))
    return values


def event_path(model, starting_box, cutoff):
    box = starting_box
    visited = []

    def query(current):
        assert current not in visited
        visited.append(current)
        return face_values(model, current)

    while box is not None:
        values = query(box)
        if None not in values and max(values) <= cutoff:
            break
        box = shrink(box, values, cutoff, strict=False)
    initial = box
    events = []
    while box is not None:
        event = max(values)
        box = shrink(box, values, event, strict=True)
        while box is not None:
            values = query(box)
            if None not in values and max(values) < event:
                break
            box = shrink(box, values, event, strict=True)
        events.append((event, box))
    assert len(visited) <= width(starting_box) + 1
    assert len(events) <= (width(initial) + 1 if initial else 0)
    assert all(events[i][0] > events[i + 1][0]
               for i in range(len(events) - 1))
    return initial, events, visited


def replay(initial, events, cutoff):
    box = initial
    for event, next_box in events:
        if cutoff < event:
            box = next_box
        else:
            break
    return box


def direct_closure(model, box, cutoff):
    # Independent route: optimize coordinate ranges in the closed cutoff LP,
    # round them, and repeat. No face minimization is used here.
    dimension = len(model['objective'])
    while box is not None:
        points = vertices(model['rows'](box) + [(model['objective'], cutoff)],
                          dimension)
        if not points:
            return None
        bounds = []
        for i in range(len(box)):
            lo = min(z[i] for z in points)
            hi = max(z[i] for z in points)
            bounds.append((-((-lo.numerator) // lo.denominator),
                           hi.numerator // hi.denominator))
        new = tuple(bounds)
        if any(lo > hi for lo, hi in new):
            return None
        if new == box:
            return box
        assert width(new) < width(box)
        box = new


def subboxes(box):
    intervals = [[(a, b) for a in range(lo, hi + 1)
                  for b in range(a, hi + 1)] for lo, hi in box]
    return product(*intervals)


def check_path(model, box, cutoff):
    initial, events, visited = event_path(model, box, cutoff)
    probes = {Q(cutoff), Q(cutoff) - Q(1, 7)}
    thresholds = [event for event, _ in events]
    for event in thresholds:
        probes.update([event, event - Q(1, 7), event + Q(1, 7)])
    for a, b in zip(thresholds, thresholds[1:]):
        probes.add((a + b) / 2)
    if thresholds:
        probes.add(min(thresholds) - 1)
    comparisons = 0
    for probe in sorted(probes):
        if probe <= cutoff:
            expected = direct_closure(model, box, probe)
            actual = replay(initial, events, probe)
            assert actual == expected, (box, cutoff, probe, actual, expected)
            comparisons += 1
    return initial, events, len(visited), comparisons


def main():
    models = {}
    models['line'] = family(((0, 4),), (1,))
    models['binary'] = family(((0, 1),) * 3, (1, 2, 4))
    models['cascade'] = family(((0, 1),) * 2, (0, 1), [((1, -2), Q(0))])
    models['wide_cascade'] = family(((0, 3), (0, 2)), (0, 1),
                                    [((1, -2), Q(0))])
    models['parity'] = family(((0, 1),) * 3, (0, 0, 0),
                              [((1, 1, 1), Q(3, 2)),
                               ((-1, -1, -1), Q(-3, 2))])
    square = family(((0, 4),), (0, 1), continuous_bounds=((0, 16),))

    def square_rows(box):
        ((lo, hi),) = box
        return box_rows(tuple(box) + ((0, 16),), 2) + [
            ((2 * lo, -1), Q(lo * lo)),
            ((2 * hi, -1), Q(hi * hi)),
            ((-(lo + hi), 1), Q(-lo * hi)),
        ]

    square['rows'] = square_rows
    models['rebuilt_square'] = square
    rng = random.Random(20261026)
    for panel in range(12):
        rows = [(tuple(rng.randint(-3, 3) for _ in range(2)),
                 Q(rng.randint(-3, 6), rng.choice([1, 2])))
                for _ in range(3)]
        objective = tuple(rng.randint(-2, 3) for _ in range(2))
        models[f'panel_{panel}'] = family(((-1, 1),) * 2, objective, rows)

    paths = comparisons = queries = 0
    summaries = {}
    for name, model in models.items():
        initial, events, visits, count = check_path(model, model['box'], Q(32))
        summaries[name] = [str(event) for event, _ in events]
        assert count > 0
        # Exercise initialization, empty LPs/faces, singleton coordinates,
        # negative bounds/objectives, ties, and lower-dimensional polyhedra.
        for box in subboxes(model['box']):
            for cutoff in [Q(32), Q(1, 2), Q(-1, 2)]:
                _, _, visits, count = check_path(model, tuple(box), cutoff)
                paths += 1
                comparisons += count
                queries += 2 * len(box) * visits

    assert summaries['line'] == ['4', '3', '2', '1', '0']
    assert summaries['binary'] == ['4', '2', '1', '0']
    assert summaries['cascade'] == ['1', '0']
    assert summaries['wide_cascade'] == ['2', '1', '0']
    assert summaries['parity'] == ['0']
    assert summaries['rebuilt_square'] == ['16', '9', '4', '1', '0']

    cache_events = []
    for a in [Q(1, 4), Q(3, 4)]:
        model = family(((0, 1),), (0, 1), [((a, -1), Q(0))], ((0, 1),))
        assert vertices(model['rows'](model['box']) + [((0, 1), Q(1))], 2)
        assert face_values(model, model['box'])[1] == a
        cache_events.append(str(a))
        expected = ((0, 1),) if a <= Q(1, 2) else ((0, 0),)
        assert direct_closure(model, model['box'], Q(1, 2)) == expected

    # Two instances of the bounded-feasibility reduction: z>=1/2 and z>=2,
    # respectively, with z in [0,1], anchor z0=0 and M equal to the RHS.
    for requirement, feasible in [(Q(1, 2), True), (Q(2), False)]:
        model = family(((0, 1),), (0, 0),
                       [((requirement, -1), Q(0))], ((0, 1),))
        face = face_values(model, model['box'])[1]
        assert (face is not None) == feasible
        assert direct_closure(model, model['box'], Q(0)) == (
            ((0, 1),) if feasible else ((0, 0),))

    parity = models['parity']
    assert direct_closure(parity, parity['box'], Q(0)) == parity['box']
    assert not any(all(dot(a, z) <= b for a, b in parity['rows'](parity['box']))
                   for z in product([0, 1], repeat=3))

    print(json.dumps({
        'status': 'PASS', 'arithmetic': 'fractions.Fraction only',
        'closure_paths_checked': paths,
        'direct_closure_replay_comparisons': comparisons,
        'face_lp_queries_on_counted_paths': queries,
        'named_event_sequences': {name: summaries[name] for name in
                                  ['line', 'binary', 'cascade', 'wide_cascade',
                                   'parity', 'rebuilt_square']},
        'cache_event_thresholds': cache_events,
        'note': 'Finite examples and query-count checks, not general proofs.'
    }, indent=2))


if __name__ == '__main__':
    main()
