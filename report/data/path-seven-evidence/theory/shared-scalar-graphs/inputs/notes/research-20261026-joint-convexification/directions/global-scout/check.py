"""Small exact-arithmetic checks of the square/reciprocal anchored-star note.

This is mathematical verification code, not a solver feature or integration.
Run from the repository root with Python's standard library only.
"""

from fractions import Fraction as Q
import json
from pathlib import Path
import random


def check(condition, message):
    if not condition:
        raise RuntimeError(message)


def call_law(a, b, m, qs, ws):
    """Deliberately small, independent all-intersections envelope construction."""
    lines = [(Q(0), Q(0)), (m, Q(1))]
    for q, w in zip(qs, ws):
        lines.extend([(w, q), (m - w, 1 - q)])
    knots = {a, b}
    for u, v in lines:
        for uu, vv in lines:
            if v != vv:
                r = (u - uu) / (v - vv)
                if a < r < b:
                    knots.add(r)
    knots = sorted(knots)
    pieces = []
    for lo, hi in zip(knots, knots[1:]):
        midpoint = (lo + hi) / 2
        u, v = max(lines, key=lambda line: line[0] - line[1] * midpoint)
        if pieces and pieces[-1][2:] == (u, v):
            pieces[-1] = (pieces[-1][0], hi, u, v)
        else:
            pieces.append((lo, hi, u, v))
    atoms = []
    previous_v = Q(1)
    for lo, hi, u, v in pieces:
        if previous_v > v:
            atoms.append((lo, previous_v - v))
        previous_v = v
    if previous_v:
        atoms.append((b, previous_v))
    check(sum(p for r, p in atoms) == 1, "least-law mass")
    check(sum(p * r for r, p in atoms) == m, "least-law mean")
    return atoms, pieces


def psi_a(x, z, a):
    if x <= z:
        return (2 * z + a) * x - z * z - 2 * a * z
    return x * x - a * z * z / x


def psi_b(x, z, b):
    if x <= z:
        return -x * x + b * z * z / x
    return (-2 * z - b) * x + z * z + 2 * b * z


def slack(family, z, a, b, v, t, atoms):
    if family == "A":
        return v - a * z * z * t - sum(p * psi_a(r, z, a) for r, p in atoms)
    return -v + b * z * z * t - sum(p * psi_b(r, z, b) for r, p in atoms)


def coefficients(family, z, a, b, v, t, atoms):
    low = [(r, p) for r, p in atoms if r <= z]
    high = [(r, p) for r, p in atoms if r > z]
    p_low = sum((p for r, p in low), Q(0))
    p_high = sum((p for r, p in high), Q(0))
    m_low = sum((p * r for r, p in low), Q(0))
    m_high = sum((p * r for r, p in high), Q(0))
    v_low = sum((p * r * r for r, p in low), Q(0))
    v_high = sum((p * r * r for r, p in high), Q(0))
    t_low = sum((p / r for r, p in low), Q(0))
    t_high = sum((p / r for r, p in high), Q(0))
    if family == "A":
        return v - a * m_low - v_high, 2 * (a * p_low - m_low), p_low + a * t_high - a * t
    return -v + v_low + b * m_high, 2 * (m_high - b * p_high), b * t - b * t_low - p_high


def minimum_slack(family, a, b, v, t, atoms):
    knots = sorted({a, b, *(r for r, p in atoms)})
    candidates = set(knots)
    for lo, hi in zip(knots, knots[1:]):
        c0, c1, c2 = coefficients(family, (lo + hi) / 2, a, b, v, t, atoms)
        midpoint = (lo + hi) / 2
        check(c0 + c1 * midpoint + c2 * midpoint**2 == slack(family, midpoint, a, b, v, t, atoms), "quadratic identity")
        if c2 > 0:
            stationary = -c1 / (2 * c2)
            if lo < stationary < hi:
                candidates.add(stationary)
    winner = min(candidates, key=lambda z: slack(family, z, a, b, v, t, atoms))
    value = slack(family, winner, a, b, v, t, atoms)
    for i in range(41):
        z = a + (b - a) * Q(i, 40)
        check(value <= slack(family, z, a, b, v, t, atoms), "minimum beats exact grid")
    return value, winner


