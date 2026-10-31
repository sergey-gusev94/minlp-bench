#!/usr/bin/env python3
"""Targeted author checks only; every mathematical claim remains 0/2 reviews.

No external packages or solvers. Interval messages are compared with an
independent exact bounded-circulation reduction and tiny vertex enumeration.
Fixtures start with evaluated native RHSs, not an arbitrary model parser.
The fixture compiler, action enumeration and reference oracles favor simple
exhaustive checks; they do not implement the theorem's complete linear batch.
"""

from collections import deque
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations
from random import Random


def meet(*intervals):
    return max(a for a, _ in intervals), min(b for _, b in intervals)


def nonempty(interval):
    return interval[0] <= interval[1]


def contains(interval, value):
    return interval[0] <= value <= interval[1]


def fiber(s, t, sb, tb):
    a, b = sb
    c, d = tb
    return (max(a*t+c*s-a*c, b*t+d*s-b*d),
            min(b*t+c*s-b*c, a*t+d*s-a*d))


class Forest:
    """Finite coefficient-+1 ranged factors; both directed messages retained."""

    def __init__(self, bounds, rows):
        self.bounds, self.rows = bounds, rows
        self.n = len(bounds)
        self.adj = [[] for _ in range(self.n + len(rows))]
        self.messages = {}
        self.roots = []
        self.work = 0  # charged incident-operand visits, not timing evidence
        for r, (variables, _) in enumerate(rows, self.n):
            if len(set(variables)) != len(variables):
                raise ValueError("repeated variable in a factor")
            for v in variables:
                self.adj[r].append(v)
                self.adj[v].append(r)
        self.parent = {}
        self.order = []
        for root in range(len(self.adj)):
            if root in self.parent:
                continue
            self.roots.append(root)
            self.parent[root] = None
            stack = [root]
            while stack:
                u = stack.pop()
                self.order.append(u)
                for v in self.adj[u]:
                    if v == self.parent[u]:
                        continue
                    if v in self.parent:
                        raise ValueError("cyclic incidence graph")
                    self.parent[v] = u
                    stack.append(v)
        self.feasible = self.solve()

    def send(self, u, others):
        incoming = [self.messages[v, u] for v in others]
        self.work += len(incoming) + 1
        if any(not nonempty(i) for i in incoming):
            return F(1), F(0)
        if u < self.n:
            return meet(self.bounds[u], *incoming)
        lo, hi = self.rows[u-self.n][1]
        return lo-sum(i[1] for i in incoming), hi-sum(i[0] for i in incoming)

    def solve(self):
        if (any(not nonempty(b) for b in self.bounds)
                or any(not nonempty(b) for _, b in self.rows)):
            return False
        for u in reversed(self.order):
            parent = self.parent[u]
            children = [v for v in self.adj[u] if v != parent]
            result = self.send(u, children)
            if parent is None:
                if not nonempty(result):
                    return False
                if u >= self.n and not contains(result, F(0)):
                    return False  # isolated row: 0 must belong to its range
            else:
                self.messages[u, parent] = result
        self.full = [None] * self.n
        # Each node's incoming messages are all available in preorder.
        for u in self.order:
            neighbors = self.adj[u]
            incoming = [self.messages[v, u] for v in neighbors]
            if u < self.n:
                prefix = [self.bounds[u]]
                suffix = [self.bounds[u]] * (len(incoming) + 1)
                for value in incoming:
                    prefix.append(meet(prefix[-1], value))
                for j in range(len(incoming)-1, -1, -1):
                    suffix[j] = meet(suffix[j+1], incoming[j])
                self.full[u] = prefix[-1]
                for j, v in enumerate(neighbors):
                    self.messages[u, v] = meet(prefix[j], suffix[j+1])
            else:
                prefix = [(F(0), F(0))]
                for a, b in incoming:
                    x, y = prefix[-1]
                    prefix.append((x+a, y+b))
                suffix = [(F(0), F(0))] * (len(incoming)+1)
                for j in range(len(incoming)-1, -1, -1):
                    x, y = suffix[j+1]
                    a, b = incoming[j]
                    suffix[j] = x+a, y+b
                lo, hi = self.rows[u-self.n][1]
                for j, v in enumerate(neighbors):
                    a, b = prefix[j]
                    x, y = suffix[j+1]
                    self.messages[u, v] = lo-b-y, hi-a-x
            self.work += 4*len(neighbors) + 1
        return True

    def reconstruct(self, root=None, fixed=None, baseline=None):
        assert self.feasible
        fixed = {} if fixed is None else fixed
        values = {} if baseline is None else dict(enumerate(baseline))
        starts = self.roots if root is None else [root]
        for start in starts:
            if start < self.n:
                values[start] = fixed.get(start, self.full[start][0])
            stack = [(start, None)]
            while stack:
                u, parent = stack.pop()
                children = [v for v in self.adj[u] if v != parent]
                if u < self.n:
                    stack.extend((r, u) for r in children)
                    continue
                lo, hi = self.rows[u-self.n][1]
                if parent is None and children:
                    # A forced pool star is the only nonisolated factor root.
                    assert all(v in fixed for v in children)
                    for v in children:
                        values[v] = fixed[v]
                else:
                    parent_value = F(0) if parent is None else values[parent]
                    intervals = [self.messages[v, u] for v in children]
                    low_sum = sum(a for a, _ in intervals)
                    high_sum = sum(b for _, b in intervals)
                    total = max(lo-parent_value, low_sum)
                    assert total <= min(hi-parent_value, high_sum)
                    extra = total-low_sum
                    for v, (a, b) in zip(children, intervals):
                        delta = min(extra, b-a)
                        values[v] = a+delta
                        extra -= delta
                    assert extra == 0
                stack.extend((v, u) for v in children)
        answer = [values[v] for v in range(self.n)]
        self.validate(answer, fixed)
        return answer

    def validate(self, values, fixed):
        assert all(contains(b, t) for b, t in zip(self.bounds, values))
        assert all(contains(r, sum(values[v] for v in vs)) for vs, r in self.rows)
        assert all(values[v] == t for v, t in fixed.items())


