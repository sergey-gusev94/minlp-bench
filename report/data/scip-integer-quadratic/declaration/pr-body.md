This adds a default-off complete exact search for small positive-definite integer quadratic models. A completed exact LDL sphere search excludes every strict improvement of an exactly feasible integer seed. Current-source inequality retention, contained boxes/types, proportional objective and exact full current witness validate optimality-preserving fixing. No incomplete search publishes a bound or fixing.

Branch `feat/integer-quadratic` starts from frozen baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. Reviewed candidate: `d6e669feec207000de2a7373b81c4aa286f71bd8`. Enable with `presolving/integerquadratic/enabled=TRUE`; default is off. Mathematical derivation and source/publication guards are documented in the feature and campaign report.

The affected subset is declared before benchmarking: 1--10 declared integer/binary source coordinates with finite boxes in [-1e6,1e6], supported scalar degree-at-most-two rows, at most24 source constraints including a unique free objective carrier, and strictly positive definite signed objective. Structural capture plus independent exact Schur-complement PD test; no seed or measured outcome selection.

The structural census identifies all 15 instances: `nvs03`, `nvs10`, `nvs11`, `nvs12`, `nvs13`, `nvs15`, `nvs17`, `nvs18`, `nvs19`, `nvs23`, `nvs24`, `st_miqp1`, `st_test6`, `st_testgr1`, `st_testph4`. This includes resource/seed refusals and uses no solve outcomes or timing selection.

Local checks:

- `cmake --build /home/sgusev/build-scip/minlp-campaign-20261027/scip-integer-quadratic/build --target scip unittest-presol-integerquadratic -j4`: passed.
- `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1 ctest --test-dir /home/sgusev/build-scip/minlp-campaign-20261027/scip-integer-quadratic/build -R '^unittest-presol-integerquadratic$' --output-on-failure`: passed; 16 Criterion regression tests.
- `cmake configure with CMAKE_DISABLE_FIND_PACKAGE_Boost=TRUE and LPS=none,PAPILO=OFF,IPOPT=OFF,SYM=none; then make -C <no-boost>/src scip/presol_integerquadratic.cpp.o`: no-Boost config generated; both executable and library plugin objects compile.
- `Compile no-boost.cpp plus current plugin without feature macro, link reusable baseline debug library, and run`: passed; default off, explicit enable returns SCIP_INVALIDCALL and flag remains false.
- `git diff --check`: passed.

The exact candidate option activated on `nvs18`, `nvs23`, `nvs24`: all activated and optimal, zero B&B nodes, exact known objectives -778.4,-1125.2,-1033.2. The activation uses the same single-thread environment as the harness. These are correctness/activation checks, not local speed claims.

The off-check ran two baseline and two disabled-feature solves per instance on `nvs03`, `nvs15`, `nvs18`, `nvs23`, `nvs24`. Settings: `{"BLIS_NUM_THREADS": 1, "MKL_NUM_THREADS": 1, "OMP_NUM_THREADS": 1, "OPENBLAS_NUM_THREADS": 1, "limits/nodes": 5, "limits/time": 600, "lp/threads": 1, "parallel/maxnthreads": 1}`. Outcome: all five instances identical in status, objective, bound, nodes and LP count/iteration rows across baseline twice and feature-off twice. The time limit did not bind.

Two independent reviewers approved the complete mathematics and implementation at the candidate SHA, including GPT `gpt-6.1-sol`. Their receipts are `review-gpt-6.1-sol.md` and `review/review.json` in the campaign evidence. Review corrections preserve explicit solver selection and the original model's mathematical authority; SCIP additionally validates the live transformed model before publishing fixings.

Planned protocol decision run: `solver=scip`, `candidate=feat/integer-quadratic`, `base=baseline`, `set=full`, `time_limit=60`, `cand_opts=presolving/integerquadratic/enabled=TRUE`; every other input default, with stored baseline results reused. The report will give full and affected-subset results, explain losses/wrong results, and record the recommendation. This PR must remain unmerged at the user's request.

