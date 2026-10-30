Protocol recommendation: **ON** for a narrow speed improvement on declared targets. Full-set aggregate timing is effectively neutral, and the run found no additional solves. The switch remains off and this PR remains unmerged.

Pure one-hot signed Potts models currently use ordinary solver search. This adds an opt-in exact categorical elimination route that can return a verified original optimum before that search. General unary costs use labeled bucket elimination; label-independent unary costs use equality patterns to eliminate common color permutations.

The producer recognizes the complete original model, computes with exact rational source coefficients, reconstructs an attaining Boolean point, checks every original row and objective, and rechecks the source before publication. Unsupported structure, unfinished work or an objective that is not exactly representable in binary64 returns to the ordinary route. No partial certificate is published. The full derivation and implementation limits are in [docs/dev/potts-elimination.md](https://github.com/sergey-gusev94/discopt-dev/blob/bb9f4cced732d331468299eac8872596b9d754f8/docs/dev/potts-elimination.md).

The idea source is B05 in `minlp-notes/solver_improvements/consolidated/features/feature-manifest.csv` and its `features/potts.py` adapter. The solver implementation and derivation were written afresh; no archived timing result is used as current evidence.

### Revision and switch

- Branch: `feat/potts-elimination`, created from frozen baseline `8740242d1688072bd9b444cc106a5b2370ccad86`.
- Reviewed final commit: `bb9f4cced732d331468299eac8872596b9d754f8`.
- Candidate options, exactly as tested: `DISCOPT_POTTS_ELIMINATION=1`.
- Default: off. With the switch off, the optional route performs only its environment read.
- Explicit backends, nondefault NLP backends, feasibility/node/cut callbacks and keyword callbacks keep their ordinary route. Existing selector validation runs before the shortcut.
- This is finite discrete optimization. It excludes the overlapping continuous relaxation and OBBT topics in `research-20261026-*`.

### Local validation

The native extension is unchanged. Local tests use the freshly built frozen-baseline wheel's extension with this worktree's Python sources through explicit `PYTHONPATH`; baseline arms use the same environment's Python with `-I`. Solver repository GitHub Actions are disabled, so these are local results.

Executed:

```sh
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1 \
  PYTHONPATH=python \
  /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python \
  -m pytest -q python/tests/test_potts_elimination.py
ruff check python/discopt/_relax/potts_elimination.py \
  python/tests/test_potts_elimination.py python/discopt/solver.py \
  python/discopt/modeling/core.py
git diff --check
```

Results: **28 tests passed**; lint and whitespace checks passed. The tests include independent exhaustive comparisons for signed graphs, row/column gauges, both senses and 2–4 labels; color symmetry beyond the ordinary state cap; original point and bound publication; side/builder rows; restricted and hidden domains; changed sources; unfinished work; callback preservation and invalid selector validation. Warnings were the expected callback-owned Python spatial route and the local pytest configuration's missing timeout plugin.

The actual target/off-check driver was:

```sh
/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python \
  /home/sgusev/work/minlp-campaign/potts/discopt/run_checks.py
```

It removes inherited `DISCOPT_*` settings, sets `DISCOPT_DETERMINISTIC=1`, `DISCOPT_MILP_CONCURRENT_CROSS=0`, and all four dependency thread variables above to one. Each solve reads the original `.nl` and calls `Model.solve(time_limit=300, max_nodes=2, threads=1, deterministic=True)`. The 300 s limit did not bind. Baseline and feature-off each ran twice in separate processes. All four results matched exactly for every off-check instance:

| Instance | Status | Objective | Bound | Reported nodes |
| --- | --- | ---: | ---: | ---: |
| `nvs03` | feasible | 17 | 8.152139935520815 | 3 |
| `nvs09` | feasible | -37.894799641495474 | -53.676905566460306 | 3 |
| `graphpart_2pm-0044-0044` | optimal | -13 | -13 | 1 |

The reported node count includes the same owning solver work in both builds and need not equal the requested limited tree count.

Using the exact candidate options above, the same original-model solve driver recorded actual activation:

| Instance | Status | Objective = bound | Nodes | `potts/activated` |
| --- | --- | ---: | ---: | ---: |
| `graphpart_2g-0044-1601` | optimal | -954077 | 0 | 1 |
| `graphpart_2pm-0044-0044` | optimal | -13 | 0 | 1 |
| `graphpart_2pm-0055-0055` | optimal | -20 | 0 | 1 |

Per-arm JSON, logs, the exact drivers, census and checks are retained under `/home/sgusev/work/minlp-campaign/potts/discopt/`. **These local checks support correctness and activation; they make no timing or speed claim.**

### Independent review gate

Two independent reviewers accepted the complete mathematics and code at the exact final commit above:

- GPT `gpt-6.1-sol`, agent `sol_engineering_review`: approval in `review-gpt-6.1-sol.md`; independently reran all 28 tests, 120 additional exact-oracle models, four fresh/disconnected-color cases through eight labels, and all three public target activations.
- Agent `finite_fibers`: approval in `review-independent.md`; independently reran all 28 tests and 64 additional exhaustive original-formula comparisons.

Both receipts are retained in the evidence directory named above. Neither review endorses performance; no blocking issue remains.

### Prospective affected subset

Declared before the decision run: every original column is integer/binary with the full declared `[0,1]` domain; every original constraint is one of a disjoint covering set of equally sized exactly-one equations; there are 2–8 labels per group, 2–128 groups and 4–384 columns; all expressions satisfy the exact supported Boolean-quadratic grammar, depth/term and rational-size limits; and every cross-group objective matrix is a row/column unary gauge plus a signed equal-label Potts potential. The subset includes source-fit models on which the finite state, work or time limits refuse. It does not infer activation from family membership.

A source-only census of the frozen 1609-instance set gives these **24 names**, selected without looking at benchmark improvements:

```text
graphpart_2g-0044-1601
graphpart_2g-0055-0062
graphpart_2g-0066-0066
graphpart_2g-0077-0077
graphpart_2g-0088-0088
graphpart_2g-0099-9211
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
graphpart_3pm-0234-0234
graphpart_3pm-0244-0244
graphpart_3pm-0333-0333
graphpart_3pm-0334-0334
graphpart_3pm-0344-0344
graphpart_clique-40
graphpart_clique-50
```

### Decision run and merge status

The [protocol decision run 40537297722](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40537297722) tested the exact reviewed candidate against the frozen baseline on all 1,609 instances. It used a 60-second limit, 48 workers, `DISCOPT_POTTS_ELIMINATION=1`, and all other default workflow inputs. Baseline results were reused from run 40441271447.

The accepted recommendation is **ON**. Completion classes were unchanged: 604 verified solves, one unverified result and 1,004 limits in each arm. There were no wrong results, errors, solved losses, borderline transitions, or instance slowdowns exceeding both a factor of two and five seconds. Four declared targets reached zero branch-and-bound nodes:

| Instance | Baseline seconds / nodes | Candidate seconds / nodes |
| --- | ---: | ---: |
| `graphpart_2g-0044-1601` | 1.47 / 1 | 0.72 / 0 |
| `graphpart_2g-0055-0062` | 2.12 / 7 | 0.92 / 0 |
| `graphpart_2pm-0044-0044` | 1.47 / 1 | 0.67 / 0 |
| `graphpart_2pm-0055-0055` | 2.17 / 3 | 0.92 / 0 |

The declared 24-instance time SGM ratio (candidate/baseline, one-second shift) was 0.942211, compared with 1.000708 in the unchanged-baseline self-comparison. The full-set ratio was 0.999805, effectively neutral. Some cohort timings increased modestly, including 14.29→15.04 and 15.44→16.14 seconds. This supports a narrow target speed improvement, without a universal speed or additional-solve claim. Root independently checked the CSV, run metadata and arithmetic; the [campaign report](https://github.com/sergey-gusev94/minlp-bench/pull/1) retains the full evidence and limits.

Feature interactions have not been measured. Keep this PR **unmerged** and its switch disabled by default, as requested by the user.
