# Independent review: unused LP primal preparation

Reviewed final candidate: `d5fb5860f7352f14b4188de854523091c83e4589`.
The complete original implementation was reviewed at `620baaff8a1e6431519fb7452e768201eaba0526`; the complete compatibility-only successor delta was independently reviewed and checked below.
Baseline: `8740242d1688072bd9b444cc106a5b2370ccad86`.
Worktree: `/home/sgusev/worktrees/minlp-lp-unused-prework`.
Reviewer: independent scope/code reviewer, not implementation or test author. I did not read the other protocol review before reaching this verdict. No feature files were edited.

**Verdict: PASS at the final candidate above. No blocking correctness or implementation findings.** This is a code review, not publication or dispatch authorization, a speed benefit or an on-by-default decision. The effect on the official full set may be small or absent; report that uncertainty plainly.

## Final compatibility correction and independent recheck

The only production difference from the original reviewed commit is `kw_only=True` on the new `lp_unused_prework` dataclass field. This prevents insertion of that field from changing existing positional constructor meanings. The only other change is its focused signature regression. The primal-work predicate and complete solve path are byte-unchanged from the original review.

At final commit `d5fb5860f7352f14b4188de854523091c83e4589`, I independently reran the exact focused command quoted below: **8 passed, 1 skipped**, with the same expected callback-route and missing-timeout-plugin warnings. The skipped existing QUBO module requires unavailable optional JAX; this is not a pass of that module. I also compared the complete `SolverTuning` constructor signatures in separate frozen-baseline and candidate Python processes: every existing parameter retains its original order and kind, and the sole added field is keyword-only. The complete lists and result are in `review-final-constructor.json`. `git diff --check 620baaff8a1e6431519fb7452e768201eaba0526 HEAD` passed and the final worktree was clean. These checks supersede the earlier seven-test receipt without relabeling the original activation and off-check runs as new executions; their unchanged solve code remains covered.

## Code and contract reasoning

The complete three-file diff was inspected against the frozen baseline, together with its surrounding solver-family dispatch, backend/option validation, seed implementation and final LP consumer.

At `python/discopt/solver.py:17277`, the new predicate requires the switch, default solver selection, HiGHS backend, a pure continuous model classified as LP at the current dispatch point, and absence of feasibility callbacks. The only skipped statements are the QUBO and trivial-primal preparation blocks. Their product is a local `initial_point`; the LP return at `:17394` calls `_solve_lp_highs(model, t_start, time_limit)` without it. The consumer at `:36884` builds the same standard form from the model, computes the remaining whole-solve allowance, invokes the same verified LP solver and performs the same dual/certificate recovery. It has no fallback path that could later consume an initial seed.

The QUBO admission function rejects any nonempty pure continuous model before quadratic search. The optional trivial seed creates/evaluates candidate points but does not alter the mathematical model or LP options. Thus under nonbinding elapsed budgets, omitting this preparation preserves the LP data and numerical proof checks. The committed standard-form test checks every supplied CSC component, objective vector/constant, rows, variable bounds and integrality positions. Faster preparation can legitimately leave more time for a time-limited LP, so the proof is not a claim of timing-independent equality on every bounded solve.

Family dispatch, explicit engine-option rejection, LP node/cut-callback warnings, solver-start accounting and the original HiGHS verification remain at their prior locations. Feasibility callbacks still force the spatial route and preserve its primal work. Native LPs and QPs keep preparation. A caller-supplied initial point remains subject to existing validation; both skipped blocks already require `initial_point is None`. With the feature off, the new code reads its tuning switch and short-circuits without new model queries or seed behavior. The tuning field defaults off and uses the existing environment parser; explicit tuning takes precedence.

No new mathematical optimizer, bound formula, objective approximation or domain assumption is introduced. The dependency/elimination argument above covers optimal, infeasible, unbounded and nonoptimal LP outcomes because none of the consumer branches reads the discarded seed.

## Independent targeted validation

Runtime: `/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python`; candidate Python source selected through `PYTHONPATH`, unchanged matching baseline extension.

Executed from the candidate worktree:

```sh
env PYTHONPATH=/home/sgusev/worktrees/minlp-lp-unused-prework/python DISCOPT_MILP_CONCURRENT_CROSS=0 /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python -m pytest -q python/tests/test_lp_unused_prework.py python/tests/test_843_qubo_primal.py
```

