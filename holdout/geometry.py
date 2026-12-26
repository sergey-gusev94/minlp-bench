"""Packing, determinant and single-row facility layout variants."""
import random
import re
from itertools import combinations


def _packing(data, rng):
    """Add a right-wall clearance. The enlarged width cap preserves feasibility."""
    lines = data.splitlines()
    bounds = lines.index(b"b") + 1
    rhs = lines.index(b"r") + 1
    # C0 is minus the product of the container dimensions.
    dims = [int(s[1:]) for s in lines[lines.index(b"C0"):lines.index(b"C1")]
            if s.startswith(b"v")]
    width = dims[0]
    limit = float(lines[bounds + width].split()[-1])
    ellipsoids = len(dims) == 3
    clearance = rng.randint(3, 10) / 100
    # Circle rows are x - W <= -radius. Vertices keep their own wall rows.
    # Ellipsoids have separate extreme-point bounds x_max - W <= 0.
    count = 0
    entry = f"{width} -1".encode()
    for i, line in enumerate(lines):
        if not line.startswith(b"J"):
            continue
        row, size = map(int, line[1:].split())
        if entry not in lines[i + 1:i + 1 + size]:
            continue
        if ellipsoids and lines[rhs + row] == b"1 0":
            # Each ellipsoid reserves its own fraction of the width.
            fraction = rng.uniform(0.01, clearance)
            j = lines.index(entry, i + 1, i + 1 + size)
            lines[j] = f"{width} {fraction - 1:.15g}".encode()
            count += 1
        if not ellipsoids and lines[rhs + row].startswith(b"1 -"):
            bound = float(lines[rhs + row].split()[1]) - clearance
            lines[rhs + row] = f"1 {bound:.15g}".encode()
            count += 1
    if not count:
        raise ValueError("missing wall rows")

    def set_limit(col, value):
        head, _ = lines[bounds + col].rsplit(b" ", 1)
        lines[bounds + col] = head + f" {value:.15g}".encode()

    new_limit = limit / (1 - clearance) if ellipsoids else limit + clearance
    set_limit(width, new_limit)
    if not ellipsoids:
        area = new_limit * float(lines[bounds + dims[1]].split()[-1])
        set_limit(width + 2, area)
        set_limit(int(lines[-1].split()[0]), area)  # unused area
    method = "ellipsoid_clearance" if ellipsoids else "circle_clearance"
    return b"\n".join(lines) + b"\n", method


def _determinant(n, data, rng):
    # Weight individual matrix entries in every permutation that uses them.
    # A random transversal keeps each row and column partly unweighted.
    for row, col in enumerate(rng.sample(range(n), n)):
        var = f"v{row * n + col}\n".encode()
        weight = rng.choice((0.75, 0.875, 1.125, 1.25))
        data = data.replace(var, f"o2\nn{weight}\n".encode() + var)
    return data


