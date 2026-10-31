"""Narrow exact-arithmetic fixtures for RESULTS.md; no solver or dependencies."""

from fractions import Fraction as F
from random import Random


def dot(a, b):
    return sum((x * y for x, y in zip(a, b)), F(0))


def support(q, lo, hi):
    return sum((max(v * l, v * u) for v, l, u in zip(q, lo, hi)), F(0))


def residual(c, rows, lam):
    return [c[j] - sum((v * a[j] for (a, _), v in zip(rows, lam)), F(0))
            for j in range(len(c))]


def bound(c, rows, lam, lo, hi):
    return dot(lam, [b for _, b in rows]) + support(
        residual(c, rows, lam), lo, hi)


def mc_row(dim, i, j, w, corner, lo, hi):
    ei, ej = corner
    alpha = (lo if ei == 0 else hi)[i]
    beta = (lo if ej == 0 else hi)[j]
    sign = 1 if ei == ej else -1
    a = [F(0)] * dim
    a[i] += sign * beta
    a[j] += sign * alpha
    a[w] -= sign
    return (a, sign * alpha * beta), alpha, beta, sign


def check_mc_identity(rng):
    corners = [(0, 0), (1, 1), (0, 1), (1, 0)]
    cases = 0
    for square in (False, True):
        n = 1 if square else 2
        dim, i, j, w = n + 1, 0, 0 if square else 1, n
        for _ in range(1000):
            lo0 = [F(rng.randrange(-12, 8), 3) for _ in range(n)]
            hi0 = [l + F(rng.randrange(0, 13), 3) for l in lo0]
            lo1 = [l + (u - l) * F(rng.randrange(5), 8)
                   for l, u in zip(lo0, hi0)]
            hi1 = [u - (u - l) * F(rng.randrange(5), 8)
                   for l, u in zip(lo0, hi0)]
            lo2 = [l + (u - l) * F(rng.randrange(5), 8)
                   for l, u in zip(lo1, hi1)]
            hi2 = [u - (u - l) * F(rng.randrange(5), 8)
                   for l, u in zip(lo1, hi1)]
            levels = [(lo0, hi0), (lo1, hi1), (lo2, hi2)]
            data = [[mc_row(dim, i, j, w, k, lo, hi) for k in corners]
                    for lo, hi in levels]
            lam = [F(rng.randrange(7), 3) for _ in corners]
            mu_lo = [F(rng.randrange(4), 3) for _ in range(n)]
            mu_hi = [F(rng.randrange(4), 3) for _ in range(n)]
            eta = F(rng.randrange(4), 3)
            cutoff = [F(0)] * dim
            cutoff[w] = F(1)
            cutoff0 = F(rng.randrange(-5, 8), 2)
            cutoffs = [cutoff0, cutoff0 - F(rng.randrange(6), 5),
                       cutoff0 - F(2)]
            # Ensure nesting even when the first decrement exceeds two.
            cutoffs[2] = cutoffs[1] - F(rng.randrange(6), 5)
            all_lam = lam + mu_lo + mu_hi + [eta]
            all_rows = []
            for level, (lo, hi) in enumerate(levels):
                rows = [r[0] for r in data[level]]
                for jbox in range(n):
                    a = [F(0)] * dim
                    a[jbox] = F(-1)
                    rows.append((a, -lo[jbox]))
                for jbox in range(n):
                    a = [F(0)] * dim
                    a[jbox] = F(1)
                    rows.append((a, hi[jbox]))
                rows.append((cutoff, cutoffs[level]))
                all_rows.append(rows)
            c = [sum((v * a[jcol] for (a, _), v in
                      zip(all_rows[0], all_lam)), F(0))
                 for jcol in range(dim)]
            d0 = dot(all_lam, [b for _, b in all_rows[0]])
            old_d = d0
            for level in (1, 2):
                lo, hi = levels[level]
                pos, neg = [F(0)] * n, [F(0)] * n
                product_gain = F(0)
                for e, (_, alpha, beta, sign) in enumerate(data[level]):
                    da = alpha - data[0][e][1]
                    db = beta - data[0][e][2]
                    product_gain += lam[e] * abs(da * db)
                    for variable, val in ((i, -lam[e] * sign * db),
                                          (j, -lam[e] * sign * da)):
                        if val >= 0:
                            pos[variable] += val
                        else:
                            neg[variable] -= val
                cancel = sum(((u - l) * min(p, m) for l, u, p, m in
                              zip(lo, hi, pos, neg)), F(0))
                box_gain = dot(mu_lo, [l - old for l, old in zip(lo, lo0)])
                box_gain += dot(mu_hi, [old - u for old, u in zip(hi0, hi)])
                predicted = (d0 + eta * (cutoffs[level] - cutoff0)
                             - product_gain - cancel - box_gain)
                q = residual(c, all_rows[level], all_lam)
                assert q[w] == 0
                actual = dot(all_lam, [b for _, b in all_rows[level]])
                actual += support(q[:n], lo, hi)
                assert predicted == actual
                prior_lo, prior_hi = levels[level - 1]
                incremental_gain = eta * (cutoffs[level - 1] - cutoffs[level])
                incremental_gain += dot(mu_lo, [l - old for l, old in
                                                 zip(lo, prior_lo)])
                incremental_gain += dot(mu_hi, [old - u for old, u in
                                                 zip(prior_hi, hi)])
                incremental_gain += sum((lam[e] * abs(
                    (data[level][e][1] - data[level - 1][e][1]) *
                    (data[level][e][2] - data[level - 1][e][2]))
                    for e in range(len(corners))), F(0))
                assert actual <= old_d - incremental_gain
                old_d = actual
                cases += 1
    return cases


