"""Change costs and kernel scales without moving the original decisions' bounds.

SONET tariffs vary by original charge in the original units, leaving traffic
and capacity rows intact.
Pedigree candidates get new merit scores with the same kinship restrictions.
Partition edges keep a common price across all three labels. Shuffle unit signs
on signed grids, perturb integer magnitudes on weighted grids and add a common
integer charge per co-clustered pair on cliques. Clique class sizes are free,
so the extra charge depends on the assignment.

Kriging changes the two positive weights in each squared distance. Use the
same weights for all centers and every copy of the Matérn kernel, including
the auxiliary distance definitions in the full formulation.
"""
import re
import struct


def _factor(rng):
    return rng.choice((13, 14, 15, 17, 18, 19)) / 16


def _kriging(name, data, rng):
    # Both encodings store "scale * (center - coordinate)^2" in prefix order.
    binary = data.startswith(b'b')
    pattern = (rb'o\x02\0\0\0n(.{8})(?=o\x05\0\0\0)' if binary else
               rb'(?m)^o2\nn([^\n]+)(?=\no5\n)')
    scales = re.findall(pattern, data, re.S)
    copies = int(name[-3:]) * (3 if binary else 1)
    if len(scales) != 2 * copies or scales != scales[:2] * copies:
        raise ValueError(f'unexpected kernel distances in {name}')
    replacements = {}
    for old in scales[:2]:
        value = struct.unpack('<d', old)[0] if binary else float(old)
        new = value * _factor(rng)
        replacements[old] = struct.pack('<d', new) if binary else repr(new).encode()

    def replace(match):
        return match[0][:-len(match[1])] + replacements[match[1]]

    return re.sub(pattern, replace, data, flags=re.S)


# Each product joins the same label of two vertices. NL omits unit factors.
_PRODUCT = re.compile(rb'(?m)^(o16\n)?o2\n(?:o2\nn([^\n]+)\n)?(v(\d+)\nv(\d+))$')


def _partition(name, objective, rng):
    def edge(match):
        return int(match[4]) // 3, int(match[5]) // 3

    prices = {}
    for match in _PRODUCT.finditer(objective):
        sign = -1 if match[1] else 1
        prices[edge(match)] = sign * int(float(match[2] or 1))
    count = int(objective.split(b'\n', 1)[0])
    if 3 * len(prices) != count:
        raise ValueError(f'unexpected partition terms in {name}')
    if 'pm-' in name:
        signs = list(prices.values())
        rng.shuffle(signs)
        prices = dict(zip(prices, signs))
    elif 'clique-' in name:
        charge = rng.randint(1, int(name.split('-')[-1]) // 3)
        prices = {e: price + charge for e, price in prices.items()}
    else:
        prices = {e: round(price * _factor(rng)) for e, price in prices.items()}

    def replace(match):
        price = prices[edge(match)]
        sign = b'o16\n' if price < 0 else b''
        factor = b'' if abs(price) == 1 else b'o2\nn%d\n' % abs(price)
        return sign + b'o2\n' + factor + match[3]

    return _PRODUCT.sub(replace, objective)


def generate(name, data, rng):
    if name.startswith('kriging_'):
        return _kriging(name, data, rng)

    # SONET versions price traffic in different units.
    unit = {'v4': 4.5, 'v5': 8, 'v6': 10}.get(name[-2:], 1)
    tariffs = {}

    def reprice(match):
        old = float(match[2])
        if name.startswith('pedigree_'):
            digits = 3 if name == 'pedigree_sim2000' else 2
            new = round(old * _factor(rng), digits)
        else:
            if abs(old) not in tariffs:
                tariffs[abs(old)] = _factor(rng)
            new = unit * round(old / unit * tariffs[abs(old)])
        return match[1] + repr(new).encode()

    if b'\nO0 0\no54\n' not in data:
        # Linear objectives end with an indexed list of gradient entries.
        head, gradient = data.rsplit(b'\nG0 ', 1)
        return head + b'\nG0 ' + re.sub(rb'(?m)^(\d+ )([^\n]+)', reprice, gradient)

    head, body = data.split(b'\nO0 0\no54\n')
    objective, tail = body.split(b'\nk', 1)
    if name.startswith('graphpart_'):
        objective = _partition(name, objective, rng)
    else:
        objective = re.sub(rb'(?m)^(n)([^\n]+)', reprice, objective)
    return head + b'\nO0 0\no54\n' + objective + b'\nk' + tail
