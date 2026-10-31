This adds a default-off exact presolver for complete ordered-grid assignment cliques, restricted to main SCIP instances. It replaces their combinatorial search with exact convex count allocation, verifies an attaining original-model point and the live model, and fixes one global optimum. Copied sub-SCIPs decline before source recognition or dynamic buffer allocation, even when they inherit the enabled parameter.

The corrected-source revision is `10b4029972b79b66c20ff0352f23a1f1eaa9f1e2` on `feat/grid-counts`, based on corrected SCIP source `820448400fca8c211672399974035ce8f2b3eeac`. The PR targets `baseline/corrected-20261028`, leaving the separately reviewed core repairs outside the feature diff. Corrected-source performance and the current recommendation are **PENDING**. All old a767 measurements and the old ON recommendation below are historical.

The Boolean switch `presolving/gridcounts/enabled` still defaults to `FALSE`. Exact candidate options:

```text
presolving/gridcounts/enabled=TRUE
```

## Local qualification on the corrected source

Both final independent source-composition and runtime reviews approve exact head `10b4029972b79b66c20ff0352f23a1f1eaa9f1e2` against corrected source `820448400fca8c211672399974035ce8f2b3eeac`. The complete feature patch, committed tests and build/registration blobs remain identical to the historical qualified feature. The original exact count proof remains applicable; the new qualification checks the corrected core interaction separately.

Both Release and Debug binaries identify the exact final head and use approved corrected-core objects in the same mode, recompiling the feature translation unit, registration and truthful GitHash metadata. No old a767 core objects or libraries are linked. This is bounded corrected-core object reuse, not a new full SCIP build for each feature. All 15 test groups pass in each mode, including the domain-marker composition case. The actual recorded commands are:

```sh
/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-156/A/grid-counts/release/bin/unittest-gridcounts_marker --jobs=1 --verbose --timeout 120
/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-156/A/grid-counts/debug/bin/unittest-gridcounts_marker --jobs=1 --verbose --timeout 120
```

The new consumer case first recognizes a complete four-item/two-group positive control. Appending an actual LOG−LOG cancellation to its original objective produces a retained zero-coefficient product carrying LOG; the same complete recognizer then refuses. The marker helper saves the invalid-at-zero and valid-at-one original-expression oracles before mutable simplification and checks that both remain afterward. Existing integration tests retain the whole-feature authority and main/copy scope coverage. Both reviewers independently check the focused case in both modes.

All six declared main targets activate in each mode and finish optimal with objective equal to bound, zero nodes and zero LP iterations:

| Target | Objective and bound |
| --- | ---: |
| `graphpart_clique-20` | 147 |
| `graphpart_clique-30` | 495 |
| `graphpart_clique-40` | 1183 |
| `graphpart_clique-50` | 2312 |
| `graphpart_clique-60` | 3990 |
| `graphpart_clique-70` | 6348 |

One actual Release activation command was:

```sh
/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-156/A/grid-counts/release/bin/scip -s /home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-156/A/grid-counts/release/native/activation-graphpart_clique-20.set -c 'read /home/sgusev/minlp-bench-data/minlplib/nl/graphpart_clique-20.nl' -c optimize -c 'display statistics' -c quit
```

That settings file uses the exact enabled option, `lp/threads=1`, `parallel/maxnthreads=1`, `limits/nodes=100` and nonbinding `limits/time=1000`. Each of `nvs01`, `nvs02`, `nvs03`, `nvs04` and `graphpart_clique-20` was solved twice with the immutable corrected-source reference and twice with the disabled feature, in each mode. All four repetitions match status, primal and dual bounds, nodes, every printed integer column in all nine LP-table rows, and first/final root iteration summaries. The reviewers checked all 52 native invocation bindings: twelve enabled runs and forty OFF runs. The local numerical-library thread variables `OPENBLAS_NUM_THREADS`, `OMP_NUM_THREADS`, `MKL_NUM_THREADS` and `BLIS_NUM_THREADS` were all one. These checks establish local activation, refusal and disabled-mode equivalence; they make no timing or server-speed claim.

The final local batch record is `baseline-transition-20261028/rebase-plan/ready-local-batch-02-reflection-grid-aliases.json`, SHA256 `b3123054bf8324bba127aa42cdf3822c493124faa77b7015aa4a20121d0b137b`. Its grid row binds:

