# SCIP integer quadratic feature

Branch: `feat/integer-quadratic` in `/home/sgusev/worktrees/minlp-scip-integer-quadratic`.

Frozen baseline: `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`.

Current candidate: `b67082bb0c61ccc71269f28c00b6e3eb228eb4c1` (approved by two independent reviewers after the closed-model follow-up; author did not push, dispatch or merge).

Switch and exact planned `cand_opts`: `presolving/integerquadratic/enabled=TRUE`, default false.

The feature captures a small all-integer quadratic source, converts every binary64 coefficient exactly to a rational, proves positive definiteness with LDL, enumerates every possible strict improvement inside the incumbent ellipsoid, and verifies the original feasible witness. It fixes integer coordinates only after exact current transformed-source validation. The carrier stays unfixed. A failed capture, seed, complete search or publication guard leaves the ordinary solver in charge.

`MATHEMATICS.md` contains the full derivation and source-authority argument. Earlier prototype code was not copied. New code is in `src/scip/presol_integerquadratic.cpp`, with default registration, CMake/Makefile integration, portable optional Boost discovery, and Criterion regressions.

## Declared affected subset

The subset was established by structural capture and an independent exact Schur-complement positive-definiteness test, without timing or successful-seed selection. It comprises finite integer/binary models with 1--10 coordinates, bounds in [-1e6,1e6], supported scalar quadratic/linear rows, at most 24 source constraints including the objective carrier, and a strictly positive definite signed quadratic objective. The NL reader's unique free objective carrier is admitted separately.

The 15 MINLPLib instances are: nvs03, nvs10, nvs11, nvs12, nvs13, nvs15, nvs17, nvs18, nvs19, nvs23, nvs24, st_miqp1, st_test6, st_testgr1, st_testph4. `affected.txt`, `census.cpp` and `census.log` retain the list and source census. The implementation can refuse a structurally eligible case after a failed seed, work limit or conservative live-source guard; the affected subset is not chosen by activation or improved results.

## Local checks

No local timing claim is made. Target runs use the exact feature option through a settings file, `lp/threads=1`, `parallel/maxnthreads=1`, a nonbinding 600 s time limit and a 1000-node limit. `activation.json` records commands and final objective/bound/nodes. nvs18, nvs23 and nvs24 each activate, return optimal, and finish in zero B&B nodes with objectives -778.4, -1125.2 and -1033.2 respectively.

The off-check compares the reusable baseline build with the branch twice each on nvs03, nvs15, nvs18, nvs23 and nvs24 under a five-node limit, 600 s time limit and one LP/search thread. Status, objective, bound, node count and the LP iteration-count rows are identical across all four solves of each instance. `offcheck.json` retains commands, fields and equality checks. Final checks also constrain BLAS/OpenMP environment variables to one thread, matching the harness.

The CMake Criterion target `unittest-presol-integerquadratic` contains 24 regression tests. Tests cover constrained versus unconstrained quadratic minima, exact one-ULP coefficients, maximization, off mode, indefinite or extra-continuous sources, wrong carrier direction, carrier reuse, disabled strong dual reductions, active pricing, added or changed transformed rows, weakened transformed source bounds/rows, and a type relaxation applied through a legal higher-priority presolver callback. Eight further regressions cover a legal unknown rowless handler, active counting, disabled transformed rows, native cliques, implied-integer carrier typing, native implications native variable-bound records and unknown fixed extras. All 24 pass; the concrete hidden/counting/disabled-row/typing failures were observed before this follow-up correction. An alternate no-Boost test checks explicit enable failure.

Build command: configure the worktree against the same SoPlex, PaPILO, Ipopt and compiler paths as the reusable baseline; the full arguments are in the tool transcript and `configure*.log`. Then run `cmake --build /home/sgusev/build-scip/minlp-campaign-20261027/scip-integer-quadratic/build --target scip unittest-presol-integerquadratic -j4` and `ctest --test-dir /home/sgusev/build-scip/minlp-campaign-20261027/scip-integer-quadratic/build -R '^unittest-presol-integerquadratic$' --output-on-failure`. Build and test logs are adjacent.

Independent mathematical stresses compare exact enumeration with brute force on bounded random problems. Reviewers retain their scripts, counts and source hashes in `review/` and `review-sol/`. The first review found a real transformed-source authority bug; additional rows, in-place changes, deletion/weakening and domain/objective changes were corrected before any server run. A later cross-feature review exposed unrepresented rowless semantics and active counting; commit b67082bb0c61ccc71269f28c00b6e3eb228eb4c1 adds conservative scope guards for those and the related native domain tables. Prior approvals at d6e669fe are superseded. Both fresh review bindings approve b67082bb0c61ccc71269f28c00b6e3eb228eb4c1: closed-model-followup/review-gpt-6.1-sol-b67082bb.md and closed-model-followup/independent-review-b67082bb.json.

## Decision-run request

Solver scip; candidate feat/integer-quadratic; base baseline; set full; time_limit 60; cand_opts presolving/integerquadratic/enabled=TRUE. All other workflow options default, especially no fresh_base and no base_opts. Both required independent final-SHA reviews, including GPT gpt-6.1-sol, have approved. Existing PR https://github.com/sergey-gusev94/scip-dev/pull/3 still showed the superseded d6e669fe head when read; the coordinator must publish b67082bb0c61ccc71269f28c00b6e3eb228eb4c1 and refresh the PR/report metadata before dispatch. No author publication occurred.

## Limitations

The supported source is small and exact; semidefinite, indefinite, continuous mixed-variable, nonpolynomial or large sources fall back. The first feasible adjacent-cell seed and fixed operation caps intentionally limit reach. Canonical live-row retention is conservative and can decline mathematically equivalent transformed representations. No partial proof is published and no arbitrary mathematical extension is claimed. Header-only Boost is optional at build time. SCIP exact-solving mode is outside the binary64-source scope and is refused. Unknown rowless handlers, active counting, implied-integer carrier types and native clique/implication/variable-bound tables are outside this proof scope. Interaction with other feature branches requires separate integration checks; branches remain independent from the baseline.
