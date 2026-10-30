Optional transport and Monge compilation

This package is new, explicit optional code. It installs no default, edits no
input, and imports no solver when `transport` is imported. Tests are authored but
unrun. Native activation, correctness qualification and performance are pending.

Use the existing feature import path to import `transport`. Internal imports are
package-relative. Native calls use the caller's corrected Discopt environment,
`scip_runtime.new_model` and the existing `scip_poly.reader` bridge. The latter
requires the current pinned SCIP10.1.0 runtime; this port does not load R183's
SCIP10.0.2 library or its hard-coded shared-library hash.

The exact declared-source API is:

```python
from fractions import Fraction as F
from transport import Source, Row, compile_plan, verify_plan, compile_model
source = Source(
    ('x0', 'x1', 'y0', 'y1'),
    (((0, 2), F(1)), ((0, 3), F(2)),
     ((1, 2), F(2)), ((1, 3), F(1))),
    (Row('==', (((), F(-1)), ((0,), F(1)), ((1,), F(1)))),
     Row('==', (((), F(-1)), ((2,), F(1)), ((3,), F(1))))))
plan = compile_plan(source, form='monge', deadline=absolute_deadline)
verify_plan(source, plan, deadline=absolute_deadline)
target = compile_model(source, plan, deadline=absolute_deadline)
```

`absolute_deadline` is an absolute `time.perf_counter()` deadline selected by the
caller. Pure calls also accept None, with fixed work/input limits. Source is an
immutable declared exact minimization problem with complete binary0/1 domains,
distinct names and original coordinate order, a quadratic objective and ALL
original affine rows. It is not an NL admission token. Coefficients must be exact
integers or Fractions, never implicit floats. A Row is a polynomial residual
against0, with sense `==`, `<=` or `>=`. Source preserves quadratic squares; their
idempotence is a separate integer rewrite only when a plan actually applies.
Source signature binds names, effective domains, sense, all rows in order,
objective and immutable identity words. `Source.check_point` checks an exact
binary assignment against all original rows; `Source.residuals` instead evaluates
an unrounded vector exactly and reports residuals without a tolerance claim.

Forms are `center`, `transport_full`, `transport_sparse`, `ordered_metric`, and
`monge`. Group extraction selects disjoint exact equal-coefficient cardinality
rows, smallest support first, with2–16 coordinates. Centering may use general
cardinalities. Every other form requires both groups to be one-of. Unsupported
blocks remain in the original residual objective. A full unsupported/nonmatching
source has status `no_change`; compile_model then preserves the original objective
and rows exactly, including original squares and nonexportable coefficients.

The mathematics is conditional and local to each rewritten block:

- For fixed-cardinality groups, exact row/column centering preserves the objective
  on their real fixed-sum slice. Replacing squares uses binary idempotence.
- Full transport uses the anchor-eliminated marginal lift. Sparse transport keeps
  only nonzero centered cells, nonnegative residual supplies/demands, and a
  complete finite Hall family on the zero-cost complement. A verified nonzero
  support cover has size at most10; larger covers abstain. Closed neighborhoods
  and strict inclusion dominance preserve the same projection. Isolated support
  rows/columns use original domain bounds instead of extra nonnegativity rows.
  Empty residual blocks become affine rewrites with no lift variables or rows.
- Ordered metric recognition verifies the original complete square cost table in
  its existing common label order, with nonnegative gaps; zero gaps are omitted.
  Quantile coupling proves the tail absolute-value LP equals the full pairwise
  transport LP at every fixed fractional marginal.
- Rectangular Monge checks every mixed difference
  `D[i,j]=B[i,j]+B[i+1,j+1]-B[i,j+1]-B[i+1,j]` and requires all D<=0. The identity
  is the first-column/first-row affine part plus `sum D[i,j]*X[i]*Y[j]`, where X,Y
  are tails. For D=-w, replace that term by
  `(w/2)*abs(X-Y)-(w/2)*(X+Y)`. Quantile coupling simultaneously attains all
  products `min(X,Y)`, proving the same full-transport block LP value. Only
  nonzero mixed differences need auxiliaries. A positive mixed difference
  abstains; a negative epigraph coefficient is never exported. The compiler
  selects the block only if its nonzero curvature count is below its original
  nonzero pair count. It does not search label permutations.

