"""Arithmetic regressions for the design; these do not exercise native solvers.

Run with python3 report/topics/low-dimension-engine/checks.py.
"""
from decimal import Decimal, localcontext
from fractions import Fraction
import json
import math


def dec(value):
    value = Fraction(value)
    return Decimal(value.numerator) / Decimal(value.denominator)


def radial_checks():
    a = Fraction(float('2.23606797749979'))
    b = Fraction(float('1.66666666666667'))
    discrepancy = a * a - 3 * b
    assert discrepancy < 0 and discrepancy != 0
    with localcontext() as ctx:
        ctx.prec = 80
        ad, bd = dec(a), dec(b)
        C, D = ad * dec(discrepancy), ad * ad * bd
        limit = 2 * bd - ad * ad
        lipschitz = (abs(limit) + bd * Decimal(-1).exp()) / 2
        p = Decimal('-1e-6')
        samples = []
        for exponent in (30, 40, 50):
            s = Decimal(10) ** -exponent
            r = s.sqrt()
            q = s - p
            P = (limit - ad * bd * r) * (-ad * r).exp()
            Kss = (C + D * r) * (-ad * r).exp() / (4 * r)
            perturbed_hessian = P + 4 * q * Kss
            exact_hessian = P + 4 * s * Kss
            assert abs(exact_hessian - limit) < Decimal('1e-10')
            assert abs(P / 2) <= lipschitz

            def kernel(t):
                z = t.sqrt()
                return (1 + ad * z + bd * t) * (-ad * z).exp()

            assert abs(kernel(s) - kernel(q)) <= lipschitz * abs(p)
            samples.append(float(perturbed_hessian))
        assert abs(samples[-1]) > 10000
        assert abs(samples[-1]) > 1000 * abs(samples[-2])
        # A literal linear coefficient mismatch uses a value reserve, not AD.
        mismatch = Decimal(2) ** -45
        reserve = abs(mismatch) * Decimal(-1).exp() / ad
        for r in (Decimal(0), Decimal('0.1'), 1 / ad, Decimal(3)):
            assert abs(mismatch * r * (-ad * r).exp()) <= reserve * (1 + Decimal('1e-70'))
    return {'stored_a2_minus_3b': str(discrepancy),
            'perturbed_hessians': samples}


def carrier_and_presolve_checks():
    tol = Fraction(float('1e-6'))
    # A carrier has a feasible slack ray, not a one-to-one decoder.
    x, tight, slack = Fraction(0), Fraction(0), Fraction(1)
    assert tight >= x * x and slack >= x * x and tight != slack
    leaking = -Fraction(1, 2**21)
    assert 0 < x * x - leaking < tol
    assert leaking < tight
    # A hypograph with negative coefficient becomes a positive epigraph.
    gamma, graph = Fraction(-2), Fraction(3, 4)
    for z in (graph, graph - 1):
        t, h = -z, -graph
        assert t >= h and gamma * z == abs(gamma) * t
        assert gamma * z >= gamma * graph

    # Gcd normalization doubles the original residual allowance.
    x, y = Fraction(3, 2**22), Fraction(0)
    transformed = x + 2 * y
    original = 2 * x + 4 * y
    assert abs(transformed) < tol < abs(original)
    assert original == 2 * transformed
    assert abs(original) <= 2 * tol

    # Aggregate y=z+v, then divide the remaining row by its gcd.
    z, v = Fraction(1), Fraction(0)
    y = z + v
    x = -2 + Fraction(3, 2**22)
    transformed = x + 2 * z + 2 * v
    assert abs(transformed) < tol < abs(2 * x + 4 * y)
    assert 2 * x + 4 * y == 2 * transformed
    # Actual floating reconstruction can also need an additive reserve.
    z, v, x = Fraction(1), Fraction(1, 2**53), Fraction(-2)
    y = Fraction(float(z) + float(v))
    reconstruction_error = y - z - v
    assert reconstruction_error == -Fraction(1, 2**53)
    transformed = x + 2 * z + 2 * v
    assert 2 * x + 4 * y == 2 * transformed + 4 * reconstruction_error

    # Simple exact-bound witness: literal Rosenbrock is a sum of squares.
    x, y, carrier = Fraction(1), Fraction(1), Fraction(0)
    objective = 100 * (y - x * x)**2 + (1 - x)**2
    assert objective == carrier == 0
    return {'gcd_map_factor': 2, 'aggregation_error': str(reconstruction_error),
            'rbrock_exact_witness': [1, 1, 0]}


def log_and_link_checks():
    # The quotient z must be enclosed even when its nearest float is smaller.
    for numerator in range(9, 17):
        m = Fraction(numerator, 8)
        z = (m - 1) / (m + 1)
        nearest = float(z)
        if Fraction(nearest) < z:
            break
    else:
        raise AssertionError('no downward-rounded quotient fixture')
    lo = max(Fraction(0), Fraction(math.nextafter(nearest, -math.inf)))
    hi = min(Fraction(1, 3), Fraction(math.nextafter(nearest, math.inf)))
    assert lo <= z <= hi < 1
    degree = 20

    def partial(t):
        return 2 * sum((t**(2*j + 1) / (2*j + 1) for j in range(degree + 1)), Fraction(0))

    tail = 2 * hi**(2*degree + 3) / ((2*degree + 3) * (1 - hi*hi))
    lower, upper = partial(lo), partial(hi) + tail
    with localcontext() as ctx:
        ctx.prec = 80
        answer = dec(m).ln()
        assert dec(lower) <= answer <= dec(upper)

    # Ranged linking 1<=x<=2 becomes x<=2 and -x<=-1.
    # For f=-x, multiplier (1,0) gives m=0 and bound -2-eta.
    eta = Fraction(1, 10**6)
    lower = -2 - eta
    for x in (1 - eta, Fraction(3, 2), 2 + eta):
        assert x <= 2 + eta and -x <= -1 + eta
        assert lower <= -x
    # An arbitrary pruning threshold gives only a lower bound, not an upper.
    threshold, exact_minimum = Fraction(1), Fraction(2)
    assert threshold <= exact_minimum
    assert not exact_minimum <= threshold
    return {'log_quotient': str(z), 'ranged_link_lower': str(lower)}


if __name__ == '__main__':
    print(json.dumps({'radial': radial_checks(),
                      'carrier_and_presolve': carrier_and_presolve_checks(),
                      'log_and_link': log_and_link_checks()}, indent=2))
