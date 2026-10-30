"""Bounded sufficient certificates, with no project or native dependencies.

Problem: (feeds, sink, d, offset, rows); feed: (h,c,f,U,a); sink:
(h,c,f,U). Rows: (sense, coefficients, rhs), in interleaved x,y order.
All containers must be exact builtin tuples; scalars are exact int/Fraction.
See README.md for the mathematical and resource contracts.
"""

from fractions import Fraction
from math import gcd, isfinite
from time import monotonic

MAX_BLOCKS = 128                       # includes the sink
MAX_ROWS = 32
INPUT_BITS = 256
ARITHMETIC_BITS = 4096
MAX_WORK = 200_000
MAX_BINDING_BYTES = 1_048_576


class Refused(ValueError):
    """Invalid input, resource limit, or failure to replay an equality witness."""


class _NotAttained(Refused):
    pass


def _require(condition, reason):
    if not condition:
        raise Refused(reason)


def _witness(condition, reason):
    if not condition:
        raise _NotAttained(reason)


class _Work:
    def __init__(self, max_work, deadline):
        _require(type(max_work) is int and 0 < max_work <= MAX_WORK, "work limit")
        _require(deadline is None or
                 (type(deadline) is float and isfinite(deadline) and deadline >= 0),
                 "deadline must be a finite nonnegative monotonic float or None")
        self.left = max_work
        self.deadline = deadline
        self.tick()

    def tick(self):
        self.left -= 1
        _require(self.left >= 0, "work exhausted")
        _require(self.deadline is None or monotonic() < self.deadline,
                 "deadline exhausted")

    def result(self, value):
        self.tick()
        _require(max(value.numerator.bit_length(), value.denominator.bit_length())
                 <= ARITHMETIC_BITS, "arithmetic bit limit")
        return value

    def add(self, a, b):
        self.tick()
        return self.result(a + b)

    def sub(self, a, b):
        self.tick()
        return self.result(a - b)

    def mul(self, a, b):
        self.tick()
        return self.result(a * b)

    def div(self, a, b):
        self.tick()
        _require(b != 0, "zero divisor")
        return self.result(a / b)


def _tuple(value, size, work):
    work.tick()
    _require(type(value) is tuple, "builtin tuple required")
    _require(len(value) == size, "tuple arity")
    return value


def _components(numerator, denominator, bits, work):
    work.tick()
    # Check component types and sizes before comparison, gcd, or construction.
    _require(type(numerator) is int and type(denominator) is int,
             "builtin rational components required")
    _require(max(numerator.bit_length(), denominator.bit_length()) <= bits,
             "rational bit limit")
    _require(denominator > 0 and gcd(numerator, denominator) == 1,
             "canonical rational required")
    work.tick()
    return Fraction(numerator, denominator)


def _number(value, bits, work):
    work.tick()
    if type(value) is int:
        return _components(value, 1, bits, work)
    _require(type(value) is Fraction, "builtin int or Fraction required")
    # Exact Fraction instances may have corrupted private components. Never use
    # their comparisons, arithmetic, or copy constructor before validation.
    try:
        numerator, denominator = value.numerator, value.denominator
    except AttributeError:
        raise Refused("missing Fraction components") from None
    return _components(numerator, denominator, bits, work)


def _pair(value, work):
    _tuple(value, 2, work)
    return _components(value[0], value[1], ARITHMETIC_BITS, work)


def _encode(value):
    return (value.numerator, value.denominator)


