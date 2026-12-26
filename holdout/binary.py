"""Same-structure scenarios for the pinned little-endian binary NL models.

Only selected eight-byte numbers change. Most are prices or measurements in
the objective. Some models encode costs in a constraint. Preserve repeated
prices, paired measurement series and the positive weights on risk terms.
The one-sided shocks below ease return or risk requirements. They need not
change the optimal decisions. These are synthetic scenarios, not forecasts.
"""
import random
import struct

from .objectives import reprice


def _number(data, pos):
    return struct.unpack_from('<d', data, pos)[0]


def _write(data, pos, value):
    struct.pack_into('<d', data, pos, value)


def _row(data, start, row):
    """Offsets of doubles in a sparse J row, after its tag and two integers."""
    pos = start
    for i in range(row + 1):
        tag, index, size = struct.unpack_from('<cii', data, pos)
        if tag != b'J' or index != i:
            raise ValueError('unexpected binary Jacobian')
        pos += 9 + 12 * size
    return range(pos - 12 * size + 4, pos, 12)


def _literals(data, start, end):
    """Read prefix tokens in the selected C/O records, skipping payload bytes.

    Yield the offset of each double and the preceding two operator codes.
    A variable, number or record boundary resets the operator sequence.
    """
    prev = before = None
    pos = start
    while pos < end:
        tag = data[pos:pos+1]
        op = None
        if tag == b'o':
            op = struct.unpack_from('<i', data, pos + 1)[0]
            pos += 9 if op == 54 else 5  # sum lists have an extra count
        elif tag == b'n':
            yield pos + 1, prev, before
            pos += 9
        elif tag in (b'C', b'v'):
            pos += 5
        elif tag == b'O':
            pos += 9
        else:
            raise ValueError('unexpected binary NL token')
        before, prev = prev, op
    if pos != end:
        raise ValueError('truncated binary expression')


def _portfolio(name, data, rng, jacobian, gradient, rows):
    # Nonnegative holdings. Increase each return by up to 10% of its
    # absolute value. For gross returns the shock applies to the excess
    # over cash. Keep both appearances of each shortfall return identical.
    amounts = _row(data, jacobian, rows - 1)
    if name.startswith('portfol_shortfall'):
        for i, pos in enumerate(amounts[1:]):
            old = _number(data, pos)
            new = old + abs(old - 1) * rng.uniform(0, .1)
            _write(data, pos, new)
            _write(data, gradient + i * 12, -new)
    else:
        # Robust models start the return equation with risk and value.
        if name.startswith('portfol_robust'):
            amounts = amounts[2:]
        for pos in amounts:
            old = _number(data, pos)
            _write(data, pos, old + abs(old) * rng.uniform(0, .1))
    return 'portfolio_returns'


def _expressions(name, data, rng, start, end):
    if name == 'milinfract':
        # Only edit the numerator. The objective is a ratio of two sums.
        end = data.rindex(b'o' + struct.pack('<i', 54), start, end)
    numbers = _literals(data, start, end)

    if name == 'johnall':
        # The same historical returns occur in successive 12-month products
        # and in both the objective and constraints. Keep every copy equal.
        returns = {}
        for pos, op, _ in numbers:
            if op == 2:
                old = _number(data, pos)
                if old not in returns:
                    returns[old] = old + abs(old) * rng.uniform(0, .1)
                _write(data, pos, returns[old])
        return 'portfolio_returns'

    if name == 'arki0018':
        # x log(a + b x). Vary each log scale, keeping a/b fixed so that
        # the domain is unchanged. This adds a distinct marginal cost to x.
        for pos, _, _ in numbers:
            other, _, _ = next(numbers)
            factor = rng.uniform(.9, 1.1)
            for offset in (pos, other):
                _write(data, offset, _number(data, offset) * factor)
        return 'log_scales'

    for pos, op, before in numbers:
        if name.startswith(('du-opt', 'gasoil')):
            # The first term of each residual sum is the observation.
            # In gasoil, leave the initial condition and grid weights alone.
            change = op == 54
        elif name == 'densitymod':
            change = op == 1  # target - abs(x)
        elif name == 'ex8_1_2':
            change = op == 3  # fraction numerators, never exponents
        elif name in ('arki0019', 'arki0020', 'arki0021'):
            change = op == 2 and data.startswith(b'o' + struct.pack('<i', 43), pos + 8)
        elif name in ('color_lab2_4x0', 'parabol_p'):
            # Select c*x, excluding c*x*y and c*x^2.
            change = op == 2 and before != 2 and data[pos+8:pos+9] == b'v'
        else:
            # Generator costs, compressor mode prices, train energy prices
            # and the explicit coefficients in the fractional numerator.
            change = op == 2
        if change:
            _write(data, pos, _number(data, pos) * rng.uniform(.9, 1.1))
    if name.startswith(('du-opt', 'gasoil', 'densitymod')):
        return 'observation_targets'
    return 'objective_coefficients'


