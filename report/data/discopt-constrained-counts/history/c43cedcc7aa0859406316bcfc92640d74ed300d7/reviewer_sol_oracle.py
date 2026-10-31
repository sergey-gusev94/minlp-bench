"""Independent review oracle: enumerate original label assignments, never blocks."""
import itertools
import json
import random
import time
from collections import defaultdict
from fractions import Fraction as Q

import discopt.modeling as dm
from discopt.solvers.constrained_counts import solve_constrained_counts

rng = random.Random(20261027061)
checked = accepted = declined = 0
methods = defaultdict(int)
for trial in range(120):
    n = rng.randrange(3, 8)
    groups = rng.randrange(2, 5)
    # Monge matrix: each item's group increments decrease with group index.
    costs = [[rng.randrange(-8, 9) for _ in range(groups)]]
    for i in range(1, n):
        increments = sorted([rng.randrange(-5, 6) for _ in range(groups)], reverse=True)
        costs.append([costs[-1][g] + increments[g] for g in range(groups)])
    profiles = []
    for g in range(groups):
        # Strict identifying profile in group 0; remaining profiles may tie.
        z = -80 + rng.randrange(8)
        h = []
        for d in range(1, n):
            z += rng.randrange(1 if g == 0 else 0, 6)
            h.append(z)
        profiles.append(h)
    seed = [rng.randrange(groups) for _ in range(n)]
    seed_counts = [seed.count(g) for g in range(groups)]
    rows = []
    for r in range(1 + trial % 4):
        w = [rng.randrange(-4, 5) for _ in range(groups)]
        if trial % 3 == 0:
            w = [2] * groups
            w[r % groups] = -3
        p = [rng.randrange(-3, 4) for _ in range(n)]
        sense = ('<=', '>=', '==')[(trial + r) % 3]
        rhs = sum(p) + sum(w[g] * seed_counts[g] for g in range(groups))
        rhs += rng.randrange(3) * (1 if sense == '<=' else -1 if sense == '>=' else 0)
        rows.append((w, p, sense, rhs))
    model = dm.Model('independent-sol-review')
    declarations = list(itertools.product(range(n), range(groups)))
    rng.shuffle(declarations)
    x = {(i, g): model.binary(f'v_{i}_{g}') for i, g in declarations}
    item_declarations = list(range(n))
    rng.shuffle(item_declarations)
    for i in item_declarations:
        # Negative, non-unit assignment scaling checks normalized row extraction.
        model.subject_to(-2 * sum(x[i, g] for g in range(groups)) == -2)
    for w, p, sense, rhs in rows:
        expr = sum((p[i] + w[g]) * x[i, g] for i in range(n) for g in range(groups))
        model.subject_to(expr <= rhs if sense == '<=' else expr >= rhs if sense == '>=' else expr == rhs)
    expr = Q(3, 2) + sum(costs[i][g] * x[i, g] for i in range(n) for g in range(groups))
    expr += sum(profiles[g][j-i-1] * x[i, g] * x[j, g] for g in range(groups) for i in range(n) for j in range(i+1,n))
    maximize = bool(trial % 2)
    model.maximize(-expr) if maximize else model.minimize(expr)
    per_count = {}
    best = None
    for labels in itertools.product(range(groups), repeat=n):
        checked += 1
        counts = tuple(labels.count(g) for g in range(groups))
        value = Q(3, 2) + sum(costs[i][labels[i]] for i in range(n))
        value += sum(profiles[labels[i]][j-i-1] for i in range(n) for j in range(i+1,n) if labels[i] == labels[j])
        per_count[counts] = min(per_count.get(counts, value), value)
        feasible = True
        for w, p, sense, rhs in rows:
            delta = sum(p[i] + w[labels[i]] for i in range(n)) - rhs
            feasible &= delta <= 0 if sense == '<=' else delta >= 0 if sense == '>=' else delta == 0
        if feasible:
            best = value if best is None else min(best, value)
    # Check simultaneous attainment separately for every count vector.
    for counts, minimum in per_count.items():
        labels = tuple(g for g, k in enumerate(counts) for _ in range(k))
        value = Q(3, 2) + sum(costs[i][labels[i]] for i in range(n))
        value += sum(profiles[labels[i]][j-i-1] for i in range(n) for j in range(i+1,n) if labels[i] == labels[j])
        assert value == minimum, (trial, counts, value, minimum)
    result = solve_constrained_counts(model, started=time.perf_counter(), deadline=time.perf_counter() + 10)
    if result is None:
        declined += 1
        continue
    accepted += 1
    assert result.objective == (-best if maximize else best), (trial, result.objective, best)
    labels = []
    for i in range(n):
        chosen = [g for g in range(groups) if result.x[x[i, g].name] == 1]
        assert len(chosen) == 1
        labels.append(chosen[0])
    for w, p, sense, rhs in rows:
        delta = sum(p[i] + w[labels[i]] for i in range(n)) - rhs
        assert delta <= 0 if sense == '<=' else delta >= 0 if sense == '>=' else delta == 0
    methods['dp' if result.solver_stats['constrained_counts/dynamic_program'] else 'enumeration'] += 1
print(json.dumps(dict(trials=120, original_assignments=checked, accepted=accepted, declined=declined, methods=dict(methods)), sort_keys=True))
assert accepted == 120
