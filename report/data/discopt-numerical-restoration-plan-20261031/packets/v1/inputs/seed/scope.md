# Next Discopt availability correction: bounded static scope

The next step should separate exact source meaning from numerical solving
policy. Keep the reviewed source capture, exact affine forms, original row and
column identity, private-domain lineage, deadline and final-publication checks.
Add a clearly named numerical-primal and numerical-value contract, then connect
one admitted LP/MILP route to the existing numerical backend. Do not reopen all
legacy algorithms or make rational witnesses a prerequisite for ordinary
numerical MINLP solving.

Before production work, obtain a small source-bound diagnostic sample with the
unchanged candidate's returned error, route and existing scope fields. The
artifact omits those fields. None of its individual errors can be assigned to
the restrictions below from this static inspection. This memo supplies no
implementation release or SOURCE/DATA vote.

The inspected sources are baseline `8740242d1688072bd9b444cc106a5b2370ccad86`
and PR30 `ef4ab0d18d430cbd432eee2e9b21202f4dbea30c`, read from immutable Git
objects. Both final SOURCE25 reviews pass within their expressly narrower
contracts. The completed run is still preliminary DATA in the inputs to this
memo. I use it to motivate an investigation, not to supply a new acceptance.

## Three concrete restrictions to distinguish

First, the new ordinary dispatcher never invokes the historical solve body.
`Model.solve` and `solve_model` retain their bodies behind the new decorator,
but `solve_entry` uses their signatures only. It rejects nonlinear rows before
search. Twenty legacy solver entry bodies are explicitly suspended. Removing
one decorator would neither restore all those bodies nor make their affected
collectors safe.

Second, numerical points must currently satisfy every affine row with zero
exact residual. Consider the admitted real LP

\[
\min 0\quad\text{subject to }3x=1,\quad 0\le x\le1.
\]

It is feasible at the real rational point `1/3`. Every finite binary64 value
is dyadic, so it has the form `k/2^e`; equality would require `3k=2^e`, which
is impossible. The nearest binary64 approximation has exact row residual
`-1/2^54`; its next higher neighbor has residual `1/2^53`. Exact projection
declines a nonexportable endpoint and retains weaker bounds, then the strict
point gate rejects every possible binary64 point. This proves an availability
obstruction in the declared contract without executing the solver. It does not
explain any named benchmark error.

Third, exact point-value export is also mandatory for ordinary numerical
objective and operand delivery. `point_value` calls `Rational::export`, and
`CheckedPoint::Affine.numerical` does the same. A product or sum of binary64
inputs need not itself be binary64-representable: `3*float(1/3)` is exactly
`1-2^-54`. Export refuses that value. Replacing only the row predicate would
leave this separate numerical-delivery restriction. A numerical view should
round a value under an explicit numerical contract while the exact form stays
the authority for source collection and inference. It must never restart the
old ordered floating coefficient collector.

## Recommended numerical-primal contract

For a captured original affine row, compute its residual from the canonical
exact form,

\[
r_i(x)=c_i+\sum_j a_{ij}x_j-b_i.
\]

Let `tau_i(x)` be the route's explicitly selected, finite, nonnegative numerical
feasibility allowance. A numerical-primal verdict compares `r_i`, `-r_i` or
`abs(r_i)` with that allowance according to the original row sense. The residual
comparison can use the native rational form and the exact stored value of the
allowance. This retains source meaning and avoids a rounded residual changing
which row was checked. It deliberately does not assert `r_i=0`.

Use the existing documented feasibility policy rather than inventing a looser
constant. The legacy model checker includes row mapping, scale handling and a
small-gradient/distance cap; the raw LP/MILP checker uses its own matrix policy.
Those are not interchangeable merely because both have tolerances. The first
implementation should explicitly choose the contract of its admitted route,
retain its boundary regressions, and judge the *original* rows after integral
columns have been snapped and binary membership checked. A coherent native
residual comparison can serve the ordinary and validation owners; it need not
grow into a new general proof framework.

Keep separate authority:

- An exact-feasible verdict continues to mean that the original strict row,
  domain and type checks passed.
- A numerical-primal verdict means that the original source passed the named
  numerical allowance. It can support numerical search and primal reporting;
  it is not an exact feasible witness or automatically an exact objective upper
  bound.
- A verified dual/global bound retains its own source and backend provenance.
  It must not be created from the primal tolerance verdict.