def circulation(nodes, arcs):
    """Independent exact lower-bound circulation; no forest/message logic."""
    if any(lo > hi for _, _, lo, hi in arcs):
        return False
    source, sink = nodes, nodes+1
    adj = [[] for _ in range(nodes+2)]
    demand = [F(0) for _ in range(nodes)]

    def add(u, v, capacity):
        # Distinct residual edge records preserve parallel and reverse arcs.
        a = [v, capacity, None]
        b = [u, F(0), a]
        a[2] = b
        adj[u].append(a)
        adj[v].append(b)

    for u, v, lo, hi in arcs:
        add(u, v, hi-lo)
        demand[u] -= lo
        demand[v] += lo
    required = F(0)
    for v, d in enumerate(demand):
        if d > 0:
            add(source, v, d)
            required += d
        elif d < 0:
            add(v, sink, -d)
    sent = F(0)
    while True:
        previous = {source: None}
        queue = deque([source])
        while queue and sink not in previous:
            u = queue.popleft()
            for edge in adj[u]:
                v, capacity, _ = edge
                if capacity > 0 and v not in previous:
                    previous[v] = (u, edge)
                    queue.append(v)
        if sink not in previous:
            return sent == required
        path = []
        v = sink
        while v != source:
            u, edge = previous[v]
            path.append(edge)
            v = u
        delta = min(edge[1] for edge in path)
        for edge in path:
            edge[1] -= delta
            edge[2][1] += delta
        sent += delta


