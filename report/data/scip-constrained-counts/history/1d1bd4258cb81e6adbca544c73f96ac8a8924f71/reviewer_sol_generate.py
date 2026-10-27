import itertools
import json
import random
from pathlib import Path

root = Path(__file__).resolve().parent
rng = random.Random(20261027062)
trials = 100
lines = [str(trials)]
checked = 0
for trial in range(trials):
    n = rng.randrange(3, 8)
    groups = rng.randrange(2, 5)
    costs = [[rng.randrange(-9, 10) for _ in range(groups)]]
    for i in range(1, n):
        increments = sorted([rng.randrange(-5, 6) for _ in range(groups)], reverse=True)
        increments[0] += 10
        costs.append([costs[-1][g] + increments[g] for g in range(groups)])
    profile = []
    for g in range(groups):
        value = -100 if trial % 2 else 1
        h = []
        for d in range(1, n):
            value += rng.randrange(1 if g == 0 else 0, 5)
            h.append(value)
        profile.append(h)
    seed = [rng.randrange(groups) for _ in range(n)]
    rows = []
    for r in range(1 + trial % 3):
        w = [rng.randrange(-5, 6) for _ in range(groups)]
        if trial % 3 == 0:
            w = [2] * groups
            w[r % groups] = -3
        p = [rng.randrange(-4, 5) for _ in range(n)]
        target = sum(p[i] + w[seed[i]] for i in range(n))
        kind = (trial+r) % 4
        lo, hi = target - rng.randrange(3), target + rng.randrange(3)
        if kind == 2:
            lo = hi = target
        rows.append((w, p, lo, hi, kind != 0, kind != 1))
    best = None
    per_count = {}
    for labels in itertools.product(range(groups), repeat=n):
        checked += 1
        counts = tuple(labels.count(g) for g in range(groups))
        value = 5 + sum(costs[i][labels[i]] for i in range(n))
        value += sum(profile[labels[i]][j-i-1] for i in range(n) for j in range(i+1,n) if labels[i] == labels[j])
        per_count[counts] = min(per_count.get(counts, value), value)
        feasible = all((not haslo or lo <= sum(p[i]+w[labels[i]] for i in range(n))) and
                       (not hashi or hi >= sum(p[i]+w[labels[i]] for i in range(n)))
                       for w,p,lo,hi,haslo,hashi in rows)
        if feasible:
            best = value if best is None else min(best, value)
    for counts, minimum in per_count.items():
        labels = tuple(g for g, count in enumerate(counts) for _ in range(count))
        value = 5 + sum(costs[i][labels[i]] for i in range(n))
        value += sum(profile[labels[i]][j-i-1] for i in range(n) for j in range(i+1,n) if labels[i] == labels[j])
        assert value == minimum
    assert best is not None
    order = list(range(n*groups))
    rng.shuffle(order)
    lines.append(f'{n} {groups} {len(rows)} {best} {17 if trial % 3 else -23}')
    lines.append(' '.join(map(str, itertools.chain.from_iterable(costs))))
    lines.append(' '.join(map(str, itertools.chain.from_iterable(profile))))
    lines.append(' '.join(map(str, order)))
    for w,p,lo,hi,haslo,hashi in rows:
        lines.append(' '.join(map(str, [lo,hi,int(haslo),int(hashi),*w,*p])))
(root/'reviewer_sol_cases.txt').write_text('\n'.join(lines)+'\n')
print(json.dumps(dict(trials=trials, original_assignments=checked, all_fixed_count_attainment=True), sort_keys=True))
