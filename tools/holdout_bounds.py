"""Independent enclosures of the exact decimal NL minima. See holdout/audit.md."""

import re
from collections import Counter
from decimal import Decimal as D
from decimal import Inexact, localcontext
from fractions import Fraction as F
from functools import cache, lru_cache
from itertools import pairwise, product
from math import isqrt

EX7 = "ex7_3_5"
FIXED = "hybriddynamic_fixedcc"
VARIABLE = "hybriddynamic_varcc"
RADAR = {"radar-2000-10-a-6_lat_7": 2000, "radar-3000-10-a-8_lat_7": 3000}
EMFL = {f"emfl{m:03d}_{k}_{k}": (m, k * k) for m in (50, 100) for k in (3, 5)}
SOURCES = {EX7, FIXED, VARIABLE, *RADAR, *EMFL}
MAX_WIDTH = F("1e-11")


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def bounds(source, name, data, original):
    """Check the entire NL against the pinned parent except for the named price slots."""
    require(source in SOURCES, "unsupported model")
    nl = data.decode("ascii").split("\n")
    parent = original.decode("ascii").split("\n")
    require(len(nl) == len(parent) and nl[0] == f"g3 0 1 0\t# problem {name}", "unexpected NL header or length")
    nl[0] = parent[0]

    def extract(i, prefix):
        require(nl[i].startswith(prefix) and parent[i].startswith(prefix), "unexpected coefficient position")
        value = nl[i][len(prefix) :]
        require(re.fullmatch(r"-?(?:\d+\.?\d*|\.\d+)(?:[eE][+-]?\d{1,2})?", value), "invalid NL number")
        nl[i] = parent[i]
        return F(value)

    if source == EX7:
        values = [-extract(parent.index(f"J{i} 2") + 2, "10 ") for i in range(11, 15)]
    elif source in (FIXED, VARIABLE):
        start = parent.index("O0 0")
        # Ten five-token weighted squares followed by the penalty multiplier.
        offsets = range(9, 60, 5) if source == FIXED else [59]
        values = [extract(start + i, "n") for i in offsets]
    else:
        start = next(i for i, line in enumerate(parent) if line.startswith("G0 "))
        count = int(parent[start].split()[1])
        prices = {}
        for i in range(start + 1, start + count + 1):
            column, _ = parent[i].split()
            prices[int(column)] = extract(i, column + " ")
        require(len(prices) == count and min(prices.values()) > 0, "expected distinct columns and positive prices")
    require(nl == parent, "model differs from the pinned template outside price slots")

    if source == EX7:
        p, p2, q, q2 = values
        require(p == p2 > 0 and q == q2 > 0 and F(".175") * q <= F(".2") * p, "unsupported epigraph weights")
        exclude_roots()
        return (F(".175") / p,) * 2
    if source in (FIXED, VARIABLE):
        require(values[-1] >= 900, "penalty too small")
        return fixed_steps(values[:-1]) if source == FIXED else variable_steps()
    if source in RADAR:
        n = RADAR[source]
        start = nl.index("C0")
        a = [F(nl[start + 15 * i + 4][1:]) for i in range(n)]
        return radar(Counter((prices[4 * n + i], prices[3 * n + i] * a[i]) for i in range(n)))

    m, n = EMFL[source]
    start = nl.index("r") + 1 + (m + n) * n
    anchors = [tuple(-F(nl[start + 2 * n * i + k].split()[1]) for k in range(2)) for i in range(m)]
    # Negative indices refer to anchors, nonnegative indices to free sites.
    edges = [(col // n - m, col % n, w) for col, w in prices.items()]
    return facilities(anchors, n, edges)


@cache
def exclude_roots():
    """Exclude any improvement for the fixed ex7 equations over the full supported price range."""

    # With t=z², the auxiliary equalities give v3,...,v9 below. All coefficients
    # are nonnegative, so each side of each equation increases in x,y,t.
    @lru_cache(maxsize=8192)
    def aux(x, y):
        a, b, c, d = x * x, x * y, x * x * y, x * x * y * y
        return (
            D("5.72") * c + D("1.13") * a + D(".425") * x,
            D("6.93") * c + D(".0911") * x + D(".00422"),
            D("1.45") * c + D(".168") * b + D(".000338"),
            D("1.56") * d + D(".00084") * c + D(".0135") * b + D(".0000135"),
            D(".125") * d + D(".0000168") * c + D(".000539") * b + D("2.7e-7"),
            D(".005") * d + D(".0000108") * b,
            D(".0001") * d,
        )

    def sides(x, y, t):
        a, b, c, d, e, f, g = aux(x, y)
        return (
            a * t + e * t**3,
            c * t**2 + g * t**4 + D("4.53") * x * x,
            b * t + f * t**3,
            d * t**2 + x * (D(".364") + D("5.28") * x),
        )

    def exclude(low, high, depth=0):
        left1, right1, left2, right2 = sides(*low)
        max_left1, max_right1, max_left2, max_right2 = sides(*high)
        if left1 > max_right1 or right1 > max_left1 or left2 > max_right2 or right2 > max_left2:
            return
        require(depth < 90, "could not exclude a common root")
        i = (2, 0, 1)[depth % 3]
        mid = (low[i] + high[i]) / 2
        exclude(low, (*high[:i], mid, *high[i + 1 :]), depth + 1)
        exclude((*low[:i], mid, *low[i + 1 :]), high, depth + 1)

    with localcontext() as context:
        context.prec = 320
        context.traps[Inexact] = True
        # For 0 < x <= X the second equation forces 85 < t/x < 131.
        # Substitution in the first equation divided by x² gives LHS > RHS.
        X, Y = D(".0001"), D(".4")
        _, b, c, d, _, f, _ = aux(X, Y)
        require(
            85 * (b + 10000 * f) < D(".364")
            and 131 * (aux(0, 0)[1] - 100 * d) > D(".364") + D("5.28") * X
            and D(".425") * 85 > c * 131**2 + D(".0001") * Y**2 * (131 * X) ** 4 + D("4.53"),
            "could not exclude roots near x=0",
        )
        for x, xhi in pairwise([X, D(".001"), D(".01"), D(".1"), D(".35")]):
            for t, thi in pairwise(map(D, [0, ".1", 1, 10, 100])):
                exclude((x, 0, t), (xhi, Y, thi))


TAU = F("1.66666666666667")


def fixed_steps(weights):
    h = F(1, 5)
    x = [-2 + h * (i + 2 * min(i, 3)) for i in range(1, 11)]
    cost = (x[-1] - TAU) ** 2 + sum(w * y * y for w, y in zip(weights, x))
    # Tangent in q at (2,2,2,0,...,0). The penalty controls deviations
    # except at the fourth step, where the tangent cannot decrease.
    g = [2 * h * (x[-1] - TAU + sum(weights[k] * x[k] for k in range(i, 10))) for i in range(10)]
    require(
        min(weights) > 0 and cost < 2 and max(map(abs, g)) < 1 and g[3] >= 0,
        "fixed-step tangent does not certify the witness",
    )
    return cost, cost


def suffix_hessian_minors(widths):
    """Leading minors in the free elapsed times with the final time fixed."""
    prev, det, s = 0, 1, 0
    for width in widths:
        t = s + width
        # (t - s)t² gives diagonal 6t - 2s and off-diagonal -2t.
        prev, det = det, (6 * t - 2 * s) * det - 4 * t * t * prev
        yield det
        s = t


def variable_steps():
    lo, hi, total = F(".16"), F(".24"), F(4, 3)
    # Four steps before crossing give this lower bound. For three steps
    # both prefix derivatives are negative throughout the enclosing box.
    four = (
        lo * sum((3 * lo * i) ** 2 for i in range(1, 4)) + total**3 / 3 + lo * total**2 / 2 + lo**3 + (total - TAU) ** 2
    )
    m = F(2, 3) - 2 * hi
    require(
        lo <= m <= hi and (2 - 3 * m) * (2 - 9 * m) < 6 * m * (2 - 6 * hi) and 2 - 12 * m < 0,
        "prefix monotonicity check failed",
    )
    prefix = hi * ((2 - 3 * hi) ** 2 + (2 - 6 * hi) ** 2)
    # Positive leading minors of the suffix Hessian at every box vertex
    # imply positive definiteness throughout (the Hessian is affine).
    for vertex in product((lo, hi), repeat=6):
        require(all(det > 0 for det in suffix_hessian_minors(vertex)), "suffix convexity check failed")

    # Trial suffix times. Only feasibility and the exact tangent matter.
    times = [
        0,
        hi,
        F(".4792160198663932967363043708177"),
        F(".6774365590620966642547075617144"),
        F(".8529267093779131292695962938476"),
        total - 2 * lo,
        total - lo,
        total,
    ]
    h = [b - a for a, b in pairwise(times)]
    require(all(lo <= d <= hi for d in h), "infeasible suffix")
    upper = prefix + (total - TAU) ** 2 + sum(d * t * t for d, t in zip(h, times[1:]))
    g = [times[i + 1] ** 2 + 2 * sum(h[k] * times[k + 1] for k in range(i, 7)) for i in range(7)]
    lower = upper + sum(min((v - d) * (z - g[2]) for v in (lo, hi)) for d, z in zip(h, g))
    require(upper < min(2, four), "could not exclude a four-step prefix")
    return lower, upper


def radar(groups):
    # The cone is a*x² <= y*b, with 0 <= x <= b binary-controlled.
    # For an active sensor the least cost is f+q*x². Rank groups by
    # the squared minimum unit cost on 0 < x <= 1.
    def rate_squared(group):
        f, q = group
        return (f + q) ** 2 if f >= q else 4 * f * q

    require(all(f > 0 and q > 0 for f, q in groups), "nonpositive sensor cost")
    best = min(groups, key=rate_squared)
    f, q = best
    # Among k identical active sensors, equal shares attain the minimum.
    cost = min(k * f + q / k for k in range(1, groups[best] + 1))
    # All sensors cost at least s*x. Activating even one outside the
    # best group must pay enough extra to rule out any cheaper mixture.
    s = f + q if f >= q else F(isqrt(int(4 * f * q * 10**24)), 10**12)
    for f, q in groups:
        if (f, q) != best:
            x = min(1, s / (2 * q))
            require(s + f + q * x * x - s * x >= cost, "could not exclude mixed sensor groups")
    return cost, cost


def facilities(anchors, n, edges):
    """Generate trial sites and slopes by ADMM. Only the rational certificate is trusted."""
    require(all(0 <= x <= 1 for point in anchors for x in point), "anchor outside unit square")
    points = [complex(*p) for p in anchors]
    # The pair graph is complete. The normal matrix for the site update
    # is diag(n + anchor counts) minus the all-ones matrix.
    pairs = {(i, j) for i, j, _ in edges if i >= 0}
    require(pairs == {(i, j) for i in range(n) for j in range(i + 1, n)}, "unexpected site graph")
    diag = [n] * n
    fixed = [0j] * n
    for i, j, _ in edges:
        if i < 0:
            diag[j] += 1
            fixed[j] += points[i]
    denom = 1 - sum(1 / d for d in diag)
    rho = 4
    radii = [float(w) / rho for _, _, w in edges]
    dual = [0j] * len(edges)
    offset = dual.copy()
    for step in range(1, 10001):
        rhs = fixed.copy()
        for (i, j, _), z, u in zip(edges, offset, dual):
            rhs[j] += z - u
            if i >= 0:
                rhs[i] -= z - u
        total = sum(y / d for y, d in zip(rhs, diag)) / denom
        sites = [(y + total) / d for y, d in zip(rhs, diag)]
        x = sites + points
        for k, (i, j, _) in enumerate(edges):
            y = dual[k] + x[j] - x[i]
            dual[k] = y * (radii[k] / abs(y)) if abs(y) > radii[k] else y
            offset[k] = y - dual[k]
        if step % 500 == 0:
            lower, upper = distance_certificate(anchors, edges, sites, [rho * u for u in dual])
            if upper - lower <= MAX_WIDTH:
                return lower, upper
    raise ValueError("facility location certificate too wide")


def distance_certificate(anchors, edges, sites, slopes):
    # On this integer grid the anchors and prices are exact. All squared
    # length tests and dot products below are in units of 1/scale².
    scale = 10**18

    def scaled(x):
        v = scale * x
        require(v == int(v), "coefficient outside distance certificate grid")
        return int(v)

    coords = [(int(p.real * scale), int(p.imag * scale)) for p in sites]
    require(all(x >= 0 for p in coords for x in p), "negative facility coordinate")
    coords += [(scaled(x), scaled(y)) for x, y in anchors]
    grad = [[0, 0] for _ in sites]
    lower = upper = 0
    for (i, j, weight), slope in zip(edges, slopes, strict=True):
        w = scaled(weight)
        a, b = int(slope.real * scale), int(slope.imag * scale)
        if a * a + b * b > w * w:
            length = isqrt(a * a + b * b) + 1
            a, b = int(F(a * w, length)), int(F(b * w, length))
        require(a * a + b * b <= w * w, "invalid distance support")
        for k, v in enumerate((a, b)):
            grad[j][k] += v
            if i < 0:
                lower -= coords[i][k] * v
            else:
                grad[i][k] -= v
        d2 = sum((x - y) ** 2 for x, y in zip(coords[i], coords[j]))
        upper += w * (isqrt(d2) + 1)

    # Projecting all sites to the anchor square never increases a distance.
    # Minimize the sum of affine supports over that square, residuals included.
    lower += scale * sum(min(0, v) for pair in grad for v in pair)
    return F(lower, scale**2), F(upper, scale**2)
