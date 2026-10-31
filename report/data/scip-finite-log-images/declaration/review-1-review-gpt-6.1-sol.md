# Independent review: SCIP finite log images

Reviewer: GPT gpt-6.1-sol, independent of implementation and the other reviewer. No solver code or committed tests authored or edited by this reviewer.

Verdict: APPROVED for the protocol decision run at `29a1d63c6a33914dcf331485f641387f8dc0caea`, against frozen baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. This replaces the request-changes verdict on `d0d37db06047d516ea30e5201ede308fac0ce553`. No blocking findings remain. Performance and merge decisions remain for the protocol run.

## Whole implementation and mathematical review

Reviewed the complete baseline-to-final implementation, arithmetic, source admission, native installation, build integration, committed tests and report-notes derivation. The exact finite affine image and offset selector link are correct. With at most 16 argument variables, coefficients and absolute variable bounds capped at 2^20, all integer products, sums, selector coefficients and link sides remain within exact binary64 integer range and signed 64-bit range. Negative affine coefficients are handled by complete finite convolution. The full-box argument minimum check conservatively enforces >=1.

For the atanh expansion, the first omitted power after 24 terms is z^49. Replacing remaining odd denominators by 49 gives the stated geometric tail. Normalization into [1,2), correctly signed combination with the log(2) interval, and exact rational back-checks after outward binary64 conversion preserve the logarithm enclosure. Unsupported operands are inspected before cancellation. Source, depth, image and rational-size caps bound work.

The formulation is additive: every original feasible point extends with its actual image selector and exact logarithm value, while the table interval contains that value. The added nonlinear equality preserves the original log relation. Projection preserves the original constraints and objective. It fixes no original variable and publishes no custom bound. Native SCIP retains solution/bound authority. Other constraint handlers remain untouched; the final documented scope accurately describes this. Proofs use freshly captured current transformed log arguments, without relying on stale original-source optimality.

The final explicit BINARY/INTEGER type check correctly excludes weakly implied continuous variables: weak implied integrality does not justify a finite graph for all feasible points. Active pricing, Benders and reoptimization are refused.

## Resolved review findings

- The Makefile now includes the C++ production object and availability macro.
- Boost discovery is optional; unsupported builds retain default-off behavior, and an explicit enable restores FALSE and returns SCIP_INVALIDCALL.
- Cooperative native stop checks cover source traversal, table/image work, rational series, completion of planning and the start of each bounded formulation installation. A completed valid prefix can remain after a noticed stop; a started formulation finishes. The documentation accurately limits this guarantee.
- Documentation now matches preservation of arbitrary other handlers and the explicit integer-domain restriction.

## Independent final-SHA checks

- Reran the supported Criterion executable: 16 passed, zero failures or crashes.
- Reran `check_optional_builds.py`: current supported source compiled as C++14; current unavailable source compiled as C++11; the no-Boost explicit-enable test passed. Output is `review-sol/optional-build-final.log`.
- Recompiled `review-sol/arithmetic.cpp` against the final source and reran 1,184 enclosures against 200-digit arithmetic, including arguments near 1 and 2 and exponent boundaries: all passed.
- Reran `review-sol/grid.py` against the final native executable: 24 bounded two-coordinate models with signed affine coefficients, signed log weights, one or two logs and an affine row all matched a separate 90-digit exhaustive original objective oracle. Fourteen activated; ten safely did not activate. Inputs and output are retained.
- Inspected the refreshed repeated four-instance off-check and both synthetic target activations. The recorded baseline/disabled status, objective, bound, nodes and LP counts match.

The documented frozen-baseline domain/secant issues remain outside the positive-box scope; no baseline move is proposed. No local timing claim is made.
