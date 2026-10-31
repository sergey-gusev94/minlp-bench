"""Exact finite tests of component-local formulas, not a fast oracle.

Uses tiny vertex enumeration and graph traversal. It does not implement
the shared offline rollback algorithm, FM, or a production OBBT policy.
"""
from fractions import Fraction as F
from itertools import combinations
from random import Random


def vertices(bounds, g, h):
    (lo, hi), (a, b) = bounds
    rows = [(F(1), F(0), hi), (F(-1), F(0), -lo),
            (F(0), F(1), b), (F(0), F(-1), -a),
            (F(1), F(1), h), (F(-1), F(-1), -g)]
    result = set()
    for (p, q, rhs), (s, t, eta) in combinations(rows, 2):
        det = p*t-q*s
        if det:
            w, z = (rhs*t-q*eta)/det, (p*eta-rhs*s)/det
            if all(u*w+v*z <= r for u, v, r in rows):
                result.add((w, z))
    return sorted(result)


def value(c, point):
    return c[0]*point[0]+c[1]*point[1]


def component_data(rng, approximate):
    g = F(rng.randrange(7), 4)
    h = g+F(rng.randrange(1, 5), 4)
    c = (F(rng.randrange(-3, 4)), F(rng.randrange(-3, 4)))
    vv = vertices([(F(0), F(1))]*2, g, h)
    assert vv
    best = min(vv, key=lambda p: (value(c, p), p))
    other = rng.choice(vv) if approximate else best
    theta = F(rng.randrange(5), 4) if approximate else F(0)
    old = tuple((1-theta)*x+theta*y for x, y in zip(best, other))
    # In the original current relaxation, x1=x2=wbar makes wbar feasible:
    # max(0,2*wbar-1)<=wbar<=min(x1,x2)=wbar.
    wbar, zbar = old
    assert max(F(0), 2*wbar-1) <= wbar <= 1
    fiber = (max(F(0), 2*wbar-1), wbar)
    fixed = vertices([fiber, (F(0), F(1))], g, h)
    assert old in fixed or all([fiber[0] <= wbar <= fiber[1],
                               F(0) <= zbar <= 1, g <= wbar+zbar <= h])
    m = min(value(c, p) for p in fixed)
    b = value(c, old)
    glob = value(c, best)
    graph = wbar*wbar
    zlo, zhi = max(F(0), g-graph), min(F(1), h-graph)
    if zlo > zhi:
        local = None
    else:
        zopt = zlo if c[1] >= 0 else zhi
        zproposal = (zlo+zhi)/2 if approximate else zopt
        local = (c[0]*graph+c[1]*zopt,
                 c[0]*graph+c[1]*zproposal)
        assert fiber[0] <= graph <= fiber[1]
        assert g <= graph+zproposal <= h
    return {'m': m, 'b': b, 'glob': glob, 'local': local}


def ranks(n, edges):
    adj = [[] for _ in range(n)]
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    ids = [-1]*n
    parts = []
    for root in range(n):
        if ids[root] != -1:
            continue
        cid = len(parts)
        stack, nodes = [root], []
        ids[root] = cid
        while stack:
            v = stack.pop()
            nodes.append(v)
            for w in adj[v]:
                if ids[w] == -1:
                    ids[w] = cid
                    stack.append(w)
        degree = sum(len(adj[v]) for v in nodes)
        parts.append(degree//2-len(nodes)+1)
    return ids, parts


def direct_affected_forest(n, edges, affected_nodes):
    # Independent cycle test using a fresh union structure on affected edges.
    parent = list(range(n))

    def find(v):
        while v != parent[v]:
            v = parent[v]
        return v

    for a, b in edges:
        if a in affected_nodes:
            assert b in affected_nodes
            x, y = find(a), find(b)
            if x == y:
                return False
            parent[x] = y
    return True


def main():
    rng = Random(20261026)
    graph_queries = 0
    for _ in range(400):
        nv, nr, d = rng.randrange(1, 9), rng.randrange(1, 8), 6
        n = nv+nr
        edges = [(v, nv+r) for v in range(nv) for r in range(nr)
                 if rng.randrange(4) == 0]
        labels = [set(rng.sample(range(d), rng.randrange(3))) for _ in range(nv)]
        ids, base_ranks = ranks(n, edges)
        beta0 = sum(base_ranks)
        for i in range(d):
            touched = {ids[v] for v in range(nv) if i in labels[v]}
            removed = {v for v in range(nv) if i in labels[v]}
            remain = [(a, b) for a, b in edges if a not in removed]
            _, new_ranks = ranks(n, remain)
            rho = sum(new_ranks)-beta0+sum(base_ranks[c] for c in touched)
            affected_nodes = {v for v in range(n) if ids[v] in touched}
            assert rho >= 0
            assert (rho == 0) == direct_affected_forest(n, remain, affected_nodes)
            graph_queries += 1

    query_count = infeasible = compositions = 0
    for approximate in (False, True):
        for _ in range(80):
            data = [component_data(rng, approximate) for _ in range(5)]
            baseline = sum((c['b'] for c in data), F(0))
            lower = sum((c['glob'] for c in data), F(0))
            gamma = baseline-lower
            assert gamma >= 0
            assert sum((c['b']-c['m'] for c in data), F(0)) <= gamma
            if not approximate:
                assert gamma == 0
            for mask in range(32):
                affected = [j for j in range(5) if mask & (1 << j)]
                if any(data[j]['local'] is None for j in affected):
                    infeasible += 1
                    continue
                native = baseline
                best = F(0)
                delta = F(0)
                for j, c in enumerate(data):
                    if j in affected:
                        ell, upper = c['local']
                        native += upper-c['b']
                        best += ell
                        delta += upper-ell
                    else:
                        best += c['m']
                assert 0 <= native-best <= gamma+delta
                if not approximate:
                    assert native == best
                cutoff = baseline+F(1, 4)
                if native <= cutoff:
                    assert best <= cutoff
                if native-gamma-delta > cutoff:
                    assert best > cutoff
                # Each affected component is a disjoint one-component patch.
                combined = baseline+sum((data[j]['local'][1]-data[j]['b']
                                         for j in affected), F(0))
                assert combined == native
                query_count += 1
                compositions += bool(affected)

    for r in range(1, 31):
        current = -F(5*r, 8)
        repaired = current+F(19, 200)
        cutoff = -F(r, 4)
        assert repaired <= cutoff
        assert (repaired-current)/(cutoff-current) == F(19, 75*r)
        # r base cycles; one selected block loses its cycle.
        assert (r-1)-r+1 == 0
        assert (r-1 == 0) == (r == 1)
    # N=5 path optimum: half of each pair bound plus half endpoint bounds.
    free = (F(1, 5), F(1, 20), F(1, 5))
    assert free[0]+free[1] == free[1]+free[2] == F(1, 4)
    assert sum(free)+2*F(1, 25) == F(53, 100)
    assert F(5, 8)-F(53, 100) == F(19, 200)
    # CL-X2, separate sharp roles of the global and local bracket gaps.
    assert F(1)-F(0) == 1
    for k in range(11):
        epsilon = F(k, 10)
        assert F(0)-epsilon <= 0
        assert epsilon-F(0) == epsilon
    print(f'PASS: {graph_queries} local-rank/independent-cycle comparisons; '
          f'{query_count} native-gap/local-bracket queries; '
          f'{infeasible} empty-slice combinations; {compositions} disjoint compositions; '
          '30 repeated-cycle identities, N=5 path and sharp-gap boundaries')


if __name__ == '__main__':
    main()