class Bank:
    """Small direct cache with inverse indices; updates exactly as in S1."""

    def __init__(self, rows, costs, multipliers, lo, hi, points):
        self.rows = [(list(a), b) for a, b in rows]
        self.costs = costs
        self.lam = [list(v) for v in multipliers]
        self.lo, self.hi, self.points = list(lo), list(hi), points
        self.s = [dot(v, [b for _, b in rows]) for v in self.lam]
        self.q = [residual(c, rows, v) for c, v in zip(costs, self.lam)]
        self.f = [[max(q * l, q * u) for q, l, u in zip(row, lo, hi)]
                  for row in self.q]
        self.d = [s + sum(f, F(0)) for s, f in zip(self.s, self.f)]
        self.byrow = [{t for t, v in enumerate(self.lam) if v[r] != 0}
                      for r in range(len(rows))]
        self.bycol = [{t for t, q in enumerate(self.q) if q[j] != 0}
                      for j in range(len(lo))]
        self.slacks = [[b - dot(a, p) for a, b in rows] for p in points]
        self.bad = [sum(s < 0 for s in ss) + self.bad_bounds(p)
                    for p, ss in zip(points, self.slacks)]
        self.visits = 0

    def bad_bounds(self, p):
        return sum(x < l for x, l in zip(p, self.lo)) + sum(
            x > u for x, u in zip(p, self.hi))

    def refresh(self, t, j):
        previous = self.f[t][j]
        q = self.q[t][j]
        self.f[t][j] = max(q * self.lo[j], q * self.hi[j])
        self.d[t] += self.f[t][j] - previous
        if q:
            self.bycol[j].add(t)
        else:
            self.bycol[j].discard(t)

    def change_row(self, r, a, b):
        old_a, old_b = self.rows[r]
        db = b - old_b
        changed = [(j, new - old) for j, (old, new) in
                   enumerate(zip(old_a, a)) if old != new]
        for t in self.byrow[r]:
            v = self.lam[t][r]
            if db:
                self.s[t] += v * db
                self.d[t] += v * db
                self.visits += 1
            for j, delta in changed:
                self.q[t][j] -= v * delta
                self.refresh(t, j)
                self.visits += 1
        for v, p in enumerate(self.points):
            old_slack = self.slacks[v][r]
            new_slack = old_slack + db - sum((da * p[j] for j, da in changed), F(0))
            self.bad[v] += int(new_slack < 0) - int(old_slack < 0)
            self.slacks[v][r] = new_slack
        self.rows[r] = (list(a), b)

    def change_bounds(self, j, lo, hi):
        for v, p in enumerate(self.points):
            self.bad[v] += (int(p[j] < lo) + int(p[j] > hi)
                            - int(p[j] < self.lo[j]) - int(p[j] > self.hi[j]))
        self.lo[j], self.hi[j] = lo, hi
        for t in list(self.bycol[j]):
            self.refresh(t, j)
            self.visits += 1

    def add_row(self, a, b):
        self.rows.append((list(a), b))
        self.byrow.append(set())
        for v in self.lam:
            v.append(F(0))
        for v, p in enumerate(self.points):
            slack = b - dot(a, p)
            self.slacks[v].append(slack)
            self.bad[v] += int(slack < 0)

    def check(self):
        for t, (c, v) in enumerate(zip(self.costs, self.lam)):
            assert self.q[t] == residual(c, self.rows, v)
            assert self.d[t] == bound(c, self.rows, v, self.lo, self.hi)
        for v, p in enumerate(self.points):
            ss = [b - dot(a, p) for a, b in self.rows]
            assert ss == self.slacks[v]
            assert self.bad[v] == sum(s < 0 for s in ss) + self.bad_bounds(p)
        for j, ts in enumerate(self.bycol):
            assert ts == {t for t, q in enumerate(self.q) if q[j] != 0}


