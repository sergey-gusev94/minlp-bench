"""Private narrow expression reader for the shared-product theorem.

This is not an importer or replacement source framework. The owning consumer
must establish raw-source admission before calling this expression-model API.
Constants retain their stored binary64 values. Every operand is visited before
algebraic cancellation, including operands of zero products and zero powers.
"""
from dataclasses import dataclass
from fractions import Fraction as Q
import math
import time


class Refusal(ValueError):
    """Unsupported, changed, malformed, or exhausted proof; no authority."""


class Work:
    def __init__(self, deadline):
        try:
            finite = type(deadline) in (int, float) and math.isfinite(deadline)
        except OverflowError:
            finite = False
        if not finite:
            raise Refusal("finite absolute perf_counter deadline required")
        self.deadline = deadline
        self.operations = 0
        self.check()

    def check(self, *values):
        self.operations += 1
        if self.operations > 200_000 or time.perf_counter() >= self.deadline:
            raise Refusal("proof work or deadline exhausted")
        for value in values:
            if type(value) is Q:
                numerator, denominator = value.numerator, value.denominator
                if type(numerator) is not int or type(denominator) is not int:
                    raise Refusal("exact integer rational components required")
                if max(numerator.bit_length(), denominator.bit_length()) > 8192:
                    raise Refusal("rational bit limit")
                if denominator <= 0:
                    raise Refusal("positive rational denominator required")

    def q(self, value):
        self.check(value)
        return value


@dataclass(frozen=True)
class Captured:
    # Full syntax is retained separately from the parsed theorem data.
    identity: tuple
    domains: tuple
    sense: str
    objective: tuple
    rows: tuple


def check_canonical(value, reference, work, depth=0):
    """Validate the existing canonical primitive tuples before their equality.

    reference is freshly derived trusted source/theorem data, not caller data.
    It fixes every tuple dimension before traversal. This rule only admits the
    tuples, bounded exact integers/strings and canonical Fractions used here;
    it neither serializes values nor walks arbitrary dataclasses/containers.
    """
    work.check()
    if depth > 136:
        raise Refusal("detached canonical depth limit")
    kind = type(reference)
    if type(value) is not kind:
        raise Refusal("exact canonical primitive type required")
    if kind is tuple:
        if len(value) != len(reference):
            raise Refusal("detached tuple dimension mismatch")
        for child, expected in zip(value, reference):
            check_canonical(child, expected, work, depth + 1)
    elif kind is Q:
        # Work checks exact component types and bit lengths before touching
        # their values. gcd sees only bounded built-in integers.
        work.check(value)
        if math.gcd(value.numerator, value.denominator) != 1:
            raise Refusal("canonical reduced rational required")
        work.check()
    elif kind is int:
        if value.bit_length() > 8192:
            raise Refusal("detached integer bit limit")
    elif kind is str:
        if len(value) != len(reference) or len(value) > 256:
            raise Refusal("detached canonical string length")
        if value != reference:
            raise Refusal("detached canonical literal changed")
    else:
        raise Refusal("unsupported canonical primitive contract")


def check_captured(value, reference, work):
    work.check()
    if type(value) is not Captured:
        raise Refusal("exact captured source required")
    check_canonical((value.identity, value.domains, value.sense, value.objective, value.rows),
                    (reference.identity, reference.domains, reference.sense,
                     reference.objective, reference.rows), work)


def check_point(point, count, work):
    check_canonical(point, (Q(0),) * count, work)


def check_authority(value, allowed, work):
    work.check()
    if type(value) is not str or len(value) > 13:
        raise Refusal("exact bounded authority literal required")
    if value not in allowed:
        raise Refusal("unsupported authority literal")
    work.check()


def _number(value, work):
    if getattr(value, "shape", ()) != ():
        raise Refusal("scalar constant required")
    try:
        value = float(value)
    except (TypeError, ValueError, OverflowError) as exc:
        raise Refusal("finite binary64 scalar required") from exc
    if not math.isfinite(value):
        raise Refusal("finite binary64 constant required")
    return work.q(Q(value))


