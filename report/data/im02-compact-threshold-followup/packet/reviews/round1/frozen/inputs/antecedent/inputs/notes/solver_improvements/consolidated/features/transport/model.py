"""Exact declared source and immutable transport records; no native imports."""
from dataclasses import dataclass, field
from fractions import Fraction as F
import hashlib
import json
import math
import time


class Refusal(ValueError):
    """Unsupported, changed or over-budget mathematics; no replacement authority."""


class Work:
    def __init__(self, deadline=None):
        if deadline is not None and (type(deadline) not in (int, float) or not math.isfinite(deadline)):
            raise Refusal('finite absolute deadline required')
        self.deadline = deadline
        self.operations = 0

    def check(self, *values):
        self.operations += 1
        if self.operations > 5_000_000 or (self.deadline is not None and time.perf_counter() >= self.deadline):
            raise Refusal('transport work or deadline exhausted')
        for value in values:
            if isinstance(value, F) and max(value.numerator.bit_length(), value.denominator.bit_length()) > 4096:
                raise Refusal('rational bit budget')


def rational(value):
    if type(value) not in (int, F):
        raise Refusal('exact integer or Fraction required; floating input is ambiguous')
    value = F(value)
    if max(value.numerator.bit_length(), value.denominator.bit_length()) > 4096:
        raise Refusal('rational bit budget')
    return value


def polynomial(items, n, degree=2):
    items = items.items() if isinstance(items, dict) else items
    out = {}
    for monomial, coefficient in items:
        if type(monomial) is not tuple or len(monomial) > degree or any(type(i) is not int or not 0 <= i < n for i in monomial):
            raise Refusal('polynomial index/degree scope')
        monomial = tuple(sorted(monomial))
        out[monomial] = rational(out.get(monomial, F(0)) + rational(coefficient))
        if len(out) > 100_000:
            raise Refusal('polynomial term budget')
    return tuple(sorted((key, value) for key, value in out.items() if value))


def add(poly, key, value, work):
    value = poly.get(key, F(0)) + value
    work.check(value)
    if value:
        poly[key] = value
    else:
        poly.pop(key, None)


def evaluate(poly, point):
    work = Work()
    value = F(0)
    for monomial, coefficient in poly:
        term = coefficient
        for index in monomial:
            term *= point[index]
            work.check(term)
        value += term
        work.check(value)
    return value


@dataclass(frozen=True)
class Row:
    sense: str
    polynomial: tuple

    def __post_init__(self):
        if self.sense not in ('<=', '>=', '=='):
            raise Refusal('affine row sense')
        object.__setattr__(self, 'polynomial', tuple(self.polynomial))


@dataclass(frozen=True)
class Source:
    """A declared exact binary0/1 minimization problem, not an NL admission token.

    Row polynomials are residuals against zero. The original quadratic is kept,
    including squares; integer idempotence belongs to the explicit compiler.
    """
    names: tuple
    objective: tuple
    rows: tuple = ()
    identity: tuple = ()
    sense: str = 'minimize'
    signature: str = field(init=False)

    def __post_init__(self):
        names = tuple(self.names)
        if not 1 <= len(names) <= 4096 or any(type(name) is not str or not name or len(name) > 4096 for name in names) or len(set(names)) != len(names):
            raise Refusal('distinct bounded original names required')
        if self.sense != 'minimize':
            raise Refusal('transport admits minimization only')
        rows = tuple(self.rows)
        if len(rows) > 4096 or any(type(row) is not Row for row in rows):
            raise Refusal('bounded exact affine rows required')
        identity = tuple(self.identity)
        if len(identity) > 32 or any(type(word) is not str or len(word) > 4096 for word in identity):
            raise Refusal('immutable source identity required')
        object.__setattr__(self, 'names', names)
        object.__setattr__(self, 'identity', identity)
        objective = polynomial(self.objective, len(names))
        normalized_rows, terms = [], len(objective)
        for row in rows:
            normalized = Row(row.sense, polynomial(row.polynomial, len(names), 1))
            terms += len(normalized.polynomial)
            if terms > 100_000:
                raise Refusal('total source term budget')
            normalized_rows.append(normalized)
        object.__setattr__(self, 'objective', objective)
        object.__setattr__(self, 'rows', tuple(normalized_rows))
        payload = [names, 'binary0/1', self.sense, identity,
                   [[list(mon), str(co)] for mon, co in self.objective],
                   [[row.sense, [[list(mon), str(co)] for mon, co in row.polynomial]] for row in self.rows]]
        object.__setattr__(self, 'signature', hashlib.sha256(json.dumps(payload, separators=(',', ':')).encode()).hexdigest())

    def revalidate(self):
        expected = Source(self.names, self.objective, self.rows, self.identity, self.sense)
        if self != expected:
            raise Refusal('source record changed')

    def check_point(self, point):
        self.revalidate()
        point = tuple(rational(value) for value in point)
        if len(point) != len(self.names) or any(value not in (0, 1) for value in point):
            raise Refusal('original binary point required')
        for row in self.rows:
            residual = evaluate(row.polynomial, point)
            if not (residual == 0 if row.sense == '==' else residual <= 0 if row.sense == '<=' else residual >= 0):
                raise Refusal('original source row violated')
        return evaluate(self.objective, point)

    def residuals(self, point):
        """Exact raw-vector evaluation, separate from binary feasibility."""
        self.revalidate()
        point = tuple(rational(value) for value in point)
        if len(point) != len(self.names):
            raise Refusal('raw source point dimension')
        equalities, inequalities = [F(0)], [F(0)]
        for row in self.rows:
            value = evaluate(row.polynomial, point)
            if row.sense == '==':
                equalities.append(abs(value))
            else:
                inequalities.append(max(F(0), value if row.sense == '<=' else -value))
        return {'max_equality_residual': max(equalities),
                'max_inequality_violation': max(inequalities),
                'max_bound_violation': max(F(0), *(max(-v, v-1) for v in point)),
                'max_binary_integrality_residual': max(min(abs(v), abs(v-1)) for v in point),
                'source_objective': evaluate(self.objective, point),
                'scope': 'Exact raw evaluation; no tolerance-based feasibility certificate.'}


@dataclass(frozen=True)
class Group:
    row: int
    indices: tuple
    cardinality: int


@dataclass(frozen=True)
class Hall:
    rows: int
    columns: int
    edges: tuple
    cover_rows: tuple
    cover_columns: tuple
    cuts: tuple


@dataclass(frozen=True)
class Block:
    kind: str
    g: int
    h: int
    row_offsets: tuple
    column_offsets: tuple
    residual: tuple = ()
    anchor: tuple = ()
    gaps: tuple = ()
    curvature: tuple = ()
    projection: Hall | None = None


@dataclass(frozen=True)
class Plan:
    source_signature: str
    form: str
    groups: tuple
    blocks: tuple
    linear: tuple
    constant: F
    pairs: tuple

    @property
    def status(self):
        return 'applied' if self.blocks else 'no_change'


@dataclass(frozen=True)
class Model:
    """Exact finite native construction target; source names occur first."""
    names: tuple
    binary_count: int
    objective: tuple
    rows: tuple
    source_signature: str
