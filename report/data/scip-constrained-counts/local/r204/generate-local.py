"""Create four R204 source models and exact count/witness oracles.

All objectives are expanded into affine and quadratic monomials. The reference
search enumerates original count choices, pruning rows only when their final
nonzero group has been assigned; it does not use the producer's frontier.
"""
from pathlib import Path
import json
import discopt.modeling as dm

HERE = Path(__file__).resolve().parent


def rows_for(n, groups):
    intervals = ({4: [(0, 1), (1, 2)],
                  6: [(0, 2), (1, 3), (3, 5)],
                  8: [(0, 2), (1, 3), (3, 5), (4, 6), (6, 7)]})[groups]
    rows = []
    for r, (first, last) in enumerate(intervals):
        center = (last-first+1)*n//groups
        rows.append({'first': first, 'last': last,
                     'lower': max(0, center-1), 'upper': center+1,
                     'factor': 1 if r % 2 == 0 else -2,
                     'complement': r % 3 == 2})
    return rows


def unary(i, g):
    return 5*g-2*g*i+i % 3-1


def pair(n, groups, distance, g):
    return distance-n-groups-3-g


def original_value(n, groups, labels):
    value = -17 + sum(unary(i, g) for i, g in enumerate(labels))
    for i in range(n):
        for j in range(i+1, n):
            if labels[i] == labels[j]:
                value += pair(n, groups, j-i, labels[i])
    return value


def oracle(n, groups, rows, lower, upper):
    table = [[[0]*(n+1) for _ in range(n+1)] for _ in range(groups)]
    for g in range(groups):
        for start in range(n+1):
            for count in range(n-start+1):
                cost = 0
                for i in range(start, start+count):
                    cost += unary(i, g)
                    cost += sum(pair(n, groups, i-j, g) for j in range(start, i))
                table[g][start][count] = cost
    counts = [0]*groups
    best, winner = None, None
    visited = 0
    def walk(g, used, cost):
        nonlocal best, winner, visited
        visited += 1
        if g == groups:
            if used == n and (best is None or cost < best):
                best, winner = cost, counts.copy()
            return
        for count in range(lower, min(upper, n-used)+1):
            counts[g] = count
            if any(not row['lower'] <= sum(counts[row['first']:row['last']+1]) <= row['upper']
                   for row in rows if row['last'] == g):
                continue
            walk(g+1, used+count, cost+table[g][used][count])
    walk(0, 0, -17)
    assert winner is not None
    labels = [g for g, count in enumerate(winner) for _ in range(count)]
    assert len(labels) == n and original_value(n, groups, labels) == best
    # Check every encoded original affine row at this original binary witness.
    for r, row in enumerate(rows):
        potentials = [(i+r) % 3-1 for i in range(n)]
        lo, hi = row['lower'], row['upper']
        if row['complement']:
            lo, hi = n-hi, n-lo
        factor = row['factor']
        lhs, rhs = sorted((sum(potentials)+factor*lo, sum(potentials)+factor*hi))
        value = sum(potentials[i]+factor*(int(not row['first'] <= g <= row['last'])
                    if row['complement'] else int(row['first'] <= g <= row['last']))
                    for i, g in enumerate(labels))
        assert lhs <= value <= rhs
    assert all(lower <= count <= upper for count in winner)
    return best, winner, labels, visited


result = {}
for n, groups in [(12, 4), (24, 4), (40, 8), (30, 6)]:
    name = f'interval-{n}x{groups}'
    rows = rows_for(n, groups)
    lower, upper = (3, 7) if n == 40 else ((0, 10) if n == 30 else (0, n))
    expected, counts, labels, visited = oracle(n, groups, rows, lower, upper)
    model = dm.Model(name)
    raw = model.binary('choice', shape=(n, groups))
    # The mathematical item/group order differs from the declared array order.
    def x(i, g):
        return raw[(7*i+3) % n, groups-1-g]
    for i in range(n):
        model.subject_to(sum(x(i, g) for g in range(groups)) == 1)
    if lower or upper < n:
        for g in range(groups):
            model.subject_to(sum(x(i, g) for i in range(n)) >= lower)
            model.subject_to(sum(x(i, g) for i in range(n)) <= upper)
    for r, row in enumerate(rows):
        potentials = [(i+r) % 3-1 for i in range(n)]
        lo, hi = row['lower'], row['upper']
        if row['complement']:
            lo, hi = n-hi, n-lo
        factor = row['factor']
        lhs, rhs = sorted((sum(potentials)+factor*lo, sum(potentials)+factor*hi))
        expression = sum((potentials[i]+factor*(int(not row['first'] <= g <= row['last'])
                         if row['complement'] else int(row['first'] <= g <= row['last'])))*x(i, g)
                         for i in range(n) for g in range(groups))
        model.subject_to(expression >= lhs)
        model.subject_to(expression <= rhs)
    objective = -17
    for i in range(n):
        for g in range(groups):
            objective += unary(i, g)*x(i, g)
            for j in range(i+1, n):
                objective += pair(n, groups, j-i, g)*x(i, g)*x(j, g)
    model.minimize(objective)
    model.to_nl(str(HERE / (name+'.nl')))
    result[name] = {'items': n, 'groups': groups, 'per_group_lower': lower,
                    'per_group_upper': upper, 'rows': rows, 'expected_exact': expected,
                    'count_witness': counts, 'original_labels': labels,
                    'reference_partial_counts_visited': visited}
    print(name, expected, counts, visited, flush=True)
(HERE / 'models.json').write_text(json.dumps(result, indent=2)+'\n')