def capture(model, work):
    # Lazy modeling imports only. No native solver or runtime is selected.
    from discopt.modeling.core import (
        Model, Objective, Constraint, Variable, Constant, BinaryOp, UnaryOp,
        SumOverExpression, VarType, ObjectiveSense,
    )
    work.check()
    if (type(model) is not Model or type(model._variables) is not list
            or type(model._constraints) is not list or type(model._objective) is not Objective
            or model._parameters
            or not 4 <= len(model._variables) <= 25 or len(model._constraints) > 32
            or getattr(model, "_builder", None) is not None
            or getattr(model, "_builder_linear_blocks", None)
            or model._num_builder_constraint_rows()
            or getattr(model, "_recentre_inner", False)):
        raise Refusal("complete static scalar expression model required")
    for name in ("_builder_linear_objective", "_builder_quadratic_objective"):
        if getattr(model, name, None) is not None:
            raise Refusal("opaque objective")
    for name in ("_complementarities", "_gdp_factory_disjunctions", "_gdp_factory_disjuncts",
                 "_atan2_preconditions", "_piecewise_domains"):
        if getattr(model, name, None):
            raise Refusal("side-channel model semantics: " + name)
    if getattr(model._objective, "_is_placeholder", False):
        raise Refusal("placeholder objective")
    senses = {ObjectiveSense.MINIMIZE: "minimize", ObjectiveSense.MAXIMIZE: "maximize"}
    if model._objective.sense not in senses:
        raise Refusal("objective sense")
    index, domains, names = {}, [], set()
    for i, v in enumerate(model._variables):
        work.check()
        if (type(v) is not Variable or v.model is not model or v._index != i or v.shape != ()
                or type(v.name) is not str or len(v.name) > 256 or v.name in names
                or v.var_type not in (VarType.CONTINUOUS, VarType.BINARY)):
            raise Refusal("distinct scalar continuous/binary original coordinates required")
        names.add(v.name)
        index[id(v)] = i
        lo, hi = _number(v.lb, work), _number(v.ub, work)
        if lo > hi:
            raise Refusal("invalid original bounds")
        domains.append((v.name, "binary" if v.var_type == VarType.BINARY else "continuous", lo, hi))
    identities, nodes = [], 0

    def walk(e, depth=0):
        nonlocal nodes
        work.check()
        nodes += 1
        if depth > 64 or nodes > 4096:
            raise Refusal("expression size/depth limit")
        identities.append(id(e))
        if type(e) is Constant:
            return ("constant", _number(e.value, work))
        if type(e) is Variable and id(e) in index:
            return ("variable", index[id(e)])
        if type(e) is UnaryOp and e.op in ("neg", "-"):
            return ("neg", walk(e.operand, depth + 1))
        if type(e) is SumOverExpression and type(e.terms) in (tuple, list) and len(e.terms) <= 4096:
            return ("sum", tuple(walk(t, depth + 1) for t in e.terms))
        if type(e) is BinaryOp and e.op in ("+", "-", "*", "/", "**"):
            return (e.op, walk(e.left, depth + 1), walk(e.right, depth + 1))
        raise Refusal("unsupported original expression node")

    objective = walk(model._objective.expression)
    rows = []
    for row in model._constraints:
        work.check()
        if (type(row) is not Constraint or row.sense not in ("<=", ">=", "==")
                or type(row.rhs) not in (int, float) or row.rhs != 0):
            raise Refusal("normalized original algebraic rows required")
        identities.append(id(row))
        rows.append((row.sense, walk(row.body)))
    result = Captured((id(model), id(model._objective), tuple(identities)), tuple(domains),
                      senses[model._objective.sense], objective, tuple(rows))
    work.check()
    return result


def _add(a, b, work, scale=Q(1)):
    out = dict(a)
    for key, value in b.items():
        out[key] = work.q(out.get(key, Q(0)) + scale * value)
    if len(out) > 512:
        raise Refusal("polynomial term limit")
    return {key: value for key, value in out.items() if value}


def _mul(a, b, work):
    out = {}
    for left, coefficient in a.items():
        for right, other in b.items():
            work.check()
            key = tuple(sorted(left + right))
            if len(key) > 2:
                raise Refusal("degree above two")
            out[key] = work.q(out.get(key, Q(0)) + coefficient * other)
            if len(out) > 512:
                raise Refusal("polynomial term limit")
    return {key: value for key, value in out.items() if value}