def _problem(problem, work):
    feeds, sink, d, offset, rows = _tuple(problem, 5, work)
    _require(type(feeds) is tuple and 1 <= len(feeds) < MAX_BLOCKS,
             "one to 127 feeds required")
    blocks = []
    for block in feeds:
        values = tuple(_number(v, INPUT_BITS, work)
                       for v in _tuple(block, 5, work))
        h, c, f, cap, a = values
        _require(h > 0 and cap > 0 and a > 0, "positive h,U,a required")
        blocks.append(values)
    sink = tuple(_number(v, INPUT_BITS, work) for v in _tuple(sink, 4, work))
    _require(sink[0] > 0 and sink[3] > 0, "positive sink h,U required")
    d = _number(d, INPUT_BITS, work)
    offset = _number(offset, INPUT_BITS, work)
    _require(type(rows) is tuple and len(rows) <= MAX_ROWS, "row cap/type")
    clean_rows = []
    width = 2 * (len(blocks) + 1)
    for row in rows:
        sense, coeffs, rhs = _tuple(row, 3, work)
        _require(type(sense) is str and len(sense) <= 2, "row sense type/size")
        _require(sense in ("<=", ">=", "=="), "row sense")
        coeffs = tuple(_number(v, INPUT_BITS, work)
                       for v in _tuple(coeffs, width, work))
        clean_rows.append((sense, coeffs, _number(rhs, INPUT_BITS, work)))
    clean = (tuple(blocks), sink, d, offset, tuple(clean_rows))
    # Full canonical bytes, not a digest or mutable Fraction object, bind every
    # field including rows and objective offset. Every leaf is validated first.
    primitive = (tuple(tuple(map(_encode, b)) for b in clean[0]),
                 tuple(map(_encode, sink)), _encode(d), _encode(offset),
                 tuple((s, tuple(map(_encode, cs)), _encode(r))
                       for s, cs, r in clean[4]))
    binding = b"onoff-star-v1:" + repr(primitive).encode("ascii")
    _require(len(binding) <= MAX_BINDING_BYTES, "binding size")
    work.tick()
    return clean, binding


def _block_minimum(block, tilt, work):
    h, c, f, cap = block[:4]
    linear = work.add(c, tilt)
    stationary = work.div(work.sub(Fraction(0), linear), work.mul(Fraction(2), h))
    # Off; active zero; active cap; active stationary when in the interval.
    # The closed interval endpoints cover clipped-stationary boundary cases.
    candidates = [Fraction(0), f]
    for x in (cap, stationary):
        work.tick()
        if 0 <= x <= cap:
            candidates.append(work.add(f, work.mul(x, work.add(work.mul(h, x), linear))))
    work.tick()
    return min(candidates)


def _floor(problem, multiplier, work):
    feeds, sink, d, offset, rows = problem
    value = work.sub(offset, work.mul(multiplier, d))
    for block in feeds:
        tilt = work.sub(Fraction(0), work.mul(multiplier, block[4]))
        value = work.add(value, _block_minimum(block, tilt, work))
    return work.add(value, _block_minimum(sink, multiplier, work))


def _point(point, count, work, encoded=False):
    _tuple(point, count, work)
    result = []
    for block in point:
        x, y = _tuple(block, 2, work)
        x = _pair(x, work) if encoded else _number(x, ARITHMETIC_BITS, work)
        _require(type(y) is int, "builtin selector required")
        _require(y.bit_length() <= 1, "selector size")
        _require(y in (0, 1), "binary selector required")
        result.append((x, y))
    work.tick()
    return tuple(result)


def _attainment(problem, multiplier, point, floor, work):
    feeds, sink, d, offset, rows = problem
    activity = Fraction(0)
    objective = offset
    for i, (block, (x, y)) in enumerate(zip(feeds + (sink,), point)):
        work.tick()
        h, c, f, cap = block[:4]
        _witness(0 <= x <= work.mul(cap, Fraction(y)), "on/off domain")
        objective = work.add(objective, work.add(
            work.mul(x, work.add(work.mul(h, x), c)), work.mul(f, Fraction(y))))
        if i < len(feeds):
            activity = work.add(activity, work.mul(block[4], x))
    residual = work.sub(work.sub(point[-1][0], activity), d)
    _witness(residual <= 0, "coupling infeasible")
    for sense, coeffs, rhs in rows:
        value = Fraction(0)
        for i, (x, y) in enumerate(point):
            value = work.add(value, work.add(work.mul(coeffs[2*i], x),
                                            work.mul(coeffs[2*i+1], Fraction(y))))
        work.tick()
        _witness(value <= rhs if sense == "<=" else
                 value >= rhs if sense == ">=" else value == rhs,
                 "extra row infeasible")
    _witness(objective == floor, "objective does not attain floor")
    # Equality already implies complementarity; replay it explicitly as well.
    _witness(work.mul(multiplier, residual) == 0, "complementarity")
    work.tick()


