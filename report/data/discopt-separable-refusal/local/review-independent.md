# Independent complete code and mathematical review

Reviewer: `/root/discopt_boolean/review_separable_independent`, independent of the feature implementation and report derivation.

Candidate: `a53059b274ba2b2a35736de4f7e5a3e5ec11d4c1` (`feat/separable-refusal`).
Frozen baseline: `8740242d1688072bd9b444cc106a5b2370ccad86`.

Verdict: **approved**. No unresolved mathematical, correctness, source-authority, resource, or default-off contract finding remains in the bounded scope inspected. No performance decision follows from this review.

## Complete source and mathematics review

I read the entire candidate diff, the new helper, its owning `_separable_objective_lower_bound` routine, exact-univariate matcher, power expansion, affine and monomial matchers, special even-power and reciprocal paths, and the existing distribution/constant-folding machinery. I also read `mathematics.tex`, `manifest.json`, the PR draft and local evidence.

For a scalar quadratic, expanding at disjointly supported vectors gives
`f(a+b)-f(a)-f(b)+f(0)=a^T H b`. A nonzero exact value proves a nonzero mixed coefficient. Even/odd registered-variable indices provide disjoint supports; a zero result is correctly inconclusive. The test need not use feasible model points, because it identifies a source polynomial property rather than an optimization bound.

The helper propagates exact four-lane integer values on a common dyadic denominator. Its absolute coefficient envelope aligns denominator exponents for addition, multiplies them for products, and transports literal signed-power-of-two division exactly, including negative exponent normalization. Degree, numerator and denominator guards are conservative. A positive envelope is retained even for zero subexpressions, so cancellation does not conceal computationally present factors. Shared children retain their full algebraic multiplicity despite memoization. Requiring every captured node to have numerator below `2^53` and denominator exponent at most 900 ensures admitted coefficient products and aligned partial sums are binary64 representable, preventing the existing fold/distribution path from rounding away the witness.

I checked this against the actual matcher, rather than inferring rejection solely from nonseparability. The hook follows exact-univariate recognition and only runs in integer-power expansion mode. Supported degree-two syntax has no transcendental or variable-denominator atom that could use another special bound. Following affordable expansion, a surviving mixed monomial fails both the univariate and affine recognizers. `SumOverExpression` can remain opaque in a legacy distribution step; this leaves additional unsupported structure rather than producing a valid alternative mixed bound. Separately flattened raw terms must each succeed, so cancellation across raw terms cannot rescue the old routine. If legacy traversal finishes, it returns `None`; the report correctly allows it to fail earlier on deep inputs.

The upper expansion limit is essential and is implemented correctly. Above the existing `2^20` distribution allowance, the old routine can retain a multivariate square and use its valid even-power bound. The guard declines these cases instead of treating mathematical nonseparability as sufficient. Unexpanded matching and successful exact-univariate paths retain their existing behavior.

## Source, resource and integration contracts

Only exact supported scalar syntax and current owned variables are admitted. Foreign variables, arrays/indices, mutable parameters, nonfinite constants, unsupported operators and non-power-of-two divisors decline. Source children are validated before zero-factor or zero-exponent simplification. Active/completed state distinguishes cycles from shared subgraphs. The memoized iterative traversal checks its node, edge and aggregate pending-frame limits before queue growth. Constant and integer operations are bounded by the per-node envelope and fixed degree. No expanded polynomial or Hessian is built by the guard.

The hook supplies only an early failure of the optional bound recognizer. It mutates neither model nor source expressions, publishes no bound or certificate, and leaves ordinary fallback behavior in place. The switch defaults to off. The disabled branch reads the switch without importing or executing the optional source capture. No tuning fields, external solver route, callback behavior or native extension change is introduced.

The prospective 313-model footprint uses original size alone, before optimizer outcomes. The static source census reports zero original objective/row admissions and six earlier flattening failures without presenting either as server activation or a repaired solve. Constructed activation and public speed potential remain distinct. The report does not claim that the local tests establish runtime gains.

## Independent tests

From the candidate worktree:

```sh
PYTHONPATH=python OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python \
  -m pytest -q python/tests/test_separable_refusal.py
```

Result: **20 passed**. The only warning concerns the unavailable pytest timeout configuration option.

```sh
PYTHONPATH=python OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python \
  /home/sgusev/work/minlp-campaign/separable-refusal/independent_review_probe.py
```

Result: **120 independent exact dyadic quadratic comparisons**, all with nonzero source witnesses and all returning `None` through the unchanged legacy matcher with the switch off. Independently computed rational point values agree with the helper's conclusion. Switch-on and switch-off results agree on every case. Twelve additional accepted-bound/unexpanded/domain/cancellation controls retain identical results. The probe also checks the expansion upper-limit refusal, cycles and wide shared source fanout. Data are retained in `independent_review_probe.json` and its command log.

```sh
PYTHONPATH=python OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python \
  /home/sgusev/work/minlp-campaign/separable-refusal/independent_integration_probe.py
```

Result: **10 fresh-process whole-model solves**, covering `nvs03` and a constructed 64-integer negative-square objective. Each family used two isolated frozen-baseline solves, two candidate-off solves and one candidate-on solve. Settings were deterministic mode, one thread, `DISCOPT_MILP_CONCURRENT_CROSS=0`, five nodes and a nonbinding 600-second limit. Every status, objective, bound and node count matched within and across builds; every original point passed `verify_point`. The exact planned `DISCOPT_SEPARABLE_REFUSAL=1` activated on the constructed case and returned its known optimum `-4096`. Tuples are retained in `independent_integration_probe.json`.

The author's four-instance repeated off-check evidence and all three constructed whole-solver activation records were also inspected. `git diff --check` passes. The worktree was clean at the reviewed SHA. I did not edit feature code or perform a push, PR action, server run or merge. These checks make no timing claim.
