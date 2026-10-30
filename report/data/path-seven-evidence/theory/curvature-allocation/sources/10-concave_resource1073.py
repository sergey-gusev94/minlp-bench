"""Exact-data, outward-certified square-root resource/budget deductions.

Research prototype; no solver integration and no performance claim.
Input fractions denote exact mathematical data. Binary64 callers must convert
explicitly and separately validate recognition and native row materialization.
See theory1070.md C1-C5. All conclusions concern the stated constraint pair;
extra constraints preserve necessary deductions, not feasibility witnesses.
"""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction as Q
from math import isqrt
from typing import Iterable


def rational(v) -> Q:
    if isinstance(v, bool) or not isinstance(v, (int, Q)):
        raise TypeError('Use exact int or Fraction data; floats are not implicit exact input')
    return Q(v)


def precision(bits: int) -> int:
    if isinstance(bits, bool) or not isinstance(bits, int) or not 0 <= bits <= 4096:
        raise ValueError('bits must be an integer from0 through4096')
    return bits


@dataclass(frozen=True)
class Interval:
    lower: Q
    upper: Q

    def __post_init__(self):
        if self.lower > self.upper:
            raise ValueError('Reversed interval')

    def __add__(self, other: Interval) -> Interval:
        return Interval(self.lower + other.lower, self.upper + other.upper)

    def times_nonnegative(self, other: Interval) -> Interval:
        if self.lower < 0 or other.lower < 0:
            raise ValueError('This product requires nonnegative enclosures')
        return Interval(self.lower * other.lower, self.upper * other.upper)


ZERO = Interval(Q(0), Q(0))