Original-review result: **7 passed, 1 skipped**. Final-commit rerun after the compatibility regression: **8 passed, 1 skipped**. The unknown pytest-timeout configuration warning and expected feasibility-callback spatial-route warning are environmental/existing behavior; no failures were hidden. The tests exercise default/env/explicit switch precedence, actual skipped seed work, identical complete standard form and answers, preserved warning behavior, and native/QP/feasibility-callback refusals.

Independently repeated exact planned environment-option activation:

```sh
env PYTHONPATH=/home/sgusev/worktrees/minlp-lp-unused-prework/python DISCOPT_LP_UNUSED_PREWORK=1 DISCOPT_DETERMINISTIC=1 DISCOPT_MILP_CONCURRENT_CROSS=0 /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python /home/sgusev/work/minlp-campaign/lp-unused-prework/local_check.py lp-only
```

Result: exported NL LP target returned optimal, objective `-14.0`, bound `-14.000000000015`, zero nodes, verified `highs-lp` route; both seed-gate call counts were zero. This verifies the exact `DISCOPT_LP_UNUSED_PREWORK=1` spelling and real NL entrypoint.

Independently repeated the baseline and disabled-candidate off-check commands:

```sh
env DISCOPT_LP_UNUSED_PREWORK=0 DISCOPT_DETERMINISTIC=1 DISCOPT_MILP_CONCURRENT_CROSS=0 /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python /home/sgusev/work/minlp-campaign/lp-unused-prework/local_check.py
env PYTHONPATH=/home/sgusev/worktrees/minlp-lp-unused-prework/python DISCOPT_LP_UNUSED_PREWORK=0 DISCOPT_DETERMINISTIC=1 DISCOPT_MILP_CONCURRENT_CROSS=0 /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python /home/sgusev/work/minlp-campaign/lp-unused-prework/local_check.py
```

The two complete four-instance outputs were identical in status, objective, bound, nodes, route and seed-gate counts. LP target, nvs01 and ex4_1_1 solved; nvs02 stopped at the same batched 31-node count with identical bound. These use deterministic mode, concurrency-cross disabled, node limit 20 and a nonbinding 600-second time limit. The author's stored two repetitions were also inspected; their values agree. No timing claim follows from these checks.

Additional inline reviewer probes are saved in `reviewer-boundaries.json`. Off/on maximization LPs had identical objective `19.0`, bound `19.000000000013` and zero nodes; rowless LPs had identical objective `-8.0`, bound `-8.000000000011` and zero nodes. Eligible ON calls skipped both seed gates, OFF called both. An infeasible LP exited before this feature in the same existing declared-box proof in both arms. A fixed-variable product objective remained classified QP, took the same spatial route and retained both seed gates in both arms. The latter is useful negative evidence: mathematical reducibility to an LP does not by itself imply this implementation activates.

## Affected subset and performance limits

Declare the subset by structure **at the existing post-normalization/presolve dispatch point**: pure continuous LPs with default solver selection, HiGHS backend and no lazy/incumbent feasibility callback. It is correct to include an originally nonlinear/mixed model only if the existing transformations actually produce this structure. Original MINLPLib metadata listing zero LPs is not a proof that this runtime subset is empty. Equally, the current evidence does not establish an affected official instance: the supplied positive target is a constructed NL LP and the fixed-product reviewer countercheck did not turn into an LP.

The ordinary baseline has trivial-primal preparation off. Its default eligible LP work is mainly QUBO gate/import and immediate structural rejection; large historical LP gains included convexity work that the frozen baseline already skips. Tests enable trivial-primal work to check the full elimination contract, not to demonstrate a default-workload speed gain. The report and PR must not attribute those test-only savings or older convexity-removal savings to this feature.

The structural subset is suitable for declaration before the decision run. A targeted real-instance reachability check would sharpen the potential-impact estimate, but absence of that evidence is a performance limitation rather than a code defect. The decision run must determine whether this small remaining optimization solves more problems or saves meaningful time. If it does neither, retain the measured negative/neutral result and apply the protocol's decision rules; do not infer improvement from fewer Python calls alone.

This review covers final SHA `d5fb5860f7352f14b4188de854523091c83e4589`. Any substantive follow-up requires review of the changed diff. PR creation, pre-run declarations, server decision data, loss/correctness investigation, artifact preservation and report compilation remain campaign responsibilities. No publication, dispatch or merge is authorized by this review.
