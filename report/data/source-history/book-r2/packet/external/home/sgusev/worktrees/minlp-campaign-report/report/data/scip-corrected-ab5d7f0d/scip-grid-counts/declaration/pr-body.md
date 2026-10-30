This adds a default-off exact presolver for complete ordered-grid assignment cliques, restricted to main SCIP instances. It replaces their combinatorial search with exact convex count allocation, verifies an attaining original-model point and the live model, and fixes one global optimum. Copied sub-SCIPs decline before source recognition or dynamic buffer allocation, even when they inherit the enabled parameter.

The current candidate is [0864c85f396ca42fe2b18ee7e169f6e145972d1f](https://github.com/sergey-gusev94/scip-dev/commit/0864c85f396ca42fe2b18ee7e169f6e145972d1f), based on corrected SCIP source [ab5d7f0d7f94588f9112b5a2800e53da1a855bcf](https://github.com/sergey-gusev94/scip-dev/commit/ab5d7f0d7f94588f9112b5a2800e53da1a855bcf). Its publication branch is `feat/grid-counts`; the prepared local branch is `epoch/ab5/grid-counts`. The PR targets `baseline/corrected-20261028` at that exact base, keeping core repairs outside the feature diff. The parameter still defaults to `FALSE`, and the enabled option is unchanged:

```text
presolving/gridcounts/enabled=TRUE
```

Corrected-source performance and the current recommendation are **PENDING**. At this packet's preparation, the separate core replacement comparison [40771432260](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40771432260) is running; baseline-tag promotion, corrected-source self-comparison and freeze have not yet occurred. These source reviews and local checks do not grant a feature timing or default-on judgment. All old a767 results and recommendations below are **HISTORICAL**. The intervening 820 feature package was never benchmarked and supplies no measured feature result.

## Method and prospective coverage

For a group selecting k distinct integer-grid positions, the total pair distance is at least `(k^3-k)/6`, attained on consecutive positions. Its count cost is `C_g(k)=c_g*k+a_g*(k^3-k)/6+b_g*k*(k-1)/2`. Disjoint consecutive blocks attain all groups' lower bounds simultaneously. The next marginal `c_g+a_g*k*(k+1)/2+b_g*k` is nondecreasing when `a_g,b_g>=0`; selecting the smallest next marginal repeatedly gives a globally optimal count allocation. Signed `c_g`, zero slopes, ties and two-position models are supported. No uniqueness is assumed.

The whole-model source contract requires minimization, explicit binary/integer `[0,1]` assignment variables, disjoint complete unweighted one-hot rows and one free objective epigraph. Positive pair weights must match one verified common ordered grid, with uniform group unary costs. Coefficients and all proof arithmetic are exact bounded integers. Every original expression operand is inspected, including under zero multipliers or exponents; unsupported or domain-sensitive operators cause refusal. The implementation does not recognize instance names or use reference optima. It was written from scratch using R200 in `minlp-notes/solver_improvements` as an idea source; domain-unsafe earlier prototypes were excluded.

Before fixing, the presolver independently recomputes the original polynomial at the point, checks exact count-bound equality, binds the original source to mapped current rows/expressions/objective/variable domains, and checks original/live SCIP feasibility. Active pricing or Benders, disabled/deleted source rows, fixed/aggregated extra variables, native cliques, implications, variable-bound stores and domain holes cause refusal. Full `SCIPcheckSol` alone does not cover those native stores. Limits remain 512 original variables, 128 assignment rows, 16 groups, expression depth 64, 200,000 visits per expression pass and integer intermediates within `2^40`.

The main-instance restriction uses two independent native ownership signals. A private `copied` bit is initialized `FALSE` and marked `TRUE` in target-owned plugin data by the presolver-copy callback. Enabled execution rejects that marker or positive `SCIPgetSubscipDepth`. Plugin-only copying followed by fresh problem creation can retain depth zero, so it needs the private marker. Independently loaded plugins followed by problem copying can have no marker but positive depth, so they need the depth guard. Parameter copying cannot clear the private nonparameter marker. The off path returns immediately after reading the enabled switch.

A committed three-route regression checks otherwise eligible copied models with inherited `enabled=TRUE`: ordinary `SCIPcopyOrig`; plugin/parameter copying followed by a fresh depth-zero problem; and independent default plugins followed by original-problem/variable/constraint copying at depth one. Each copy withholds grid fixings and solution publication; the main control still fixes all eleven variables to objective 3 at zero nodes. This does not identify arbitrary external provenance. A manually reconstructed depth-zero model using independently loaded plugins remains subject to normal main-model admission. There is no instance-name filter or new provenance option.

The unchanged prospective cohort is defined by the structural whole-model contract for fresh main SCIP instances, with copied/sub-SCIP invocations excluded. Its six reporting names are `graphpart_clique-20`, `graphpart_clique-30`, `graphpart_clique-40`, `graphpart_clique-50`, `graphpart_clique-60` and `graphpart_clique-70`. They are preserved in `/home/sgusev/work/minlp-campaign/scip-grid-counts/main-only/affected.txt`, SHA256 `bcf091aad4750087ffc595dd57f0037618c0f359fd1af43fc755211961f0ad85`. Structure, not timing or solved status, defines the cohort. The list is not a claim that every future invocation activates.

## Local qualification on AB5

Both fresh independent whole-feature composition/runtime reviews approve exact candidate `0864c85f396ca42fe2b18ee7e169f6e145972d1f` against `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf`. The complete feature production/test/build patch equals its preserved 820 package byte for byte; the original mathematical and legal-fixture proofs are retained through that exact identity. Their reuse is not described as a fresh proof or a rerun of the old source census. This epoch has its own exact-head Release and Debug binaries, tests and native logs; earlier 156/820 execution prefixes are not relabeled as AB5 runs.

The immutable same-mode AB5 core snapshot includes the repaired production overlays. The builds reuse those same-mode core objects and rebuild the feature translation units, registration and truthful candidate GitHash metadata; no 820 or a767 library is relabeled or linked as the corrected core. The recorded 435-object inventory is not a claim that 435 objects were reused unchanged, or that a full SCIP build was repeated for each feature. Complete compile/link commands and binary/object hashes are in the current build receipts.

Each mode passes 15 groups: fourteen committed feature groups and one focused domain-marker case, including the existing main/copy-route contracts. All six enabled targets in each mode finish at zero nodes, with objective/bound 147, 495, 1183, 2312, 3990 and 6348 on `graphpart_clique-20` through `graphpart_clique-70`. Each mode records five OFF instances: `nvs01`, `nvs02`, `nvs03`, `nvs04` and `graphpart_clique-20`. These are 52 actual native records: twelve enabled and forty OFF, forming ten four-run OFF comparisons. The records include 28 optimal results and 24 normal node-one limits, with rejected initial candidates retained. Limited results are not represented as optimum proofs. Enabled settings use node limit 100; OFF settings use node limit one, so these are not claimed to share one node limit.

The focused case uses genuine LOG−LOG cancellation retained as a zero-coefficient product carrying LOG, invalid at zero and valid at one. The owning feature reader or recognizer refuses the partial-domain expression and accepts an otherwise supported positive control. Both reviews bind the actual AB5 core/feature composition and original-feasibility audit; no final original-solution infeasibility warning was found in these selected native logs.

For each OFF instance, each mode runs two immutable AB5-baseline repetitions and two exact candidate repetitions with the option explicitly `FALSE`. All four agree on status, primal/dual bounds, nodes, every printed signed integer column of all nine LP rows, and first/final root LP iteration summaries. Local commands set `lp/threads=1` and `parallel/maxnthreads=1`; `OMP_NUM_THREADS`, `OPENBLAS_NUM_THREADS`, `MKL_NUM_THREADS` and `BLIS_NUM_THREADS` are each one. These activation, refusal and OFF checks make no server-speed, whole-corpus-correctness or global-bug-freedom claim.

Two recorded current test commands, one per mode, are:

```sh
/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-ab5/A/grid-counts/release/bin/unittest-gridcounts_marker --jobs=1 --verbose --timeout 120
/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-ab5/A/grid-counts/debug/bin/unittest-gridcounts_marker --jobs=1 --verbose --timeout 120
```

One recorded current Release activation command is:

```sh
/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-ab5/A/grid-counts/release/bin/scip -s /home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-ab5/A/grid-counts/release/native/activation-graphpart_clique-20.set -c 'read /home/sgusev/minlp-bench-data/minlplib/nl/graphpart_clique-20.nl' -c optimize -c 'display statistics' -c quit
```

The full command/settings/input/binary/log bindings are under `feature-requalification-ab5/A/grid-counts/`, not the earlier 156/820 qualification directory. The accepted core retains three documented inherited numerical LP ERROR outcomes and one normal TIME/LIMIT; their backend cause remains unresolved, and the original 62-case batch is not called 62 PASS. The separate public checked-flag/lifecycle API defects remain documented and unfixed, with no current campaign trigger established. These limits are not cleared by this selected feature qualification.

The final release index is `rebase-plan-ab5/final-reviewed-local-release-index-ab5d7f0d.json`, SHA256 `2a5fde3c5380df6c8ae75ef84c7cf0a5c9d51936659ff0d4d37a1891e0bd885c`. Its current row binds:

- Author qualification: `feature-requalification-ab5/A/grid-counts/qualification-receipt.json`, SHA256 `31fc80afd627eefb3b69c4de80d779ce69e3f14caa2bebd356720242e28c468b`.
- Required GPT `gpt-6.1-sol` review: `feature-review-sol-ab5/grid-counts/receipt.json`, SHA256 `6ebe45f68ddbb680943076655910593e93a0de0005db0661de7f9ebb48b8dc32`.
- Separate independent review: `review-independent/feature-rebase-ab5/grid-counts/receipt-v2.json`, SHA256 `ba7fc2513d3862a9dd7814ad3cebb02308e5e46fbe3e4e54babb3a724e1105f5`.

These paths are relative to `/home/sgusev/work/minlp-campaign/baseline-transition-20261028/`. The author receipt's earlier pending-review wording predates the two completed exact-head review receipts and final index; its bytes remain preserved. Current core qualification is bound by `regression-407420/final-ab5d7f0d-core-handoff.json`, SHA256 `ed36728d219a79b21c00170c7ebe59df2b4a09208357707976a2c0e495a47971`, and the immutable same-mode core snapshot receipt, SHA256 `7b3aba54043ab1417cabf6f8670fa8f4ee763f703a41989c0098739dc97f8fec`.

## Historical a767 measurements and ON judgment

Every measurement, comparison and recommendation in this section belongs to old baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. None measures corrected-source head `10b4029972b79b66c20ff0352f23a1f1eaa9f1e2`. The [initial run 40526309748](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40526309748) used historical head `fd6257cc8352f7ed0f103590f9a24d74f1de5227`; the [main-only repeat 40551787665](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40551787665) used historical head `39fdb21f20ab63fe429c2f54166c8f8c42ae90ee`. Both remain USED, with their actual outcomes, deployment scopes and uncertainty preserved. The main-only revision changed deployment policy, not the count kernel, source admission, proof arithmetic, witness checks or fixing loop. It is not a wrong-answer correction or evidence that copied work caused the earlier differences.

The historical repeat used full-set, 60-second, 48-worker pinned-CPU settings with the declared candidate option, reused old baseline run [40077599340](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40077599340), no base options and no `fresh_base`. Four clear clique completion gains repeated, taking cohort solves from two to six; all six targets reported zero nodes. Full solves increased from 796 to 799, including the borderline packing gain and two retained proof losses below. Historical SGM ratios were 0.986978 full-set, 0.993740 common-finished and 0.00237499 affected. Five wrong classifications and seven errors were unchanged, with no all-class actual-wall slowdown above both 2× and five seconds.

| Historical clear target gain | Candidate seconds | Objective and bound | Nodes |
| --- | ---: | ---: | ---: |
| `graphpart_clique-40` | 0.06 | 1183 | 0 |
| `graphpart_clique-50` | 0.06 | 2312 | 0 |
| `graphpart_clique-60` | 0.07 | 3990 | 0 |
| `graphpart_clique-70` | 0.11 | 6348 | 0 |

The historical raw proof losses remain:

| Instance | Old stored baseline seconds / nodes | Old feature class / seconds / nodes |
| --- | ---: | --- |
| `crudeoil_lee2_09` | 59.87 / 204 | limit / 60.06 / 146 |
| `crudeoil_lee3_05` | 59.77 / 413 | limit / 60.06 / 253 |

The outside-cohort packing gain was borderline (60.04 seconds limited→59.51 seconds solved) and received no clear feature-gain credit. Favorable completion counts and means do not establish uniform paired-limit incumbent/bound quality; all limited outcomes remain in the retained data, and no quantified quality improvement is inferred here.

The separate [historical baseline-only diagnostic 40555497107](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40555497107) re-executed identical old a767 source at full-set, 60-second, 48-worker settings without the feature. It reused the original stored base arm, whose raw CSV fields matched exactly. The control itself lost both crude-oil proofs and gained `p_ball_30b_5p_3d_m`; the three examined feature cohorts' baseline classes were unchanged between the stored and new baseline executions.

| Instance | Old stored baseline seconds / nodes | New execution of old baseline class / seconds / nodes |
| --- | ---: | --- |
| `crudeoil_lee2_09` | 59.87 / 204 | limit / 60.06 / 145 |
| `crudeoil_lee3_05` | 59.77 / 413 | limit / 60.08 / 225 |
| `p_ball_30b_5p_3d_m` | 60.04 / 11124 | solved / 59.76 / 11498 |

Every non-cohort class in the historical final grid run matched that control. Root and two independent methodology reviewers accepted this bounded baseline-level explanation and the historical recommendation **ON**, retaining every raw flip. The diagnostic did not replace the stored baseline, original noise reference or feature SGM values. It did not establish a unique hardware/timing cause, random noise, zero overhead or a measured marginal feature cost. Main/copy qualification does not quantify all registration, dispatch or timing effects; the initial copied-instance uncertainty and residual integration cost remain explicit. Isolated gains are not additive, and combined feature interactions have not been measured.

## Corrected-source disposition remains pending

Corrected-source performance and the recommendation for `0864c85f396ca42fe2b18ee7e169f6e145972d1f` remain **PENDING**. Old a767 ON judgments remain historical; neither those judgments nor the unmeasured 820 packages establish AB5 performance. Feature measurement waits for the accepted-source comparison, actual tag promotion, independently audited corrected-source self-comparison and freeze. Keep the switch disabled by default and this PR open and unmerged. The [campaign report](https://github.com/sergey-gusev94/minlp-bench/pull/1) retains the historical measurements, unchanged prospective declaration and corrected-baseline transition. Isolated feature gains are not additive, and no combined-feature performance is claimed.

