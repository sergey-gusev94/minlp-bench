Adds a default-off native presolver for complete binary assignment models with count restrictions or nonuniform Monge linear costs. It exactly optimizes consecutive group counts with a dynamic program or a capped complete count search, reconstructs an attaining original point, and fixes variables only after verifying the complete original and live proof source.

Baseline: `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. Candidate: `1d1bd4258cb81e6adbca544c73f96ac8a8924f71`. Branch starts directly at that frozen baseline. Switch: `presolving/constrainedcounts/enabled`, default `FALSE`. Planned decision options: `presolving/constrainedcounts/enabled=TRUE`.

For a group containing k positions, monotone pair profiles give the exact attained block bound `sum_d (k-d) p_g(d)`, including signed profiles. Monge uncrossing minimizes the unary costs at the same consecutive blocks. Affine extra rows must be count-only after exact item-potential removal. No count-cost convexity is assumed. Individually tautological count rows do not qualify an ordinary uniform unconstrained model for this extension.

Source admission is bounded and conservative: full {0,1} choices, one objective epigraph, integer coefficients with checked intermediates at most 2^40, complete nonzero pair cliques and a verified common Toeplitz ordering. Unsupported syntax/domains, missing choices, arbitrary item coupling and incomplete searches decline. Publication checks exact mapped live rows, objective and explicit integer domains, plus original/live point feasibility; active pricers and Benders decompositions decline. Hidden clique, implication, variable-bound and hole stores also decline, including epigraph restrictions that full solution checking does not certify. Native linear objective coefficients and original objective offsets are preserved.

Validation completed locally:

- CMake targeted suite: 25 tests passed, including independent original-assignment oracles, source/live mutation boundaries, disabled rows, incomplete search and domain refusals. Producer/test UBSan run also passed all 25 cases.
- The exact planned `cand_opts` string activates three constructed NL models, with independently enumerated original optima 66, 241 and −377; all finish at zero nodes and LP iterations.
- Baseline and candidate with the feature off were each repeated twice on the bounded constructed target, `nvs01`, `nvs02` and `ex4_1_1`: status, objective, bound, nodes and all LP-iteration categories are identical. Settings: `lp/threads=1`, `parallel/maxnthreads=1`, node limit 1, nonbinding time limit 1000, BLAS/OpenMP thread counts one.
- GPT gpt-6.1-sol independently checked 100 native generated models against 138,432 original assignments, plus final target/refusal tests; both renewed whole-code/math review receipts approve exact safety fix `1d1bd4258cb81e6adbca544c73f96ac8a8924f71`, including eight additional native metadata probes under UBSan.

Commands:

```sh
cmake --build /home/sgusev/build-scip/minlp-campaign-20261027/scip-constrained-counts --target scip unittest-presol-constrainedcounts -j 2
/home/sgusev/build-scip/minlp-campaign-20261027/scip-constrained-counts/tests/presol/unittest-presol-constrainedcounts --verbose
/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python /home/sgusev/work/minlp-campaign/constrained-counts/scip/check-local.py
```

The affected subset is declared before measurement by the complete assignment/Toeplitz/Monge/count-row structure and fixed source/work caps described above. A source-only census of all 1,609 headers selected 715 by fixed dimensions, parsed 713 successfully and found zero producer matches; 894 exceed the gate, and two ordinary reader failures (`ann_compressor_tanh`, `ann_fermentation_tanh`) are recorded separately. There is currently no affected official-family or solver-speed claim. Constructed activation and reduced mathematical work do not establish a full-set improvement.

No decision run has been made. Its full correctness/side-effect results and the report's decision must be added before treating this as a measured improvement. Leave this pull request unmerged, as requested by the user.

