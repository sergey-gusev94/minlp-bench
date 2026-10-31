# Independent diagonal-attainment review

Reviewed commit: `07900a19006e89709ffd7eccab0c4c02db3a2864`.
Baseline: `8740242d1688072bd9b444cc106a5b2370ccad86`.
Reviewer: independent GPT gpt-6.1-sol review requested under PROTOCOL.md section 3.4.
Worktree: `/home/sgusev/worktrees/minlp-discopt-diagonal`.
Verdict: **request changes before the decision run**.

## Blocking finding

**P1 — Shared multiplication expressions defeat the complete-solve deadline and the 0.1-second feature budget.** `python/discopt/_relax/diagonal_attainment.py:239–246` recursively expands each product occurrence without memoization, early repeated-factor rejection, or a deadline check. The source-capture walker correctly memoizes the expression DAG, but `product()` then converts that DAG into an exponentially large traversal. The deadline check in `terms()` occurs only before entering this traversal.

A normal supported expression API reproduces this with about 24 distinct source nodes:

```python
m = dm.Model()
x = m.integer("x", lb=1, ub=3)
y = m.integer("y", lb=1, ub=3)
p = x * y
for _ in range(18):
    p = p * p
m.minimize(-p**0.5)
start = time.perf_counter()
result = prove_diagonal_attainment(m, deadline=start + 0.001)
print(time.perf_counter() - start, result)
```

Measured independently on the exact reviewed commit: depths 12, 16, 18 returned `None` after 0.0155, 0.2386, 0.8856 seconds respectively, all with a 0.001-second deadline. Each additional level doubles the traversal; source limits allow far more levels. Thus a model that should quickly refuse repeated factors can monopolize a solve for minutes or much longer, including after its complete deadline expires. This directly contradicts the advertised bounded optional attempt and affects unsupported models, not just successful activation.

Fix the product analysis so work scales with captured source nodes, for example by memoizing immutable multiplicity summaries and rejecting counts above one immediately, and check the deadline during the analysis. Add a shared-expression regression that refuses a deep repeated-product DAG promptly without a brittle sub-millisecond timing assertion. Re-run the local checks and obtain review of the revised exact SHA.

## Proof and arithmetic assessment

The stated Jensen proof is correct for the admitted mathematical form. For negative coefficients, each aggregate is a concave exponential of the sum of coordinate logarithms, including zero and negative exponents. The constant and identical univariate terms combine to give the average of diagonal objectives. A strictly smallest diagonal objective implies a unique full-box minimizer: any different vector contains at least one coordinate with a strictly larger diagonal objective. Neither strict aggregate concavity nor convexity of the univariate function is required.

The admission checks match that narrow theorem: scalar integer variables, equal finite positive integer domains, minimization, no explicit/builder rows or hidden listed semantic objects, identical exact univariate templates with multiplicities and rational coefficients, and negative full-product powers with every variable once and positive constant factors. Source-node evaluation, including zero-weight nodes, preserves the admitted expressions' domain restrictions. Constants and the binary64 exponent are retained exactly with `Decimal.from_float`.

