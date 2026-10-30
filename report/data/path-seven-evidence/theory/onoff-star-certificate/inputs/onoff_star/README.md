# Exact sufficient on/off star certificates

This isolated kernel computes rational relaxation floors and certifies their
attainment by a complete feasible point. Its producer tries the historical
all-on saturated feed proposal. It is a candidate for independent review;
its tests have not been run.

There are no project imports, model readers, Source objects, ROOT selectors,
native consumers, solver calls, or registration changes in this package.

## Problem and API

The exact input is a builtin tuple:

```python
problem = (feeds, sink, d, offset, rows)
feeds = ((h, c, f, U, a), ...)  # one to 127 feeds
sink = (h, c, f, U)
rows = ((sense, coefficients, rhs), ...)
```

Every container must be an exact builtin tuple. Every numeric input must be
an exact builtin `int` or exact `fractions.Fraction`; booleans, floats,
strings, subclasses, and other coercible objects are refused. Selectors in
points must be builtin integers 0 or 1. Each Fraction's numerator and
denominator must be builtin integers of bounded size, with positive denominator
and gcd one. These checks precede numeric comparison, copying, and arithmetic.

Each block has its own continuous `x` and binary `y`, with `0 <= x <= U*y`.
The objective is `offset + sum(h*x*x + c*x + f*y)`. All `h`, `U`, and feed
`a` must be strictly positive. Signed `c`, `f`, `d`, and `offset` are supported.
The coupling is exactly `x_sink - sum(a_i*x_i) <= d`.

Extra rows use sense `<=`, `>=`, or `==`, with a dense coefficient tuple in
interleaved order `(x_feed0, y_feed0, ..., x_sink, y_sink)`, and the supplied
right side. Rows have no implicit constant; put it in the right side. Rows
are fully checked for attainment, and included in the problem binding, but
are relaxed when computing the floor. An empty `rows` tuple means exactly
that the supplied problem has no extra rows. This API does not certify a
caller's omission of an original model row or a narrower original domain.

Public functions all accept keyword-only `max_work` and `deadline`:

| Function | Result and authority |
| --- | --- |
| `lower_bound(problem, multiplier)` | Exact Fraction floor for any nonnegative multiplier; no attainment claim. |
| `certify(problem, multiplier, point)` | Immutable certificate after replay of every domain, coupling, row, and exact objective equality. Raises `Refused` on failure. |
| `verify(problem, certificate)` | Independently reconstructs the floor and feasibility/equality checks; returns `False` for malformed data, exhausted resources, or failed replay. Never calls `propose` or trusts a producer flag. |
| `propose(problem)` | Certificate for the single all-on saturated proposal, or `None` if that proposal fails. Invalid inputs or exhausted resources raise `Refused`. |

For example, the following is an API illustration, not an execution receipt:

```python
from features.onoff_star import propose, verify

p = (((1, 0, 0, 1, 1),), (1, -6, 0, 3), 0, 0, ())
certificate = propose(p)
# Candidate point: ((1, 1), (1, 1)); lambda=4; floor=objective=-4.
# verify(p, certificate) independently replays the supplied problem.
```

`point` is a tuple of `(x, y)` pairs, feeds first, sink last. A certificate
is `(binding_bytes, multiplier_pair, point_pairs, floor_pair)`, where rational
pairs are `(numerator, denominator)` and point pairs are `((num, den), y)`.
All certificate leaves are immutable builtin integers or bytes. The binding
contains the entire canonical problem, including every row and the offset,
with a version prefix. It is compared by full byte equality, rather than by
hash alone. Original input Fraction objects are not retained. Certificates
are data, not authorization tokens, and are always replayed against an
independently supplied problem. Their byte format is specific to this version.

## Limits and refusals

- At most 128 total blocks including the sink, and 32 extra rows.
- Problem rational components: at most 256 bits each; witness/multiplier and
  certificate components: at most 4096 bits each. Lower-bound multipliers use
  the same 4096-bit limit. Every rational arithmetic result is capped at 4096
  bits. Individual operations have at most two bounded operands; multiplication
  and addition can form bounded temporary components before result checking.
- One all-on candidate, at most four block candidates: off, active zero,
  active capacity, active stationary point within the interval. Endpoints
  cover stationary points outside the interval.
- One operation allowance covers the entire public call: validation, binding,
  proposal, block minimization, and complete replay. `max_work` is a builtin
  integer in `[1, 200000]`; callers may lower it. Work units include structural
  visits and arithmetic checks; they are not time measurements.
- `deadline` is `None` or a finite nonnegative builtin float specifying an
  absolute `time.monotonic()` deadline. The same value is checked throughout
  each call and before successful return. Deadline checks are cooperative,
  between bounded operations. `None` retains finite work and size caps.
- Full canonical binding bytes are capped at 1 MiB. Serialization uses only
  validated bounded builtin primitive data, and can also refuse for size.

`None` and `Refused` prove neither source infeasibility nor absence of a
global optimum. They supply no fallback optimizer. In particular, all-on
saturation can miss the zero optimum, and the stationarity proposal at a
zero-flow sink can miss a different certifying multiplier. The explicit
checker accepts other exact rational witnesses when they satisfy the theorem.

The chapter's theorem permits zero curvature, but this port preserves the
historical source wrapper's stricter **positive** curvature boundary. It
does not claim general on/off-star optimization, strong duality, or a native
primal solution. See the direct proof and handoff in
`work/oct25-consolidation/onoff-star-port/` for provenance and remaining gaps.
