# Independent code and mathematical review: Discopt finite fibers

Verdict: **APPROVE** commit `dc4d20007c040d7a93cf1a84fdac92c63e50f671` on `feat/finite-fibers`, compared with frozen baseline `8740242d1688072bd9b444cc106a5b2370ccad86`. The candidate worktree was clean and the commit was checked before and after final validation. The reviewer did not edit production code or committed tests.

Reviewed the complete feature module, public solver hook, bound-source integration, committed tests, mathematical packet, activation metadata and off-check metadata. This is an end-to-end review of source capture, exact search completeness, source/witness validation and publication rather than a component-only argument.

## Mathematical and implementation checks

- Exact scalar source capture validates every child before algebraic simplification, retains monomial denominator restrictions, rejects foreign/custom/unsupported source objects, and rechecks the complete source snapshot before issuing a proof.
- Product-image recognition covers the complete independent finite image. The quadratic nearest-neighbor argument is valid for positive or negative image factors; convex quadratics need the two neighbors of the rational stationary value, while linear/concave cases need endpoints. The normalized objective sign handles maximization.
- Private binary/copy projection requires an exclusive child and one owner per projected continuous image. Denominator uses prevent eliminating a child. Projection is confined to the product-image proof: any refusal restarts the generic finite-fiber search from the original domains, rows and columns. The previous projection/domain concerns are resolved in the reviewed source.
- The univariate quadratic feasible-set routine splits at a discrete extremum, so each binary search operates on a monotone integer sequence. Intersecting the interval unions preserves all original rows. Candidate objective minima on each interval cover endpoints and the clipped neighboring integers of a convex vertex. Original denominator holes remain enforced.
- Termwise exact interval contraction is conservative even with repeated variables; it only shrinks a private complete-enumeration box and publishes no endpoint or infeasibility result.
- A triangular lift is accepted only when each remaining continuous coordinate is forced by a nonzero exact affine equality after substitution. An incomplete fiber declines the entire proof. This proves completeness of the finite core plus its unique rational lifts.
- Every published witness is exactly feasible for the full original source and exactly representable in binary64. The numerical original-model checker is an additional gate. Outward objective/bound conversion has the correct direction in both senses, and publication respects the requested gap. No partial search or infeasibility claim is published.
- Explicit solver routes and callbacks are excluded at the public hook; the switch-off path imports no feature module and inspects no feature source. The hook follows ordinary solve-option validation. All complete-solve work remains charged to the solve clock.

## Finding and resolution

The earlier `aaa93c7...` source normalized individually bounded rational coefficients through an unchecked, uncharged common denominator. Coprime denominators can make the common scale and scaled integer coefficients much larger than each input. This violated the documented resource contract and could spend substantial time/materialize large integers before the next deadline check.

The reviewed `dc4d200...` source constructs and checks the common scale incrementally, charges this work, checks stored integer coefficients, and also checks derived interval/image/fiber arithmetic. Both an internal boundary test and an original-source coprime-denominator regression are committed. The finding is resolved. No wrong-answer defect remains from this review.

## Independent validation

Executed the final committed suite:

```
PYTHONPATH=python /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python -m pytest python/tests/test_finite_fibers.py -q
```

Result: **28 passed**, with the pre-existing missing pytest-timeout configuration warning. Log: `review-independent-tests.log`.

Executed `review-independent-check.py`, written independently of the feature tests: 80 signed/minimization/maximization constrained Laurent problems over complete two-integer grids, and 40 constrained rational triangular-lift problems over complete integer grids. Every exact optimum and original witness matched direct Fraction arithmetic enumeration. Result: **120 cases passed**. Log: `review-independent-check.log`.

These targeted checks support the proof and local contracts; they make no runtime or full-library speed claim. The protocol decision run remains necessary. The method's documented bounded source scope, refusal behavior, exact representability gate and untested feature interactions remain limitations.
