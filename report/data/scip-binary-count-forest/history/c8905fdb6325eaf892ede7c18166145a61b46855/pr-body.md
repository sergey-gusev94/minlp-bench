Dense binary quadratic objectives can have a wide ordinary variable frontier while their interaction types form a small forest. This default-off presolver groups equal interaction patterns, sorts each group's individual unary costs, solves the exact count-forest messages and reconstructs a cube optimum. It fixes the original 0/1 coordinates only if the exact full point passes all supported original/live constraints and closed-model metadata checks. The objective carrier remains for SCIP; incomplete work publishes no reduction.

Baseline: `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. Candidate: `c8905fdb6325eaf892ede7c18166145a61b46855`. Switch/default: `presolving/binarycountforest/enabled=TRUE` / FALSE. Proof and limits: `doc/features/binary-count-forest.md`.

Declared affected subset before measurement: `st_miqp1`, `st_test1`, `st_test5`, `st_test6`. The definition is structural:1--128 original integer/binary coordinates with exact [0,1] boxes, one free continuous objective carrier, at most 24 supported quadratic/linear original rows, and either an ordinary interaction forest or at most 8 exact interaction classes with a forest quotient. Production bounded source-capture limits are part of this definition; later DP/current-model refusals remain in the cohort. It does not select by witness feasibility, solve outcome or speed.

Local validation:

- `cmake --build /home/sgusev/build-scip/minlp-campaign-20261027/scip-binary-count-forest/build --target scip unittest-presol-binarycountforest -j4`; then `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1 ctest --test-dir /home/sgusev/build-scip/minlp-campaign-20261027/scip-binary-count-forest/build -R '^unittest-presol-binarycountforest$' --output-on-failure`:19 tests passed, including 32 original-binary exhaustive oracle cases.
- Independent750-model exact rational core oracle: all optimum/witness checks match; no refusals.
- `python /home/sgusev/work/minlp-campaign/binary-count-forest/scip/run_local.py`: actual constructed 32/64-variable `.nl` sources and public `st_test1` activate using exact planned candidate options and return the expected optimal objective with zero nodes. Feature-off checks run baseline twice and candidate twice on five instances with `lp/threads=1`, `parallel/maxnthreads=1`, `limits/nodes=5`, nonbinding `limits/time=600`, and all four thread environment settings 1. Status/objective/bound/nodes/LP counts and iterations are identical.
- Focused no-Boost configure/plugin-object/stub-runtime compatibility check; `git diff --check`.

Local runs support no timing claims. Independent final-SHA review receipts and full commands/results are preserved in the campaign evidence. The protocol full60-second decision run and report will be supplied by the coordinator. Do not merge this PR.

Two independent whole-code/mathematical reviews approved final candidate `c8905fdb6325eaf892ede7c18166145a61b46855`: GPT gpt-6.1-sol and the independent exact-method reviewer. Their separate original-bit oracles match all 280 and 750 rational cases, respectively. Both reran the final 19-test suite; no unresolved findings remain.