def sqrt_interval(r, bits: int = 96) -> Interval:
    """Bounds sqrt(r) by exact integer inequalities, not floating arithmetic."""
    r = rational(r)
    bits = precision(bits)
    if r < 0:
        raise ValueError('Negative radicand')
    scaled_num = r.numerator << (2 * bits)
    s = isqrt(scaled_num // r.denominator)
    scale = 1 << bits
    lo = Q(s, scale)
    exact = s * s * r.denominator == scaled_num
    return Interval(lo, lo if exact else Q(s + 1, scale))


@dataclass(frozen=True)
class CapResult:
    status: str  # infeasible, feasible_for_pair, or unknown
    minimum: Interval | None
    resource_allocation: tuple[Q, ...] | None
    reason: str


@dataclass(frozen=True)
class DominanceResult:
    pair_infeasible: bool
    unique_dominant_proved: bool
    possible_anchors: tuple[int, ...] | None
    half_cap_cost: Interval | None
    reason: str


@dataclass(frozen=True)
class GapResult:
    certified: bool
    subset: tuple[int, ...]
    alpha: Q
    beta: Q
    endpoint_costs: tuple[Interval, Interval]
    # Each row is coeff*x<=0. Their DISJUNCTION, never conjunction, is valid.
    branch_rows: tuple[tuple[Q, ...], tuple[Q, ...]] | None


class SqrtResourceBudget:
    """sum c_i*x_i >=d (or =d), sum a_i*sqrt(x_i)<=B, x_i>=0.

    Common-cap queries impose c_i*x_i<=M. Dominance and gap rows are valid
    for the demand inequality too. They refer to actual total sum c_i*x_i.
    """

    def __init__(self, a: Iterable, c: Iterable, d, budget):
        self.a = tuple(map(rational, a))
        self.c = tuple(map(rational, c))
        self.n = len(self.a)
        self.d, self.budget = rational(d), rational(budget)
        if self.n < 1 or len(self.c) != self.n:
            raise ValueError('Nonempty matching coefficient vectors required')
        if any(v <= 0 for v in self.a + self.c) or self.d <= 0:
            raise ValueError('Cost/resource coefficients and demand must be positive')
        self.lam = tuple(a * a / c for a, c in zip(self.a, self.c))
        self.order = tuple(sorted(range(self.n), key=lambda i: (self.lam[i], i)))
        self._prefix: dict[int, tuple[Interval, ...]] = {}

    def _prefix_costs(self, bits: int) -> tuple[Interval, ...]:
        bits = precision(bits)
        if bits not in self._prefix:
            p = [ZERO]
            for i in self.order:
                p.append(p[-1] + sqrt_interval(self.lam[i], bits))
            self._prefix[bits] = tuple(p)
        return self._prefix[bits]

    def common_cap(self, cap, bits: int = 96) -> CapResult:
        """Certified exact C2 value enclosure and one attaining allocation."""
        cap = rational(cap)
        bits = precision(bits)
        if cap < 0:
            raise ValueError('Cap must be nonnegative')
        if self.n * cap < self.d:
            return CapResult('infeasible', None, None, 'linear_resource_capacity')
        z = [Q(0)] * self.n
        if cap >= self.d:
            z[self.order[0]] = self.d
            value = sqrt_interval(self.lam[self.order[0]] * self.d, bits)
        else:
            q = int(self.d // cap)
            r = self.d - q * cap
            p = self._prefix_costs(bits)
            value = p[q].times_nonnegative(sqrt_interval(cap, bits))
            for i in self.order[:q]:
                z[i] = cap
            if r:
                i = self.order[q]
                z[i] = r
                value = value + sqrt_interval(self.lam[i] * r, bits)
        if value.lower > self.budget:
            status = 'infeasible'
        elif value.upper <= self.budget:
            status = 'feasible_for_pair'
        else:
            status = 'unknown'
        return CapResult(status, value, tuple(z), 'concave_common_cap_envelope')

    def dominance(self, resource_upper=None, bits: int = 96) -> DominanceResult:
        """C3/C5: safe anchor superset. Extra upper bounds are optional.

        A selected anchor i implies 2*c_i*x_i >= sum_j c_j*x_j; multiple
        anchors give a disjunction. This does not imply other x_j are zero.
        """
        bits = precision(bits)
        upper = None if resource_upper is None else tuple(map(rational, resource_upper))
        if upper is not None and (len(upper) != self.n or any(u < 0 for u in upper)):
            raise ValueError('Nonnegative matching resource bounds required')
        costs = tuple(sqrt_interval(l * self.d, bits) for l in self.lam)
        if all(v.lower > self.budget for v in costs):
            return DominanceResult(True, False, (), None, 'pure_vertex_minimum_exceeds_budget')
        if upper is not None and sum(upper) < self.d:
            return DominanceResult(True, False, (), None, 'linear_resource_capacity')
        if self.n == 1:
            return DominanceResult(False, True, (0,), None, 'one_positive_resource_component')
        half = self.common_cap(self.d / 2, bits).minimum
        assert half is not None
        if half.lower <= self.budget:
            return DominanceResult(False, False, None, half, 'dominance_not_certified')
        possible = tuple(i for i, v in enumerate(costs)
                         if v.lower <= self.budget and (upper is None or 2 * upper[i] > self.d))
        return DominanceResult(not possible, True, possible, half,
                               'no_possible_anchor' if not possible else 'strict_half_resource_threshold')

    def _subset(self, subset) -> tuple[int, ...]:
        t = tuple(subset)
        if any(isinstance(i, bool) or not isinstance(i, int) for i in t):
            raise TypeError('Subset indices must be integers')
        if len(set(t)) != len(t) or not t or len(t) >= self.n or min(t) < 0 or max(t) >= self.n:
            raise ValueError('A nonempty proper subset with unique valid indices is required')
        return tuple(sorted(t))

    def subset_value(self, subset, resource, bits: int = 96) -> Interval:
        t = self._subset(subset)
        resource = rational(resource)
        bits = precision(bits)
        if not 0 <= resource <= self.d:
            raise ValueError('Subset resource must be within the fixed-demand interval')
        members = set(t)
        left = min(self.lam[i] for i in t)
        right = min(self.lam[i] for i in range(self.n) if i not in members)
        return sqrt_interval(left * resource, bits) + sqrt_interval(right * (self.d - resource), bits)

    def subset_gap(self, subset, alpha, beta, bits: int = 96) -> GapResult:
        """C1/C5. Only strict lower-bound violations authorize branch rows."""
        t = self._subset(subset)
        alpha, beta = rational(alpha), rational(beta)
        if not 0 <= alpha < beta <= 1:
            raise ValueError('Require0<=alpha<beta<=1')
        endpoints = (self.subset_value(t, self.d * alpha, bits),
                     self.subset_value(t, self.d * beta, bits))
        certified = all(v.lower > self.budget for v in endpoints)
        rows = None
        if certified:
            members = set(t)
            left = tuple(((1 - alpha) if i in members else -alpha) * c for i, c in enumerate(self.c))
            right = tuple(((beta - 1) if i in members else beta) * c for i, c in enumerate(self.c))
            rows = (left, right)
        return GapResult(certified, t, alpha, beta, endpoints, rows)
