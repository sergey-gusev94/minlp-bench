# Independent whole-proof review: unique integer minimum fiber

Reviewer: `/root/integer_energy/math_review`, independent of the author.

Complete reviewed note: `singleton-fiber-proof.txt`, SHA-256 `3fc2c46dc759bad85280eaf57dc58625c196896c3f5ceb1204de27e461c1e8af`.

Verdict: **accepted within its stated exact-arithmetic/source contract**. No remaining mathematical finding. This is one independent whole-proof review; it does not review implementation, establish measured speed, or establish novelty.

## Complete claim and proof

For each nonempty closed integer interval, a strictly positive quadratic has a finite minimum, including one-sided and fully unbounded intervals. The floor and ceiling of its real vertex, clamped to exact integer bounds and deduplicated, contain every minimizer. Exact comparison detects ties. Given a unique integer minimizer, convexity and monotonicity on either side imply that the best different integer is a feasible adjacent neighbor. The alternative gap is positive, or infinite precisely for a singleton domain.

The residual energies `g_i(x_i)-m_i` are nonnegative. A vector different from the coordinate minimizer changes some coordinate j and has resource value at least `M+Delta_j`. Under `M<=0` and `B=-M<Delta_j` for every available alternative, that value is positive. Thus the complete resource-feasible set is the single coordinate minimizer, which itself has resource value M. Every other original constraint can only retain or remove this point. Checking the complete original point and objective therefore permits an optimum for any recognized objective, without an objective-convexity assumption.

Checked the strict boundary example, tied integer minima, singleton and empty intervals, unbounded endpoints, exactly fixed coordinates, and refusal of fixed noninteger declared-integer values. The carrier exception is sufficient: a mathematically free continuous objective carrier occurring linearly in its sole original defining equality with nonzero constant coefficient has a unique exact value once the independent vector is fixed. Its source restrictions exclude an extra continuous degree of freedom. Full original row/type/bound/objective checks and exact finite binary64 round trips are necessary publication obligations and are explicitly stated.

A known exact violation of another row would mathematically prove infeasibility once the resource set is known to be a singleton. The note correctly distinguishes this implication from the implementation policy of declining this optimization route in that case.

## Finding corrected before acceptance

The first submitted note incorrectly described the two actual target boxes as lower bound -100 and unbounded upper bounds. Independent inspection of the pinned `.nl` models showed original bounds [-1,1] for every variable in both models. The revised note fixes this factual error; the theorem and target proof remain valid.

## Independent checks

Ran:

```sh
/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python \
  /home/sgusev/work/minlp-campaign/finite-energy-cover/check-singleton-fiber-independent.py
```

The fixed-seed check generated 500 rational separable quadratic/box cases. There were 490 cases with unique coordinate minima and 10 tied cases. All 1,690 exact budget/box comparisons passed, including strict-boundary budgets, singleton boxes and complete enumeration of candidate points. Explicit strict-boundary and tie counterexamples passed.

For each current pinned actual target, independently expanded the complete original row and objective DAG using rational binary64 literal arithmetic, checked their exact coefficients and all original bounds, and verified the unique resource point is the origin with objective zero:

- `ball_mk2_10`: every box is [-1,1], all diagonal coefficients are 1, all linear coefficients are the negative exact binary64 value of 0.987420882906575. The alternative gap is `113302614109197/9007199254740992` (about 0.012579117093425).
- `ball_mk2_30`: same structure with the negative exact binary64 value of 0.99582461641931. The alternative gap is `37608511876249/9007199254740992` (about 0.004175383580690).

Both resource budgets are exactly zero; both gaps exceed 1e-6. These checks are correctness evidence, not timing or prevalence evidence.

## Numerical and implementation limits

The theorem is exact. Its strict comparison `B<Delta_i` alone does not promise equivalence to a numerical row allowance: retaining alternatives whose row violation is within epsilon would instead require a numerical guard such as `Delta_i-B>epsilon`. Exact integerization of fractional bounds likewise does not promise equivalence to arbitrary bound-snapping tolerances. These are implementation/publication considerations, not gaps in the exact theorem. The actual two target margins are well separated from the usual 1e-6 allowance.

Source capture, complete-model recognition, carrier elimination, budget refusal and binary64 publication still require independent implementation review. This receipt grants no authority to a partial expansion or approximately checked point.

The independent source check first rejected assumed coefficients taken from rounded six-significant-digit expression display. The check was corrected to use the full original NL literals, rerun, and then matched the complete original polynomial. Rounded display values grant no certificate authority.