def _minors(data, rng):
    # Each adjacent pair bounds the two signs of one minor by the same
    # multiple of the epigraph variable. Its nonnegativity row stays intact.
    var = data.split(b"\nG0 1\n")[1].split()[0]
    pattern = rb"(?m)^" + var + rb" -1$"
    count = len(re.findall(pattern, data))
    if count not in (30, 40):
        raise ValueError("unexpected number of minor bounds")
    weights = rng.sample(range(102, 123), count // 2)
    factors = (f" -{weight / 100}".encode() for weight in weights for _ in range(2))
    return re.sub(pattern, lambda _: var + next(factors), data)


_QUADRATIC = re.compile(rb"(o16\n)?o2\no2\nn([^\n]+)\nv(\d+)\nv(\d+)\n")
_LINEAR = re.compile(rb"o2\nn([^\n]+)\nv(\d+)\n(?!v)")


def _layout(n, data, rng):
    """Resample pair flows and re-expand their weighted center distances."""
    prefix, expr = data.split(b"\nC0\n")
    expr, tail = expr.split(b"C1\n")
    pairs = list(combinations(range(n), 2))
    if b"\nJ1 3\n0 -1\n1 1\n2 1\n" in tail:
        # The second NL ordering starts with the first transitivity triangle.
        pairs = ([(0, 2), (1, 2), (0, 1)] +
                 [(i, j) for j in range(3, n) for i in (0, 1)] +
                 list(combinations(range(2, n), 2)))

    # For endpoints i,j and intervening facility k the quadratic coefficient
    # has magnitude 2 * flow[i,j] * width[k]. Each adjacent linear coefficient
    # includes minus half the signed quadratic coefficient.
    flows = {}
    for m in _QUADRATIC.finditer(expr):
        v, w = int(m[3]), int(m[4])
        a, b = set(pairs[v]), set(pairs[w])
        k, = a & b
        group = flows.setdefault(tuple(sorted(a ^ b)), {})
        group[k] = (v, w, int(float(m[2])) // 2, m.span(2))

    linear = {int(m[2]): m for m in _LINEAR.finditer(expr)}
    # The first positive flow gives relative widths for all other facilities.
    # Keep its two endpoints out of the draw. Preserve implicit +/-1 terms
    # and terms that vanished during the original expansion.
    widths = {k: term[2] for k, term in next(iter(flows.values())).items()}
    # Track hundredths exactly so cancellations cannot introduce near-zero terms.
    values = {v: 100 * int(float(m[1])) for v, m in linear.items()}
    changes = {}
    offset = 0
    for (i, j), terms in flows.items():
        if i not in widths or j not in widths:
            continue
        factor = rng.choice((-1, 1)) * rng.randint(5, 15)
        updated = {}
        for k, (v, w, cost, _) in terms.items():
            delta = cost * factor * (1 if i < k < j else -1)
            if (v not in values or w not in values or
                    values[v] * (values[v] + delta) <= 0 or
                    values[w] * (values[w] + delta) <= 0):
                break
            updated[v] = values[v] + delta
            updated[w] = values[w] + delta
        else:
            values.update(updated)
            for k, (_, _, cost, span) in terms.items():
                changes[span] = 2 * cost * (100 + factor) / 100
                if i < k < j:
                    offset += 2 * factor * cost
            anchor = next(k for k in terms if k in widths)
            endpoints = terms[anchor][2] * (widths[i] + widths[j]) // widths[anchor]
            offset += factor * endpoints

    if not changes:
        raise ValueError("no adjustable layout flows")
    for v, m in linear.items():
        if values[v] / 100 != float(m[1]):
            changes[m.span(1)] = values[v] / 100
    # Keep any original rounding offset in the cost at the identity ordering.
    head, rhs = prefix.split(b"\nr\n2 ")
    base, rest = rhs.split(b"\n", 1)
    out = [head, f"\nr\n2 {float(base) + offset / 200:.15g}\n".encode(), rest, b"\nC0\n"]
    pos = 0
    for (start, end), value in sorted(changes.items()):
        out.extend((expr[pos:start], f"{value:.15g}".encode()))
        pos = end
    return b"".join(out) + expr[pos:] + b"C1\n" + tail


def generate(name: str, data: bytes, rng: random.Random) -> tuple[bytes, str]:
    if name.startswith("kall_"):
        return _packing(data, rng)
    if name.startswith("pointpack"):
        n = int(name[9:])
        lines = data.splitlines()
        y = lines.index(b"b") + 1 + n
        height = rng.randint(105, 125) / 100
        lines[y:y + n] = [f"0 0 {height}".encode()] * n
        return b"\n".join(lines) + b"\n", "point_rectangle"
    if name.startswith("orth_"):
        return _minors(data, rng), "weighted_minors"
    if name.startswith("hadamard_"):
        return _determinant(int(name[9:]), data, rng), "weighted_determinant"
    if name.startswith("faclay"):
        return _layout(int(name[6:].rstrip("h")), data, rng), "layout_flow"
    raise ValueError(name)
