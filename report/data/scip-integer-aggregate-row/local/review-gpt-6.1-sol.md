# Independent review: native integer aggregate-row cuts

Reviewer: GPT gpt-6.1-sol, `/root/sol_counts_review`.
Date: 2026-10-27.
Verdict: **approve for the protocol decision run; no unresolved blockers or required code changes.**

Reviewed final commit `9bd4bf672f606ba5d05524170e52a9de11e34a4c` in
`/home/sgusev/worktrees/minlp-scip-integer-aggregate-row`, branch
`feat/integer-aggregate-row`, against frozen baseline
`a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. The worktree is clean.
Producer SHA-256: `9ed387931a5229cac630a97aa79dc634f8a066a07e15f77a18823034a21a3bbd`.
Test SHA-256: `eed2429e9cd42d55b856ec9e2cb6bbc4154959bc660cc02154d5fd368079c9bf`.

I independently reviewed the complete C++ producer, committed tests, public
header, Make/CMake and default-plugin changes, mathematical derivation, local
evidence and PROTOCOL.md. This is a whole-feature mathematical and code review,
not a review limited to a port or final compatibility delta. I made no feature
source edits or remote actions. Approval establishes local readiness, not a
performance decision, publication authorization or permission to merge.

## Findings and resolution

During review I found that initial default-plugin registration was inside
`SCIP_WITH_PAPILO`, although this feature has no PaPILO dependency. Test setup's
manual fallback inclusion masked that missing registration in other builds.
The final commit moves registration outside the guard and removes fallback
registration from both available and unavailable tests; both now require the
default plugin to be present. The optional Boost path is also explicit: CMake
detects supported multiprecision headers independently of exact-solving mode;
Make uses its existing Boost setting. Without them the default-off plugin
remains registered, and explicit enabling reports unavailable and remains off.
I reviewed these changes and independently ran the final full and stub tests.

No unresolved mathematical, source-ownership, cut-validity or integration defect
was found within the stated limits.

## Mathematical assessment

The proof concerns a necessary affine consequence of one enforced quadratic
row. It does not optimize the whole objective or claim a new bound or incumbent.
Other constraints, objectives, continuous variables outside this row and native
restrictions remain with SCIP.

Orient an upper row side as `q=p-rhs<=0`, or a lower side as `q=-p+lhs<=0`.
The code constructs the exact symmetric matrix with square coefficients on
the diagonal and half each cross coefficient off the diagonal. A positive
diagonal pivot defines rational ratios `r[i]=M[p,i]/M[p,p]`, with `r[p]=1`.
Every matrix entry must equal `M[p,p]*r[i]*r[j]`, and every linear coefficient
must equal `l[p]*r[i]`. Thus acceptance proves the full polynomial is
`A0*(r*x)^2+B0*(r*x)+C` with `A0>0`, including all mixed and linear terms.
No floating rank tolerance or square-root factorization enters recognition.

LCM clearing of the ratios and division by the positive GCD yields primitive
integer weights `w` and an exact positive rational quantum `s` such that
`r*x=s*(w*x)`. Since every participating variable has explicit integer type,
`t=w*x` is an integer even when its attainable values have gaps. Substitution
and positive denominator clearing produce `a*t^2+b*t+c<=0`, with integer
`a>0`. Signed weights, rational pivot ratios, nonprimitive initial aggregates,
and negative aggregate values are handled by this same identity.

Completing the square gives `(2*a*t+b)^2<=D`, where `D=b^2-4*a*c`.
For `D<0` there are no feasible integers. Otherwise `2*a*t+b` is an integer,
so its squared bound is exactly equivalent to absolute value at most
`floor(sqrt(D))`. The resulting endpoints
`ceil((-b-k)/(2*a))` and `floor((-b+k)/(2*a))` therefore give precisely the
feasible integers. Signed floor/ceiling division is correct for positive
denominators. This covers negative roots, irrational roots, perfect-square
discriminants, repeated roots and real intervals containing no integer.

An empty interval gives a contradictory affine row. On equality or ranged
rows the producer adds only an oriented convex sublevel consequence; the
original nonlinear row remains to enforce the other side or separated roots.
Replacing an equality by its enclosing interval would be unsound; this code
does not do that.

## Source and publication assessment

All binary64 constants are converted to their exact rational values. The
polynomial reader recursively validates each child before zero multiplication,
cancellation or exponent zero can erase it. Only the documented scalar
polynomial syntax and powers 0/1/2 are admitted. Declared continuous variables
in the inspected row decline, including erased operands; active live variables
must have explicit BINARY or INTEGER type. Binary squares are retained as
quadratic terms, so recognition does not silently depend on a Boolean fold.
The original associated expression supplies an additional eager domain/syntax
guard; all mathematics is derived from freshly captured current coefficients
and sides, so a weakened or generically mutated live row cannot reuse a
stronger original polynomial.

Only global, active, enabled, enforced, checked, nondeleted, nonmodifiable
current nonlinear rows supply authority. A cut valid for that row and declared
integrality remains necessary after arbitrary other model restrictions are
added. Consequently native cliques, holes, implications, other constraints,
pricing, Benders or custom handlers do not require the full-box exclusions
needed by optimum-fixing producers. No feasible-point callback or complete
whole-model source match substitutes for this local implication proof.

Primitive coefficients and both finite endpoints must lie within `[-2^53,2^53]`
before export, so the emitted binary64 integers are exact. No inward floating
root rounding is used. The original nonlinear row is retained. Ordinary SCIP
continues to own tolerances, infeasibility handling, bounds and final status;
the feature does not relabel its result as a rational global certificate or
promise to preserve every point accepted only by an original row's tolerance.

The bit limits apply to accepted rational numerators/denominators and integers;
performed arithmetic combines bounded operands before each size check. Depth,
variable, polynomial and shared work limits bound recognition. Cancellation and
stop exhaustion are latched, and a final stop check precedes each publication.
Failure on a later row cannot invalidate earlier added necessary rows. The
presolver runs once per transformed problem and resets on a fresh transformation.
Separate exact-solving mode is refused. The disabled callback returns after
reading its switch, before model work or allocation.

## Independent checks actually run

1. Ran the proper final CMake Criterion executable
   `/home/sgusev/build-scip/minlp-campaign-20261027/integer-aggregate-row/tests/presol/unittest-presol-integeraggrow --verbose`:
   **19 tests passed**, including the 120-row original grid oracle, live mutation,
   exact export/bit limits, eager zero-domain refusal, owner flags, equality
   retention, concave lower sides and arbitrary other model structure.
2. Wrote external `reviewer_sol_math.cpp`, included the actual final producer,
   and compiled it with UBSan. In a legal presolver callback it tested **2,000
   exact signed three-variable rows against 9,826,000 original grid points**.
   All emitted intervals matched the independent integer polynomial predicate.
   The panel included **445 negative discriminants, 11 repeated discriminants
   and 463 empty intervals**. It also checked **8,040 signed numerator/divisor
   pairs**, an explicit repeated-root aggregate, and exact `2^53` acceptance
   versus `2^53+1` export refusal. No UBSan diagnostic occurred. This instruments
   the included producer/probe, not all shared SCIP dependencies.
3. Independently ran the final unavailable-Boost `stub-tests` executable:
   **one test passed**. Default registration is asserted, enabling returns
   `SCIP_INVALIDCALL`, and the setting remains false. The expected unavailable
   error appears in its output. The separate no-Boost CMake configure evidence
   was inspected; I did not claim to rebuild every optional configuration.
4. Wrote and ran `reviewer_sol_public.py`. It independently computed complete
   original-domain optima for the 12-bit and six-integer targets and a separate
   multiple-choice aggregate/count DP for the 30-bit target. Final public NL
   solves under exact `presolving/integeraggrow/enabled=TRUE` each added one row
   and returned matching primal/dual objectives **8, 17 and -18**.
5. Independently inspected all **16 recorded baseline/off observations**:
   the four observations per instance match status, objective, bound, nodes and
   every recorded LP iteration category. Commands use one thread, node limit
   one and nonbinding 1000-second limits. These are the author's repeated
   processes; I do not claim fresh baseline runs of my own.

An initial public probe hit an in-progress unavailable-stub build during the
author's compatibility rebuild. I excluded that diagnostic from accepted
activation evidence and reran successfully against the completed final build.
No server run or timing claim follows from these local checks. The source census
records zero admissions among 848 selected inputs, with five budget refusals
and one native reader error separate. The final declared affected set is the
entire 848-instance nonlinear/integer header family, including refusals and
recognition overhead; no zero-runtime-activation claim follows from the source
census. The chapter's derivation and local-validation claims match this audit.
Performance disposition,
publication and integration remain for the protocol and root coordination.