Original decisions and every original affine row remain. These LP statements
are about independent block transport at fixed marginals, not nonlinear objective
values at fractional points, arbitrary solver cuts, time to optimality or a
no-regression guarantee. Extra affine source rows do not invalidate the local
formulation equivalence. The separate signed-curvature cover/min-cut oracle
requires NO extra side constraints; it remains theory only and is not included.
Profile quotient, arbitrary tree/crossing-cut metrics, exact LP multiplier repair,
native bound certification and changing solver defaults are also outside this port.

Plan replay reconstructs groups and every original block from Source, including
its exact coefficients, anchors and residual support. It checks the original
entrywise affine/metric/Monge identities, source-derived Hall graph and complete
closed cut family, then the entire compiled objective. It does not validate a
plan using its own edge list as the source. Full plans, sparse plans, empty blocks,
changed coefficients, stale rows and changed column order all use the same check.
All mathematical guards use explicit exceptions, including under Python `-O`.

Native construction is explicit:

```python
from transport import build_scip, build_discopt
result = build_scip(source, form='monge', deadline=absolute_deadline)
# build_discopt has the same signature. An optional plan= argument is reverified.
if result.handle is not None:
    with result.handle as owner:
        answer = owner.solve(time_limit=complete_seconds, threads=1)
```

Build returns status `applied`, `no_change` or `declined`, a reason, and a handle
only for a completed checked construction. Native builders require a finite
absolute deadline; omitted/None deadlines decline before native imports/work. Both builders preflight all target
coefficients and normalized RHSs before native imports/model creation. Each
builds a fresh private model; neither accepts/mutates an existing native model.
Any ambiguous partial construction is discarded. A cleanup failure raises rather
than returning uncertain state. Handle.close is explicit and idempotent; callers
may use a context manager. Discopt modeling construction launches no solver process.

SCIP final readback checks every named original/lift variable and domain, complete
row set and normalized row polynomial, original objective offset and stored linear
objective, and the quadratic residual objective carrier if needed. A native array
reordering is mapped back to certified requested names. Discopt reads its stored
objective and every normalized zero-rhs row back through the existing exact
expression parser and checks variable order/domains. These checks detect changed
constant elimination and coefficient aggregation even when every input scalar is
individually representable. Unsupported native forms decline. Build and solve
revalidate the plan and target; applied NL owners repeat the shared full raw-model
comparison on their retained actual theorem model and verified ordinal mapping.

Handle.solve accepts one thread and one positive complete allowance measured from
builder/reader entry. It must begin while the existing owner is live; an expired
owner cannot be revived by a larger limit. The solve deadline is `started+time_limit`,
never `now+time_limit`. Revalidation, preflight, native getters, variable/row/objective
mutations, parameter calls and optimize/solve have deadline checks before work.
Remaining solve time is recomputed after preprocessing/readback and parameter
setup. No fresh postsolve receipt/readback allowance is created. Calls already
started can finish late; then no later getters, mutations or solve are started.
Cleanup is allowed after expiry. The external root watchdog is still required.
Owners are single-solve and close on validation/call failure.

The result preserves the existing numerical native status/objective/dual, raw
original coordinates/residuals and separately checked rounded source assignment.
`native_bound_valid` is a NEW explicit numerical validity key: Discopt requires its
own `bound_valid` plus a finite supplied bound; SCIP uses its finite non-infinity
native global-dual getter. Invalid/missing bounds are withheld. This is not an
exact dual certificate. New `original_columns` and `source_authority` keys distinguish
original ordinal labels and `verified_raw_model` versus `declared_exact_problem`.
All prior result keys remain. A worker using a fixed schema or finite-number-only
validity needs reconciliation; compatibility is not inferred. Augmented-model
Discopt dual/KKT reports are withheld. Do not drive or mutate the model concurrently.

NL entrypoints are gated on the new shared utility:

```python
from transport import read_scip, read_discopt
with read_scip(path, enabled=True, form='monge', budget=preprocessing_seconds,
               deadline=absolute_read_cap) as read:
    if read.handle is not None:
        answer = read.handle.solve(time_limit=complete_seconds)
    else:
        # read.model is the unchanged ordinary model, owned until read.close().
        # Ordinary native solving, if desired, stays with the caller.
        pass
```

Both public readers have the explicit signature
`(path, *, enabled=False, form='monge', budget=.5, deadline=None)`.
`deadline` is a finite absolute `time.perf_counter()` cap, inherited unchanged
from the caller's clock domain. The effective READ cap is the smaller of that
cap and public-entry time plus `budget`. Without an inherited cap, the relative
budget starts at public entry, before lazy admission imports; it is never rebased
at `_read` entry. Checks precede and follow that lazy import, guard downstream
admission/native/fallback work, and dispose a returned owner if publication is
late. An expired cap cannot be revived by a positive budget. Callers pass
`min(D, O)` when enabled and `D` when disabled; OFF never consults an expired O.
For root's prospective Q1V3, ON uses its actual `O-now <= 1` and OFF `D-now`,
without a positive floor or renewed allowance. The one applied solve still uses
`time_limit=D-handle.started` with the caller's `now<D` guard. READ expiry cannot
be revived to enter that solve. Existing cooperative-call/watchdog limits apply.

