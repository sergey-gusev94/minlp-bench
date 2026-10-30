"""Independent, small exact falsification checks; no external imports or solver.

The reduced side actually splits rational polygons by arrangement lines.
The reference side enumerates faces in the original variables. Neither side
imports or executes author/other-review code. Finite agreement proves no theorem.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations, product
from random import Random


def solve(a, b):
    """Return a unique rational solution, or None for a singular system."""
    n = len(b)
    a = [list(map(F, row)) + [F(v)] for row, v in zip(a, b)]
    for j in range(n):
        k = next((k for k in range(j, n) if a[k][j]), None)
        if k is None:
            return None
        a[j], a[k] = a[k], a[j]
        pivot = a[j][j]
        a[j] = [v / pivot for v in a[j]]
        for k in range(n):
            if k != j:
                t = a[k][j]
                a[k] = [v - t * u for v, u in zip(a[k], a[j])]
    return tuple(row[-1] for row in a)


@dataclass
class Model:
    w: tuple
    d: tuple
    e: tuple
    f: tuple
    beta: F = F(1)
    gamma: F = F(1)
    lo: F = F(0)
    hi: F = F(1)
    a0: F = F(0)
    a1: F = F(0)
    a2: F = F(0)

    def __post_init__(self):
        for name in ('w', 'd', 'e', 'f'):
            setattr(self, name, tuple(map(F, getattr(self, name))))
        for name in ('beta', 'gamma', 'lo', 'hi', 'a0', 'a1', 'a2'):
            setattr(self, name, F(getattr(self, name)))
        assert len(self.w) == len(self.d) == len(self.e) == len(self.f)
        assert self.w and all(w > 0 for w in self.w) and self.lo <= self.hi

    def eval(self, z):
        y, *x = z
        return self.a0 + self.a1*y + self.a2*y*y + sum(
            d*t*t + (e*y+f)*t for d, e, f, t in zip(self.d, self.e, self.f, x))

    def interval(self):
        lo, hi = self.lo, self.hi
        total = sum(self.w)
        if not self.gamma:
            return (lo, hi) if 0 <= self.beta <= total else None
        ends = sorted((-self.beta/self.gamma, (total-self.beta)/self.gamma))
        lo, hi = max(lo, ends[0]), min(hi, ends[1])
        return (lo, hi) if lo <= hi else None

    def feasible(self, z):
        y, *x = z
        return (self.lo <= y <= self.hi and all(0 <= u <= 1 for u in x)
                and sum(w*u for w, u in zip(self.w, x)) == self.beta+self.gamma*y)


def original_faces(m):
    """Global stationarity enumeration in the original n+1 coordinates."""
    size = len(m.w)+1
    q = [[F(0) for _ in range(size)] for _ in range(size)]
    q[0][0] = m.a2
    for i, (d, e) in enumerate(zip(m.d, m.e), 1):
        q[i][i] = d
        q[0][i] = q[i][0] = e/2
    linear = (m.a1,) + m.f
    row = (-m.gamma,) + m.w
    bounds = ((m.lo, m.hi),) + ((F(0), F(1)),)*(size-1)
    best = None
    for face in product((-1, 0, 1), repeat=size):
        free = [i for i, state in enumerate(face) if state == -1]
        fixed = [i for i, state in enumerate(face) if state != -1]
        z = [F(0)]*size
        for i in fixed:
            z[i] = bounds[i][face[i]]
        rhs = m.beta - sum(row[i]*z[i] for i in fixed)
        has_row = any(row[i] for i in free)
        if not has_row and rhs:
            continue
        if free:
            a = [[2*q[i][j] for j in free] for i in free]
            b = [-linear[i]-2*sum(q[i][j]*z[j] for j in fixed) for i in free]
            if has_row:
                a = [r + [row[i]] for r, i in zip(a, free)]
                a.append([row[i] for i in free] + [F(0)])
                b.append(rhs)
            value = solve(a, b)
            if value is None:
                continue
            for i, v in zip(free, value):
                z[i] = v
        if m.feasible(z):
            item = (m.eval(z), tuple(z))
            if best is None or item[0] < best[0]:
                best = item
    return best


def affine(a, u):
    return a[0] + a[1]*u[0] + a[2]*u[1]


def distinct(points):
    return list(dict.fromkeys(points))


def clip(poly, line):
    """Intersect a convex polygon/segment/point with line(u)>=0."""
    if not poly:
        return []
    out = []
    for a, b in zip(poly, poly[1:]+poly[:1]):
        fa, fb = affine(line, a), affine(line, b)
        if fa >= 0:
            out.append(a)
        if fa*fb < 0:
            t = fa/(fa-fb)
            out.append(tuple(a[i]+t*(b[i]-a[i]) for i in range(2)))
    return distinct(out)


def cross(a, b, c):
    return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])


def polygon_min(poly, fun):
    """Use values to reconstruct a planar quadratic; test edges and interior."""
    if not poly:
        return None
    origin = (F(0), F(0))
    c = fun(origin)
    posx, negx = fun((F(1), F(0))), fun((F(-1), F(0)))
    posy, negy = fun((F(0), F(1))), fun((F(0), F(-1)))
    lx, ly = (posx-negx)/2, (posy-negy)/2
    xx, yy = (posx+negx)/2-c, (posy+negy)/2-c
    xy = fun((F(1), F(1)))-c-lx-ly-xx-yy
    candidates = list(poly)
    for a, b in zip(poly, poly[1:]+poly[:1]):
        mid = tuple((s+t)/2 for s, t in zip(a, b))
        f0, f1, fm = fun(a), fun(b), fun(mid)
        curvature = 2*(f0+f1-2*fm)
        slope = f1-f0-curvature
        if curvature:
            t = -slope/(2*curvature)
            if 0 <= t <= 1:
                candidates.append(tuple(s+t*(v-s) for s, v in zip(a, b)))
    area = sum(a[0]*b[1]-a[1]*b[0] for a, b in zip(poly, poly[1:]+poly[:1]))
    if area:
        stationary = solve([[2*xx, xy], [xy, 2*yy]], [-lx, -ly])
        if stationary is not None and all(
                cross(a, b, stationary)*area >= 0 for a, b in zip(poly, poly[1:]+poly[:1])):
            candidates.append(stationary)
    u = min(candidates, key=fun)
    return fun(u), u


def reduced(m):
    interval = m.interval()
    if interval is None:
        return None, (0, 0)
    lo, hi = interval
    positive = [i for i, d in enumerate(m.d) if d > 0]
    nonpositive = [i for i, d in enumerate(m.d) if d <= 0]
    types = [tuple(i for i in nonpositive if m.w[i] == w)
             for w in sorted({m.w[i] for i in nonpositive})]
    big = 1+max(((max(abs(m.e[i]*lo+m.f[i]), abs(m.e[i]*hi+m.f[i]))+2*m.d[i])/m.w[i]
                 for i in positive), default=F(0))
    cells = [distinct([(lo, -big), (hi, -big), (hi, big), (lo, big)])]
    lines = []
    for i in positive:
        lines += [(m.f[i], m.e[i], m.w[i]), (m.f[i]+2*m.d[i], m.e[i], m.w[i])]
    ordering = set()
    for group in types:
        for i, j in combinations(group, 2):
            if m.e[i] != m.e[j]:
                ordering.add(-(m.d[i]+m.f[i]-m.d[j]-m.f[j])/(m.e[i]-m.e[j]))
    lines += [(-r, F(1), F(0)) for r in sorted(ordering)]
    for line in lines:
        new = []
        for cell in cells:
            values = [affine(line, u) for u in cell]
            if min(values) < 0 < max(values):
                new += [clip(cell, line), clip(cell, tuple(-v for v in line))]
            else:
                new.append(cell)
        cells = new
    p, k = len(positive), len(ordering)
    assert len(cells) <= 1+2*p+k+(2*p)*(2*p-1)//2+2*p*k
    best, feasible_polygons = None, 0
    for cell in cells:
        mid = tuple(sum(u[j] for u in cell)/len(cell) for j in range(2))
        forms = {}
        for i in positive:
            raw = (-m.f[i]/(2*m.d[i]), -m.e[i]/(2*m.d[i]), -m.w[i]/(2*m.d[i]))
            v = affine(raw, mid)
            forms[i] = (F(0), F(0), F(0)) if v <= 0 else ((F(1), F(0), F(0)) if v >= 1 else raw)
        exceptions = nonpositive or [None]
        for j in exceptions:
            orders = [sorted((i for i in group if i != j),
                             key=lambda i: (m.d[i]+m.e[i]*mid[0]+m.f[i], i)) for group in types]
            for counts in product(*(range(len(order)+1) for order in orders)):
                selected = {i for order, count in zip(orders, counts) for i in order[:count]}
                residual = [m.beta-sum(m.w[i] for i in selected), m.gamma, F(0)]
                for i, form in forms.items():
                    residual = [v-m.w[i]*u for v, u in zip(residual, form)]
                if j is None:
                    poly = clip(clip(cell, tuple(residual)), tuple(-v for v in residual))
                    exceptional = None
                else:
                    exceptional = tuple(v/m.w[j] for v in residual)
                    poly = clip(clip(cell, exceptional), (1-exceptional[0], -exceptional[1], -exceptional[2]))
                if not poly:
                    continue
                feasible_polygons += 1

                def lift(u):
                    x = [F(i in selected) for i in range(len(m.w))]
                    for i, form in forms.items():
                        x[i] = affine(form, u)
                    if j is not None:
                        x[j] = affine(exceptional, u)
                    return (u[0], *x)

                optimum = polygon_min(poly, lambda u: m.eval(lift(u)))
                value, where = optimum
                point = lift(where)
                assert m.feasible(point), (m, point)
                assert value == m.eval(point)
                if best is None or value < best[0]:
                    best = value, point
    upper = len(cells)
    if nonpositive:
        upper *= len(nonpositive)
        for group in types:
            upper *= len(group)+1
    assert feasible_polygons <= upper
    return best, (len(cells), feasible_polygons)


def cases():
    base = dict(w=(1, 1), d=(-1, -1), e=(0, 0), f=(0, 0))
    out = [Model(**base, beta=F(1, 2), gamma=0),
           Model(**base, beta=-1, gamma=0),
           Model(**base, beta=2, gamma=1),
           Model(**base, beta=0, gamma=-1),
           Model(**base, beta=1, gamma=0, lo=-2, hi=-2),
           Model(**base, beta=1, gamma=-3, lo=-2, hi=2)]
    out += [Model((1,), (0,), (0,), (0,), beta=0, gamma=0),
            Model((1,), (1,), (0,), (0,), beta=1, gamma=0),
            Model((1, 2, 3), (0, 0, 0), (1, -1, 0), (0, 0, 0), beta=2, gamma=0, lo=0, hi=0),
            Model((1, 1, 1), (1, 1, 1), (0, 0, 0), (0, 0, 0), beta=F(3, 2), gamma=0),
            Model((1, 1), (1, 1), (0, 0), (0, -4), beta=1, gamma=0),
            Model((F(1, 7), F(11, 3), F(2, 5), F(2, 5)),
                  (F(1, 2**53), F(1, 2**47), -1, 0), (1, -2, 1, -1), (0, 1, 0, 2),
                  beta=F(1, 2), gamma=F(1, 3), lo=-1, hi=1),
            Model((1, 1, 2), (-1, 0, 1), (1, -1, 0), (0, -1, 0), beta=1, gamma=0, lo=F(1, 2), hi=F(1, 2)),
            Model((1, 1), (-1, -1), (0, 0), (1, 1), beta=1, gamma=0),
            Model((1, 1, 1), (-1, -1, 1), (0, 0, 0), (1, 1, 0), beta=2, gamma=0)]
    rng = Random(2026102609)
    for j in range(40):
        n = 1+j % 5
        w = tuple(rng.choice((F(2, 3), F(7, 5), F(1), F(11, 4))) for _ in range(n))
        d = tuple(F(rng.randint(-2, 2)) for _ in range(n))
        e = tuple(F(rng.randint(-3, 3), rng.randint(1, 3)) for _ in range(n))
        f = tuple(F(rng.randint(-3, 3), rng.randint(1, 3)) for _ in range(n))
        lo = F(rng.randint(-2, 0))
        hi = F(rng.randint(0, 2))
        out.append(Model(w, d, e, f, beta=F(rng.randint(-2, 7), 2), gamma=F(rng.randint(-2, 2)),
                         lo=lo, hi=hi, a0=1, a1=rng.randint(-2, 2), a2=rng.randint(-2, 2)))
    return out


def support_checks():
    empty = singleton = maxcells = maxpolys = maxbits = 0
    test_cases = cases()
    for index, m in enumerate(test_cases):
        a = original_faces(m)
        b, stats = reduced(m)
        assert (a is None) == (b is None), (index, a, b)
        if a is None:
            empty += 1
        else:
            assert a[0] == b[0], (index, m, a, b)
            assert m.feasible(a[1]) and m.feasible(b[1])
            maxbits = max(maxbits, *(max(v.numerator.bit_length(), v.denominator.bit_length()) for v in (b[0], *b[1])))
        interval = m.interval()
        singleton += interval is not None and interval[0] == interval[1]
        maxcells, maxpolys = max(maxcells, stats[0]), max(maxpolys, stats[1])
    # Direct polygon boundary, singular, and lower-dimensional contracts.
    square = [(F(0), F(0)), (F(1), F(0)), (F(1), F(1)), (F(0), F(1))]
    tests = [(square, lambda u: (u[0]-F(1, 3))**2, F(0)),
             (square, lambda u: (u[0]-u[1])**2, F(0)),
             (square, lambda u: -(u[0]-F(1, 2))**2, -F(1, 4)),
             (square, lambda u: (u[0]-F(1, 3))**2+(u[1]-F(2, 5))**2, F(0)),
             (square[:2], lambda u: (u[0]-F(2, 7))**2+1, F(1)),
             (square[:1], lambda u: F(5), F(5)),
             (square, lambda u: F(2), F(2))]
    for poly, fun, expected in tests:
        assert polygon_min(poly, fun)[0] == expected
    assert polygon_min([], lambda u: F(0)) is None
    print(f'{len(test_cases)} exact arrangement/original-face comparisons passed; empty={empty}, singleton-J={singleton}, max cells={maxcells}, max feasible polygons={maxpolys}, max result bits={maxbits}.')
    print('8 direct polygon checks passed: empty, point, segment, interior, singular, flat and concave cases.')


def witness(stronger):
    mean = [F(1, 2)] + ([F(3, 8)] + [F(25, 56)]*7 if stronger else [F(7, 16)]*8)
    matrix = [[u*v for v in mean] for u in mean]
    start, scale, count = (2, F(2, 49), 7) if stronger else (1, F(9, 256), 8)
    for i in range(start, 9):
        for j in range(start, 9):
            matrix[i][j] += scale*(count*(i == j)-1)
    # Check defining entries independently of the Gram-based construction.
    assert matrix[0][0] == F(1, 4)
    assert matrix[start][start] == (F(199, 448) if stronger else F(7, 16))
    assert matrix[start][start+1] == (F(71, 448) if stronger else F(5, 32))
    if stronger:
        assert matrix[1][1] == F(9, 64) and matrix[0][1] == F(3, 16)
        assert matrix[0][2] == F(25, 112) and matrix[1][2] == F(75, 448)
    cov = [[matrix[i][j]-mean[i]*mean[j] for j in range(9)] for i in range(9)]
    gram = [[F(0) for _ in range(9)] for _ in range(9)]
    for i, j in combinations(range(start, 9), 2):
        gram[i][i] += scale
        gram[j][j] += scale
        gram[i][j] -= scale
        gram[j][i] -= scale
    assert cov == gram
    a = (-F(1),) + (F(1),)*8
    assert sum(u*v for u, v in zip(a, mean)) == 3
    for i in range(9):
        assert sum(matrix[i][j]*a[j] for j in range(9)) == 3*mean[i]
    slacks = []
    for i, j in product(range(9), repeat=2):
        for bi, bj in product((0, 1), repeat=2):
            # Literal z_i if b=0, 1-z_i if b=1.
            si, sj = 1-2*bi, 1-2*bj
            value = bi*bj+bi*sj*mean[j]+bj*si*mean[i]+si*sj*matrix[i][j]
            assert value >= 0
            slacks.append(value)
    projected = 0
    for size in (1, 2, 3):
        for indices in combinations(range(9), size):
            active = [i for i in indices if i >= start]
            extended = active + [i for i in range(start, 9) if i not in active][:3-len(active)]
            radius = F(199, 200) if stronger else F(1)
            mass = ([F(37207, 277207), F(35625, 277207), F(44375, 277207)]
                    if stronger else [F(5, 32), F(1, 8), F(5, 32)])
            law = []
            for bits in product((0, 1), repeat=3):
                weight = mass[sum(bits)] if sum(bits) <= 2 else F(0)
                z = [mean[i] for i in indices]
                for pos, i in enumerate(indices):
                    if i in active:
                        z[pos] = radius*bits[extended.index(i)]
                law.append((weight, z))
            assert sum(weight for weight, z in law) == 1
            for r, i in enumerate(indices):
                assert sum(weight*z[r] for weight, z in law) == mean[i]
                for s, j in enumerate(indices):
                    assert sum(weight*z[r]*z[s] for weight, z in law) == matrix[i][j]
            for weight, z in law:
                assert weight >= 0 and all(0 <= v <= 1 for v in z)
                # Construct an extension of every projected atom to the full domain.
                assignment = dict(zip(indices, z))
                y = assignment.get(0, F(0))
                remaining = [i for i in range(1, 9) if i not in assignment]
                residual = 3+y-sum(v for i, v in assignment.items() if i)
                assert 0 <= residual <= len(remaining)
                full = [y]+[assignment.get(i, residual/len(remaining)) for i in range(1, 9)]
                assert sum(full[1:]) == 3+full[0]
            projected += 1
    budget = 3+matrix[0][0]-sum(matrix[i][i] for i in range(1, 9))
    sharp = (F(401, 128)-F(7, 16)*mean[0]+F(13, 8)*matrix[0][0]
             -F(1, 2)*matrix[1][1]-sum(matrix[i][i] for i in range(2, 9))
             -F(1, 2)*matrix[0][1]-F(1, 8)*mean[1])
    assert budget == (0 if stronger else -F(1, 4))
    assert sharp == (0 if stronger else -F(1, 8))
    print(f'Witness stronger={stronger}: exact PSD Gram identity, 324 ordered literal products, 10 budget equations, {projected} projected laws with atom extensions passed; minimum literal slack={min(slacks)}, budget slack={budget}, sharp value={sharp}, sharp support slack={sharp-F(1,160)}.')


def sharp_support():
    expected = [(F(9, 160), F(7, 20)), (F(1, 160), F(9, 20)), (F(25, 160), F(3, 4))]
    for branch, pair in enumerate(expected):
        def fun(u):
            y = u[0]
            x = (F(0), y, F(1))[branch]
            return ((x-y/2-F(1, 8))**2+(y-F(1, 2))**2)/2
        value, where = polygon_min([(F(0), F(0)), (F(1), F(0))], fun)
        assert (value, where[0]) == pair
    model = Model((1,)*8, (-F(1, 2),)+(-F(1),)*7, (-F(1, 2),)+(F(0),)*7,
                  (-F(1, 8),)+(F(0),)*7, beta=3, gamma=1, a0=F(401, 128), a1=-F(7, 16), a2=F(13, 8))
    value, stats = reduced(model)
    assert value[0] == F(1, 160) and model.feasible(value[1])
    print(f'Sharpened support: three exact branch minima={expected}; independent arrangement minimum={value[0]}, cells={stats[0]}, feasible polygons={stats[1]}.')


if __name__ == '__main__':
    support_checks()
    witness(False)
    witness(True)
    sharp_support()