def linear_solve(matrix, rhs):
    n = len(rhs)
    a = [list(row)+[b] for row, b in zip(matrix, rhs)]
    for j in range(n):
        pivot = next((i for i in range(j, n) if a[i][j]), None)
        if pivot is None:
            return None
        a[j], a[pivot] = a[pivot], a[j]
        scale = a[j][j]
        a[j] = [t/scale for t in a[j]]
        for i in range(n):
            if i != j:
                scale = a[i][j]
                a[i] = [x-scale*y for x, y in zip(a[i], a[j])]
    return [row[-1] for row in a]


def vertices(bounds, rows, fixed=None):
    """Exhaust all full-rank active sets of a tiny bounded rational LP."""
    fixed = {} if fixed is None else fixed
    n = len(bounds)
    constraints = []
    for v, b in enumerate(bounds):
        row = [F(int(j == v)) for j in range(n)]
        constraints.append((row, b))
    for vs, b in rows:
        constraints.append(([F(int(j in vs)) for j in range(n)], b))
    for v, t in fixed.items():
        constraints.append(([F(int(j == v)) for j in range(n)], (t, t)))
    if n == 0:
        return [()] if all(contains(b, F(0)) for _, b in constraints) else []
    boundaries = [(row, t) for row, b in constraints for t in set(b)]
    found = set()
    for chosen in combinations(boundaries, n):
        point = linear_solve([a for a, _ in chosen], [b for _, b in chosen])
        if point is not None and all(
                contains(b, sum(a*t for a, t in zip(row, point)))
                for row, b in constraints):
            found.add(tuple(point))
    return sorted(found)


@dataclass
class Native:
    pools: int
    terminals: int
    edges: list
    flows: list
    flow_boxes: list
    concentrations: list  # attribute-major lists
    concentration_boxes: list
    masses: list          # evaluated incoming quality masses M, attribute-major
    terminal_ranges: list  # evaluated quality-mass ranges; None sides allowed
    affine_ok: bool = True
    value: F = F(0)
    cutoff: F = F(1)

    def compile(self):
        bounds, rows, targets = [], [], []
        ok = self.affine_ok and self.value <= self.cutoff
        ok = ok and all(contains(b, t) and b[0] >= 0
                        for b, t in zip(self.flow_boxes, self.flows))
        for k, ps in enumerate(self.concentrations):
            ok = ok and all(contains(b, t) for b, t in
                            zip(self.concentration_boxes[k], ps))
            bs = [fiber(ps[l], self.flows[e], self.concentration_boxes[k][l],
                        self.flow_boxes[e]) for e, (l, _) in enumerate(self.edges)]
            rs = []
            for l in range(self.pools):
                vs = [e for e, (pool, _) in enumerate(self.edges) if pool == l]
                rs.append((vs, (self.masses[k][l], self.masses[k][l])))
            for j in range(self.terminals):
                vs = [e for e, (_, terminal) in enumerate(self.edges) if terminal == j]
                lo, hi = self.terminal_ranges[k][j]
                implied = sum(bs[e][0] for e in vs), sum(bs[e][1] for e in vs)
                rs.append((vs, (implied[0] if lo is None else max(lo, implied[0]),
                                implied[1] if hi is None else min(hi, implied[1]))))
            bounds.append(bs)
            rows.append(rs)
            targets.append([ps[l]*self.flows[e] for e, (l, _) in enumerate(self.edges)])
        return ok, bounds, rows, targets

    def actions(self, targets):
        actions = {}
        for e in range(len(self.edges)):
            actions['f', e] = [{e: target[e]} for target in targets]
        for k in range(len(targets)):
            for l in range(self.pools):
                forced = [{} for _ in targets]
                forced[k] = {e: targets[k][e] for e, (pool, _) in enumerate(self.edges)
                             if pool == l}
                actions['p', k, l] = forced
        actions['affine',] = [{} for _ in targets]
        return actions


