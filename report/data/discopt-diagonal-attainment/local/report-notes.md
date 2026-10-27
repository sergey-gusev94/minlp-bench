# Discopt diagonal attainment

Implementation commit: `546f119c5b118e8566d8afc99c71b0dbf7907106`.
Implementation branch: `feat/diagonal-attainment`, from frozen baseline `8740242d1688072bd9b444cc106a5b2370ccad86`.
Worktree: `/home/sgusev/worktrees/minlp-discopt-diagonal`.
Decision option: `DISCOPT_DIAGONAL_ATTAINMENT=1`; default off. Python equivalent: `SolverTuning(diagonal_attainment=True)`.
Two independent reviewers, including GPT gpt-6.1-sol, approve this final commit. No PR or server measurement yet. Local measurements support activation and correctness only; no timing claim follows.

## Mathematics and exact scope

Let D be a nonempty finite set of positive integers, with n ≥ 2 independently chosen coordinates. Suppose the complete minimized objective is

F(x) = C + sum_i f(x_i) + sum_j c_j (beta_j product_i x_i)^p_j,

where every coordinate has the same f and domain D, beta_j>0, c_j<0, and each p_j is a finite real constant. All source expressions must be defined at every admitted domain value. No convexity of f is required. Define H_j(s)=c_j exp(p_j log(beta_j)+p_j s). Then H_j''(s)=c_j p_j² exp(p_j log(beta_j)+p_j s)≤0, including p_j=0. With s_i=log(x_i), concavity gives H_j(sum_i s_i)≥(1/n)sum_i H_j(n s_i). Summing and defining d(v)=F(v,...,v) yields F(x)≥(1/n)sum_i d(x_i)≥min_v d(v). Every minimizing diagonal attains this lower bound.

The implementation encloses every d(v) in an interval [L_v,U_v]. It acts only if one v* satisfies U_v*<L_v for every v≠v*. Thus d(v*) is the unique diagonal minimum. Any different vector x contains a coordinate with d(x_i)>d(v*), so the Jensen average is strictly larger than d(v*). Therefore (v*,...,v*) is the unique complete-model minimizer. This uniqueness argument does not require strict concavity of H or convexity of f.

There are no arbitrary constraints in this contract. The recognizer rejects every explicit row, bulk-builder row/objective, GDP factory object, complementarity, mutable parameter, unsupported atom, or model subclass. It accepts 2–64 scalar declared integer variables with an identical independent positive integer domain, at most 64 values and upper endpoint ≤10^6. Every additive term is either constant, supported on one coordinate with an identical exact syntactic template/multiplicity/coefficient under renaming, or a negative full-product-power aggregate. Every product contains each model variable exactly once; only positive constant factors are allowed. Partial/repeated products and positive aggregate coefficients refuse. No instance names or reference values are read.

All source nodes are captured and evaluated, including zero-coefficient terms. This preserves domain restrictions: `0*log(x-1)` at x=1 refuses rather than becoming an innocuous zero. A domain failure or unresolved enclosure anywhere refuses the entire method. The source objective is not rewritten, and the original model and bounds remain unchanged.

## Arithmetic and publication

Every binary64 literal is converted exactly with `Decimal.from_float`; in particular the source literal 0.2 remains its binary64 value rather than 1/5. The standard Python 3.12 decimal contract specifies correctly rounded natural log and exponential in ROUND_HALF_EVEN. Their results are widened using next_minus/next_plus; elementary interval arithmetic uses separate ROUND_FLOOR/ROUND_CEILING contexts. Noninteger powers use exp(p*log(base)) on positive interval bases. Integer powers up to 1024 use bounded repeated squaring and reciprocal as needed. No ambient decimal settings enter the interval operations. Source exponents are bounded by 1024, expression nodes 4096, expression depth 192, evaluation node-count×domain-size 100000, and scalar-coefficient rational bits 8192. The optional attempt is bounded by the lesser of the complete solve deadline and 0.1 seconds; deterministic mode disables this role-2 time slice while retaining the complete solve deadline and fixed work caps. Product recognition memoizes disjoint variable supports, so shared multiplication DAGs cannot expand exponentially. Decimal exponent bounds and explicit exp argument bounds cap individual operations; arithmetic uncertainty, overflow or exhaustion refuses.

