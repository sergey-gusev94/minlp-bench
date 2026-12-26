"""Weighted autocorrelation and tournament variants of the original polynomials.

For binary sequences, add selected squared lag correlations to the stored
energy. Group each (window, lag) pair with its mirror, then sample half
the groups, rounding down. Subtract the value at the all-zero sequence
from each new square to keep the original constant. This preserves reversal
and odd/even flip symmetries.

For tournaments, double the signed cut weights of a random greedy matching
of edges with both linear terms present. At each endpoint the linear
coefficient changes by one, keeping its sign since its magnitude was at
least two. The interaction graph and the symmetry under flipping every
variable are unchanged, including for the continuous columns of size 14.
"""
import random
import re
from collections import Counter
from itertools import combinations


def _autocorrelation(name, rng):
    n, width = map(int, re.findall(r"\d+", name))
    # The corrected model stores the last sequence position in column 1.
    column = [0, *range(2, n), 1] if name.endswith("fix") else range(n)
    last = n - width
    groups = [(start, lag) for start in range(last // 2 + 1) for lag in range(1, width - 1)]
    spins = Counter()
    for start, lag in rng.sample(groups, len(groups) // 2):
        for left in {start, last - start}:
            # Each cross product occurs twice. Repeated spins square to one.
            for i, j in combinations(range(left, left + width - lag), 2):
                positions = {i, i + lag} ^ {j, j + lag}
                spins[tuple(sorted(column[p] for p in positions))] += 2

    # Expand products of (1 - 2*x), omitting the constant.
    delta = Counter()
    for term, weight in spins.items():
        for degree in range(1, len(term) + 1):
            for subset in combinations(term, degree):
                delta[subset] += (-2) ** degree * weight
    return delta


def _tournament(coefficients, rng):
    edges = [term for term in coefficients if len(term) == 2]
    rng.shuffle(edges)
    delta = {}
    for i, j in edges:
        if (i,) in coefficients and (j,) in coefficients and (i,) not in delta and (j,) not in delta:
            # Each signed cut contributes +/- (2*x_i*x_j - x_i - x_j).
            delta[i, j] = coefficients[i, j]
            delta[(i,)] = delta[(j,)] = -coefficients[i, j] // 2
    return delta


# These two families encode C0 as a sum of optionally negated products.
# Retain the exact multiplication order, signs and variable references.
_TERM = re.compile(rb'(o16\n)?(?:o2\n)+n([^\n]+)\n((?:v\d+\n)+)')


def generate(name: str, data: bytes, rng: random.Random) -> bytes:
    coefficients = {}
    spans = {}
    for match in _TERM.finditer(data):
        negative, scalar, variables = match.groups()
        term = tuple(sorted(map(int, variables.replace(b"v", b"").split())))
        coefficients[term] = (-1 if negative else 1) * int(float(scalar))
        spans[term] = (*match.span(2), bool(negative))

    delta = (_autocorrelation(name, rng) if name.startswith("autocorr_")
             else _tournament(coefficients, rng))
    if delta.keys() - coefficients.keys():
        raise ValueError(f'{name}: new monomial')
    pieces = []
    pos = 0
    for term, (start, end, negated) in spans.items():
        if term in delta:
            old = coefficients[term]
            new = old + delta[term]
            if old * new <= 0:
                raise ValueError(f'{name}: coefficient changed sign')
            pieces.extend((data[pos:start], str(-new if negated else new).encode()))
            pos = end
    return b''.join(pieces) + data[pos:]
