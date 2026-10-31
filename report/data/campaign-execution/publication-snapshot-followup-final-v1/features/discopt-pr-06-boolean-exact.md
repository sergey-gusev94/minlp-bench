Protocol recommendation: **ON**, based on 11 additional verified solves with no losses in the isolated full-set decision run. The feature remains disabled by default and this PR remains unmerged.

## Change

Add an optional exact root solver for Boolean polynomial objectives. It combines exact rational source capture, strict quadratic fixed-spin and strong-bond substitutions, and bounded min-sum factor elimination. For example, `autocorr_bern20-05` retains the baseline's uncertified 10-node result with the switch off; with the switch on it returns the verified optimum `-416` with bound `-416` and zero branch-and-bound nodes.

The method changes no model in place. It publishes only a completed unconstrained objective optimum whose reconstructed attainer satisfies every original row exactly. Otherwise it returns no result and the ordinary solver continues. Original-coordinate witness values and objective must be exactly representable as finite binary64 values. Completed certificates use the explicit provenance value `exact_search`.

- Branch: `feat/boolean-exact`.
- Baseline the branch was created from: `8740242d1688072bd9b444cc106a5b2370ccad86` (`baseline`).
- Reviewed candidate: `4dc4335f362113e7dd4ed5a9726743d08da84e01`.
- Switch: `DISCOPT_BOOLEAN_EXACT`; default **off** (`0`).
- Exact planned candidate options: `DISCOPT_BOOLEAN_EXACT=1`.

## Mathematical and implementation scope

Stored binary64 literals are interpreted as exact rationals. Only owned Boolean integer coordinates and supported scalar polynomial syntax are accepted. Every source child is checked before cancellation; an active/complete graph walk rejects cycles, unsupported domains and foreign references. One genuinely free continuous scalar is supported only when a linear objective and its sole binding row permit exact objective-variable elimination, with sense and coefficient signs checked.

For a quadratic objective, the substitution `s_i = 2*x_i - 1` gives fields `H_i = 2*a_i + sum_j q_ij` and couplings `J_ij = q_ij`. Strict field dominance fixes a spin, and strict edge dominance establishes an equality or complement relation. A one-spin flip proves each implication. Exact substitution and reverse replay preserve an attaining assignment. Higher-degree polynomials skip these quadratic reductions.

Each min-sum step replaces all factors containing one variable by their exact two-way minimum over that variable for every neighboring assignment. This preserves the global optimum. Reverse table traceback reconstructs an attainer, which is checked against the original expanded polynomial and every original row. Objective-only reductions are never imposed as fixings on the constrained model.

Admission is bounded by 512 original scalar coordinates, 40,000 nonzero terms, 512-bit rational coefficients and checked accumulators, 80,000 pending source frames, frontier width 16, 300,000 cumulative table entries and two million counted work units. Source edges and factor adjacency work are charged before expansion. The optional wall allowance is within the whole-solve deadline and at most 0.5 seconds and five percent of the requested limit. Polling is cooperative; a bounded inner operation can cross a deadline poll. Refusals confer no bound or certificate.

Explicit solver/backend routes, NLP-BB selection, nondefault NLP backends, tree selectors, callbacks, extra options and nondefault GDP routes retain their ordinary behavior. The disabled path only reads the switch. No `SolverTuning` fields or native-code changes are introduced.

## Prospective affected subset

Declared before the decision run: the **114** instances in `full` admitted by the deterministic source-capture and common-scaling checks, before optimization. They have at most 512 original scalar coordinates, Boolean integer domains, accepted scalar polynomial objective and rows, and at most one genuinely free isolated objective variable with a binding sole row. The census suppresses the optimization kernel. It does not select by optimum, feasible attainer, frontier success, timing or gain. Later resource refusals remain in the affected subset; all overhead and other side effects are also assessed on `full`.

<details>
<summary>All 114 prospectively declared instances</summary>

