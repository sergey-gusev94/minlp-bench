# Independent review: Discopt integer aggregate-row cuts

Reviewer: GPT gpt-6.1-sol, `/root/sol_counts_review`.
Date: 2026-10-27.
Verdict: **approve for the protocol decision run; no unresolved blockers or required code changes.**

Final reviewed commit: `32625d85c40617f7976871ee53bfb7a08f90db8b`, branch
`feat/integer-aggregate-row`, worktree
`/home/sgusev/worktrees/minlp-discopt-integer-aggregate-row`, from frozen
baseline `8740242d1688072bd9b444cc106a5b2370ccad86`. I verified that merge base
and the clean worktree. I made no feature-source edits or publication actions.

SHA-256 bindings:

- `python/discopt/_integer_aggregate_row.py`:
  `3eaaf28b1702a350d08da4ad934533a238764f01b1fece0e32f4187791874716`.
- `python/discopt/modeling/core.py`:
  `d9d4114e10adb977dad426bbda31c990480c1c7e2c7eeadca7cdf95e1327f4c4`.
- `python/discopt/solver.py`:
  `5aa8655c8a96f359c51006504849d816963f962f456beba755eb1f388e0bdf95`.
- `python/tests/test_integer_aggregate_row.py`:
  `0a44bf0b9f37da3f122860f771ad3fb68d5944fea6ba3fec30568fad9667d548`.

I independently reviewed the complete 363-line producer, all 341 test lines,
both public integration sites and surrounding solve ownership/timing code,
the exact coordinate resolver, mathematical derivation, local evidence and
PROTOCOL.md. This is a complete mathematical and implementation assessment,
not an approval based on the native port or another review. It establishes local
readiness, not performance benefit, publication authorization or a merge decision.

## Findings and resolution

I identified two integration issues in the initial `17ced171` revision:

1. `presolve=False` still allowed this root presolver. The final implementation
   extracts the complete signature-bound request, including Model.solve's
   `**kwargs`, and declines before recognition for that request. Actual public
   and direct regressions forbid the recognition function and verify the
   ordinary path is used.
2. Direct `solve_model` deducted preprocessing from its budget but omitted it
   from reported wall/Python time. Its inner solve clock starts after the row
   decorator, and the outer timing stamp preserves a nonzero returned wall.
   The final implementation includes preprocessing at both entrypoints. The
   active-model guard prevents nested duplicate work and double deduction;
   controlled-clock regressions verify once-only totals.

I reviewed the entire corrective diff and independently reran final tests and
oracles. No unresolved correctness, ownership, option-contract, arithmetic or
accounting defect was found within the documented scope.

## Mathematical assessment

This feature derives a necessary affine consequence from a quadratic constraint
on explicitly integer coordinates. It retains every original row and objective.
It supplies neither a standalone optimum nor a new incumbent or independently
certified objective bound. Other model structure may remain arbitrary.

Orient the relevant row side as `q<=0`. Its symmetric matrix has square
coefficients on the diagonal and half each cross coefficient off-diagonal.
A positive diagonal pivot defines rational ratios `r[i]=M[p,i]/M[p,p]` and
`r[p]=1`. Every matrix entry and linear coefficient is checked exactly against
`M[p,p]*r[i]*r[j]` and `l[p]*r[i]`. Acceptance therefore proves the full
polynomial equals `A0*(r*x)^2+B0*(r*x)+C`, with `A0>0`. Rank-two residuals and
unaligned linear terms cannot be silently discarded.

Clearing the ratios' denominators by a positive LCM and dividing the resulting
weights by their positive GCD gives a primitive integer vector `w`. The exact
positive rational quantum `s` satisfies `r*x=s*t`, where `t=w*x` is integer.
Substitution and positive denominator clearing give integer coefficients
`a>0,b,c` for `a*t^2+b*t+c<=0`. The attainable aggregates may have gaps;
equivalence over all integer t remains valid on that subset.

Completing the square yields `(2*a*t+b)^2<=D`, where `D=b^2-4*a*c`.
Negative D implies no feasible integer. Otherwise `2*a*t+b` is integer, so the
condition is exactly absolute value at most `isqrt(D)`. The implemented lower
endpoint `ceil((-b-k)/(2*a))` and upper endpoint `floor((-b+k)/(2*a))` are
therefore exact. Python floor division and the signed ceiling identity handle
negative endpoints correctly. Irrational roots, repeated roots, negative
discriminants and real intervals with no integer need no floating rounding.

Concave lower sides are negated before recognition. On equality, only an
oriented convex sublevel consequence is added and the original two-root
condition remains. A reversed interval gives an implied contradictory row;
it is not an unsupported claim of original infeasibility. A normal interval
is a necessary consequence even when other rows, callbacks or native domain
restrictions further reduce the feasible set.

## Source and integration assessment

Constants are interpreted as exact binary64 rationals. The recursive reader
eagerly parses children before cancellation, zero multiplication or exponent
zero can erase a domain-bearing operand. Unsupported functions, division,
parameters, higher degree, noninteger powers and continuous row factors decline.
It accepts only model-listed declared integer/binary scalar coordinates,
unambiguous full integer-array sums, and scalar array indices. Negative and
multidimensional indices use the existing exact flat-index resolver; coordinate
ordering follows model declaration order. The original source is never replaced.