The interval implementation uses separate directed contexts for elementary arithmetic. It widens correctly rounded `ln`/`exp` results by adjacent representable decimals and handles negative integer powers through an interval reciprocal. Python 3.12 documents correctly rounded ROUND_HALF_EVEN `ln`/`exp` and exact float conversion: [decimal documentation](https://docs.python.org/3.12/library/decimal.html). Directed conversion to binary64 preserves enclosure for finite published values. I found no wrong-answer defect in the theorem or arithmetic on this review.

The solve hook uses the complete captured objective, preserves model expressions and variable bounds, checks the actual absolute-or-relative gap criterion before returning, uses recognized bound provenance, and keeps the ordinary Model.solve verification guards. Callback and explicit solver/backend gates are visible in the hook. The default remains off, with the recognizer lazily imported only after reading the switch. The product traversal above is the outstanding budget defect.

## Independent checks

- Exact worktree HEAD verified; working tree initially clean.
- `PYTHONPATH=python /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python -m pytest python/tests/test_diagonal_attainment.py -q`: **16 passed**, one existing unknown `timeout` configuration warning.
- Complete 2-variable integer boxes, domain 1..4, constant offset 17, nonconvex identical quartic univariate terms, positive product scale 2, and exponents `0, -2, -0.2, 0.2, 0.5, 2`: independently enumerated all 16 points per model using 160-digit Decimal reference arithmetic (exact integer powers when appropriate). Every admitted point and outward objective enclosure matched the complete-box optimum.
- Zero absolute and relative gap tolerances with an irrational optimum: the feature correctly refused publication and ordinary search continued.
- Maximization admission: refused.
- Repeated target activation using the exact planned option `DISCOPT_DIAGONAL_ATTAINMENT=1`, deterministic mode, max_nodes 3, 600-second nonbinding budget, one thread, and `DISCOPT_MILP_CONCURRENT_CROSS=0`: both nvs09 runs returned `optimal`, objective `-43.1343369180353`, bound `-43.13433691803531`, 0 nodes, route `diagonal_attainment`.
- Reviewed report-notes.md, affected.txt (`nvs09`), activation and off-check evidence. The affected set is stated structurally before the decision run; no server performance conclusion is justified yet.

No feature files were edited. The committed tests cover substantive arithmetic and admission cases, but miss the shared-DAG budget boundary that exposed the blocker.

## Final corrected-commit review

Final exact reviewed commit: `04c31c33bd46e02eeb6eb5b99776aaa851cb8205` (semantic fixes in `146bae99cd113ae895cbc9ce1e2bcbd9086bc037`, followed by formatting).
Final verdict: **APPROVE for the protocol decision run**. No unresolved blocking finding from this review.

I reviewed the correction against the initially reviewed commit. Product analysis now memoizes node supports, rejects overlapping child supports immediately, and checks the deadline at each invocation. The independent 60-level shared-product reproducer now refuses in approximately 0.00052 seconds; the P1 exponential-traversal finding is fixed. The new regression covers this boundary. The optional 0.1-second clock uses the existing role-2 deadline helper, which preserves the complete-solve deadline and removes the sub-budget in deterministic mode. Source and evaluation work caps remain in place.

The hook now follows solver/backend/option/callback validation and declines explicit `nlp_bb`, tree controls, backend options, NLP options and scaling. The new tuning field is keyword-only, preserving prior positional construction. Those corrections are coherent with the existing solver contracts. The mathematical and enclosure assessment above remains applicable.

Independently rerun on the final exact commit:

```text
PYTHONPATH=python /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python -m pytest python/tests/test_diagonal_attainment.py python/tests/test_1244_bound_valid.py::test_an_unknown_bound_source_is_refused -q
23 passed, 1 warning in 2.58s
```

The warning is the existing absent pytest-timeout configuration support. The current report's count of 22 is stale; this review observed 22 feature-module tests plus the existing vocabulary contract, 23 total. This is an evidence-description correction, not a code blocker or performance decision.

### Final publication guard successor

Exact final approved commit: `912116ee7ef5a5c5e723b489a12073b2169c39be`.
Verdict: **APPROVE for the protocol decision run**.

I also reviewed its narrow successor change against `04c31c33`: outward float conversion now refuses objective/bound magnitudes at or above the shared `BOUND_INF = 1e19`, preserving SolveResult's certificate and bound publication contract. The added large-offset refusal test exercises that boundary. This change is sound and conservative. The 23-test command recorded above ran after this successor was present in the shared worktree and includes its new regression; it is the final-tip result. No outstanding finding remains. No default/performance decision is implied by this approval.

### Final outward-sentinel boundary correction

Exact final approved commit: `546f119c5b118e8566d8afc99c71b0dbf7907106`.
Verdict: **APPROVE for the protocol decision run**.

Reviewed the final narrow correction against `912116ee`: the shared BOUND_INF range check now occurs after the outward `nextafter` adjustment, also refusing an endpoint that rounds exactly onto either sentinel. This closes the remaining conversion boundary without changing the proof or recognition contract. Both sign regressions exercise complete source models. Independently reran the feature module and existing bound-source contract: **25 passed**, one existing timeout-configuration warning, in 0.89 seconds. This supersedes earlier exact-SHA approvals in this document.
