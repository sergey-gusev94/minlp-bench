"""New cost data on the original feasible sets, with one draw per formulation pair.

Both families use independent uniform points in the unit square. In SQUFL the
quadratic shipping price is 50 times distance and opening fees are uniform
integers from 1 to 100 (adapted from Günlük and Linderoth, §5.1.1). In SSSD
the assignment price is 600 times demand times distance. The common congestion
price remains 100 times the largest assignment price. The factor 600 gives
the same order of magnitude as the original travel costs. Station capacities,
mode prices and demands are unchanged.

SQUFL source: https://jlinderoth.github.io/papers/Gunluk-Linderoth-09-TR.pdf#page=13
"""
import math
import random
import re


def _distances(rows, columns, rng):
    sites = [(rng.random(), rng.random()) for _ in range(rows + columns)]
    return [math.sqrt((x - u) * (x - u) + (y - v) * (y - v))
            for x, y in sites[:rows] for u, v in sites[rows:]]


def _squfl(body, gradient, facilities, customers, perspective, rng):
    # Both NL files list arcs in facility-major order. The quadratic form
    # puts their costs in O0, with zero entries in G0 for the nonlinear flows.
    shipping = [50 * d for d in _distances(facilities, customers, rng)]
    if perspective:
        gradient[:len(shipping)] = shipping
    else:
        def price(match):
            i = int(match[1])
            return f"o2\no2\nn{shipping[i]:.15g}\nv{i}\nv{i}\n".encode()

        body, count = re.subn(rb"o2\no2\nn[^\n]+\nv(\d+)\nv\1\n", price, body)
        if count != len(shipping):
            raise ValueError("unexpected SQUFL quadratic objective")
    gradient[-facilities:] = [rng.randint(1, 100) for _ in range(facilities)]
    return body


def _sssd(body, gradient, customers, stations, perspective, rng):
    # All stations see the same demands. In the first load row the three
    # capacity coefficients precede the customer coefficients.
    load = body.split(f"\nJ{3 * stations} ".encode())[1].splitlines()
    demand = [float(line.split()[1]) for line in load[4:4 + customers]]
    distances = _distances(customers, stations, rng)
    charges = [600 * demand[i // stations] * d for i, d in enumerate(distances)]
    gradient[:stations] = [100 * max(charges)] * stations
    # In the perspective form the three mode selectors per station precede
    # the assignments. In the original form they follow the assignments.
    start = 4 * stations if perspective else stations
    gradient[start:start + len(charges)] = charges


def generate(name: str, data: bytes, rng: random.Random) -> bytes:
    """Call with an identically seeded random stream for both members of a pair."""
    body, tail = data.split(b"\nG0 ")
    count, *entries = tail.splitlines()
    indices, values = zip(*(line.split() for line in entries))
    gradient = list(map(float, values))
    perspective = name.endswith("persp")
    size = name.removesuffix("persp")
    if name.startswith("squfl"):
        facilities, customers = map(int, size[5:].split("-"))
        body = _squfl(body, gradient, facilities, customers, perspective, rng)
    else:
        customers, stations = map(int, size[4:].split("-"))
        _sssd(body, gradient, customers, stations, perspective, rng)
    rows = [i + b" " + format(value, ".15g").encode()
            for i, value in zip(indices, gradient, strict=True)]
    return body + b"\nG0 " + b"\n".join([count, *rows]) + b"\n"
