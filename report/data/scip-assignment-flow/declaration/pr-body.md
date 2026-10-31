This adds a default-off exact presolver for uniform quadratic assignment cliques. It handles arbitrary signed unary costs and missing assignment choices by integral min-cost flow, then independently verifies compact group-price optimality and an original feasible point before fixing one optimum. Three constructed NL targets activate and finish correctly with zero nodes. No compatible official MINLPLib instance was found in the source census, and no timing improvement is claimed from local checks.

The branch `feat/assignment-flow` starts from frozen baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. The exact reviewed feature commit is `eb7d412a6ff2f3c44d185ebe5f0a9ad700a2dc5f`. The implementation was written from scratch using R201 idea sources `theory2471.md`, `flow_assignment2474.py`, and `compact_flow2472.py` in `minlp-notes/solver_improvements/oct25`; no prototype code was copied.

Switch: Boolean `presolving/assignmentflow/enabled`, default `FALSE`. Exact planned decision-run candidate options:

```text
presolving/assignmentflow/enabled=TRUE
```

Each item chooses one allowed group. Uniform group pair weights give convex count cost `H_g(k)=b_g*k*(k-1)/2`; unary costs may have either sign or arbitrary row/group variation. The flow network has item/group arcs for allowed choices and unit marginal group slots. Exact shortest residual augmentations construct an assignment. The separate price checker verifies that each chosen `c_ig+p_g` is an item's minimum and that `b_g*(k_g-1)<=p_g<=b_g*k_g`, omitting the inequality at the corresponding empty/full boundary. These conditions prove a lower bound attained by the checked original assignment. The checker does not trust flow status, residual arcs or shortest-path history.

This scope differs from common ordered-grid count allocation and Monge assignment. Missing choices and singleton zero-curvature groups are supported. Native binary-variable unary objective coefficients are combined exactly with the epigraph polynomial for optimization; the epigraph value is separately reconstructed before publication.

Admission requires explicit Boolean/integer `[0,1]` variables, disjoint unweighted one-hot equalities covering them, one free continuous objective epigraph, and complete positive uniform within-group cliques. Source coefficients and all arithmetic intermediates are exact bounded integers. Unsupported/domain-sensitive expressions are refused even underneath zero multipliers. The parser admits sums of monomials, not arbitrary expansion of products of multichild sums. Additional linking/count restrictions, nonunit loads, negative or heterogeneous group curvature, fractional coefficients, incomplete source ownership and exhausted budgets cause refusal.

Before fixing, independent original/live polynomial capture and mapped row checks bind the proof to the current model. Variable identity, types, bounds, objective coefficients and row authority flags are checked. Active pricing/Benders, fixed/aggregated extra variables, native cliques, implications, variable bounds and domain holes cause refusal; full `SCIPcheckSol` alone does not cover those native stores. Original and full live feasibility checks are followed by a fresh original/live binding check, since those external checker callbacks can change the model. Strong dual reductions must be allowed, which also excludes reoptimization. The default-off callback reads its switch and returns.

Limits are256 original variables including the epigraph,64 items,128 groups, expression depth64,100000 visits per capture pass (at most four bounded passes), and a shared5000000 residual-edge-visit flow budget. Arithmetic intermediates must remain within2^45, exactly representable in int64 and binary64. SCIP's stop condition is checked at entry, every1024 expression/flow visits and immediately before fixing.

The affected subset is declared before the decision run: all whole models satisfying that structure and those fixed limits. Recognition uses no instance names or reference values. A source-only census inspected63 metadata-compatible full-set instances (MINLPLib original variables3..255, continuous variables0, constraints2..64; the reader adds the objective epigraph variable/constraint) and admitted none. `census.json` records every attempt. No flow, solve or timing comparison was run in that census. This lack of observed official-library reach is a material limitation and must remain in the report.

Local checks completed:

