# PB author verification record

2026-10-26. All new claims remain **0/2 independent reviews**. The finite
checks below supplement complete proofs; they are neither broad experiments
nor CI results. No external source, solver, dependency installation,
project-wide verification or CI inspection was used.

Actual commands run from the repository root:

```
python3 -B research-20261026-bound-tightening/directions/pq-repair-bridge/check_exact.py
python3 -B research-20261026-bound-tightening/directions/pq-repair-bridge/check_retained.py --output research-20261026-bound-tightening/directions/pq-repair-bridge/feature-fit.json
```

Both exited 0. The final mathematical checker reports:

```
PB1 full-input cases without column consistency: 502
PB1/PB2 exact convex-mixture cases: 500
PB-X and zero/fixed/nonadditive boundaries: 9
PB4 exhaustive subset-extrema cases: 364
PB3/PB4 direct-vs-sparse row evaluations: 2540
PASS; finite checks supplement proofs and are not independent review
```

The 500 no-column random cases start from independent rational points in
old McCormick fibers; their full q+y repair checks outlet bounds, unit
simplex q, new fibers and both margins. Additional explicit cases verify
narrowed-q rejection, changed-y acquisition and its uncanceled direct-y
objective term. The other 500 cases are convex mixtures of exact states
with narrowed q/y boxes; they test PB1Q's stronger automatic in-box result,
margin preservation and additive-cost equality. Degenerate one-source,
one-outlet, fixed-q and zero-flow boundaries are included. Exhaustive
sign/subset comparisons check PB4; raw duplicate/zero row entries are
included in direct-versus-cached delta checks. These are finite cases, not
a proof of the general operation or bit bounds.

The static checker reports five selected files, pool counts 10,10,17,30,2,
and path counts 329,968,1153,2826,20. Every declared source×outlet pool
rectangle is complete; q boxes are unit; path coefficients are exactly
additive; q/y objective coefficients are absent. No outlet y occurs in a
raw affine row; hence no raw column equality, including a rescaled version,
is present. `feature-fit.json` records every pool's IDs, the exact
alpha/beta cost decomposition, per-column equality-row matches, raw model
hashes and the reused parser's hash. No primal vector, flag or objective
certificate on those files was acquired or inferred.

The static check imports only
`audit/native-structure-fit/check_structure.py`, a standard-library
read-only parser, and invokes its exact `read`, `path_definitions` and
`pq_physical` helpers. It does not call `build` or main, run another
study's experiments or import any solver-bearing pooling module. Its
`--output` option is explicit so reviewers can regenerate into their own
scratch and compare the JSON without writing the frozen package.

Before the full-input extension, an earlier targeted mathematical run
passed 500 mixture cases, 9 boundaries, 364 subset cases and 2540 sparse
row evaluations. The first static run already exposed the missing raw
column rows; that finding changed the next action to full q+y acquisition.
An initial static-filter implementation was corrected before its first
run to avoid converting symbolic INF row bounds to rational numbers.
No failed mathematical claim is hidden by a passing final command.

`sources.sha256` binds the consulted local sources. The parent must freeze
the final producer, scripts, feature-fit and source identities and obtain
two distinct independent full reviews for PB0--PB6, PB1Q and PB-X0--PB-X2.