def integral_rhs(family, z, a, b, m, pieces):
    """Evaluate the frozen-line integral, independently of atom formulas."""
    if family == "A":
        out = (2 * z + a) * m - z * z - 2 * a * z
        left, right, c0, c1 = z, b, Q(2), -2 * a * z * z
    else:
        f_a = -a * a + b * z * z / a
        d_a = -2 * a - b * z * z / (a * a)
        out = f_a + d_a * (m - a)
        left, right, c0, c1 = a, z, Q(-2), 2 * b * z * z
    for lo, hi, u, vv in pieces:
        lo, hi = max(lo, left), min(hi, right)
        if lo < hi:
            ordinary = u * (hi - lo) - vv * (hi * hi - lo * lo) / 2
            inverse = u * (1 / (lo * lo) - 1 / (hi * hi)) / 2 - vv * (1 / lo - 1 / hi)
            out += c0 * ordinary + c1 * inverse
    return out


def spread(family, z, a, b, atoms):
    output = []
    for r, p in atoms:
        if family == "A" and r < z:
            output.extend([(a, p * (z - r) / (z - a)), (z, p * (r - a) / (z - a))])
        elif family == "B" and r > z:
            output.extend([(z, p * (b - r) / (b - z)), (b, p * (r - z) / (b - z))])
        else:
            output.append((r, p))
    return [(r, p) for r, p in output if p]