def check_sparse(rng):
    d, m, k = 5, 8, 9
    rows = [([F(rng.randrange(-2, 3)) for _ in range(d)], F(rng.randrange(-2, 4)))
            for _ in range(m)]
    costs = [[F(int(j == t % d) * (1 if t % 2 else -1)) for j in range(d)]
             for t in range(k)]
    multipliers = [[F(rng.randrange(4) if rng.randrange(3) == 0 else 0)
                    for _ in range(m)] for _ in range(k)]
    points = [[F(rng.randrange(-2, 3), 2) for _ in range(d)] for _ in range(7)]
    bank = Bank(rows, costs, multipliers, [F(-2)] * d, [F(2)] * d, points)
    bank.check()
    for event in range(300):
        r = rng.randrange(len(bank.rows))
        a, b = bank.rows[r]
        a = list(a)
        a[rng.randrange(d)] += F(rng.randrange(-3, 4), 3)
        bank.change_row(r, a, b + F(rng.randrange(-3, 4), 3))
        j = rng.randrange(d)
        lo = F(rng.randrange(-8, 4), 4)
        hi = lo + F(rng.randrange(9), 4)
        bank.change_bounds(j, lo, hi)
        if event % 30 == 0:
            bank.add_row([F(int(j == event % d)) for j in range(d)], F(0))
        if event % 37 == 0:
            # A deleted row is represented by 0<=0; its old contribution is erased.
            bank.change_row(r, [F(0)] * d, F(0))
        bank.check()
    # Explicit zero -> negative -> positive -> zero residual on one coordinate.
    crossing = Bank([([F(1)], F(1))], [[F(1)]], [[F(1)]], [F(-1)], [F(1)], [[F(1)]])
    for coeff in (F(2), F(0), F(1)):
        crossing.change_row(0, [coeff], F(1))
        crossing.change_bounds(0, F(-2), F(3))
        crossing.check()
    return 300, bank.visits


def rank(matrix):
    a = [list(row) for row in matrix]
    r = 0
    for j in range(len(a[0])):
        p = next((i for i in range(r, len(a)) if a[i][j]), None)
        if p is None:
            continue
        a[r], a[p] = a[p], a[r]
        scale = a[r][j]
        a[r] = [v / scale for v in a[r]]
        for i in range(r + 1, len(a)):
            scale = a[i][j]
            a[i] = [x - scale * y for x, y in zip(a[i], a[r])]
        r += 1
    return r


def check_examples():
    # Existing square example, reproduced as an arithmetic anchor for M1.
    u = F(5, 4)
    rows = [([2 * u, F(-1)], u * u), ([F(0), F(1)], F(1))]
    assert bound([F(1), F(0)], rows, [F(1, 4), F(1, 4)],
                 [F(0), F(0)], [u, u * u]) == F(71, 64)
    old_point = [F(5, 4), F(1)]
    assert rows[0][1] - dot(rows[0][0], old_point) == F(-9, 16)
    # A signed coordinate certificate with first-order cancellation.
    t = F(1, 2)
    rows = [mc_row(3, 0, 1, 2, corner, [t, t], [2-t, 2-t])[0]
            for corner in ((0, 0), (1, 1))]
    rows.append(([F(0), F(-1), F(1)], F(0)))
    lam = [F(1, 2), F(1, 2), F(1)]
    assert residual([F(1), F(0), F(0)], rows, lam) == [0, 0, 0]
    assert dot(lam, [b for _, b in rows]) == F(5, 4)
    p = [F(1), F(1, 2), F(1, 2)]
    for corner in ((0, 0), (1, 1), (0, 1), (1, 0)):
        a, b = mc_row(3, 0, 1, 2, corner, [t, t], [2-t, 2-t])[0]
        assert dot(a, p) <= b
    assert dot(rows[-1][0], p) <= rows[-1][1]
    # General-row monotonicity failure and added-row primal invalidation.
    assert bound([F(1)], [([F(1)], F(1))], [F(1)], [F(0)], [F(1)]) == 1
    assert bound([F(1)], [([F(0)], F(1))], [F(1)], [F(0)], [F(1)]) == 2
    bank = Bank([([F(1)], F(1))], [[F(1)]], [[F(1)]],
                [F(0)], [F(1)], [[F(1)]])
    assert bank.bad == [0]
    bank.add_row([F(1)], F(0))
    bank.check()
    assert bank.bad == [1] and bank.d == [1]
    # One changed center endpoint produces a full-rank leaf update block.
    for m in range(1, 13):
        dim = 2 * m + 1
        lo, hi = [F(0)] * (m + 1), [F(2)] * (m + 1)
        new_lo = list(lo)
        new_lo[0] = F(1, 3)
        changes = []
        for j in range(1, m + 1):
            a0 = mc_row(dim, 0, j, m + j, (0, 0), lo, hi)[0][0]
            a1 = mc_row(dim, 0, j, m + j, (0, 0), new_lo, hi)[0][0]
            changes.append([a1[col] - a0[col] for col in range(1, m + 1)])
        assert rank(changes) == m
    return 12


