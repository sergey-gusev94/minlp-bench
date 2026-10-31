SCIP can spend many branch-and-bound nodes proving a Boolean polynomial objective whose variable interactions fit a short ordered window. This adds an exact presolver that recognizes that structure, solves a complement quotient by dynamic programming, submits a checked attaining point, and tightens the continuous objective variable's implied bound. It makes no individual Boolean fixing.

The current candidate is [b43cf2e1cf650ac5e81b76803c2dbfb9706415a6](https://github.com/sergey-gusev94/scip-dev/commit/b43cf2e1cf650ac5e81b76803c2dbfb9706415a6), based on corrected SCIP source [ab5d7f0d7f94588f9112b5a2800e53da1a855bcf](https://github.com/sergey-gusev94/scip-dev/commit/ab5d7f0d7f94588f9112b5a2800e53da1a855bcf). Its publication branch is `feat/boolean-lowreach`; the prepared local branch is `epoch/ab5/boolean-lowreach`. The PR targets `baseline/corrected-20261028` at that exact base, keeping core repairs outside the feature diff. The parameter still defaults to `FALSE`, and the enabled option is unchanged:

```text
presolving/booleanlowreach/enabled=TRUE
```

Corrected-source performance and the current recommendation are **PENDING**. At this packet's preparation, the separate core replacement comparison [40771432260](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40771432260) is running; baseline-tag promotion, corrected-source self-comparison and freeze have not yet occurred. These source reviews and local checks do not grant a feature timing or default-on judgment. All old a767 results and recommendations below are **HISTORICAL**. The intervening 820 feature package was never benchmarked and supplies no measured feature result.

## Method and declared coverage

With the parameter off, the callback returns before source recognition, allocation, random draws, or model mutation. Registration is independent of PaPILO. Both CMake and Make include the plugin. With the switch enabled, optimization now runs only in a main instance under SCIP's ownership APIs: a private COPY marker or positive public sub-SCIP depth returns before recognition, allocation or publication. The private marker is not a parameter, so copying the enabled setting cannot clear it. Public problem-copy depth also covers independently loaded plugins. No instance-name filter is used. External manual clones that use neither API mechanism are not identified by this policy.

The admitted live model has one global, nonmodifiable, active, enabled, checked, enforced and nondeleted nonlinear row `L <= p(x) + a*z <= U`, full-domain binary variables, and one continuous variable `z` with the sole nonzero transformed objective coefficient. Both that coefficient `c` and `a` must be exactly +1 or -1. Recognition reads current transformed variables, objective coefficients, expression, row sides and bounds. Additional current rows, active pricers, and active Benders decompositions are refused. Original and current variable counts must agree and retained fixed/aggregated owners of any origin, including transformed-only owners, are refused. Any native clique, original domain hole, or current variable implication, VLB, VUB, global hole or local hole is refused; the scan includes the continuous objective carrier. Only finite integral constants, sums, products, and integer powers from zero through four are supported. Unsupported expression children remain refusal cases under zero coefficients or zero powers. The continuous variable never receives Boolean idempotence. The solve contract is one static mathematical problem; semantics-preserving presolve transformations are supported, while arbitrary model-changing publication callbacks are outside that contract.

For `side=U` when `c*a<0`, and `side=L` otherwise, the row implies `c*z >= f(x)=c*a*(side-p(x))`. An exact minimum of `f` therefore gives an implied bound on `z`. Expanding `x_i=(1-(-1)^x_i)/2` yields integer scaled Walsh coefficients. Odd-cardinality terms must vanish. The quotient uses `y_i=x_i XOR x_(i+g)`, with `g=2` if each support is even separately on even and odd positions, and `g=1` otherwise. Pairing consecutive support positions within each residue gives an equivalent parity objective in `y`. Walsh-Hadamard transforms build exact local cost tables; a sliding-window DP minimizes them and records traceback. Reconstructing `x` with zero final anchors loses no objective values. The original integer polynomial is evaluated again at the witness, the scaled DP value must divide exactly, the auxiliary value must satisfy its bounds, and both `SCIPcheckSol` and `SCIPcheckSolOrig` must accept the point before submission. The bound derives freshly from the live imposed row, independently of original-row syntax. The original checker validates the incumbent; it supplies no bound authority. The current checker alone does not cover native clique/implication/VLB/VUB stores. The implementation therefore refuses those stores conservatively rather than claiming its point check covers them. Cancellation is polled during source and DP work and throughout publication, including immediately after `SCIPtrySolFree` and before bound tightening. SCIP owns objective offsets and conversion back to the original sense.

Admission limits include 2–120 binary variables, degree at most four, natural source reach at most 16, quotient width at most 15, source coefficient absolute sum below `2^46`, 30 million estimated DP operations and 8 MiB of DP arrays. Checked integer arithmetic refuses before overflow. Source depth, visited edges, expansion operations, cached terms and copied cached-polynomial terms are bounded. Refusal leaves the model unchanged.

The affected cohort is declared before the decision run by this filter on the pinned MINLPLib metadata:

```text
2 <= nbinvars <= 120; nintvars = 0; nsemi = 0;
and either
  ncontvars = 1, ncons = 1, nobjnz = 1, nobjnlnz = 0
or
  ncontvars = 0, ncons = 0, nobjnlnz > 0.
```

These are binary objectives with a sole explicit or reader-generated continuous objective epigraph. All 55 matches remain in the cohort: 44 `autocorr_bern`, six `hadamard`, and five `sporttournament` instances. The list includes refusals due to coefficients, grammar, symmetry, reach, auxiliary bounds or work limits. Timing, solved status and measured benefit are not selection criteria. The full-set view covers effects outside this cohort. The complete prospective list is:

```text
autocorr_bern20-03
autocorr_bern20-05
autocorr_bern20-10
autocorr_bern20-15
autocorr_bern25-03
autocorr_bern25-06
autocorr_bern25-13
autocorr_bern25-19
autocorr_bern25-25
autocorr_bern30-04
autocorr_bern30-08
autocorr_bern30-15
autocorr_bern30-23
autocorr_bern30-30
autocorr_bern35-04
autocorr_bern35-09
autocorr_bern35-18
autocorr_bern35-26
autocorr_bern35-35fix
autocorr_bern40-05
autocorr_bern40-10
autocorr_bern40-20
autocorr_bern40-30
autocorr_bern40-40
autocorr_bern45-05
autocorr_bern45-11
autocorr_bern45-23
autocorr_bern45-34
autocorr_bern45-45
autocorr_bern50-06
autocorr_bern50-13
autocorr_bern50-25
autocorr_bern50-38
autocorr_bern50-50
autocorr_bern55-06
autocorr_bern55-14
autocorr_bern55-28
autocorr_bern55-41
autocorr_bern55-55
autocorr_bern60-08
autocorr_bern60-15
autocorr_bern60-30
autocorr_bern60-45
autocorr_bern60-60
hadamard_4
hadamard_5
hadamard_6
hadamard_7
hadamard_8
hadamard_9
sporttournament06
sporttournament08
sporttournament10
sporttournament12
sporttournament16
```

## Local qualification on AB5

Both fresh independent whole-feature composition/runtime reviews approve exact candidate `b43cf2e1cf650ac5e81b76803c2dbfb9706415a6` against `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf`. The complete feature production/test/build patch equals its preserved 820 package byte for byte; the original mathematical and legal-fixture proofs are retained through that exact identity. Their reuse is not described as a fresh proof or a rerun of the old source census. This epoch has its own exact-head Release and Debug binaries, tests and native logs; earlier 156/820 execution prefixes are not relabeled as AB5 runs.

The immutable same-mode AB5 core snapshot includes the repaired production overlays. The builds reuse those same-mode core objects and rebuild the feature translation units, registration and truthful candidate GitHash metadata; no 820 or a767 library is relabeled or linked as the corrected core. The recorded 435-object inventory is not a claim that 435 objects were reused unchanged, or that a full SCIP build was repeated for each feature. Complete compile/link commands and binary/object hashes are in the current build receipts.

Each mode passes 17 groups: twelve integration, four exact-core and one focused domain-marker case. All three enabled targets in each mode (`autocorr_bern20-05`, `autocorr_bern25-06`, `autocorr_bern30-08`) finish at zero nodes and zero LP iterations with matching objective/bound −416, −960 and −2952. Each mode also records four OFF instances: `nvs03`, `nvs06`, `autocorr_bern20-03` and `autocorr_bern25-06`. Across both modes this is 38 actual native records: six enabled and 32 OFF, forming eight four-run OFF comparisons. Eight OFF records honestly stop at node 50; rejected initial candidates remain visible. Those limited primal values are not optimum proofs.

The focused case uses genuine LOG−LOG cancellation retained as a zero-coefficient product carrying LOG, invalid at zero and valid at one. The owning feature reader or recognizer refuses the partial-domain expression and accepts an otherwise supported positive control. Both reviews bind the actual AB5 core/feature composition and original-feasibility audit; no final original-solution infeasibility warning was found in these selected native logs.

For each OFF instance, each mode runs two immutable AB5-baseline repetitions and two exact candidate repetitions with the option explicitly `FALSE`. All four agree on status, primal/dual bounds, nodes, every printed signed integer column of all nine LP rows, and first/final root LP iteration summaries. Local commands set `lp/threads=1` and `parallel/maxnthreads=1`; `OMP_NUM_THREADS`, `OPENBLAS_NUM_THREADS`, `MKL_NUM_THREADS` and `BLIS_NUM_THREADS` are each one. These activation, refusal and OFF checks make no server-speed, whole-corpus-correctness or global-bug-freedom claim.

Two recorded current test commands, one per mode, are:

```sh
/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-ab5/A/boolean-lowreach/release/bin/unittest-booleanlowreach --jobs=1 --verbose --timeout 120
/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-ab5/A/boolean-lowreach/debug/bin/unittest-booleanlowreach --jobs=1 --verbose --timeout 120
```

One recorded current Release activation command is:

```sh
/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-ab5/A/boolean-lowreach/release/bin/scip -s /home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-ab5/A/boolean-lowreach/release/native/activation-autocorr_bern20-05.set -c 'read /home/sgusev/minlp-bench-data/minlplib/nl/autocorr_bern20-05.nl' -c optimize -c 'display statistics' -c quit
```

The full command/settings/input/binary/log bindings are under `feature-requalification-ab5/A/boolean-lowreach/`, not the earlier 156/820 qualification directory. The accepted core retains three documented inherited numerical LP ERROR outcomes and one normal TIME/LIMIT; their backend cause remains unresolved, and the original 62-case batch is not called 62 PASS. The separate public checked-flag/lifecycle API defects remain documented and unfixed, with no current campaign trigger established. These limits are not cleared by this selected feature qualification.

The final release index is `rebase-plan-ab5/final-reviewed-local-release-index-ab5d7f0d.json`, SHA256 `2a5fde3c5380df6c8ae75ef84c7cf0a5c9d51936659ff0d4d37a1891e0bd885c`. Its current row binds:

- Author qualification: `feature-requalification-ab5/A/boolean-lowreach/qualification-receipt.json`, SHA256 `ea1cc927bbbd1c261f86a0d391d8c46c077157fe74284e67bf6a0cfc3aaa0239`.
- Required GPT `gpt-6.1-sol` review: `feature-review-sol-ab5/boolean-lowreach/receipt.json`, SHA256 `4b6e5a31d218c5dfd8cc78aaafadc1af9d9ae201f0d689305fd21a7f2bd593c1`.
- Separate independent review: `review-independent/feature-rebase-ab5/boolean-lowreach/receipt.json`, SHA256 `b39a0362bf86ec04446cd6e5bc76490d8767874e98b2535fbf490fd2b5c6000c`.

These paths are relative to `/home/sgusev/work/minlp-campaign/baseline-transition-20261028/`. The author receipt's earlier pending-review wording predates the two completed exact-head review receipts and final index; its bytes remain preserved. Current core qualification is bound by `regression-407420/final-ab5d7f0d-core-handoff.json`, SHA256 `ed36728d219a79b21c00170c7ebe59df2b4a09208357707976a2c0e495a47971`, and the immutable same-mode core snapshot receipt, SHA256 `7b3aba54043ab1417cabf6f8670fa8f4ee763f703a41989c0098739dc97f8fec`.

## Historical a767 measurements and recommendation

Every measurement, comparison and ON recommendation in this section belongs to old SCIP baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. None measures the corrected-source head above. The original stored baseline and noise reference was [run 40077599340](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40077599340). The historical experiments used the then-current full-set, 60-second, 48-worker execution profile with pinned CPUs, reused baseline data, no base options and no `fresh_base`. They remain preserved and used as provenance, pending the required corrected-baseline measurement.

The [initial feature run 40526279754](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40526279754) measured historical head `b056113e71052358c3950b30ba12d7ac83f466c3`. Verified full-set solves increased from 796 to 809 and the declared cohort from 14 to 29, with fifteen clear cohort gains. The three borderline non-cohort losses were `crudeoil_lee2_09`, `crudeoil_lee3_05` and `wastepaper4`; the extra packing gain `p_ball_30b_5p_3d_m` was also borderline. The full/cohort shifted-mean ratios were 0.95209385/0.23946885. Five wrong classifications and seven errors were unchanged. This initial run remains USED, not superseded or relabeled as wrong code.

The [historical main-only repeat 40540761157](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40540761157) measured `96437b4f9dcb5e05418536c51bac909112791655`. It retained fifteen clear target completion gains, cohort verified solves 14→29 and full solves 796→810. The historical one-second-shift SGM ratios were 0.952351 full-set, 0.977365 common-finished and 0.239997 affected; the affected original self-comparison ratio was 1.000481. Five wrong classifications and seven errors remained unchanged, with no all-class actual-wall slowdown above both 2× and five seconds.

The historical repeat retained both crude-oil proof losses:

| Instance | Old stored baseline seconds / nodes | Old feature class / seconds / nodes |
| --- | ---: | --- |
| `crudeoil_lee2_09` | 59.87 / 204 | limit / 60.08 / 124 |
| `crudeoil_lee3_05` | 59.77 / 413 | limit / 60.07 / 247 |

The corresponding node deficits were 39.22% and 40.19%. `wastepaper4` recovered in that repeat (57.97→58.31 seconds, 18,671 nodes in both arms). The additional packing completion remained borderline (60.04 seconds limited→59.76 seconds solved), without clear target-benefit credit.

The separate [historical baseline-only diagnostic 40555497107](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40555497107) re-executed identical old a767 source without the feature, retaining the original stored base CSV exactly. It itself lost both crude-oil proofs and gained the packing completion. The old control outcomes were:

| Instance | Old stored baseline seconds / nodes | New execution of old baseline class / seconds / nodes |
| --- | ---: | --- |
| `crudeoil_lee2_09` | 59.87 / 204 | limit / 60.06 / 145 |
| `crudeoil_lee3_05` | 59.77 / 413 | limit / 60.08 / 225 |
| `p_ball_30b_5p_3d_m` | 60.04 / 11124 | solved / 59.76 / 11498 |

The historical Boolean repeat's non-cohort final classes all matched this old-source control; the three examined target cohorts' baseline classes did not change between baseline executions. Root and two independent methodology reviewers accepted that bounded baseline-level explanation and revised the old Boolean recommendation from OFF to **ON**. The earlier OFF judgment, both feature measurements and the diagnostic remain retained. The node losses were not erased. This did not establish a unique hardware/timing cause, random noise, zero overhead or the feature's marginal cost. Main-instance shape refusal and main/copy qualification do not observe every later copied heuristic sub-SCIP; registration, dispatch and timing costs remain unquantified. Those limits remain part of the historical accepted result.

Earlier premeasurement native-metadata defects and canceled run `40459304534` remain separately documented; they are not attributed to the main-only deployment policy or relabeled as a b056 wrong answer. The main-only revision bounds mathematical publication to main presolve without claiming that copied work caused or that the revision fixed the old losses. Isolated feature gains are not additive, and combined feature interactions have not been measured.

## Corrected-source disposition remains pending

Corrected-source performance and the recommendation for `b43cf2e1cf650ac5e81b76803c2dbfb9706415a6` remain **PENDING**. Old a767 ON judgments remain historical; neither those judgments nor the unmeasured 820 packages establish AB5 performance. Feature measurement waits for the accepted-source comparison, actual tag promotion, independently audited corrected-source self-comparison and freeze. Keep the switch disabled by default and this PR open and unmerged. The [campaign report](https://github.com/sergey-gusev94/minlp-bench/pull/1) retains the historical measurements, unchanged prospective declaration and corrected-baseline transition. Isolated feature gains are not additive, and no combined-feature performance is claimed.