- `cmake --build /home/sgusev/build-scip/minlp-campaign-20261027/scip-assignment-flow --target scip unittest-presol-assignmentflow -j 4`: passed against the harness's SoPlex8.1.0, PaPILO3.0.2 and Ipopt3.14.20 dependencies.
- `ctest --test-dir /home/sgusev/build-scip/minlp-campaign-20261027/scip-assignment-flow -R '^unittest-presol-assignmentflow$' --output-on-failure`: passed all12 committed contracts.
- `bash /home/sgusev/work/minlp-campaign/assignment-flow/scip/verify-debug.sh`: final feature source compiled against the matching frozen-baseline Debug library with `-fsanitize=undefined -fno-sanitize-recover=all`; all12 contracts passed with Debug API stage checks.
- `python3 /home/sgusev/work/minlp-campaign/assignment-flow/scip/check-local.py`: all three NL activations and five repeated off-checks passed.
- `python3 /home/sgusev/work/minlp-campaign/assignment-flow/scip/census.py`:63 source-only attempts,0 admissions, no reader errors.

The committed tests cover exhaustive agreement with arbitrary unary/missing-choice models, native unary-column epigraph publication and default-off behavior,48 additional randomized exhaustive models, rejection of a false price certificate, nonuniform cliques, hidden log domains under zero coefficients, native hidden clique and epigraph implication restrictions, weakened current rows and legally changed objectives, active pricing, generic current-expression mutation, mutation during a solution checker, and resource/arithmetic refusal.

Activation solves used the exact candidate switch plus `lp/threads=1`, `parallel/maxnthreads=1`, `limits/nodes=100`, `limits/time=1000` (nonbinding). The shared fresh NL targets `assignment-target-1`, `assignment-target-2`, `assignment-target-3` finished optimal with objective equal to bound−15,−11,−55 respectively, each at zero nodes and zero LP iterations. The generator independently enumerates the original assignments. These constructed activations establish correctness, not a representative performance result.

For each of `nvs01`, `nvs02`, `nvs03`, `nvs04`, and `graphpart_clique-20`, two frozen-baseline and two default-off feature solves used `lp/threads=1`, `parallel/maxnthreads=1`, `limits/nodes=1`, and nonbinding `limits/time=1000`. Status, objective, bound, node count and all8 LP iteration categories matched across each instance's four solves. Every final subprocess set `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1`. No local timing comparison, project-wide test or CI inspection was performed.

Two independent whole-feature reviews approved exact commit `eb7d412a6ff2f3c44d185ebe5f0a9ad700a2dc5f` before a server run:

- GPT `gpt-6.1-sol`: whole mathematics/code approval; independently passed the12 standard contracts and14 scratch tests, including120 additional exhaustive models, native/poly unary forms, missing choices, objective offsets and row-authority controls; final source also passed14 scratch tests against Debug SCIP with UBSan. Receipt: `review-gpt-6.1-sol.md`.
- `/root/sol_engineering_review`: whole mathematics/code approval; independently passed14 Debug/UBSan tests including180 additional exhaustive cases, row flags, expired-budget and strong-dual refusals, plus the three final CLI activations; inspected the five four-arm off-checks. Receipt: `review-independent.md`.

The distinct suites are not summed as unique test coverage. A separate mathematical reviewer passed242 independent exact models and controls, documented in `math-review.md` and `math-check.py`.

Full local evidence and the report-ready derivation are in `/home/sgusev/work/minlp-campaign/assignment-flow/scip/`, including `REPORT.md`, `manifest.json`, raw solve logs and `local-results.json`.

The decision run is pending: `solver=scip`, `candidate=feat/assignment-flow`, `base=baseline`, `set=full`, `time_limit=60`, exact candidate option above, and every other input default. Do not use `fresh_base`. The eventual report must retain the empty observed official affected subset, investigate every wrong result/loss/qualifying slowdown, and judge overhead and maintenance cost honestly. Keep this PR unmerged as requested by the user.