```text
autocorr_bern20-03
autocorr_bern20-05
autocorr_bern20-10
autocorr_bern20-15
autocorr_bern25-03
autocorr_bern25-06
autocorr_bern25-13
autocorr_bern25-19
autocorr_bern25-25
autocorr_bern30-04
autocorr_bern30-08
autocorr_bern30-15
autocorr_bern30-23
autocorr_bern30-30
autocorr_bern35-04
autocorr_bern35-09
autocorr_bern35-18
autocorr_bern35-26
autocorr_bern35-35fix
autocorr_bern40-05
autocorr_bern40-10
autocorr_bern40-20
autocorr_bern40-30
autocorr_bern40-40
autocorr_bern45-05
autocorr_bern45-11
autocorr_bern45-23
autocorr_bern45-34
autocorr_bern45-45
autocorr_bern50-06
autocorr_bern50-13
autocorr_bern50-25
autocorr_bern50-38
autocorr_bern50-50
autocorr_bern55-06
autocorr_bern55-14
autocorr_bern55-28
autocorr_bern55-41
autocorr_bern60-08
autocorr_bern60-15
autocorr_bern60-30
cardqp_iqp
chimera_mgw-c8-439-onc8-001
chimera_mgw-c8-439-onc8-002
chimera_mgw-c8-507-onc8-01
chimera_mgw-c8-507-onc8-02
chimera_selby-c8-onc8-01
chimera_selby-c8-onc8-02
color_lab3_3x0
color_lab3_4x0
color_lab6b_4x20
crossdock_15x7
crossdock_15x8
graphpart_2g-0044-1601
graphpart_2g-0055-0062
graphpart_2g-0066-0066
graphpart_2g-0077-0077
graphpart_2g-0088-0088
graphpart_2g-0099-9211
graphpart_2g-1010-0824
graphpart_2pm-0044-0044
graphpart_2pm-0055-0055
graphpart_2pm-0066-0066
graphpart_2pm-0077-0777
graphpart_2pm-0088-0888
graphpart_2pm-0099-0999
graphpart_3g-0234-0234
graphpart_3g-0244-0244
graphpart_3g-0333-0333
graphpart_3g-0334-0334
graphpart_3g-0344-0344
graphpart_3g-0444-0444
graphpart_3pm-0234-0234
graphpart_3pm-0244-0244
graphpart_3pm-0333-0333
graphpart_3pm-0334-0334
graphpart_3pm-0344-0344
graphpart_3pm-0444-0444
graphpart_clique-20
graphpart_clique-30
graphpart_clique-40
graphpart_clique-50
graphpart_clique-60
graphpart_clique-70
hadamard_4
hadamard_5
hadamard_6
hadamard_7
hmittelman
ising2_5-300_5555
qap
qspp_0_10_0_1_10_1
qspp_0_11_0_1_10_1
qspp_0_12_0_1_10_1
sonet22v5
sonet23v4
sonet24v5
sonet25v6
sonetgr17
sporttournament06
sporttournament08
sporttournament10
sporttournament12
sporttournament16
sporttournament18
sporttournament20
sporttournament22
sporttournament24
sporttournament26
sporttournament28
sporttournament30
sporttournament32
toroidal2g20_5555
toroidal3g7_6666
```

</details>

## Local validation

Commands ran from `/home/sgusev/worktrees/minlp-discopt-boolean` using the fresh frozen-baseline Python/native environment and the feature's Python sources:

```sh
PYTHONPATH=python /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python -m pytest -q python/tests/test_boolean_exact.py python/tests/test_1244_bound_valid.py
ruff check python/discopt/solver.py python/discopt/modeling/core.py python/discopt/solvers/boolean_exact.py python/tests/test_boolean_exact.py
git diff --check
```

Results: **46 passed**: 31 feature tests and 15 selected existing bound-source contracts; repository gates deselected 49 existing tests. Ruff and whitespace checks passed. The only pytest warning concerns the unavailable timeout configuration option. The committed tests include 240 independently enumerated random objectives, strict/tied dominance, traceback, fixed domains, objective-variable signs and senses, exact source cancellation, unsupported hidden domains, cyclic expressions, shared fanout, rational-growth limits, provenance and route preservation.

Protocol off-check command:

```sh
/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python /home/sgusev/work/minlp-campaign/discopt-boolean/check_local.py
```

The script used two fresh-process repetitions per build, deterministic mode (`deterministic=True`, `DISCOPT_DETERMINISTIC=1`), one thread, `DISCOPT_MILP_CONCURRENT_CROSS=0`, `max_nodes=10`, and a nonbinding `time_limit=600`. Baseline imports used `python -I`; candidate imports used `PYTHONPATH=worktree/python` with the identical baseline native extension. Every within-build and cross-build status, objective, bound and node count matched exactly:

