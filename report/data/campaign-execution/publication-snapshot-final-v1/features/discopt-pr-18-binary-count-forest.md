Protocol recommendation: **OFF**, overriding the mechanical numerical ON default. The valid count-forest method saves 0.55 seconds on one short case, with no broader material gain; adverse limited-solve quality and overruns remain documented. The switch stays off and this PR stays open and unmerged.

This adds an optional complete exact optimizer for binary quadratic objectives whose interaction graph is a forest or becomes a forest after grouping at most eight interaction types. Variables within a type may have unequal unary costs: sorted prefix sums provide the exact cost at each count. Forest messages and traceback recover a global objective minimizer. Publication requires that this point satisfy every original constraint exactly; otherwise the method declines and ordinary solving continues.

Branch `feat/binary-count-forest` starts from frozen baseline `8740242d1688072bd9b444cc106a5b2370ccad86`. Candidate: `a153e65970b4efbbc4879a59fcd1a76bfe98cc06`. Enable with `DISCOPT_BINARY_COUNT_FOREST=1`; its default is off. With the switch off, the integration only reads the environment switch. No tuning field or arithmetic dependency is added. The complete derivation is in `docs/dev/binary-count-forest.md`.

Exact scalar source capture validates both operands before cancellation and accumulates additive DAG weights without retaining every polynomial prefix. Every original internal and cross interaction is rechecked. Operand fanouts are charged before tuple copying or pending-stack allocation; exact builtin term containers prevent underreported lengths or arbitrary iteration callbacks. Recognition, messages, source revalidation and witness checks share 262,144 counted operations, 4,096 rational bits and at most 0.5 seconds of remaining solve time. No partial proof or bound is published. Explicit algorithm, backend, tuning and callback controls retain their ordinary route.

The affected subset is declared before benchmarking: original sources with 1–128 scalar coordinates whose integer domains are exactly `{0,1}`, at most 128 supported quadratic rows, and a signed quadratic interaction graph that is an ordinary forest or a forest after compression into at most eight exact interaction types. Resource and original-witness refusals remain in the subset. The census uses source structure and no solve outcome or timing selection.

All four full-set instances in that subset are `st_miqp1`, `st_test1`, `st_test5`, and `st_test6`. The corpus census and raw structural records are retained in the campaign evidence.

Local checks:

- `env PYTHONPATH=/home/sgusev/worktrees/minlp-discopt-binary-count-forest/python /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python -m pytest python/tests/test_binary_count_forest.py -q`: 24 passed. The existing environment warning says the optional pytest-timeout configuration is unavailable.
- `ruff check python/discopt/_relax/binary_count_forest.py python/tests/test_binary_count_forest.py`: passed.
- `ruff format --check python/discopt/_relax/binary_count_forest.py python/tests/test_binary_count_forest.py`: passed.
- `git diff --check`: passed.

The tests compare exact messages and recovered points to exhaustive finite binary optimization. They cover unequal unary costs, mixed signs, interior counts, shared DAGs, expanded `.nl` inputs, original quadratic/affine rows, unsupported operators and domains, source changes, resource refusal, outward rounding, invalid backend validation, explicit tuning and the disabled switch. An independent reviewer also checked 500 shared-DAG cases against 10,464 exact point evaluations and 500 count-forest cases against exhaustive optima and witnesses; all matched.

With the exact planned `cand_opts=DISCOPT_BINARY_COUNT_FOREST=1`, `Model.solve(time_limit=60, threads=1)` certified `st_test1` and two constructed expanded `.nl` cliques (32 and 64 bits), each with zero B&B nodes and the `binary-count-forest` route. The constructed references are independently given by the minimum of their univariate count formula. These runs demonstrate activation and correctness and support no speed claim.