- Author qualification: `feature-requalification-156/A/grid-counts/qualification-receipt.json`, SHA256 `9c11397ef7cd9d6756e83abecdbe6d0128d9ab69dbff98666ca847e0d0cb57bb`.
- Required GPT `gpt-6.1-sol` review: `feature-review-sol/grid-counts/receipt.json`, SHA256 `2a07d94be3b003cb1eb338465b153b8bd4462ff395e468689a8efc1c44c25d34`.
- Separate independent review: `review-independent/feature-rebase/grid-counts/receipt.json`, SHA256 `ce6eb90f8a08d8f7bfd145fabd62297117281d77fe41253a7eb4376f6ae882e7`.

These three paths are relative to `/home/sgusev/work/minlp-campaign/baseline-transition-20261028/`. The author receipt's earlier pending-review status is retained as execution history; the subsequent two final approvals and local batch record establish the current qualification state. Build commands, binary hashes, test logs and per-invocation settings are preserved in the linked packet.

## Method and prospective coverage

For a group selecting k distinct integer-grid positions, the total pair distance is at least `(k^3-k)/6`, attained on consecutive positions. Its count cost is `C_g(k)=c_g*k+a_g*(k^3-k)/6+b_g*k*(k-1)/2`. Disjoint consecutive blocks attain all groups' lower bounds simultaneously. The next marginal `c_g+a_g*k*(k+1)/2+b_g*k` is nondecreasing when `a_g,b_g>=0`; selecting the smallest next marginal repeatedly gives a globally optimal count allocation. Signed `c_g`, zero slopes, ties and two-position models are supported. No uniqueness is assumed.

The whole-model source contract requires minimization, explicit binary/integer `[0,1]` assignment variables, disjoint complete unweighted one-hot rows and one free objective epigraph. Positive pair weights must match one verified common ordered grid, with uniform group unary costs. Coefficients and all proof arithmetic are exact bounded integers. Every original expression operand is inspected, including under zero multipliers or exponents; unsupported or domain-sensitive operators cause refusal. The implementation does not recognize instance names or use reference optima. It was written from scratch using R200 in `minlp-notes/solver_improvements` as an idea source; domain-unsafe earlier prototypes were excluded.

Before fixing, the presolver independently recomputes the original polynomial at the point, checks exact count-bound equality, binds the original source to mapped current rows/expressions/objective/variable domains, and checks original/live SCIP feasibility. Active pricing or Benders, disabled/deleted source rows, fixed/aggregated extra variables, native cliques, implications, variable-bound stores and domain holes cause refusal. Full `SCIPcheckSol` alone does not cover those native stores. Limits remain 512 original variables, 128 assignment rows, 16 groups, expression depth 64, 200,000 visits per expression pass and integer intermediates within `2^40`.

The main-instance restriction uses two independent native ownership signals. A private `copied` bit is initialized `FALSE` and marked `TRUE` in target-owned plugin data by the presolver-copy callback. Enabled execution rejects that marker or positive `SCIPgetSubscipDepth`. Plugin-only copying followed by fresh problem creation can retain depth zero, so it needs the private marker. Independently loaded plugins followed by problem copying can have no marker but positive depth, so they need the depth guard. Parameter copying cannot clear the private nonparameter marker. The off path returns immediately after reading the enabled switch.

A committed three-route regression checks otherwise eligible copied models with inherited `enabled=TRUE`: ordinary `SCIPcopyOrig`; plugin/parameter copying followed by a fresh depth-zero problem; and independent default plugins followed by original-problem/variable/constraint copying at depth one. Each copy withholds grid fixings and solution publication; the main control still fixes all eleven variables to objective 3 at zero nodes. This does not identify arbitrary external provenance. A manually reconstructed depth-zero model using independently loaded plugins remains subject to normal main-model admission. There is no instance-name filter or new provenance option.

The unchanged prospective cohort is defined by the structural whole-model contract for fresh main SCIP instances, with copied/sub-SCIP invocations excluded. Its six reporting names are `graphpart_clique-20`, `graphpart_clique-30`, `graphpart_clique-40`, `graphpart_clique-50`, `graphpart_clique-60` and `graphpart_clique-70`. They are preserved in `/home/sgusev/work/minlp-campaign/scip-grid-counts/main-only/affected.txt`, SHA256 `bcf091aad4750087ffc595dd57f0037618c0f359fd1af43fc755211961f0ad85`. Structure, not timing or solved status, defines the cohort. The list is not a claim that every future invocation activates.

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

The corrected-source performance result and recommendation are **PENDING**. The historical ON judgment does not transfer automatically to this corrected baseline. The corrected-source performance comparison is separate from local code qualification; historical measurements are not relabeled as new-source outcomes. Keep the switch disabled by default and the PR unmerged. The [campaign report](https://github.com/sergey-gusev94/minlp-bench/pull/1) preserves the historical evidence and corrected-baseline transition.