def flow_feasible(case, compiled, forced):
    ok, bounds, rows, _ = compiled
    if not ok:
        return False
    root = case.pools+case.terminals
    for k, bs in enumerate(bounds):
        arcs = [(root, l, *rows[k][l][1]) for l in range(case.pools)]
        for e, (l, j) in enumerate(case.edges):
            interval = bs[e]
            if e in forced[k]:
                interval = meet(interval, (forced[k][e], forced[k][e]))
            arcs.append((l, case.pools+j, *interval))
        arcs += [(case.pools+j, root, *rows[k][case.pools+j][1])
                 for j in range(case.terminals)]
        if not circulation(root+1, arcs):
            return False
    return True


def check_case(case, use_vertices=False):
    compiled = case.compile()
    ok, bounds, rows, targets = compiled
    forests = [Forest(bs, rs) for bs, rs in zip(bounds, rows)]
    base = ok and all(tree.feasible for tree in forests)
    assert base == flow_feasible(case, compiled, [{} for _ in bounds])
    baseline = [tree.reconstruct() for tree in forests] if base else None
    results = {}
    for action, forced in case.actions(targets).items():
        flag = base
        if base and action[0] == 'f':
            e = action[1]
            flag = all(contains(tree.full[e], targets[k][e])
                       for k, tree in enumerate(forests))
        elif base and action[0] == 'p':
            k, l = action[1:]
            flag = (sum(forced[k].values()) == case.masses[k][l] and
                    all(contains(forests[k].messages[e, forests[k].n+l], t)
                        for e, t in forced[k].items()))
        assert flag == flow_feasible(case, compiled, forced), (case, action)
        results[action] = flag
        if use_vertices:
            assert flag == (ok and all(vertices(bs, rs, fix)
                                       for bs, rs, fix in zip(bounds, rows, forced)))
        if flag:
            for k, tree in enumerate(forests):
                if not forced[k]:
                    tree.validate(baseline[k], {})
                else:
                    root = (action[1] if action[0] == 'f'
                            else tree.n+action[2])
                    tree.reconstruct(root, forced[k], baseline[k])
    if base and use_vertices:
        # Independent exhaustive LP vertices check every full interval endpoint.
        for tree in forests:
            points = vertices(tree.bounds, tree.rows)
            for e in range(tree.n):
                assert tree.full[e] == (min(p[e] for p in points), max(p[e] for p in points))
                for r in tree.adj[e]:
                    without_row = [row for j, row in enumerate(tree.rows)
                                   if j != r-tree.n]
                    cavity_points = vertices(tree.bounds, without_row)
                    assert tree.messages[e, r] == (min(p[e] for p in cavity_points),
                                                   max(p[e] for p in cavity_points))
    return results, forests


def noncomposition():
    case = Native(1, 2, [(0, 0), (0, 1)], [F(1, 2)]*2, [(F(0), F(1))]*2,
                  [[F(1, 2)]], [[(F(0), F(1))]], [[F(3, 4)]],
                  [[(None, None)]*2])
    assert F(1, 4)+F(3, 4) == sum(case.flows)  # actual feed mass
    flags, trees = check_case(case, True)
    assert flags['f', 0] and flags['f', 1] and not flags['p', 0, 0]
    assert trees[0].full == [(F(1, 4), F(1, 2))]*2
    assert not flow_feasible(case, case.compile(), [{0: F(1, 4), 1: F(1, 4)}])
    return case


