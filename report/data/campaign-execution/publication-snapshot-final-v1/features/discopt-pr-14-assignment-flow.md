Protocol recommendation: **OFF**. The exact assignment-flow method has a deliberately empty official prospective cohort and no measured completion or speed gain. Process improvements and adverse limited quality remain documented without causal claims. The switch stays off and this PR stays open and unmerged.

Solve complete uniform-clique assignment models by exact integral min-cost flow, with arbitrary signed unary costs and missing choices. An independent compact group-price checker and original-model witness/objective checks must agree before returning a certified optimum. `DISCOPT_ASSIGNMENT_FLOW` defaults to `0`.

The branch starts from frozen baseline `8740242d1688072bd9b444cc106a5b2370ccad86`. Current implementation: `799ba42248d473407090c14c63677e9044035be9`.

The full mathematical derivation and recognition, resource and publication contracts are in `docs/dev/assignment-flow.md`. Group pair costs are `b_g k_g(k_g-1)/2`, `b_g >= 0`; source-item-choice-slot flow has integral capacities. Publication independently verifies that each selected `c_ig+p_g` is item-minimal and every actual count satisfies the available adjacent marginal price inequalities. This supplies an exact finite-sum lower bound attained by the original point. No model changes, source-name matching, supplied optima, or partial certificates are used.

## Local validation

```sh
PYTHONPATH=python OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 DISCOPT_MILP_CONCURRENT_CROSS=0 \
 /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python \
 -m pytest -q python/tests/test_assignment_flow.py
```

Result: 27 passed. This includes exhaustive exact flow comparisons, missing choices, arbitrary signed unary costs, original-model reconstruction, compact-price rejection, domain/cycle/fanout/shared-DAG guards, budgets, and explicit-route/default-off contracts. Ruff and `git diff --check` pass. Existing missing `pytest-timeout` warning only.

```sh
PYTHONPATH=python /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python /home/sgusev/work/minlp-campaign/assignment-flow/discopt/check_local.py activation
PYTHONPATH=python /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python /home/sgusev/work/minlp-campaign/assignment-flow/discopt/check_local.py offcheck
```

The three fresh exported `.nl` targets activate with exact planned **`cand_opts=DISCOPT_ASSIGNMENT_FLOW=1`**, return optimal objective equal to bound at −15, −11 and −55, use zero nodes, and pass original `verify_point`. Their objectives match independent exhaustive assignment enumeration.

Off-check: `DISCOPT_DETERMINISTIC=1 DISCOPT_MILP_CONCURRENT_CROSS=0`, `Model.solve(time_limit=600, threads=1, deterministic=True, max_nodes=1)`, switch unset. Two baseline and two candidate solves each on `nvs03`, `nvs04`, `ex3_1_1`, and `graphpart_clique-20` give identical status, objective, bound and nodes, including within-build repeats. No time budget binds. Python-only candidate uses the matching freshly built frozen-baseline native extension. These local checks support no timing claim.

## Affected subset declared before measurement

The structural subset is complete scalar Boolean assignment models with disjoint exactly-one rows covering all variables and positive complete uniform objective group cliques, arbitrary unary costs and missing choices, within the documented limits. Singleton variables form separate zero-curvature groups. Recognition uses no instance name, reference optimum or measured outcome.

The full-set structural-only census called source recognition without flow or optimization: **zero admissions among 69 metadata-eligible models**. Thus the declared affected MINLPLib subset is empty for this implementation. The full benchmark measures refusal overhead and side effects; constructed cases establish activation rather than an official-library speed gain. The raw census, activation/off-check records, generators and commands are in `/home/sgusev/work/minlp-campaign/assignment-flow/discopt/`.

## Review and decision

Two independent whole-code and mathematical reviews, including GPT gpt-6.1-sol, approved final exact commit `799ba42248d473407090c14c63677e9044035be9` before the decision run. The final receipts are `review-gpt-6.1-sol.md` and `review-independent.md` in the evidence directory; their hashes are recorded in the manifest.

## Protocol decision: OFF

The accepted recommendation is **OFF**, agreeing with the numerical default. The [decision run 40604050344](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40604050344) measured exact `799ba42248d473407090c14c63677e9044035be9` with `solver=discopt`, `candidate=feat/assignment-flow`, `base=baseline`, `set=full`, `time_limit=60`, `cand_opts=DISCOPT_ASSIGNMENT_FLOW=1`, and all other defaults: 48 workers, no base options and no `fresh_base`. Stored baseline 40441271447 was reused unchanged.

Both arms finish the same 605 cases, with no completion flips, wrong/error results or strict actual-wall severe slowdown. Full/common-finished SGM ratios 1.001218/1.003837 show no measured speed gain. The deliberately empty original prospective cohort has **N/A** affected/noise means, not zero or one. Three constructed exported-NL activations establish a nonempty supported exact class and local correctness, not official server speed.

The real process improvement on `watercontamination0202` remains recorded: hard kill→normal limited exit, actual wall 124.4076→68.4213 seconds, without an incumbent, bound or newly finished case. Total kills fall four→three. This is not credited causally to assignment-flow. Three other actual overruns increase by more than five seconds but remain below twice baseline; limit charging does not hide them.

Limited-solve quality is mixed and all three mean gaps worsen. Six incumbent outcomes and 51 bounds worsen across 57 distinct adverse cases; three incumbent reports disappear and two are acquired. These costs remain explicit, without noise or feature-cause attribution. No route/phase trace proves whole-solve inactivity or zero import/refusal/descendant cost.

The bounded source review finds no admitted original positive case or concrete simple significant fix. Relaxing proven source conditions from metadata alone is unjustified. No source variant, new probe/test or extra server run is warranted.

Publication provenance is retained separately: the old declaration c4e89780 and approved predispatch ready snapshot 37f4a369 differ only by publication_status='prepared', declaration path and existing_pr_requires_head_and_body_update=false. The approved snapshot was refreshed before workflow submission; source, baseline, options, cohort, reviews and root authority remain identical. Both byte versions, the original preparation and later completion metadata are archived with their roles. This is not run invalidity or a reason to repeat.

Root independently verified metadata, baseline identity and bound raw/source audits. The [campaign report](https://github.com/sergey-gusev94/minlp-bench/pull/1) retains the valid exact method, constructed examples, full process/quality observations and provenance. Keep this PR open and **unmerged**, with the switch disabled by default. No source/baseline/cache/noise-reference change or combined-feature gain is claimed.