def _certificate(problem, binding, multiplier, point, work):
    floor = _floor(problem, multiplier, work)
    _attainment(problem, multiplier, point, floor, work)
    result = (binding, _encode(multiplier),
              tuple((_encode(x), y) for x, y in point), _encode(floor))
    work.tick()
    return result


def lower_bound(problem, multiplier, *, max_work=MAX_WORK, deadline=None):
    """Return an exact relaxation floor; it makes no attainment claim."""
    work = _Work(max_work, deadline)
    clean, binding = _problem(problem, work)
    multiplier = _number(multiplier, ARITHMETIC_BITS, work)
    _require(multiplier >= 0, "nonnegative multiplier required")
    result = _floor(clean, multiplier, work)
    work.tick()
    return result


def certify(problem, multiplier, point, *, max_work=MAX_WORK, deadline=None):
    """Build a certificate only after full feasibility and equality replay."""
    work = _Work(max_work, deadline)
    clean, binding = _problem(problem, work)
    multiplier = _number(multiplier, ARITHMETIC_BITS, work)
    _require(multiplier >= 0, "nonnegative multiplier required")
    point = _point(point, len(clean[0]) + 1, work)
    return _certificate(clean, binding, multiplier, point, work)


def verify(problem, certificate, *, max_work=MAX_WORK, deadline=None):
    """Independently replay a certificate. Malformation/limits return False."""
    try:
        work = _Work(max_work, deadline)
        clean, binding = _problem(problem, work)
        subject, multiplier, point, floor = _tuple(certificate, 4, work)
        _require(type(subject) is bytes, "builtin binding bytes required")
        _require(len(subject) <= MAX_BINDING_BYTES, "binding size")
        multiplier = _pair(multiplier, work)
        point = _point(point, len(clean[0]) + 1, work, encoded=True)
        floor = _pair(floor, work)
        _require(subject == binding, "full problem binding mismatch")
        _require(multiplier >= 0, "nonnegative multiplier required")
        actual = _floor(clean, multiplier, work)
        _require(floor == actual, "floor mismatch")
        _attainment(clean, multiplier, point, actual, work)
        work.tick()
        return True
    except Refused:
        return False


def propose(problem, *, max_work=MAX_WORK, deadline=None):
    """Try only the historical all-on saturated proposal; return cert or None.

    None says nothing about feasibility or existence of other global optima.
    Invalid input and exhausted resources raise Refused, including in replay.
    """
    work = _Work(max_work, deadline)
    clean, binding = _problem(problem, work)
    feeds, sink, d, offset, rows = clean
    t = d
    for block in feeds:
        t = work.add(t, work.mul(block[4], block[3]))
    h, c, f, cap = sink
    work.tick()
    if not 0 <= t <= cap:
        return None
    if t < cap:
        multiplier = work.sub(Fraction(0), work.add(work.mul(work.mul(Fraction(2), h), t), c))
    else:
        low = Fraction(0)
        for hi, ci, fi, ui, a in feeds:
            derivative = work.div(work.add(work.mul(work.mul(Fraction(2), hi), ui), ci), a)
            on_value = work.add(work.mul(ui, work.add(work.mul(hi, ui), ci)), fi)
            preference = work.div(on_value, work.mul(a, ui))
            low = max(low, derivative, preference)
        sink_derivative = work.sub(Fraction(0), work.add(work.mul(work.mul(Fraction(2), h), cap), c))
        sink_value = work.add(work.mul(cap, work.add(work.mul(h, cap), c)), f)
        high = min(sink_derivative, work.div(work.sub(Fraction(0), sink_value), cap))
        work.tick()
        if low > high:
            return None
        multiplier = low
    work.tick()
    if multiplier < 0:
        return None
    point = tuple((b[3], 1) for b in feeds) + ((t, 1),)
    try:
        return _certificate(clean, binding, multiplier, point, work)
    except _NotAttained:
        # Budget and validation refusals are deliberately not caught here.
        work.tick()
        return None