def cyclic_boundary():
    case = Native(3, 4, [(0, j) for j in range(4)]+[(1, 0), (1, 1), (2, 2), (2, 3)],
                  [F(1)]*8, [(F(0), F(2))]*8,
                  [[F(1, 2), F(7, 10), F(3, 10)]], [[(F(0), F(1))]*3],
                  [[F(2), F(7, 5), F(3, 5)]], [[(F(1), F(1))]*4])
    comp = case.compile()
    _, bounds, rows, targets = comp
    for e, (l, _) in enumerate(case.edges):
        assert bounds[0][e] == [(F(0), F(1)), (F(2, 5), F(1)),
                                (F(0), F(3, 5))][l]
    baseline = list(map(F, [F(3, 10), F(3, 10), F(7, 10), F(7, 10),
                            F(7, 10), F(7, 10), F(3, 10), F(3, 10)]))
    assert all(contains(b, w) for b, w in zip(bounds[0], baseline))
    assert all(contains(b, sum(baseline[e] for e in es)) for es, b in rows[0])
    for action, forced in case.actions(targets).items():
        assert flow_feasible(case, comp, forced) == (action != ('p', 0, 0))
    assert sum(targets[0][:4]) == case.masses[0][0]
    # Pair equations give exact marginals independently of the flow routine.
    for e in range(4):
        interval = (F(0), F(3, 5)) if e < 2 else (F(2, 5), F(1))
        assert contains(interval, targets[0][e])
        for endpoint in interval:
            assert flow_feasible(case, comp, [{e: endpoint}])
        for outside in (interval[0]-F(1, 100), interval[1]+F(1, 100)):
            assert not flow_feasible(case, comp, [{e: outside}])
    try:
        Forest(bounds[0], rows[0])
    except ValueError as error:
        assert str(error) == 'cyclic incidence graph'
    else:
        raise AssertionError('cycle accepted as forest')
    for l, (a0, a1) in enumerate([(F(2), F(2)), (F(3, 5), F(7, 5)),
                                  (F(7, 5), F(3, 5))]):
        assert a1 == case.masses[0][l]
        assert a0+a1 == sum(case.flows[e] for e, (pool, _) in enumerate(case.edges)
                            if pool == l)


def random_case(rng, max_edges=7):
    pools, terminals = rng.randint(1, 4), rng.randint(1, 4)
    # Independent union-find builds a literal bipartite physical forest.
    parent = list(range(pools+terminals))
    def find(v):
        while parent[v] != v:
            v = parent[v]
        return v
    pairs = [(l, j) for l in range(pools) for j in range(terminals)]
    rng.shuffle(pairs)
    edges = []
    for l, j in pairs:
        a, b = find(l), find(pools+j)
        if a != b and len(edges) < max_edges and rng.randrange(4):
            parent[a] = b
            edges.append((l, j))
    attrs = rng.randint(1, 3)
    flows = [F(rng.randrange(5), 4) for _ in edges]
    fboxes = [(F(0), F(1)) if rng.randrange(4) else (f, f) for f in flows]
    ps, pboxes, masses, ranges = [], [], [], []
    for _ in range(attrs):
        p = [F(rng.randrange(-4, 5), 4) for _ in range(pools)]
        pb = [(F(-1), F(1)) if rng.randrange(4) else (s, s) for s in p]
        bs = [fiber(p[l], flows[e], pb[l], fboxes[e]) for e, (l, _) in enumerate(edges)]
        lift = [a+(b-a)*F(rng.randrange(5), 4) for a, b in bs]
        mass = [sum(lift[e] for e, (pool, _) in enumerate(edges) if pool == l)
                for l in range(pools)]
        if edges and rng.randrange(5) == 0:
            mass[rng.randrange(pools)] += F(1, 7)
        rs = []
        for j in range(terminals):
            total = sum(lift[e] for e, (_, terminal) in enumerate(edges) if terminal == j)
            lo, hi = total-F(rng.randrange(3), 4), total+F(rng.randrange(3), 4)
            mode = rng.randrange(5)
            rs.append((None if mode == 0 else lo, None if mode == 1 else hi))
        ps.append(p)
        pboxes.append(pb)
        masses.append(mass)
        ranges.append(rs)
    return Native(pools, terminals, edges, flows, fboxes, ps, pboxes, masses, ranges)


