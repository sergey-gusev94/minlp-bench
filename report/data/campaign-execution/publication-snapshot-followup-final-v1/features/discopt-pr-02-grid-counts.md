Protocol decision: recommend **ON** after [run 40457246063](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40457246063), using the predeclared affected subset and frozen baseline. Five additional instances finish: graphpart_clique-30, -40, -50, -60 and -70. The full-set SGM ratio is 0.989447 and the six-instance affected ratio is 0.035397. No instance is lost.

There are no wrong results, errors, lost instances, or qualifying large slowdowns in this run. The full derivation, copied data, subset tables, noise comparison and decision reasoning are documented in [the campaign report PR](https://github.com/sergey-gusev94/minlp-bench/pull/1). This is a recommendation only: the measured implementation remains off by default, and this PR remains unmerged at the user's request.

The decision used `full`, 60 seconds, 48 workers, the exact candidate switch below, and otherwise default inputs. Baseline results were reused from frozen self-comparison run `40441271447`.

---

Recognize complete binary assignment cliques whose pair costs follow a common ordered grid, and solve their exact count problem before building a generic relaxation. The optional route checks the whole source model, constructs an attaining original-model assignment, and returns a certified optimum. `DISCOPT_GRID_COUNTS` defaults to `0`.

The branch starts from frozen baseline `8740242d1688072bd9b444cc106a5b2370ccad86`. Reviewed implementation: `c50a3fbf8c990a530615c1d61e452fda01ac8f63`.

## Mathematics and implementation

For group `g` with pair weights `a_g |r-s| + b_g`, `a_g,b_g >= 0`, and uniform linear cost `c_g`, every assignment of `k` ordered items costs at least

`C_g(k) = c_g k + a_g (k^3-k)/6 + b_g k(k-1)/2`.

Consecutive disjoint blocks attain all group bounds simultaneously for every count vector summing to the item count. Marginals `c_g + a_g k(k+1)/2 + b_g k` are nondecreasing, so selecting the cheapest available next marginal minimizes the count problem. The code independently checks the selected/unselected marginal boundary, exact original assignments, and equality of the original objective with the count lower bound.

Recognition requires scalar binary/integer variables with full `[0,1]` domains, disjoint unweighted exactly-one rows covering every variable, equal numbers of choices, positive complete group cliques, and an exactly verified common uniform grid. Every operand is audited before cancellation, including operands under zero multipliers or powers. Opaque builders, extra relations, unsupported domains, callbacks, and explicit alternative algorithm requests decline. Publication requires an exactly binary64-representable optimum. The model is never changed.

Additive scales are accumulated in topological order and completed polynomial factors are memoized, so shared expression graphs do not expand every root-to-leaf path. Recognition has fixed dimension, work, coefficient, nesting, and fanout limits and checks a one-second deadline inside the remaining solve budget. With the switch off, this code only reads the switch.

## Local validation

The Python-only change uses the native extension freshly built from the exact frozen baseline. From the feature worktree:

```sh
PYTHONPATH=python OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 DISCOPT_MILP_CONCURRENT_CROSS=0 \
  /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python \
  -m pytest -q python/tests/test_grid_counts.py python/tests/test_1244_bound_valid.py \
  -k 'grid_counts or bound_source'
```

Result: **31 passed, 63 deselected**: 30 new grid-count tests and one existing bound-source contract. The environment emits its existing `pytest-timeout` configuration warning. Tests cover exhaustive small assignments, signed costs, order permutations, constant cliques, ties, binary squares, domain restrictions hidden by zero operations, unsupported full models, exact publication, callback/route preservation, shared DAGs, and fanout limits. Targeted Ruff and `git diff --check` pass.

```sh
python3 /home/sgusev/work/minlp-campaign/discopt-grid-counts/local_checks.py activation
python3 /home/sgusev/work/minlp-campaign/discopt-grid-counts/local_checks.py offcheck
```

The activation run uses the exact planned `cand_opts`, **`DISCOPT_GRID_COUNTS=1`**. All six target models return `optimal`, objective equal to bound, zero nodes, and `grid_counts/solved=1`: objectives 147, 495, 1183, 2312, 3990, and 6348 for item counts 20, 30, 40, 50, 60, and 70.

The off-check runs two baseline and two candidate solves per instance with the switch unset, `DISCOPT_DETERMINISTIC=1`, `DISCOPT_MILP_CONCURRENT_CROSS=0`, and `Model.solve(time_limit=600, threads=1, deterministic=True, max_nodes=1)`. No time budget binds. All four results per instance agree exactly:

| Instance | Status | Objective | Bound | Nodes |
| --- | --- | ---: | ---: | ---: |
| nvs03 | feasible | 17 | 8.152139935520815 | 3 |
| nvs04 | feasible | 0.720000000000006 | 0 | 3 |
| ex3_1_1 | node_limit | absent | 2797.6562401135416 | 1 |
| graphpart_clique-20 | feasible | 196 | 0 | 1 |

The final source has two independent whole-code and mathematical approvals: GPT `gpt-6.1-sol`, and a separate reviewer. Both reviewed `c50a3fbf8c990a530615c1d61e452fda01ac8f63`; their independent checks include additional exact exhaustive models. Receipts and raw local records are under `/home/sgusev/work/minlp-campaign/discopt-grid-counts/`.

## Affected subset declared before the decision run

The affected subset is defined by the complete ordered-grid assignment clique structure above, within the documented implementation limits. Its expected MINLPLib members are:

- `graphpart_clique-20`
- `graphpart_clique-30`
- `graphpart_clique-40`
- `graphpart_clique-50`
- `graphpart_clique-60`
- `graphpart_clique-70`

Recognition uses no instance names, reference values, or observed improvement. A separate fresh whole-library recognition census was not run. The full benchmark must also measure overhead and side effects outside the expected subset.

This does not implement the separate constrained-count, Monge, missing-choice, quota, or later hull methods.
