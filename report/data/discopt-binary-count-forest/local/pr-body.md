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

Two independent reviewers approved the complete implementation, mathematics, API contracts and final resource corrections at the candidate SHA, including GPT `gpt-6.1-sol`. Their receipts are `review/review.json` and `review-gpt-6.1-sol.md` in the campaign evidence. Both approvals bind the final candidate.

Planned decision run: `solver=discopt`, `candidate=feat/binary-count-forest`, `base=baseline`, `set=full`, `time_limit=60`, `cand_opts=DISCOPT_BINARY_COUNT_FOREST=1`; every other input default and stored baseline results reused. The report will retain all full-set side effects and every affected instance. Keep this PR unmerged as requested.