def parse(e, domains, work):
    """Polynomial plus positive-axis sqrt atoms, with operand-domain checks."""
    work.check()
    op = e[0]
    if op == "constant":
        return {(): e[1]} if e[1] else {}, {}
    if op == "variable":
        return {(e[1],): Q(1)}, {}
    if op == "neg":
        p, r = parse(e[1], domains, work)
        return {k: -v for k, v in p.items()}, {k: -v for k, v in r.items()}
    if op == "sum":
        p, r = {}, {}
        for child in e[1]:
            a, b = parse(child, domains, work)
            p, r = _add(p, a, work), _add(r, b, work)
        return p, r
    # Always parse BOTH operands before considering a zero factor/exponent.
    p, r = parse(e[1], domains, work)
    a, b = parse(e[2], domains, work)
    if op in ("+", "-"):
        scale = Q(1) if op == "+" else Q(-1)
        return _add(p, a, work, scale), _add(r, b, work, scale)
    if op == "/" and not b and set(a) <= {()} and a.get((), 0):
        divisor = a[()]
        return {k: work.q(v / divisor) for k, v in p.items()}, {k: work.q(v / divisor) for k, v in r.items()}
    if op == "*":
        if not r and set(p) <= {()}:
            scale = p.get((), Q(0))
            return {k: work.q(scale * v) for k, v in a.items() if scale * v}, {k: work.q(scale * v) for k, v in b.items() if scale * v}
        if not b and set(a) <= {()}:
            scale = a.get((), Q(0))
            return {k: work.q(scale * v) for k, v in p.items() if scale * v}, {k: work.q(scale * v) for k, v in r.items() if scale * v}
        if not r and not b:
            return _mul(p, a, work), {}
    if op == "**" and not b and set(a) <= {()} and not r:
        power = a.get((), Q(0))
        if power in (0, 1, 2):
            # This base is polynomial and total over every original box.
            if power == 0:
                return {(): Q(1)}, {}
            return (p if power == 1 else _mul(p, p, work)), {}
        if power == Q(1, 2):
            linear = [(k, v) for k, v in p.items() if k]
            shift = p.get((), Q(0))
            if len(linear) == 1 and len(linear[0][0]) == 1 and linear[0][1] == 1:
                i = linear[0][0][0]
                if shift >= 0 and domains[i][2] >= 0:
                    return {}, {(i, shift): Q(1)}
    raise Refusal("unsupported expression or operand domain")


def root(value, work):
    work.check(value)
    if value < 0:
        raise Refusal("negative square-root argument")
    n, d = math.isqrt(value.numerator), math.isqrt(value.denominator)
    if n * n != value.numerator or d * d != value.denominator:
        raise Refusal("irrational endpoint needs a directed-power implementation")
    return work.q(Q(n, d))


def evaluate(e, point, work):
    """Replay original syntax without polynomial simplification."""
    work.check()
    op = e[0]
    if op == "constant":
        return e[1]
    if op == "variable":
        return point[e[1]]
    if op == "neg":
        return -evaluate(e[1], point, work)
    if op == "sum":
        total = Q(0)
        for child in e[1]:
            total = work.q(total + evaluate(child, point, work))
        return total
    a, b = evaluate(e[1], point, work), evaluate(e[2], point, work)
    if op == "+":
        return work.q(a + b)
    if op == "-":
        return work.q(a - b)
    if op == "*":
        return work.q(a * b)
    if op == "/" and b:
        return work.q(a / b)
    if op == "**":
        if b == Q(1, 2):
            return root(a, work)
        if b in (0, 1, 2):
            return work.q(a ** int(b))
    raise Refusal("unsupported original point evaluation")


def feasible(source, point, work):
    if type(point) is not tuple or len(point) != len(source.domains) or any(type(v) is not Q for v in point):
        raise Refusal("complete exact rational original point required")
    for value, (_, kind, lo, hi) in zip(point, source.domains):
        work.check(value)
        if not lo <= value <= hi or (kind == "binary" and value not in (0, 1)):
            return False
    for sense, expression in source.rows:
        value = evaluate(expression, point, work)
        if not (value <= 0 if sense == "<=" else value >= 0 if sense == ">=" else value == 0):
            return False
    return True
