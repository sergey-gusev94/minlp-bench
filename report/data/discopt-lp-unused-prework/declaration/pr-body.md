Skip unused primal seed preparation before the default HiGHS LP return. On this route the generic QUBO and trivial-primal blocks can only construct a local `initial_point` that the LP consumer never reads. The feature omits those blocks without changing the extracted LP, HiGHS options, model verification or certificate checks.

Branch: `feat/lp-unused-prework`, created from frozen discopt baseline `8740242d1688072bd9b444cc106a5b2370ccad86`. Reviewed candidate: `d5fb5860f7352f14b4188de854523091c83e4589`. PR target: `main`. The switch remains off by default: `DISCOPT_LP_UNUSED_PREWORK=1` enables it; an explicit `SolverTuning(lp_unused_prework=...)` takes precedence. The new field is keyword-only, preserving every existing positional constructor parameter.

The guard applies at the existing post-normalization/presolve dispatch point: default solver selection, resolved HiGHS backend, a pure continuous model currently classified as LP, and no lazy-constraint or incumbent feasibility callback. Explicit solver routes, native LPs, QPs, MILPs and feasibility-callback solves retain their preparation. Existing route validation and callback warnings stay at their original locations. With the switch off, the new predicate short-circuits after reading the switch.

The discarded seed is not an input to `_solve_lp_highs(model, t_start, time_limit)`. Both preparation blocks write only `initial_point` and local temporaries, so removing them preserves all LP data and numerical proof checks under nonbinding budgets. Saved preparation time may change a time-limited solve's outcome by leaving more time for HiGHS. No objective, bound or domain formula is introduced.

This implements only the remaining unused seed preparation. Baseline #1712 already caches variable offsets and skips LP convexity work. Those earlier changes and historical speed gains are not part of this PR. Under the planned default options, trivial-primal preparation is already off; the expected remaining saving is small, mainly avoiding QUBO import and immediate rejection work. Tests explicitly enable trivial-primal preparation to exercise the complete elimination contract; those test-only savings are not claimed for the decision run.

Validation from the candidate worktree used the frozen-baseline Python environment and its unchanged matching Rust extension; this PR changes no native code. Final-commit checks were repeated before this packet was prepared.

```sh
env PYTHONPATH=/home/sgusev/worktrees/minlp-lp-unused-prework/python DISCOPT_MILP_CONCURRENT_CROSS=0 /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python -m pytest -q python/tests/test_lp_unused_prework.py python/tests/test_843_qubo_primal.py
```

Result: **8 passed, 1 skipped**. The skipped existing QUBO module requires optional JAX, which is unavailable in this environment. Warnings are the expected callback-route warning and the missing pytest-timeout configuration plugin. The tests check environment and explicit tuning precedence, positional compatibility, actual skipped work, bitwise-identical complete CSC standard forms and verified results, and preserved native/QP/feasibility-callback preparation. `git diff --check` passes.

Exact planned candidate option activation:

```sh
env PYTHONPATH=/home/sgusev/worktrees/minlp-lp-unused-prework/python DISCOPT_LP_UNUSED_PREWORK=1 DISCOPT_DETERMINISTIC=1 DISCOPT_MILP_CONCURRENT_CROSS=0 /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python /home/sgusev/work/minlp-campaign/lp-unused-prework/local_check.py lp-only
```

The constructed `.nl` LP minimizes `-3*x0-2*x1+x2` on `0 <= xi <= 10`, `x0+x1+x2 <= 6`, `2*x0+x1 <= 8`. Its analytic optimum is `(2,4,0)`, objective `-14`. Importing and solving it returns verified HiGHS LP optimal, objective `-14.0`, bound `-14.000000000015`, zero nodes, and zero entries to either seed gate. With the feature off, both gates are entered once. This establishes the switch and real NL route; it is not an official MINLPLib activation.

Repeated off-check commands (each run twice):

```sh
env DISCOPT_LP_UNUSED_PREWORK=0 DISCOPT_DETERMINISTIC=1 DISCOPT_MILP_CONCURRENT_CROSS=0 /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python /home/sgusev/work/minlp-campaign/lp-unused-prework/local_check.py
env PYTHONPATH=/home/sgusev/worktrees/minlp-lp-unused-prework/python DISCOPT_LP_UNUSED_PREWORK=0 DISCOPT_DETERMINISTIC=1 DISCOPT_MILP_CONCURRENT_CROSS=0 /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python /home/sgusev/work/minlp-campaign/lp-unused-prework/local_check.py
```

All four records for each of `lp-target`, `nvs01`, `nvs02` and `ex4_1_1` match exactly in status, objective, bound, nodes, route and seed-gate counts. Settings are deterministic mode, cross-concurrency disabled, one solve thread, 20 nodes and a nonbinding 600-second time limit. All numerical-library thread environment variables were set to one. The existing batched node limit reports 31 nodes on `nvs02` in every arm. No local timing claim is made.

Two independent whole-code reviews approve final commit `d5fb5860f7352f14b4188de854523091c83e4589`, including the keyword-only compatibility correction:

- Independent scope/code reviewer: `/home/sgusev/work/minlp-campaign/lp-unused-prework/review-independent.md`.
- GPT gpt-6.1-sol: `/home/sgusev/work/minlp-campaign/lp-unused-prework/review-gpt-6.1-sol.md`.

Pre-run affected-subset declaration: the runtime structural condition is the guarded post-presolve continuous LP route stated above. Original MINLPLib metadata contains **zero LP instances** among the 1,609 members of `sets/full.txt`; `source-lp.txt` is therefore empty. This original-source classification does not establish an empty runtime subset, because existing normalization or presolve might change classification. Runtime reachability has not been exhaustively surveyed, and no official instance is currently confirmed to activate. For outcome-independent coverage, `affected.txt` conservatively contains **all 1,609 full-set instances**, copied before any decision run from `sets/full.txt` (SHA-256 `db359b6ee0538402923ce951dd3120eeb6590a5eeac95e9e148472b47bfb2c0a`). It is a coverage superset, not an activation list. The full and coverage-superset views coincide; attribute a gain to this feature only with evidence that the guard was reached.

Planned protocol decision run: solver `discopt`, candidate `feat/lp-unused-prework` at the reviewed commit, base `baseline` at `8740242d1688072bd9b444cc106a5b2370ccad86`, set `full`, time limit `60`, `cand_opts=DISCOPT_LP_UNUSED_PREWORK=1`, all other inputs at their defaults (48 workers; no `base_opts` or `fresh_base`). Frozen baseline self-comparison: run `40441271447`. The decision run, correctness/loss investigation and report remain pending. A neutral or negative result must be reported under the protocol; fewer Python calls alone do not establish solver-speed improvement.

Local evidence is in `/home/sgusev/work/minlp-campaign/lp-unused-prework/`: `implementation.json`, `manifest.json`, `source-census.json`, `final-pytest.log`, `final-on.json`, `final-baseline-{1,2}.json`, `final-off-{1,2}.json`, the NL target and checker, and both final review receipts. No publication or server run is authorized by the local qualification packet. Keep the switch off and leave the PR unmerged, as the user requested.