- Numerical convergence and exact/global certificate claims must keep their
  distinct scopes in result fields and benchmark records. A status change
  alone must not manufacture a successful source certificate.

The ordinary numerical objective path should likewise have a rounded scalar
delivery from the captured source, separate from `exact_value`. Strict exact
coefficient export, exact inference and exact-value APIs remain strict. Partial
domain checks still inspect every reachable original child; a finite masking
parent must not hide undefined logarithms, roots or division. Overflow, malformed
source and exhausted ownership remain refusals. No unlimited arithmetic fallback
or reset allowance is proposed.

Rational repair or symbolic witnesses can later strengthen selected certificates
where they are cheap. They are not a requirement for returning useful numerical
points on every problem. A general tolerance-to-exact-feasibility error bound or
universal rational reconstruction would be a much larger project and is outside
this first correction.

## Smallest useful route restoration

After the policy is documented and reviewed, first retain the existing affine
LP route and add an admitted **affine-objective, affine-row MILP adapter**. The
raw `lp_milp_highs.solve_milp_std` implementation is byte-identical at the two
inspected commits, but the new ordinary owner does not call it. Integer affine
models instead enter Cartesian enumeration plus feasibility LP/SLSQP and have
global bounds explicitly withheld. A direct adapter can avoid that new search
cost without rebuilding all legacy B&B machinery.

The adapter should receive only the exact captured matrix/objective/offset,
original integer-column mapping and private numerical work arrays. Reuse the
current standard-form extractor's row/column/slack map; do not call suspended
algebraic, tape-probing or quadratic collectors. Keep the operation's remaining
deadline across the backend and its cross-solves, the scoped thread request,
original-source final point check and final-publication validation. The original
live model must not become the backend's mutable work model.

There is a real certificate-policy boundary. The unchanged MILP backend labels
its general tree bound `highs-fp`, uses presolve-free/form cross-checks and an
NS-safe root check, and has explicit refusal/demotion cases. Those checks do not
turn a floating tree bound into an exact rational tree proof. Reuse that
existing numerical contract only with its actual provenance and source-bound
qualification. Do not relabel it `exact_affine`. If ROOT elects a stricter bound
policy, retain only independently verified bounds and close certificates only
where that stronger authority supports them. Either policy must be explicit;
neither silently transferring old certificates nor demanding a new proof of the
entire numerical solver is appropriate for the known affine-source repair.

This first route will not restore all MINLP families. Its potential payoff is
conditional on authentic admitted models and measured saved work. Current
artifacts contain no route census, so no corpus coverage or speed gain is
predicted.

## Source-owner map

| Owner in the frozen candidate | Keep or change in the next bounded scope |
| --- | --- |
| Native `exact_affine.rs` forms, row projection and original-domain attribution | Keep exact source/inference authority. Add numerical row/value delivery only as a distinct contract; preserve existing strict methods. |
| `expr_bindings.rs` capture, immutable scalar buffers and proof inputs | Keep capture/publication/deadline hardening. Validate any new numerical allowance before conversion; no arbitrary user callbacks or mutable proof vectors. |
| `_source_capture.py` operation | Keep common source, sticky stronger failures, nested/final validation and cumulative allowance. A numerical capability decline is not permission to catch a latched source failure and continue. |
| `_certified_solve.py` dispatch, `_checked_point` and result publication | Own the admitted numerical-primal/value policy and direct LP/MILP route. Preserve result/cache withdrawal on source change or expiry. |
| `validation/feasibility.py` | Share the selected source-aware numerical row predicate where the same contract applies; preserve original row mapping, binary/integer and small-row protections. |
| `_relax/problem_classifier.py` exact affine extraction | Keep exact coefficients, original rows, senses, offsets and sparse layout. No numeric-probing fallback or threshold deletion of a nonzero term. |
| `solvers/lp_milp_highs.py` raw numerical kernel | Reuse as an existing numerical backend after source mapping and deadline tests; preserve `highs-fp`, NS and refusal provenance. No unrelated backend redesign is proposed. |
| Native presolve pass adapters | Existing suspended adapters already return charged no-effect deltas; exact affine projection can coexist with structural nonlinear-row declines. They need not be reenabled to run an affine numerical backend. |
| Legacy Python model-mutating presolve, global/nonlinear/QP paths | Keep suspended for this first adapter. Restoring them needs an explicit source/derived-model and consequence map; removing top-level guards is not a repair. |
| Frozen benchmark worker | Current output omits the needed route/error/scope fields. Add only a separately qualified diagnostic record first; do not silently alter the original decision recipe or reinterpret its generic errors. |