The default is `enabled=False`, using the ordinary reader without transport
recognition. Read budgets are finite and guard ordinary native entry too. Enabled
calls first require shared `source_admission.admit_source` with affine-row/power
capabilities, then MANDATORY `verify_imported_model(receipt, actual_theorem_model,
deadline=...)`. This full exact comparison checks raw O+G, every J coefficient and
row side, objective sense, original domains and operator/domain structure. Two
agreeing imports never establish raw authority. There is no importer-version or
polynomial-only bypass.

Only a successful full check with a non-None `OrdinalMapping` permits Source
construction and group extraction. Source is derived from the verified RAW table,
not an imported polynomial. Original `.col` labels remain unchanged metadata;
selected internal x0,x1,... model ordinals are independently verified. Mapping,
actual theorem model, complete raw table and receipt are retained privately and
rechecked before publication/point claims. Returned coordinates are in original
ordinal order. `Read.mapping` is an observed mapping at return, not authority over
a later-mutated ordinary model.

The shared checker may refuse nonlinear/opaque imported model views or mathematically
equivalent operator rewrites. Such refusal blocks NL transport; no alternative lossy
capture is tried. The subsequent transport class is narrower still: complete raw
zero-one integer/binary domains, minimization, affine rows and a domain-free
quadratic polynomial. Raw log/exp, variable or zero divisors, non-square powers,
and partial-domain operands under zero factors/powers are unsupported and decline.
Original row senses remain in Source; exact coefficient/constant negation permits
native `>=` to `<=` normalization. This is not sense reversal or tolerance matching.
Current nonlinear NL activation/parity is UNQUALIFIED and may conservatively decline;
explicit declared Source algebra remains available for its stated input problem.

SCIP also audits its ordinary native view against the verified raw Source, including
objective-carrier elimination and all original affine rows. Its retained theorem
model is a separately imported object that must pass the SAME full raw checker.
Discopt's actual ordinary theorem model is checked directly. Applied owners retain
the checked Discopt theorem model for raw-equivalence revalidation; it is not solved.
A verified nonmatch returns the same untouched ordinary object before export.
Refusal can return that ordinary object only while its byte receipt is still current
and within deadline. Ordinary fallback is not a raw-feasibility proof; the underlying
importer can be lossy. Source change, final expiry or ambiguous release discards
uncertain private state and raises. No current-experiments/harness code is edited.

Raw constants use the exact binary64-derived values specified by the shared checker.
Snapping `1.0000000000000002` to1 or dropping a tiny O constant is a model change,
not a decimal-versus-binary convention. Such mismatch must refuse before recognition.
Historical R183 decimal-literal evidence remains separate.

Fixed scope limits include4096 source variables/rows,100000 total source terms,
4096-bit rational intermediates,5 million cooperative compiler checks,16-coordinate
groups, Hall dimensions64/cover10,16384 total target variables and32768 target
rows. Existing native reader/expression parser limits also apply. None is a process
memory cap or a hard wall-time guarantee. No resource manager or heavy-job lock is
created; root owns costly execution through its audited existing shared lock.

Authored tests cover tiny exact assignments and independently enumerated
transport/LP vertices, rectangular curvature, zero support, all64 support graphs
on2x3 with1152 mass pairs, adversarial missing Hall conditions, stale/tampered
plans, extra source rows, unequal cardinalities, nonexportable2^53+1 derived
coefficients, stored-native constant changes, partial-model cleanup and unchanged
no-match paths under `-O`. They remain unrun. New P0/P1 tests add the literal lossy applied-path counterexample,
near-unit J/G of both signs, tiny O+G constants, row sides, original labels/ordinals,
partial-domain operands, stale theorem models, both-consumer variable/row/preflight
expiry, expired getters/owners, SCIP parameter expiry and no renewed postsolve
allowance. All imports/tests/native/build/jobs for these repairs are UNRUN.

R183's84 capped-quality records remain historical evidence:65 certified rounded
assignments,65 raw replays with7 nonzero residual vectors, and19 no-incumbent
outcomes. They qualify neither this port nor the new rectangular extension.
