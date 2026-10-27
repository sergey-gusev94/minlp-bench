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

The protocol run will use solver `discopt`, candidate `feat/assignment-flow`, base `baseline`, set `full`, time limit `60`, `cand_opts=DISCOPT_ASSIGNMENT_FLOW=1`, with all other inputs default and no `fresh_base` or base options. Baseline noise reference: run `40441271447`. Run data, correctness/loss investigation and decision will be documented after measurement. No new timing claim or default recommendation is made here. Keep the PR unmerged at the user's request.

