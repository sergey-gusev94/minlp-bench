"""Numerical variants for crossing, portfolio, gas and nuclear benchmarks."""
import random
import re


def _crossings(data, rng):
    # C0 bounds the crossing cost from above. Each interaction costs either
    # x + y - 2xy or 1 - x - y + 2xy. NL moves the variable terms to the
    # other side of the inequality, leaving the constant on the right.
    head, rest = data.split(b"\nr\n")
    rhs, rest = rest.split(b"\nC0\n")
    expression, tail = rest.split(b"\nC1\n")
    rows = rhs.splitlines()
    terms = expression.splitlines()
    linear = {}
    pairs = []
    for i, token in enumerate(terms):
        if not token.startswith(b"n"):
            continue
        # Explicit products use a multiply (o2) for each variable.
        if terms[i - 2] == b"o2":
            sign = 1 if terms[i - 3] == b"o16" else -1
            pairs.append((i, sign, terms[i + 1], terms[i + 2]))
        else:
            linear[terms[i + 1]] = i

    # Double a sample of crossing penalties. Select only pairs for which
    # both linear coefficients are explicit and grow in absolute value.
    eligible = [(i, sign, x, y) for i, sign, x, y in pairs
                if all(v in linear and sign * int(terms[linear[v]][1:]) > 0 for v in (x, y))]
    constant = int(float(rows[0][2:]))
    for i, sign, x, y in rng.sample(eligible, len(eligible) // 2):
        terms[i] = b"n4"
        for j in (linear[x], linear[y]):
            terms[j] = f"n{int(terms[j][1:]) + sign}".encode()
        if sign == 1:
            constant += 1
    rows[0] = f"2 {constant}".encode()
    return b"\n".join([head, b"r", *rows, b"C0", *terms, b"C1", tail])


def _portfolio(data, rng):
    # Add independent asset-specific risk. A positive diagonal increment
    # preserves positive semidefiniteness and leaves all allocations feasible.
    def increase(match):
        value = float(match[1]) * rng.uniform(1.03, 1.15)
        return f"o2\nn{value:.15g}\no5\n".encode()

    result, count = re.subn(rb"o2\nn([^\n]+)\no5\n(?=v\d+\nn2\n)", increase, data)
    if count != 30:
        raise ValueError("unexpected portfolio risk matrix")
    return result


def _gas_prices(data, rng):
    # Keep prices tied within each supplier group, changing the spread.
    head, prices = data.split(b"\nG0 5\n")
    change = rng.choice((-1, 1)) * rng.randint(4, 16)
    prices = prices.replace(b" 2.28\n", f" {(228 + change) / 100:.2f}\n".encode())
    prices = prices.replace(b" 1.68\n", f" {(168 - change) / 100:.2f}\n".encode())
    return head + b"\nG0 5\n" + prices


def _velocity_caps(data, rng):
    head, rest = data.split(b"\nr\n")
    rhs, body = rest.split(b"\nC0\n")
    rows = rhs.splitlines()
    # Each pipe has one velocity row per endpoint, with a shared absolute
    # flow variable. Other constraints can also have a right hand side of 50.
    caps = {}
    for row, pipe in re.findall(rb"\nC(\d+)\no3\no2\no2\nn[^\n]+\no15\nv(\d+)\no54\n", data):
        if rows[int(row)] != b"1 50":
            raise ValueError("unexpected gas velocity limit")
        if pipe not in caps:
            caps[pipe] = f"1 {rng.uniform(51, 54):.15g}".encode()
        rows[int(row)] = caps[pipe]
    return b"\n".join([head, b"r", *rows, b"C0", body])


def _peaking_caps(data, rng):
    head, rest = data.split(b"\nr\n")
    rhs, body = rest.split(b"\nC0\n")
    rows = rhs.splitlines()
    # In these formulations the only fractional upper limits are the
    # peaking rows. Keep their common value across all nodes and periods.
    factor = rng.uniform(1.01, 1.06)
    for i, row in enumerate(rows):
        if row.startswith(b"1 ") and 0 < float(row[2:]) < 1:
            rows[i] = f"1 {float(row[2:]) * factor:.15g}".encode()
    return b"\n".join([head, b"r", *rows, b"C0", body])


def generate(name: str, data: bytes, rng: random.Random) -> tuple[bytes, str]:
    if name.startswith("edgecross"):
        return _crossings(data, rng), "crossing_weights"
    if name.startswith("smallinvDAXr"):
        return _portfolio(data, rng), "asset_variances"
    if name == "gastrans":
        return _gas_prices(data, rng), "gas_prices"
    if name.startswith("gastrans"):
        return _velocity_caps(data, rng), "gas_velocity_caps"
    if name.startswith("nuclear"):
        return _peaking_caps(data, rng), "peaking_caps"
    raise ValueError(f"unsupported instance {name}")
