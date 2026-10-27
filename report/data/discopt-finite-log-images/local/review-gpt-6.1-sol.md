# Independent review: discopt finite log images

Reviewer: GPT gpt-6.1-sol, independent of implementation and the other reviewer. No solver code or committed tests authored or edited by this reviewer.

Verdict: APPROVED for the protocol decision run at `fb07c4b8fa65517722616e3d56b06ec6d22518a8`, against frozen baseline `8740242d1688072bd9b444cc106a5b2370ccad86`. This replaces the request-changes verdict on `931d3fbe53a350f2549623545d36a72a91efa71e`. No blocking findings remain. Performance and merge decisions remain for the protocol run.

## Whole implementation and mathematical review

Reviewed the complete baseline-to-final source and integration, committed tests, mathematical derivation and corrective implementation. Exact finite convolution and representable integer selector links preserve all admitted positive affine-log domains and affine rows. Both operands are inspected before zero multiplication or zero-power simplification, so hidden domains remain restrictions. Directed Decimal division, correctly rounded logarithms and outward decimal neighbors enclose log values; multiplication by negative weights reverses endpoints. Downward table costs and centered differences, exact power-of-two scaling and exact restoration of the common offset preserve a lower approximation to the original objective.

The corrected global certificate is independent of native floating point MIP authority. The freshly built exact sparse LP data correctly mirrors original affine rows, one-hot rows, image links, scaled costs and finite boxes. For every retained row multiplier, its chosen side makes `y*(b-Az)<=0` on feasible points. Therefore exact residual minimization over each column box yields the valid lower bound

`sum(y*b) + sum_i min((c-A^T*y)_i*l_i, (c-A^T*y)_i*u_i)`.

Wrong signs, missing values and nonfinite multipliers are ignored. Any completed multiplier prefix remains a certificate; unprocessed rows have multiplier zero. Transport by the positive exact scale and offset, followed by downward binary64 rounding, preserves validity. This proof needs neither LP convergence nor dual feasibility. Native MIP bounds, optimality and infeasibility flags supply no original-model authority; the MIP contributes only candidate primal points.

Candidate coordinates are checked for integer proximity, original bounds, every exact original row and every strict log domain. Original objective intervals, rather than a rounded table value, close the requested gap against the actual downward-published bound. The additional original float evaluator check prevents API publication from replacing a mathematically correct value by inaccurate cancellation. Complete enumeration is limited to 256 original-box points with exactly representable coordinates; its minimum objective lower endpoint contributes a bound only after complete coverage. Empty complete feasible coverage proves infeasibility. Interrupted coverage contributes no global bound or infeasibility claim.

Source, depth, rational, image and selector caps bound recognition. LP work, dual validation, enumeration and primal MIP work share the whole-solve clock. Callback, principal explicit backend, warm-start, decomposition, custom NLP/HiGHS option and nondefault-thread contracts retain the ordinary route. Invalid selectors are checked before this hook. The disabled path reads its switch without importing the implementation.

## Blocking finding resolved

The original SHA trusted the normalized native MIP bound. My public reproducer used `w=1e15`, `a=nextafter(w*log(2),-inf)`, integer x in [-1,2], and objective `a*(x-1)-w*log(x)`. It returned certified optimal x=1 with objective/bound zero although x=2 achieves approximately -0.184417232121458. A weight of 1e12 and an unscaled strict-zero-gap example also failed. Normalization and coefficient-range guards did not address cancellation.

The final implementation removes this premise entirely. Independently replaying both public cancellation cases now returns feasible x=1 with a valid negative bound and no false certificate. It conservatively refuses the numerically unreportable better point. The strict-zero-gap case also remains feasible and carries a valid lower bound. Smaller differences within the caller's absolute allowance may correctly close that allowance.

## Independent final-SHA checks

- Reran the committed focused suite: all 32 tests passed; only the existing pytest-timeout configuration warning appeared.
- Replayed `review-sol/public_factored_probe.py` and `review-sol/tie_probe.py`; the earlier wrong certificates are gone and bounds lie below the independently evaluated original optima.
- Independently authored `review-sol/dual_property.py`: 300 boxed linear models, signed rational rows and costs, and 1,050 arbitrary, invalid-sign, nonfinite or partial multiplier vectors. Every exact Lagrangian bound was below a separate exhaustive feasible integer-grid oracle.
- Reran `review-sol/oracle.py`: 40 independently constructed affine-log grid models with signed weights and affine rows; 37 checked results matched the separate 170-digit exhaustive original objective oracle and three safely refused. Its 300 random rational log intervals and 62 near-one intervals also enclosed independent 200/250-digit evaluations.
- Reran both actual `.nl` activation targets: certified optimal with zero tree nodes and seven selectors, objectives 1.241711094513896 and 166.33901374728177, with valid independently transported bounds.
- Inspected the refreshed repeated three-instance baseline/disabled off-check; status, objective, bound and nodes match.

Reviewed external derivation SHA-256: `80e72233babc674bbadae7984ead69f92140c5b21a7771e982576b43cd1dc9ee`. It now clearly states that native MIP bounds are never transported. The official affected subset remains empty; synthetic correctness and full-library side-effect measurement remain distinct. No local timing claim is made.