Variable, depth, monomial, shared-work and rational/integer bit limits bound
recognition. Arithmetic combines bounded operands and checks normalized results
and LCMs incrementally. The solve deadline bounds recognition and is rechecked
before row publication. A refused row does not invalidate earlier exact
implications. Primitive weights and both endpoints must fit `[-2^53,2^53]`,
so the transported binary64 integers are exact. There is no inward floating
root rounding. Subsequent numerical feasibility tolerances and certificates
remain ordinary Discopt semantics; this feature does not promise to preserve
every point accepted only by an unstrengthened nonlinear tolerance.

The shared lazy decorator sits inside existing model ownership scopes on both
`Model.solve` and direct `solve_model`. Both sites are necessary because the
model-level convex route can finish without the direct dispatcher. The off
branch only reads its environment switch and imports no feature. The enabled
path computes and appends necessary rows before the ordinary solve. A context
variable prevents duplicate augmentation on the same model. Original constraints,
variable domains and objective are restored by the outer ownership scope on
success and exception; generated rows retain no persistent model authority.

Named engines, decomposition, initial points, backend options and callbacks
continue through the original signature; this operation adds valid feasibility
rows rather than choosing an alternative solver. Explicit disabled presolve,
warm-start duals and sensitivity requests use the ordinary path. Time spent
recognizing and materializing cuts is deducted from the solve allowance and
reported once in wall/Python totals at either public entrypoint.

Appending cuts preserves every original constraint index. I also inspected the
explicit decomposition structure consumers: current Benders/GBD uses the
unchanged complicating-variable names; current Lagrangian extraction rejects
the retained nonlinear source row before consuming its per-row block map.
I found no newly invalid supported request there. This is an assessment of the
current owning engines, not a promise to remap arbitrary future row-index data.

When rows are added, untransported original-row duals, bound duals, KKT data,
infeasibility certificate, solve report and POUNCE QP iterate are withheld.
The primal point, original objective, status and native global bound remain
ordinary solver outputs. There is no independent bound-source or result
publisher. Extra restrictions cannot invalidate the local row implication,
so whole-cube/whole-objective source guards would be unnecessary here.

## Independent checks actually run

Runtime: `/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python`,
with branch `PYTHONPATH` and single-thread OpenBLAS/OpenMP settings.

1. Independently ran
   `python -m pytest -q python/tests/test_integer_aggregate_row.py` on the final
   worktree: **27 tests passed in 0.75 seconds**. The only warning is the known
   missing pytest-timeout configuration plugin. These include 120-row truth
   oracles, both actual solve entrypoints, nested ownership and exception
   restoration, caps, exact coordinate handling, diagnostics, named requests,
   disabled presolve and once-only timing. The earlier 23-test revision also
   passed when I ran it before requesting the integration fixes.
2. Newly wrote external `reviewer_sol_oracle.py`. On the final source it checked
   **400 independently generated signed/dyadic three-variable models at all
   1,350,000 original grid points**. Inputs included permuted scalar declarations,
   multidimensional negative array indices, heterogeneous dyadic aggregate
   weights, convex upper sides, concave lower sides and equality consequences.
   Every emitted interval matched the independent scaled-integer polynomial
   predicate for the appropriate sublevel side. The panel contained **76
   negative discriminants/empty intervals and one repeated discriminant**.
   Original row senses remained unchanged. No production recognizer or root
   formula supplied the original-point truth oracle.
3. Newly wrote and ran `reviewer_sol_public.py` under exact candidate option
   `DISCOPT_INTEGER_AGGREGATE_ROW=1`, with concurrent MILP cross-check disabled.
   All three actual NL targets added one interval and completed with native
   objectives and bounds within `1e-6` of **8, 17 and -18**. I had independently
   recomputed these original-target references using full small-domain
   enumeration and a separate 30-bit state DP in the companion native review.
   Every public model's original row identities were restored after solving.
4. Ran a fresh disabled public solve in a separate process and verified
   `discopt._integer_aggregate_row` never appeared in `sys.modules`.
5. Independently checked the stored **16 baseline/off observations**. Four
   observations per instance agree exactly in status, objective, bound and
   nodes, with deterministic mode, single-thread settings, concurrent cross
   disabled, node limit one and nonbinding time limit 1000. Those are the
   author's repeated processes, not fresh baseline reruns of my own.
6. Independently ran `git diff --check` against the frozen baseline: passed.

No project-wide verification, server run, speed claim, push, PR or merge is
implied. The independent source screen reports 848 sources, no parse errors and
zero recognitions. The affected declaration conservatively retains that entire
structural header superset to include recognition overhead; it is not selected
using improved outcomes. Zero source-only recognition is not a runtime
activation proof. Constructed checks establish correctness and activation,
not benchmark usefulness. Protocol performance and integration decisions
remain pending under root coordination.