Arithmetic reference: [Python 3.12 decimal documentation](https://docs.python.org/3.12/library/decimal.html), sections Decimal.exp, Decimal.ln and Decimal.from_float. No arbitrary-precision dependency was added.

The selected interval is rounded outward to binary64; endpoints outside the shared public-bound range (magnitude at least 10^19) refuse so result normalization cannot erase the certificate. Its upper endpoint is a conservative objective value at the exact integer point, and its lower endpoint is a valid global lower bound. The route returns only when the caller's actual absolute-or-relative gap criterion accepts this pair. It uses the shared approved `bound_source="exact_search"`, valid/certified flags and route `diagonal_attainment`; the ordinary final objective/point guard still runs. No callback or explicit backend contract is bypassed: the optional route requires no callbacks, solver selector, decomposition or extra keyword options, default pounce NLP selection, no LP/MILP backend override, no explicit NLP-BB/tree controls/backend options, and presolve enabled. The hook follows solver/backend/callback option validation, preserving explicit errors. The new tuning field is keyword-only, preserving existing positional constructors. On every refusal, the ordinary path continues. With the switch off, only the tuning field is read and the module remains unimported.

## Local checks

Baseline package: `/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv`, fresh build of 8740242d. Candidate is imported from its worktree using PYTHONPATH=python and the matching baseline native extension via an ignored symlink. No native source changed.

```
PYTHONPATH=python /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python -m pytest python/tests/test_diagonal_attainment.py python/tests/test_1244_bound_valid.py::test_an_unknown_bound_source_is_refused -q
ruff check python/discopt/_relax/diagonal_attainment.py python/tests/test_diagonal_attainment.py python/discopt/solver.py python/discopt/solver_tuning.py python/discopt/modeling/core.py
```

Outcome: 25 tests passed (24 new feature tests plus one existing closed-bound-source vocabulary contract); ruff passed. Tests include independent complete small-box search, exact binary64 exponent versus 1/5, multiple aggregates/negative powers, asymmetric/missing/repeated factors, constrained/continuous/heterogeneous boxes, zero-weight domain restrictions, tied minima, exhaustion, ambient decimal context, original-model preservation, conservative publication, hard off-switch, shared-DAG refusal, public bound-range refusal, explicit-engine/validation preservation and tuning-constructor compatibility. Pytest prints the existing unknown-timeout-config warning because pytest-timeout is absent from the baseline build environment.

The actual activation run uses the exact planned candidate option:

```
DISCOPT_DIAGONAL_ATTAINMENT=1 DISCOPT_MILP_CONCURRENT_CROSS=0 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONPATH=python /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python /home/sgusev/work/minlp-campaign/diagonal/discopt/offcheck.py nvs09
```

Both repetitions return optimal, objective −43.1343369180353, bound −43.13433691803531, node_count 0, route diagonal_attainment,10 variables fixed conceptually to 9. The original model is not changed. See `activation.json`.

The off-check runs exactly the same script over nvs02, nvs03, nvs09, ex2_1_1 twice per build. All use threads=1, deterministic=True, max_nodes=3, time_limit=600 and DISCOPT_MILP_CONCURRENT_CROSS=0. Baseline uses Python -I to exclude feature imports; candidate uses PYTHONPATH=python and DISCOPT_DIAGONAL_ATTAINMENT=0. The nonbinding time budget is documented by all runs terminating on the 3-node work limit. Status, objective, bound and node_count agree exactly within each repeated build and across baseline/candidate. See `offcheck-base.json`, `offcheck-candidate.json`, and the script.

## Declared affected subset

Before any decision run, declare all MINLPLib instances meeting the structural source contract above: an unconstrained common finite positive integer box, identical univariate objective templates and one or more powers of a full positive variable product with negative coefficients. The metadata prefilter ncons=0, 2≤nvars≤64, nintvars=nvars and minimization yields gear, nvs04, nvs06, nvs09, nvs16. Exact source recognition admits only nvs09; the other four refuse. The affected subset is therefore {nvs09}. The full set still measures recognition/refusal overhead and unrelated side effects. No aggregate subset statistic is meaningful for one instance.

## Limits and decision data still required

The theorem is narrow and syntactic capture intentionally misses equivalent algebraic forms. No constrained diagonal certificate, unequal weights, heterogeneous domains, partial certificate, or unresolved-tie fixing is exposed. Eighty decimal digits may refuse hard comparisons. This is ordinary Jensen diagonal attainment, not a literature novelty claim. Historical timings are not current-protocol evidence. A full 1,609-instance decision run at 60 seconds, its correctness/loss review, and independent reviews are required before making a performance/default decision; root coordinates them. Interactions with other features remain untested.
