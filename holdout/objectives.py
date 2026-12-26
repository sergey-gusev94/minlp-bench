"""Cost scenarios for text NL files whose constraints stay fixed.

The grammar covers objective expressions in the pinned library. Only complete
objective components receive weights. Numbers inside a power, logarithm or
denominator are not treated as cost coefficients.
"""
import re

from . import single


def _weights(rng):
    # Guarantee a change in relative cost even with only two terms.
    direction = rng.choice((-1, 1))
    yield 1 + direction * rng.uniform(.03, .10)
    yield 1 - direction * rng.uniform(.03, .10)
    while True:
        yield 1 + rng.choice((-1, 1)) * rng.uniform(.03, .10)


def _number(value):
    return format(value, '.15g').encode()


def reprice(prices, rng, *, by_column=False):
    # Match repeated tariffs even when another formulation permutes columns.
    # With only one price, make costs specific to each item.
    weights = _weights(rng)
    unique = sorted(set(prices) - {0})
    tied = len(unique) > 1 and not by_column
    rates = {v: next(weights) for v in unique} if tied else {}
    for value in prices:
        if value:
            yield _number(value * (rates[value] if tied else next(weights)))


def _end(tokens, start):
    """Index immediately past one prefix expression."""
    pending = 1
    i = start
    while pending:
        t = tokens[i]
        i += 1
        if t.startswith((b'v', b'n')):
            pending -= 1
        elif t in (b'o0', b'o1', b'o2', b'o3', b'o5'):
            pending += 1
        elif t in (b'o54', b'o11'):
            pending += int(tokens[i]) - 1
            i += 1
        elif t not in (b'o15', b'o16', b'o39', b'o41', b'o43', b'o44', b'o46'):
            raise ValueError(f'unexpected NL operator {t!r}')
    return i


def _terms(tokens, start):
    """Find an outer sum, skipping scalar factors, signs and offsets."""
    i = start
    while tokens[i] not in (b'o54', b'o11', b'o0', b'o1'):
        if tokens[i] in (b'o16', b'o3', b'o5'):
            i += 1  # negated expression, numerator or base
        elif tokens[i] == b'o2':
            i += 2 if tokens[i + 1].startswith(b'n') else 1
        else:
            raise ValueError(f'no sum at token {i}')
    if tokens[i] in (b'o54', b'o11'):
        count = int(tokens[i + 1])
        i += 2
    else:
        count = 2
        i += 1
    starts = []
    for _ in range(count):
        if not tokens[i].startswith(b'n'):
            starts.append(i)
        i = _end(tokens, i)
    if len(starts) == 1:
        return _terms(tokens, starts[0])
    return starts


def _weighted(expression, rng):
    tokens = expression.splitlines()
    weights = _weights(rng)
    starts = _terms(tokens, 0)
    # Prefer changing numbers already present. A scalar factor on the
    # leading multiplicand or numerator scales the entire term.
    coefficients = []
    for i in starts:
        j = i
        while tokens[j] in (b'o2', b'o16', b'o3'):
            j += 1
        if tokens[j].startswith(b'n'):
            coefficients.append(j)
    if coefficients:
        for j in coefficients:
            tokens[j] = b'n' + _number(float(tokens[j][1:]) * next(weights))
    else:
        for i in starts:
            tokens[i] = b'o2\nn' + _number(next(weights)) + b'\n' + tokens[i]
    return b'\n'.join(tokens)


def _quadratic(name, expression, rng):
    # These semidefinite forms have mixed terms. Increase the magnitudes
    # of explicit diagonal terms, preserving the sign of the Hessian.
    if name in ('st_qpk2', 'st_qpk3'):
        # Unit diagonals are implicit. Shrink all off-diagonals together,
        # a convex combination of the matrix and its diagonal.
        return expression.replace(b'n.5\n', b'n' + _number(.5 * rng.uniform(.90, .97)) + b'\n')
    if name == 'alan':
        # xᵀQx written as three factored rows. The diagonal is 4, 6, 10.
        pattern = rb'(?m)^(n)(4|6|10)$'
    else:
        pattern = rb'(?m)^(o2\nn)([^\n]+)(?=\n(?:o5\nv\d+\nn2|(v\d+)\n\3)$)'

    def increase(m):
        return m[1] + _number(float(m[2]) * rng.uniform(1.03, 1.10))

    return re.sub(pattern, increase, expression)


def generate(name, data, rng, meta):
    if name in ('gear', 'gear2', 'gear3', 'gear4'):
        # The fourth model uses absolute deviations in millionths.
        target = round(.14427932477276 * next(_weights(rng)), 8)
        if name == 'gear4':
            return data.replace(b'4 -144279.32477276\n', b'4 ' + _number(-1e6 * target) + b'\n'), 'gear_ratio'
        return data.replace(b'n.14427932477276\n', b'n' + _number(target) + b'\n'), 'gear_ratio'

    head, sep, gradient = data.rpartition(b'\nG0 ')
    entries = gradient.splitlines()[1:] if sep else []
    prices = [float(row.split()[1]) for row in entries]
    count = sum(v != 0 for v in prices)
    nonlinear = meta['objtype'] not in ('constant', 'linear')
    if count and (nonlinear or count >= 2):
        # In forest the positive terms are fixed by equations, so each
        # cost column needs its own rate to change relative prices.
        costs = reprice(prices, rng, by_column=name == 'forest')

        def change(m):
            return m[1] + next(costs) if float(m[2]) else m[0]

        updated = re.sub(rb'(?m)^(\d+ )([^\n]+)', change, gradient)
        return head + sep + updated, 'linear_costs'
    if not nonlinear:
        return single.generate(name, data, rng)

    start = data.index(b'\n', data.index(b'\nO0 ') + 1) + 1
    end = re.search(rb'\n[kGJ]', data[start:]).start() + start
    expression = data[start:end]
    if name == 'ann_compressor_exp':
        # Use the same two mode-price draws as the binary tanh formulation.
        result = re.sub(rb'o2\no2\nn120\.40939193257074\n',
                        lambda m: b'o2\no2\nn' + _number(120.40939193257074 * rng.uniform(.9, 1.1)) + b'\n',
                        expression)
        method = 'objective_coefficients'
    elif name == 'gasoil50':
        # Measurement offsets in the same order as the binary discretizations.
        result = re.sub(rb'(o54\n\d+\nn)([^\n]+)',
                        lambda m: m[1] + _number(float(m[2]) * rng.uniform(.9, 1.1)), expression)
        method = 'observation_targets'
    elif name == 'spring':
        # Change the fixed end allowance in the material cost.
        result = expression.replace(b'n1.570796327', b'n' + _number(1.570796327 * next(_weights(rng))))
        method = 'spring_allowance'
    elif name == 'mathopt5_3':
        # sin(x) times a square. Weight the two terms inside the square.
        i = expression.index(b'o1\n')
        result = expression[:i] + _weighted(expression[i:], rng)
        method = 'component_weights'
    elif name == 'nvs01':
        result = expression.replace(b'n900\n', b'n' + _number(900 * next(_weights(rng))) + b'\n')
        method = 'length_parameter'
    elif (meta['objtype'] == 'quadratic' and meta['objcurvature'] in ('convex', 'concave')
          and re.search(rb'(?m)^v(\d+)\nv(?!\1$)\d+$', expression)):
        result = _quadratic(name, expression, rng)
        method = 'quadratic_scaling'
    else:
        result = _weighted(expression, rng)
        method = 'component_weights'
    return data[:start] + result + data[end:], method