## Genuine NL open bounds are a separate issue

The frozen NL parser initializes open sides to actual `-infinity/+infinity`.
Its free marker retains those values; one-sided markers set only the stated
side. `model_from_repr` forwards the parsed values explicitly to scalar variable
construction, and the immutable bound setter does not change them. The finite
`abs(bound)>=1e19` capture guard therefore does **not** reject those genuine
infinity markers. Infinite rest arithmetic can cause a local exact-projection
decline without changing the incoming box.

The Python convenience default `+/-9.999e19` is a distinct finite-sentinel
convention. Explicit large finite NL bounds are another distinct case. Do not
turn them into infinity by magnitude. Diagnose actual stored sides and refusal
reasons first. Only if a consequential source is authenticated should a later
change admit explicit large finite bounds with a backend interface that preserves
them, or preserve bound-kind provenance where needed. A general new provenance
layer is not justified by the current artifact alone.

## Bounded sequence and milestones

1. **Unchanged-candidate diagnostic.** Use at most twelve separately charged
   ordinary processes as a proposed initial ceiling, with one existing solve
   per process and no internal monkeypatch. Export already returned error,
   route, source/primal/certificate scope, named delivery counters and the small
   source/profile identifiers. Choose actual cases across early errors,
   near-cap errors/slowdowns, warning/no-warning and feasible-only outputs, plus
   the semantic controls below. Selection must be frozen from observed data,
   not tuned to a favorable result. A broader source/admission census, if useful,
   must have its own counted acquisition scope. No diagnostic runs in this memo.
2. **Theory/report decision.** Record the numerical-primal and rounded-value
   contracts, the `3x=1` obstruction, existing tolerance ownership and bound/status
   provenance before code. Review the changed contracts; unchanged capture and
   exact-affine proofs retain their existing authority.
3. **Coherent first implementation.** Change only the numerical point/value
   boundary and admitted LP/MILP adapter needed by that contract. Keep unrelated
   suspensions and all stronger refusal/publication rules. If policy and adapter
   are separate PRs, bind the combined head for qualification; do not test one
   and publish another. No implementation or release is granted here.
4. **Distinct semantic regressions.** Require non-dyadic `3x=1`; a representable
   exact cancellation equality and its false restriction; a nonzero tiny
   coefficient; a genuinely violated nearly flat row; post-snap big-M binary
   feasibility; a nonrepresentable numerical affine objective; masked undefined
   nonlinear children; source mutation/copy/cache and earliest/final deadline
   controls; and original row/slack/offset/sense mapping. These are distinct
   contracts, not repeated implementation-shaped tests.
5. **Real ordinary/corpus evidence.** Require native ordinary LP and MILP
   activation, returned point and bound provenance, retained original-domain
   cancellation controls, and exact source/runtime bindings. Select small
   authenticated official examples in each newly admitted class before another
   full comparison. Parser admission or a helper test is insufficient. Measure
   capture/check/backend cost with status/quality; do not count merely faster
   failure as payoff. A two-source full comparison follows only when ready.
6. **Next nonlinear family, separately.** If actual source maps justify it,
   add numerical nonlinear-row point delivery on detached canonical callbacks,
   preserving partial-domain and row mapping rules. This can restore useful
   primal search without granting global certificates. Then select one existing
   bound-producing family, such as a qualified quadratic/convex route, with its
   own source and consequence contract. Do not reopen all twenty legacy entries
   or all nonlinear presolve transformations in one change.

ROOT can authorize these bounded next steps under the user's ongoing campaign;
this memo does not impose another user-confirmation loop. ROOT retains the
theory/report/code gates and experiment release. Both feature holds and all
baseline/default/tag/merge boundaries remain unchanged.

## Evidence and limits

The fresh static audit passes 566 checks, including 476 protected-file checks,
69 exact captured inputs, AST entry/body comparisons, the twenty suspended owner
map and small exact-arithmetic checks. `static-checks.json` binds the results.
The retained raw LP/MILP backend and NL parser are identical at the two source
commits. The whole numerical backend, nonlinear compiler, corpus or physical
runtime was not requalified. No native program, numerical library, solver,
archived checker or saved ROOT program ran. No source, shared report, Git ref,
workflow, experiment or PR changed. These findings are a bounded static scope,
not a third SOURCE review, official DATA review, speed claim or code-ready vote.