def boundary_checks(base):
    # Complete false-test handling, even for otherwise empty/affine labels.
    for field, value in [('affine_ok', False), ('cutoff', F(-1))]:
        kwargs = dict(vars(base))
        kwargs[field] = value
        flags, _ = check_case(Native(**kwargs))
        assert not any(flags.values())
    empty = Native(2, 2, [], [], [], [[F(0), F(-1)]],
                   [[(F(-1), F(1))]*2], [[F(0), F(0)]], [[(None, None)]*2])
    flags, _ = check_case(empty, True)
    assert all(flags.values())
    empty.masses[0][1] = F(1)
    assert not any(check_case(empty, True)[0].values())
    empty.masses[0][1] = F(0)
    empty.terminal_ranges[0][0] = F(1), F(2)
    assert not any(check_case(empty, True)[0].values())
    no_attrs = Native(1, 1, [(0, 0)], [F(0)], [(F(0), F(0))], [], [], [], [])
    assert all(check_case(no_attrs)[0].values())
    # A unary bound can exclude a graph target while leaving a feasible base.
    bs = [(F(3, 8), F(1, 2)), (F(0), F(1, 2))]
    rows = [([0, 1], (F(3, 4), F(3, 4)))]
    tree = Forest(bs, rows)
    assert tree.feasible and not contains(tree.full[0], F(1, 4))
    assert not vertices(bs, rows, {0: F(1, 4)})
    assert not Forest([(F(0), F(2))]*2,
                      [([0, 1], (F(1), F(0)))]).feasible
    assert not Forest([(F(1), F(0))], []).feasible
    assert Forest([], [([], (F(0), F(0)))]).feasible
    # Parallel physical arcs create a four-cycle after subdivision.
    try:
        Forest([(F(0), F(1))]*2,
               [([0, 1], (F(1), F(1))), ([0, 1], (F(1), F(1)))])
    except ValueError:
        pass
    else:
        raise AssertionError('parallel physical arcs silently simplified')


def shape_checks():
    records = []
    for degree in [1, 8, 64, 512]:
        tree = Forest([(F(-1), F(1))]*degree,
                      [(list(range(degree)), (F(0), F(0)))])
        assert tree.feasible
        tree.reconstruct()
        assert tree.work <= 20*(degree+1)
        records.append((degree, tree.work))
    n = 1200  # exceed customary recursive traversal depths
    deep = Forest([(F(0), F(1))]*n,
                  [([v, v+1], (F(1), F(1))) for v in range(n-1)])
    assert deep.feasible
    deep.reconstruct(n-1, {n-1: F(1, 3)})
    assert deep.work <= 20*(n+len(deep.rows))
    # Raw coefficient encoding/reading cannot be replaced by canceled size.
    for t in [1, 17, 129, 1025]:
        m = 2**t+1
        raw = [F(m), F(1-m)]+[F(0)]*t
        assert sum(raw) == 1 and len(raw) == t+2
        assert m.bit_length() > t
        assert F(1, 2**t).denominator.bit_length() == t+1
    return records


def main():
    base = noncomposition()
    cyclic_boundary()
    boundary_checks(base)
    rng = Random(20261026)
    feasible = failed = 0
    actions = 0
    for _ in range(320):
        case = random_case(rng)
        flags, _ = check_case(case)
        actions += len(flags)
        feasible += flags['affine',]
        failed += not flags['affine',]
    # Exhaustive active-set LP checks on smaller independent fixtures.
    for _ in range(24):
        case = random_case(rng, max_edges=3)
        flags, _ = check_case(case, True)
        actions += len(flags)
    records = shape_checks()
    print(f'PASS: 344 seeded native forest fixtures; {actions} singleton flags checked')
    print(f'PASS: first 320 fixtures: {feasible} feasible bases, {failed} infeasible bases')
    print('PASS: 24 tiny fixtures + tree example: LP vertices check flags, full/cavity intervals')
    print('PASS: tree noncomposition; cyclic true-marginal obstruction; exact reconstruction')
    print('PASS: empty/zero/unary/signed/missing/equality/range/cutoff/parallel/raw-bit boundaries')
    print(f'PASS: high-arity operand counts {records}; iterative depth {1200}')
    print('AUTHOR CHECKS ONLY: NS0--NS6 and all support/cost claims remain 0/2 reviews')


if __name__ == '__main__':
    main()