The off-check ran two baseline and two disabled-feature solves per instance on `nvs03`, `nvs04`, `nvs06`, `nvs08`, and `nvs10`. Both arms used deterministic mode, one thread, `DISCOPT_MILP_CONCURRENT_CROSS=0`, `max_nodes=5`, and a nonbinding 300-second limit. Status, objective, bound and node count matched exactly within and between both builds. The existing convex-kernel route on `nvs10` reports 22 nodes despite the outer node limit; all four solves followed that same route and finished identically.

The recorded off-check commands were:

```sh
env DISCOPT_DETERMINISTIC=1 DISCOPT_MILP_CONCURRENT_CROSS=0 DISCOPT_BINARY_COUNT_FOREST=0 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 nice -n 15 /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python -I /home/sgusev/work/minlp-campaign/binary-count-forest/discopt/check_instances.py nvs03 nvs04 nvs06 nvs08 nvs10
env DISCOPT_DETERMINISTIC=1 DISCOPT_MILP_CONCURRENT_CROSS=0 DISCOPT_BINARY_COUNT_FOREST=0 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=/home/sgusev/worktrees/minlp-discopt-binary-count-forest/python nice -n 15 /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python /home/sgusev/work/minlp-campaign/binary-count-forest/discopt/check_instances.py nvs03 nvs04 nvs06 nvs08 nvs10
```

Each runner reads a fresh `.nl` per repetition and calls `model.solve(time_limit=300, max_nodes=5, deterministic=True, threads=1)`. Raw results remain in the campaign evidence.

Two independent whole-code and mathematical reviews approve exact `a153e65970b4efbbc4879a59fcd1a76bfe98cc06`, including the final resource/fanout corrections: GPT `gpt-6.1-sol` in `review-gpt-6.1-sol.md`, and the independent exact reviewer in `review/review.json`. Both final receipts were bound before root authorized the decision run. The metadata clarification and immutable pre-run wording remain retained in the publication addendum; the completed performance decision follows.

## Protocol decision: OFF, overriding the mechanical numerical default

The accepted recommendation is **OFF**, an explicit override of the mechanical numerical default ON. The [decision run 40593625949](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40593625949) measured exact `a153e65970b4efbbc4879a59fcd1a76bfe98cc06` with `solver=discopt`, `candidate=feat/binary-count-forest`, `base=baseline`, `set=full`, `time_limit=60`, `cand_opts=DISCOPT_BINARY_COUNT_FOREST=1`, and all other defaults: 48 workers, no base options and no `fresh_base`. Baseline 40441271447 was reused unchanged.

The method has a useful narrow gain on `st_test1`: 1.22→0.67 CSV seconds and 7→0 nodes with the same zero optimum. The other three declared rows retain their node counts; all four are already short solves, and no full-set completion is gained. Full/common-finished time SGM ratios 1.00002621/1.00008251 are neutral. The four-row 0.892287 summary does not establish broad performance benefit; a single half-second saving does not justify enabling this optional path globally.

All 3218 raw classifications/process records reconcile with no wrong/error result, completion loss, new process anomaly or strict actual-wall slowdown exceeding both 2x and 5 seconds. Limited-solve means improve slightly and one more incumbent is available, but six incumbent outcomes and 49 bounds worsen, including two incumbent disappearances. All adverse rows and four longer actual-wall overruns remain recorded without unsupported causal or noise attribution.

The bounded source assessment explains the other three cohort cases: each has a unique containing-cube minimizer that violates an original constraint. A tie, cap or ownership correction cannot repair that witness; dropping feasibility checks would be unsound, while constrained optimization is a different method. Runtime routing is unlogged, so this explains the source contract rather than proving the server's refusal path. No justified source variant, local test or extra server experiment follows from the evidence.

The [campaign report](https://github.com/sergey-gusev94/minlp-bench/pull/1), organized by mathematical topic, retains the valid recurrence/implementation, all four prospective rows, useful target and quality/overrun tradeoffs. The pre-run metadata addendum preserves stale pending-review prose separately from completed final approval facts, without invalidating or repeating this run. Keep this PR open and **unmerged**, with its switch disabled by default; no baseline tag/cache/noise change or combined-feature claim is made.