def run():
    a, b = Q(1), Q(3)
    pointwise = 0
    for iz in range(21):
        z = a + (b - a) * Q(iz, 20)
        for ix in range(21):
            x = a + (b - a) * Q(ix, 20)
            phi_a = x * x - a * z * z / x
            ell_a = (2 * z + a) * x - z * z - 2 * a * z
            phi_b = -x * x + b * z * z / x
            ell_b = (-2 * z - b) * x + z * z + 2 * b * z
            check(phi_a - ell_a == (x - z)**2 * (x - a) / x, "A factorization")
            check(phi_b - ell_b == (b - x) * (x - z)**2 / x, "B factorization")
            check(phi_a >= psi_a(x, z, a), "A underestimation")
            check(phi_b >= psi_b(x, z, b), "B underestimation")
            pointwise += 1

    rng = random.Random(20261026)
    random_mixtures = 0
    integral_checks = 0
    spread_checks = 0
    for trial in range(80):
        n = trial % 5
        source = []
        raw_weights = [rng.randint(1, 9) for _ in range(4)]
        weight_sum = sum(raw_weights)
        for weight in raw_weights:
            x = a + (b - a) * Q(rng.randint(0, 12), 12)
            ys = [Q(rng.randint(0, 6), 6) for _ in range(n)]
            source.append((Q(weight, weight_sum), x, ys))
        m = sum(p * x for p, x, ys in source)
        v = sum(p * x * x for p, x, ys in source)
        t = sum(p / x for p, x, ys in source)
        qs = [sum(p * ys[j] for p, x, ys in source) for j in range(n)]
        ws = [sum(p * x * ys[j] for p, x, ys in source) for j in range(n)]
        atoms, pieces = call_law(a, b, m, qs, ws)
        for family in ["A", "B"]:
            value, winner = minimum_slack(family, a, b, v, t, atoms)
            check(value >= 0, "feasible mixture rejected")
            for z in [a, winner, (a + b) / 2, b]:
                expected = sum(p * (psi_a(r, z, a) if family == "A" else psi_b(r, z, b)) for r, p in atoms)
                check(expected == integral_rhs(family, z, a, b, m, pieces), "call integral equals atom sum")
                integral_checks += 1
                expanded = spread(family, z, a, b, atoms)
                check(sum(p for r, p in expanded) == 1, "spread mass")
                check(sum(p * r for r, p in expanded) == m, "spread mean")
                phi = lambda x: x*x-a*z*z/x if family == "A" else -x*x+b*z*z/x
                check(sum(p * phi(r) for r, p in expanded) == expected, "support minimum construction")
                for s in {a, b, *(r for r, p in atoms), *(r for r, p in expanded)}:
                    check(sum(p * max(0, r-s) for r, p in expanded) >= sum(p * max(0, r-s) for r, p in atoms), "convex-order spread")
                spread_checks += 1
        random_mixtures += 1

    # Each regression passes every atom/end parameter but fails at a rational
    # stationary point strictly inside a parameter interval.
    stationary_atoms = [(Q(2), Q(1))]
    for family, vv, tt, expected_z, expected_value in [
        ("A", Q(22, 5), Q(3, 5), Q(5, 2), Q(-1, 10)),
        ("B", Q(239, 50), Q(3, 5), Q(5, 4), Q(-3, 100)),
    ]:
        for endpoint in [a, Q(2), b]:
            check(slack(family, endpoint, a, b, vv, tt, stationary_atoms) >= 0, "stationary regression endpoint")
        value, winner = minimum_slack(family, a, b, vv, tt, stationary_atoms)
        check((winner, value) == (expected_z, expected_value), "strict interior stationary witness")

    m, q, w, v, t, z = Q(2), Q(1, 2), Q(5, 4), Q(43, 10), Q(13, 23), Q(23, 10)
    atoms, pieces = call_law(a, b, m, [q], [w])
    check(atoms == [(Q(3, 2), Q(1, 2)), (Q(5, 2), Q(1, 2))], "witness least law")
    v_low = sum(p*r*r for r, p in atoms)
    t_low = sum(p/r for r, p in atoms)
    check(v_low <= v <= (a+b)*m-a*b, "separate square hull")
    check(t_low <= t <= (a+b-m)/(a*b), "separate reciprocal hull")
    scalar_atoms = [(a, Q(3, 13)), (z, Q(10, 13))]
    check(sum(p*r for r, p in scalar_atoms) == m, "scalar pair mean")
    check(sum(p*r*r for r, p in scalar_atoms) == v, "scalar pair square")
    check(sum(p/r for r, p in scalar_atoms) == t, "scalar pair reciprocal")
    lhs = v-a*z*z*t
    rhs = sum(p*psi_a(r, z, a) for r, p in atoms)
    check(lhs == Q(131, 100), "witness lhs")
    check(rhs == Q(661, 500), "witness rhs")
    check(rhs-lhs == Q(3, 250), "witness violation")
    affine_rhs = lambda mm, qq, ww: Q(28, 5)*mm + Q(154, 625)*ww - Q(74, 125)*qq - Q(989, 100)
    check(affine_rhs(m, q, w) == rhs, "explicit witness cut contact")
    for ix in range(41):
        x = a+(b-a)*Q(ix, 40)
        for iy in range(11):
            y = Q(iy, 10)
            check(x*x-a*z*z/x >= affine_rhs(x, y, x*y), "explicit cut valid on grid")

    return {
        "status": "passed",
        "arithmetic": "fractions.Fraction throughout; no numerical optimizer",
        "pointwise_envelope_pairs": pointwise,
        "feasible_rational_mixtures": random_mixtures,
        "atom_integral_comparisons": integral_checks,
        "explicit_support_minimum_spreads": spread_checks,
        "strict_interior_stationary_regressions": 2,
        "strict_witness_violation": "3/250",
        "witness": {"a":"1", "b":"3", "m":"2", "q":"1/2", "w":"5/4", "v":"43/10", "t":"13/23", "z":"23/10"},
        "scope": "Targeted corroboration of written proofs; no CI, solver implementation, benchmark, or novelty certification."
    }


if __name__ == "__main__":
    result = run()
    output = Path(__file__).with_name("check-results.json")
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