def generate(name: str, data: bytes, rng: random.Random) -> tuple[bytes, str]:
    """Change numerical data without rewriting the NL header or records."""
    header = data[:1024].split(b'\n', 10)
    variables, rows = map(int, header[1].split()[:2])
    nj, ng = map(int, header[7].split()[:2])
    # The pinned files end with k, one J per row and a single G0. Sparse
    # entries are an int32 index and a float64 value. Never scan the sparse
    # arrays for byte patterns that may accidentally look like NL tags.
    g = len(data) - 9 - 12 * ng
    j = g - 9 * rows - 12 * nj
    k = j - 5 - 4 * (variables - 1)
    if (struct.unpack_from('<cii', data, g) != (b'G', 0, ng)
            or struct.unpack_from('<ci', data, k) != (b'k', variables - 1)):
        raise ValueError(f'unexpected binary NL layout for {name}')
    result = bytearray(data)
    gradient = range(g + 13, len(data), 12)

    if name.startswith(('portfol_robust', 'portfol_shortfall')) or name == 'qp3':
        method = _portfolio(name, result, rng, j, gradient.start, rows)
    elif name in ('arki0005', 'arki0006'):
        # All r records are fixed equalities. Rows 3360..4367 define free
        # residuals (bounds ±10000) against fitted values (bounds ±5000).
        # Targets below 20 in magnitude leave ample slack in both bounds.
        first = data.index(b'C' + struct.pack('<i', 0)) - 9 * rows
        for row in range(3360, 4368):
            pos = first + 9 * row + 1
            if data[pos-1:pos] != b'4' or not 0 < abs(_number(data, pos)) < 20:
                raise ValueError('unexpected residual definition')
            _write(result, pos, _number(data, pos) * rng.uniform(.9, 1.1))
        method = 'observation_targets'
    elif name in ('portfol_buyin', 'portfol_card', 'portfol_roundlot'):
        # The same variance underlies the risk limit and the objective.
        # Lowering positive weights preserves PSD and cannot increase risk.
        c0, c1, c2 = (data.index(b'C' + struct.pack('<i', r)) for r in range(3))
        weights = [p for p, op, _ in _literals(data, c0, c2)
                   if op == 2 and data.startswith(b'o' + struct.pack('<i', 5), p + 8)]
        if len(weights) != 44 or not weights[21] < c1 < weights[22]:
            raise ValueError('unexpected portfolio variance')
        for a, b in zip(weights[:22], weights[22:]):
            value = _number(data, a) * rng.uniform(.9, 1)
            _write(result, a, value)
            _write(result, b, value)
        method = 'scenario_risk_weights'
    elif name.startswith('powerflow'):
        # The matching powerflow and transswitch formulations use text NL.
        positions = [pos for pos in gradient if _number(data, pos)]
        prices = [_number(data, pos) for pos in positions]
        for pos, value in zip(positions, reprice(prices, rng), strict=True):
            _write(result, pos, float(value))
        method = 'linear_costs'
    elif name.startswith('ann_cumene'):
        # Row 257 defines the objective variable. Preserve opposite signs
        # on the same price and leave the final -1 on the carrier intact.
        factors = {}
        for pos in _row(data, j, 257)[:-1]:
            old = _number(data, pos)
            if old and abs(old) not in factors:
                factors[abs(old)] = rng.uniform(.9, 1.1)
            if old:
                _write(result, pos, old * factors[abs(old)])
        method = 'objective_coefficients'
    elif name in ('johnall', 'parabol_p'):
        # In parabol_p the first constraint defines the objective epigraph.
        first = data.index(b'C' + struct.pack('<i', 0))
        end = data.index(b'C' + struct.pack('<i', 1)) if name == 'parabol_p' else k
        method = _expressions(name, result, rng, first, end)
    elif name.startswith('acopf_caseactiv') or not any(_number(data, p) for p in gradient):
        obj = data.rindex(b'O' + struct.pack('<ii', 0, int(name == 'milinfract')), 0, k)
        method = _expressions(name, result, rng, obj, k)
    else:
        for pos in gradient:
            old = _number(data, pos)
            if old:
                _write(result, pos, old * rng.uniform(.9, 1.1))
        method = 'objective_coefficients'
    if result == data:
        raise ValueError(f'no numerical change for {name}')
    return bytes(result), method
