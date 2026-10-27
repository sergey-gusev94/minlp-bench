Enable an optional native presolver for static one-hot signed Potts objectives. Complete categorical elimination proves a carrier bound and reconstructs an attaining point. When unary fields are label-independent, separator label partitions remove global color-permutation duplicates. This can close structured nonlinear instances before ordinary search. The default remains off.

Branch `feat/potts-elimination` was created directly from frozen `baseline^{}` commit `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`, targeting `main`. Current candidate: `f8c8cc074c73e9b658a073ad2ddd51303da1d866`. Decision option: `presolving/pottselimination/enabled=TRUE`. No PR has been published, no decision workflow has run, and no merge is authorized.

The recognizer requires complete disjoint equal-size exactly-one groups, full Boolean domains, an integral quadratic objective and one continuous unit-objective carrier. Each pair block must equal a signed equal-label potential plus unary row/column terms. Complete min-sum elimination and reverse traceback cover every label assignment, with exact checked integer arithmetic. Original expression operators are scanned eagerly, including canceled zero-factor operands. Unsupported syntax, additional rows, noninteger coefficients and bounded-resource refusal retain the ordinary solver. The implementation never dispatches on instance names, reference values or timings. The full derivation and caps are in `doc/features/potts-elimination.md`.

Proof authority is explicit: every current row is checked, enforced, enabled, active, global, nonmodifiable and undeleted, and original rows are checked and enforced. Every original variable maps directly to the complete active set, and the native fixed/aggregated variable inventory must be empty, including transformed-only owners. Pricing, Benders, reoptimization, cliques, implications, VLB/VUB and domain holes decline. Both native transformed and original point checks run before storage/publication. Native metadata probes demonstrate why point checking alone cannot cover clique/conditional-bound ownership; raw asserted metadata can also be omitted by ordinary solve, so these are conservative admission tests rather than claims of a default-baseline defect. A bounded inactive MULTAGGR original-owner regression confirms refusal even with no active clique/VLB/VUB/implication metadata.

An independent review found and fixed a feature defect in the prior candidate: a checked but unenforced carrier row allowed OFF objective/bound -100 while Potts incorrectly published 1. Final admission requires enforced authority from both original and live rows. Four public-API cases independently remove checked or enforced authority from one owner while the other retains both flags; each withholds both source attainer and bound.

A further independent probe found that a transformed-only bounded owner could be multiaggregated without changing original/live variable counts. The prior candidate stored an attainer violating its retained bound. The final candidate refuses a nonempty fixed/aggregated inventory. Its committed regression preserves equal original/live counts and empty active metadata while requiring no source point or bound publication.

All four targeted CTest entries pass. Separate suites include 20 Criterion registration/authority cases, kernel fixtures with 720 independent exhaustive random models plus signed-grid/resource cases, and 16 native exact-optimum/refusal cases. The native suite also passes its baseline comparison. Standalone kernel optimized and ASan/UBSan checks pass; no whole-SCIP sanitizer claim is made. Both independent whole-feature reviewers, GPT gpt-6.1-sol and finite_fibers, approve the exact final commit after rechecking the ownership corrections.

Build/check commands:

```sh
cmake --build <build> --target scip unittest-presol-pottselimination unittest-presol-potts_registration -j2
ctest --test-dir <build> -R presol-potts --output-on-failure
python tests/regression/potts_elimination.py <candidate>/bin/scip --baseline <baseline>/bin/scip
```

Four official enabled targets activate and solve optimally at the library objective and bound:

| Target | Objective = bound | Groups | Counted operations |
| --- | ---: | ---: | ---: |
| graphpart_2pm-0044-0044 | -13 | 16 | 6,031 |
| graphpart_2g-0044-1601 | -954077 | 16 | 6,031 |
| graphpart_2pm-0055-0055 | -20 | 25 | 133,498 |
| graphpart_3pm-0234-0234 | -20 | 24 | 235,831 |

All use three labels, canonical label partitions and a tightened carrier bound. `nvs01` declines and solves ordinarily. These are activation/correctness checks; counted operations are not timings.

The final disabled check runs two baseline and two candidate processes for each of four official instances. Status, objective, dual bound, nodes and every LP call/iteration category match exactly: graphpart_2pm-0044-0044 (-13, 1 node), graphpart_2g-0044-1601 (-954077, 1 node), nvs01 (12.4696688215682, 15 nodes), and st_e40 (30.4142135, 37 last-run / 38 total nodes). Settings are `lp/threads=1`, `parallel/maxnthreads=1`, `limits/nodes=1000`, and nonbinding `limits/time=600`, with OPENBLAS/OMP/MKL/BLIS thread variables set to 1. Command shape is `scip -s <settings> -c 'read <instance>.nl' -c optimize -c 'display statistics' -c quit`. Enabled targets add exactly the decision option above.

The affected subset was declared before measurement: all 31 graphpart inputs (seven 2g, six 2pm, six 3g, six 3pm and six clique), including admission/resource refusals. Its complete list is `affected.txt` in campaign evidence; every affected row and every loss must appear in the report. The planned protocol run is full set, 60 seconds and 48 workers, base `baseline`, no base options and no fresh_base. SCIP noise reference: self-comparison run 40077599340.

Retained evidence under `potts/scip/` includes final validation, exact-head review receipts, raw logs with SHA-256 bindings, target/offcheck JSON, row-authority and metadata probes, and earlier packets in `before-owner-guard/`, `before-bounded-owner-test/`, `before-row-flags-fix/` and `before-transformed-owner-fix/`. `chapter-draft.tex` is a self-contained LaTeX chapter for report integration. No solver-speed improvement or final qualification is claimed before the decision run. Do not merge.