def check_gap_region():
    cases = 0
    epsilon = F(1, 8)
    p = [F(1), F(1)]
    for numerator in range(8, 17):
        u = F(numerator, 8)
        for cutoff_numerator in range(12, 25):
            cutoff = F(cutoff_numerator, 16)
            rows = [mc_row(2, 0, 0, 1, corner, [F(0)], [u])[0]
                    for corner in ((0, 0), (1, 1), (0, 1), (1, 0))]
            rows.append(([F(0), F(1)], cutoff))
            lam = [F(0), F(1, 4), F(0), F(0), F(1, 4)]
            d = bound([F(1), F(0)], rows, lam,
                      [F(0), F(0)], [u, u * u])
            polynomial_gap = u - u * u / 4 + cutoff / 4 - 1
            assert d - 1 == polynomial_gap
            feasible = all(dot(a, p) <= b for a, b in rows)
            assert feasible == (cutoff >= 1)
            membership = feasible and d - 1 <= epsilon
            assert membership == (cutoff >= 1 and polynomial_gap <= epsilon)
            if membership:
                assert polynomial_gap >= 0
            cases += 1
    assert F(5, 4) - F(5, 4) ** 2 / 4 + F(21, 20) / 4 - 1 == F(39, 320)
    return cases


def check_nonstationary(rng):
    cases = 200
    corners = ((0, 0), (1, 1), (0, 1), (1, 0))
    for _ in range(cases):
        lo0, hi0 = [F(-2), F(-1)], [F(3), F(4)]
        lo1 = [l + (u - l) * F(rng.randrange(5), 8)
               for l, u in zip(lo0, hi0)]
        hi1 = [u - (u - l) * F(rng.randrange(5), 8)
               for l, u in zip(lo0, hi0)]
        old = [mc_row(3, 0, 1, 2, corner, lo0, hi0) for corner in corners]
        new = [mc_row(3, 0, 1, 2, corner, lo1, hi1) for corner in corners]
        rows0, rows1 = [r[0] for r in old], [r[0] for r in new]
        rows0.append(([F(0), F(0), F(1)], F(2)))
        rows1.append(([F(0), F(0), F(1)], F(1)))
        lam = [F(rng.randrange(7), 3) for _ in rows0]
        c = [F(0)] * 3
        c[rng.randrange(2)] = F(rng.choice((-1, 1)))
        q0 = residual(c, rows0, lam)
        zlo0, zhi0 = lo0 + [F(-64)], hi0 + [F(64)]
        zlo1, zhi1 = lo1 + [F(-32)], hi1 + [F(32)]
        d0 = bound(c, rows0, lam, zlo0, zhi0)
        d1 = bound(c, rows1, lam, zlo1, zhi1)
        positive = [max(F(0), q) for q in q0[:2]]
        negative = [max(F(0), -q) for q in q0[:2]]
        product_gain = F(0)
        for e, (_, alpha, beta, sign) in enumerate(new):
            da, db = alpha - old[e][1], beta - old[e][2]
            product_gain += lam[e] * abs(da * db)
            for j, val in ((0, -lam[e] * sign * db), (1, -lam[e] * sign * da)):
                positive[j] += max(F(0), val)
                negative[j] += max(F(0), -val)
        cancel = sum(((u - l) * min(p, n) for l, u, p, n in
                      zip(lo1, hi1, positive, negative)), F(0))
        domain_gain = support(q0, zlo0, zhi0) - support(q0, zlo1, zhi1)
        predicted = d0 - lam[-1] - product_gain - domain_gain - cancel
        assert d1 == predicted
        assert d1 <= d0 - lam[-1] - product_gain
    return cases


def main():
    rng = Random(20261026)
    identities = check_mc_identity(rng)
    updates, visits = check_sparse(rng)
    ranks = check_examples()
    region_cases = check_gap_region()
    nonstationary_cases = check_nonstationary(rng)
    print(f"PASS: {identities} exact M1 identities and M2 nested-step checks")
    print(f"PASS: {updates} sparse bank updates; {visits} counted dual incidence visits")
    print("PASS: residual sign switches, additions/deletions, and primal feasibility counts")
    print(f"PASS: worked examples and rank obstruction sizes 1..{ranks}")
    print(f"PASS: {region_cases} exact quadratic gap-region membership checks")
    print(f"PASS: {nonstationary_cases} nonstationary-dual gain identities with auxiliary residuals")
    print("Arithmetic fixtures only; general statements rely on the written proofs.")


if __name__ == "__main__":
    main()
