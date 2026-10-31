This adds a default-off exact presolver for complete ordered-grid assignment cliques. It replaces their combinatorial search with exact convex count allocation, constructs an attaining original-model point, verifies the live model, and fixes one global optimum. All six structurally matching MINLPLib clique instances activate locally and finish with zero solving nodes. These local checks establish activation and correctness; they support no timing claim.

The branch `feat/grid-counts` starts from frozen baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. The final reviewed implementation is `83b6f2aa85ab797dfd35946b4027fc33418195d7`. It was written and reviewed from scratch, using R200 in `minlp-notes/solver_improvements` as an idea source. The original R199 parser's hidden-domain behavior was excluded.

The switch is `presolving/gridcounts/enabled`, default `FALSE`. The exact planned decision-run `cand_opts` is:

```text
presolving/gridcounts/enabled=TRUE
```

For k selected grid positions, their total pair distance is at least `(k^3-k)/6`, attained by consecutive positions. A group's exact count cost is therefore `C_g(k)=c_g*k+a_g*(k^3-k)/6+b_g*k*(k-1)/2`. Disjoint consecutive blocks attain all groups' lower bounds simultaneously. Its next marginals `c_g+a_g*k*(k+1)/2+b_g*k` are nondecreasing for nonnegative `a_g,b_g`; choosing the smallest next marginal N times gives a globally optimal count allocation. Signed `c_g`, zero slopes, two-position models and ties are supported. No uniqueness is assumed.

Admission requires a whole-model minimization problem with one free continuous objective epigraph, explicit binary or integer `[0,1]` assignment variables, disjoint unweighted one-hot rows, and complete positive group cliques on one verified common grid. Coefficients and proof arithmetic are exact bounded integers. Fractional coefficients, extra restrictions, missing choices, non-grid weights and unsupported expressions are refused. Original expressions are inspected even beneath zero multipliers or exponents. Before fixing, the presolver verifies exact original/live polynomial equality, mapped assignment rows, live objective direction and coefficients, variable types and bounds, and original/live numerical feasibility. Active pricing, active Benders decomposition, disabled/deleted source constraints and disabled strong dual reductions cause refusal. Limits are 512 variables, 128 assignment rows, 16 groups, expression depth64, 200000 visits per original/live expression pass and integer intermediates within `2^40`. With the switch off the callback reads it and returns.

The affected subset is declared before the decision run: all whole models satisfying these structural contracts. In the inspected full MINLPLib set, the complete ordered-grid clique family is `graphpart_clique-20`, `graphpart_clique-30`, `graphpart_clique-40`, `graphpart_clique-50`, `graphpart_clique-60`, `graphpart_clique-70`. The implementation does not inspect names or reference solutions. Each affected instance must be included in the report's affected-subset table.

Local verification completed:

- Release native build with the harness's SoPlex8.1.0, PaPILO3.0.2 and Ipopt3.14.20 dependencies, four build jobs: passed. Build directory: `/home/sgusev/build-scip/minlp-campaign-20261027/scip-grid-counts`.
- `cmake --build /home/sgusev/build-scip/minlp-campaign-20261027/scip-grid-counts --target scip unittest-presol-gridcounts -j 4`: passed.
- `ctest --test-dir /home/sgusev/build-scip/minlp-campaign-20261027/scip-grid-counts -R '^unittest-presol-gridcounts$' --output-on-failure`: passed the targeted executable, all11 committed contracts.
- `bash /home/sgusev/work/minlp-campaign/scip-grid-counts/verify-debug.sh`: final source compiled against the matching frozen-baseline Debug library with `-fsanitize=undefined -fno-sanitize-recover=all`; all11 contracts passed with Debug API stage checks and no sanitizer finding.
- `python3 /home/sgusev/work/minlp-campaign/scip-grid-counts/check-local.py`: passed all six target activations and five repeated off-checks. This script, exact settings, raw logs and `local-results.json` are retained in that directory.

The tests cover exhaustive enumeration of all243 assignments of a permuted five-position, three-group model with signed linear costs; constant cliques and two positions; non-grid edge refusal; an extra restriction; a logarithm hidden under a zero coefficient; arithmetic overflow refusal; actual integration and default-off behavior; active pricing; a disabled mapped source constraint; weakened live assignment rows; and a legally changed live objective.

The six activation solves used the exact planned candidate option plus `lp/threads=1`, `parallel/maxnthreads=1`, `limits/nodes=100`, and nonbinding `limits/time=1000`. Their optimal objective/dual-bound values were respectively147,495,1183,2312,3990,6348, with zero solving nodes and zero LP iterations.

The off-check compared the frozen-baseline binary `/home/sgusev/build-scip/fix-244-245/release/build/bin/scip` with the feature binary, leaving the switch at its default. Each of `nvs01`, `nvs02`, `nvs03`, `nvs04`, and `graphpart_clique-20` was solved twice by each build with `lp/threads=1`, `parallel/maxnthreads=1`, `limits/nodes=1`, and nonbinding `limits/time=1000`. Status, objective, dual bound, node count and every LP iteration category matched across all four solves of each instance. Every final target/off-check process used `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1`. No CI status or project-wide test was inspected or run.

Two independent whole-feature reviews approved the exact final commit before a server run:

- GPT `gpt-6.1-sol`, agent `/root/sol_grid_review`: mathematics, exact arithmetic, source/live ownership, lifecycle and tests accepted. Independently reran the11 committed tests plus three extra objective-offset, strong-dual-disabled and maximization controls: all14 passed. Receipt: `review-gpt-6.1-sol.md` in the evidence directory.
- Agent `/root/lp_unused_prework`: mathematics, implementation and all resolved ownership/stage findings accepted. Independently reran Release CTest11 and Debug-linked UBSan11: passed. Receipt: `review-independent.md` in the evidence directory.

Review corrections added finite-model and live-source ownership guards. A malformed zero-subproblem Benders test mock was removed; all fixture API calls now use Criterion assertions, and the objective-change fixture runs in a legal presolving callback. Every final check passed after these corrections.

The protocol decision run is still to be recorded: `solver=scip`, `candidate=feat/grid-counts`, `base=baseline`, `set=full`, `time_limit=60`, the candidate option above, and all other inputs default; do not set `fresh_base`. The report must investigate every wrong result, loss and qualifying slowdown and use only fresh protocol measurements for the decision. No server timing or decision is claimed here. Keep this pull request unmerged, as requested by the user.

