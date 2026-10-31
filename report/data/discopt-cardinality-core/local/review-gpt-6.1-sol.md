# Independent review: discopt cardinality core

Reviewer: GPT gpt-6.1-sol, independent of implementation and the first reviewer. No production source or committed tests authored or edited by this reviewer.

Verdict: APPROVED as a code/mathematics review at `3971fe7e6cdda65d3edc451833fb1c47df9b0fba`, against frozen baseline `8740242d1688072bd9b444cc106a5b2370ccad86`. No blocking findings remain. This preparatory review is not root-ready authorization, benchmark dispatch approval, publication approval or a measured merge decision.

## Complete proof and implementation review

Reviewed the full baseline-to-feature diff, mathematical design, source extractor, kernel, source replay/publication, solve hook, tests and local evidence.

On the count slice, every selected vertex appears in exactly k-1 selected pairs. The doubled-potential identity therefore holds for arbitrary potentials. Exact residual support, rather than an approximate low-rank test, determines the graph. Greedy matching is a lower bound for vertex cover, and endpoint branching exhausts every cover within the attempted size. The minimum successful cover for a proposal leaves no outside-outside residual edge. After fixing its coordinates, sorting exact adjusted outside scores solves the remaining count problem. Complete cover assignment enumeration and original polynomial replay establish the exact global optimum. Boundary counts are handled directly. Negative costs, arbitrary signs, nonprefix covers and ties are supported.

The anchor coverage explanation is correct: a cover of size at most ten leaves three clean vertices in any thirteen, and their proposal retains residual edges only incident to the original cover. Finite proposal/work budgets can still refuse; the implementation and documentation make no unconditional admission-completeness claim.

The bounded iterative parser preserves broadcasting, indexing, complete sums and vector/matrix products. Boolean idempotence is applied only to full declared binary coordinates. Products involving a nonconstant carrier and another nonconstant factor are rejected. Both operands are parsed before zero cancellation or powers; unsupported domains do not disappear. Coefficient, node/depth, array, term, cache, proposal and total-work limits are coherent and cover refusals. Python exact integers/rationals avoid overflow; normalization requires the stated dyadic scale and magnitude bounds.

The complete original source excludes hidden builder/logical/complementarity/GDP/domain semantics, recognizes a full equal-coefficient count equality, and supports a correctly oriented unit carrier row or direct quadratic objective. Original variable layout/identity/bounds, row identity/polynomials, objective sense and coefficients are recaptured after optimization. The retained witness satisfies all original rows and bounds exactly and replays the original objective. Output coordinates and objective must be exactly representable and below the public sentinel threshold; an additional numerical verifier can only refuse. `exact_search` provenance and zero tree nodes accurately describe this complete optional root proof. No model bounds or rows are mutated.

The disabled path only reads the switch. Callback, explicit alternate backend, decomposition, warm-start/tuning and unsupported option routes are preserved. The optional two-second budget includes import/setup and remains inside the whole-solve deadline; parsing, optimization, replay and publication check it.

## Independent checks

- Reran all committed focused tests: 26 passed. The existing pytest-timeout configuration warning was the only warning.
- Independently authored and ran `review-sol/oracle.py`: 64 full original models, dimensions 2–16, random signed dyadic coefficients, dense weak-sum terms plus arbitrary nonprefix residual cores, all boundary/interior counts, scalar/vector layouts, direct objectives and unit carriers with both signs, all objective senses, and equality/epigraph/hypograph rows. Every exact optimum and retained assignment matched a separate exhaustive original formula oracle; no refusal or wrong result occurred.
- Inspected repeated baseline/disabled off-checks and all three constructed target activations. The official `cardqp_iqp` refusal remains in the declared cohort; no official speed gain is inferred.

No timing claim is made. Native SCIP review remains separate and does not affect this exact SHA verdict.