| Instance | Status | Objective | Bound | Nodes |
| --- | --- | ---: | ---: | ---: |
| autocorr_bern20-03 | optimal | -72 | -72 | 1 |
| autocorr_bern20-05 | feasible | -416 | -1896 | 10 |
| autocorr_bern25-03 | optimal | -92 | -92 | 1 |
| nvs03 | optimal | 16 | 16 | 3 |

Every reported off-check point passed original-model `verify_point`.

Actual activation used the exact planned `DISCOPT_BOOLEAN_EXACT=1`, the same deterministic/thread/concurrency settings, a 10-node limit and a nonbinding 600-second limit. The off-check script runs the first three targets; the supplemental command runs the remaining three:

```sh
DISCOPT_BOOLEAN_EXACT=1 DISCOPT_DETERMINISTIC=1 DISCOPT_MILP_CONCURRENT_CROSS=0 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=python /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python /home/sgusev/work/minlp-campaign/discopt-boolean/activation_extra.py
```

| Instance | Objective and bound | Branch-and-bound nodes |
| --- | ---: | ---: |
| autocorr_bern20-03 | -72 | 0 |
| autocorr_bern20-05 | -416 | 0 |
| autocorr_bern25-03 | -92 | 0 |
| autocorr_bern20-10 | -2936 | 0 |
| autocorr_bern25-06 | -960 | 0 |
| autocorr_bern30-04 | -324 | 0 |

All six results record feature activation, use `exact_search`, match the MINLPLib reference objective, and pass original-model `verify_point`. These local checks support correctness and activation and make **no timing claim**.

## Independent reviews

Two independent complete code and mathematical reviews approve the exact candidate SHA above:

1. **GPT gpt-6.1-sol**: `review-gpt-6.1-sol.md`. On the final SHA, independently reran all 46 selected tests, all six real exact-option activations, and baseline/off pairs. Its separate original-DAG audit checked 240 constrained rational-dyadic models; every one of the 163 returned certificates matched exhaustive constrained enumeration.
2. **Independent reviewer `/root/grid_counts`**: `review-independent.md`. On the final SHA, reran all 31 feature tests, 168 independent exact-kernel comparisons and 168 independent whole-model comparisons; all 144 published points matched enumeration and passed `verify_point`.

Both reviewers checked the complete corrective diff. Hidden cycles, unpaid source fanout, unchecked rational verification growth and oversized-factor refusal costs were fixed and covered by regressions. Neither review has an unresolved blocking finding.

The review receipts, exact local commands and results, prospective census, and rederived report mathematics are retained under `/home/sgusev/work/minlp-campaign/discopt-boolean/` in `manifest.json`, `review-gpt-6.1-sol.md`, `review-independent.md`, `local-checks.json`, `extra-activations.json`, `affected.txt`, and `mathematics.tex`.

## Decision measurement and merge status

The [protocol decision run 40533898819](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40533898819) tested the exact reviewed candidate above against the frozen baseline on all 1,609 instances, with a 60-second limit, 48 workers, `DISCOPT_BOOLEAN_EXACT=1`, and all other workflow inputs at their defaults. Baseline results were reused from run 40441271447; no fresh baseline was requested.

The accepted recommendation is **ON**. Verified solves increased from 604 to 615, with one unverified result unchanged. All 11 clear gains lie in the 114-instance prospective affected subset. Each gained CSV row reports zero branch-and-bound nodes and a candidate time between 0.97 and 3.62 seconds. There were no solved losses, borderline transitions, wrong results, errors, or all-row slowdowns exceeding both 2x and 5 seconds.

Candidate/baseline time SGM ratios with a one-second shift were 0.975326 on the full set, 0.990086 on common-finished instances, and 0.687324 on the declared subset. The corresponding subset ratio in the unchanged-baseline self-comparison was 1.000838. Root independently checked the CSV, run metadata and decision arithmetic; the [campaign report](https://github.com/sergey-gusev94/minlp-bench/pull/1) records the evidence and limitations.

These are isolated-feature results. They do not measure interactions with other improvements. Keep this PR **unmerged** and leave its switch disabled by default, as requested by the user.
