# Independent review: SCIP integer aggregate-row cuts

Verdict: **APPROVE** `9bd4bf672f606ba5d05524170e52a9de11e34a4c`.

Reviewer: `/root/diagonal_attainment`, independent of both implementation authors. This review made no solver source edits, remote writes, publication or benchmark dispatch. The worktree was clean at the reviewed commit. Approval concerns code, mathematics and local contracts; it is not a performance decision.

## Mathematics

I checked the complete implementation and re-derived the reduction. For a chosen row side, exact binary64-to-rational capture gives `q(x) = x^T M x + l^T x + c <= 0`. A positive diagonal pivot and exact tests of every matrix entry and linear coefficient establish `M = alpha*r*r^T` and `l = beta*r`, with `alpha > 0`. The LCM of the rational ratios' denominators and the GCD of their scaled integer numerators give primitive integer weights `w` and a positive rational quantum `s`, so `r^T x = s*(w^T x)`. Explicit binary/integer source coordinates imply that `t = w^T x` is integer. No independent-box or aggregate-attainability assumption is needed.

After positive denominator clearing, `a*t^2+b*t+c <= 0`, with `a > 0`, is equivalent to `(2*a*t+b)^2 <= b^2-4*a*c`. A negative discriminant is empty. Otherwise `k = floor(sqrt(D))` is exact, and the integer interval is `ceil((-b-k)/(2*a)) <= t <= floor((-b+k)/(2*a))`. I checked the signed-division implementation, orientation for a concave lower side, primitive scaling, zero weights, irrational roots and empty intervals. A retained equality is essential: its affine interval alone would also allow interior non-root points. The implementation retains every nonlinear source.

## Whole-source and ownership review

The parser validates children before zero multiplication, cancellation or exponent zero can erase them; unsupported domains/operators and continuous factors refuse. It captures the current transformed expression and side, while parsing an associated original expression as an additional syntax/domain guard. Global, active, enabled, checked, enforced, nondeleted, nonmodifiable nonlinear ownership is required. Current variables must be active explicit binary/integer variables.

This feature adds only an implication of one current row. Arbitrary other rows, hidden native restrictions, inactive aggregate owners, pricing, callbacks and custom handlers can further restrict the feasible set without invalidating that implication. The whole-model ownership guards needed by objective-fixing features are consequently unnecessary here. The source row is retained, no optimum or independently exact solver certificate is published, and the documentation states the native floating-feasibility tolerance limitation.

Exported primitive coefficients and interval endpoints are exact binary64 integers in `[-2^53,2^53]`. Empty intervals publish a contradictory native affine row. Bit, degree, variable, monomial, recursion and total-operation caps are finite; operands are checked between operations, integer square root receives a bounded nonnegative discriminant, cancellation is polled periodically and before publication, and exhaustion is latched. Lifecycle state resets for a new transformation. With the switch off, the callback returns before model inspection.

I reviewed CMake, Make, generated configuration, registration and the unavailable-build callback. Boost headers are optional independently of exact-solving mode. The plugin registers outside the PaPILO conditional. A missing Boost build retains the default-off parameter and rejects attempts to enable unavailable behavior explicitly. No speculative dependency was added.

## Independent checks

- All 19 committed Criterion cases passed against the final Release feature build: `reviewer2-release-tests.log`.
- I compiled the exact final feature source with `-O0 -g -UNDEBUG -DSCIP_WITH_INTEGERAGGROW` and linked it to the full Debug frozen-baseline SCIP library. A separate public-API harness constructed 180 three-variable signed dyadic rows with shifted aggregates, proportional linear terms, upper sides, concave lower sides and retained equalities. All **131,220** integer-grid comparisons between the actual emitted native affine row and a separate scaled-integer polynomial oracle passed: `reviewer2-public-api.c` and `reviewer2-public-api.log`.
- I inspected the author's full Debug 19-case results, unavailable-build test, exact-option activation and repeated deterministic off-check records. The fresh final activation records add one affine row and ordinary SCIP reaches independently referenced optima 8, 17 and -18 on the three constructed NL targets. Baseline and candidate-off repeat pairs match status, objective, bound, nodes and printed LP iteration counts on all four off-check instances.
- `git diff --check` passed; `git status --short` was empty at the exact reviewed SHA.

The first attempted CTest filter found no registered CTest tests in this build. I therefore ran the actual Criterion executable directly; this is not recorded as a passing CTest run.

No unresolved correctness, mathematical, API, lifecycle or build blocker was found. The declared benchmark subset is empty after the current source census; the constructed activation results establish functionality and make no local timing claim. The protocol decision run and its performance judgment belong to the coordinator.
