SCIP can spend many branch-and-bound nodes proving a Boolean polynomial objective whose variable interactions fit a short ordered window. This adds an exact presolver that recognizes that structure, solves a complement quotient by dynamic programming, submits a checked attaining point, and tightens the continuous objective variable's implied bound. It makes no individual Boolean fixing.

The corrected-source revision is `95cd30ed92873f6c6c1423f158eae5623530d985` on `feat/boolean-lowreach`, based on corrected SCIP source `820448400fca8c211672399974035ce8f2b3eeac`. The PR base is the holding branch `baseline/corrected-20261028`, so the feature diff excludes the separately reviewed core repairs. Corrected-source performance and the current recommendation are **PENDING**; all a767 measurements and their ON recommendation below are historical.

The parameter still defaults to `FALSE`. The candidate option is unchanged:

```text
presolving/booleanlowreach/enabled=TRUE
```

The unchanged 55-name declaration is `/home/sgusev/work/minlp-campaign/scip-boolean/affected.txt`, SHA256 `1c1e29f14203d21bbd48d42cf754dca69b955bef6b66674e1655fdae5a53d16c`. It is a prospective structural cohort, including refusals, rather than an activation or benefit list.

## Local qualification for the corrected source

Both independent exact-head reviews approve `95cd30ed92873f6c6c1423f158eae5623530d985` against source `820448400fca8c211672399974035ce8f2b3eeac`. The complete feature patch and its original mathematical proof are unchanged. The requalification also checks composition with the corrected core's retained domain markers: genuine LOG−LOG cancellation retains a zero-coefficient product carrying LOG, invalid at zero and valid at one. The feature's owning extractor rejects that marked expression, while an otherwise supported positive control is accepted. This supplies a concrete corrected-core interaction check without changing feature production code.

The author packet records the actual execution identities:

| Qualification | Actual feature head | Passing groups |
| --- | --- | ---: |
| Release canonical integration and core tests | `acf7b32e392a5012d7600294428f05cdd504d2ab` | 16: twelve integration and four core |
| Debug integration, core and domain-marker case | `95cd30ed92873f6c6c1423f158eae5623530d985` | 17: twelve integration, four core and one focused case |
| Release domain-marker case | `95cd30ed92873f6c6c1423f158eae5623530d985` | 1 |

The canonical Release executions at `acf7b32e392a5012d7600294428f05cdd504d2ab` are not relabeled as executions of the final binary. Its complete production `src` tree equals the final head's; the corrected core's predecessor `15634418c7c877fdf94502beed302c31db68bbfe` and final `820448400fca8c211672399974035ce8f2b3eeac` likewise have identical production trees, with the final successor changing only the entropy test premise. Debug and focused Release use the exact final feature head. The builds reuse approved corrected-core objects in the same mode, recompiling the feature translation unit, registration and truthful GitHash metadata. No old a767 core objects or libraries are linked. This is bounded object reuse, not a new full SCIP build for each feature.

Recorded test commands include the following. Compiler/link arguments, environments, binary hashes and full command records are in the corresponding `build-receipt.json` and `tests/test-results.json` files under `baseline-transition-20261028/feature-requalification-156/A/boolean-lowreach/`.

```sh
/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-156/A/boolean-lowreach/debug/bin/unittest-booleanlowreach --jobs=1 --verbose --timeout 120
/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-156/A/boolean-lowreach/debug/bin/unittest-booleanlowreach_core --jobs=1 --verbose --timeout 120
/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-156/A/boolean-lowreach/debug/bin/unittest-booleanlowreach_capture --jobs=1 --verbose --timeout 120
/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-156/A/boolean-lowreach/focused-820/release/bin/unittest-booleanlowreach_capture --jobs=1 --verbose --timeout 120
```

Native qualification records three enabled NL targets per mode, all optimal with zero nodes and zero LP iterations:

| Target | Objective and bound |
| --- | ---: |
| `autocorr_bern20-05` | −416 |
| `autocorr_bern25-06` | −960 |
| `autocorr_bern30-08` | −2952 |

Release native activation and OFF runs retain their actual `acf7b32e392a5012d7600294428f05cdd504d2ab` identity; Debug uses the final head. OFF references use the immutable corrected-source `820448400fca8c211672399974035ce8f2b3eeac` snapshot. In each mode, `nvs03`, `nvs06`, `autocorr_bern20-03` and `autocorr_bern25-06` were each solved twice per binary, with the optional feature disabled. All four repetitions match status, primal and dual bounds, nodes, every printed integer column of all nine LP rows, and the first/final root iteration summaries. Both reviewers checked all 38 native invocation bindings. The solves used one LP/solver thread, fixed node limits and a nonbinding time limit; all four thread-library environment variables were explicitly set to one. One actual final-head Debug activation command was:

```sh
/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-156/A/boolean-lowreach/debug/bin/scip -s /home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-156/A/boolean-lowreach/debug/native/activation-autocorr_bern20-05.set -c 'read /home/sgusev/minlp-bench-data/minlplib/nl/autocorr_bern20-05.nl' -c optimize -c 'display statistics' -c quit
```

That settings file contains `lp/threads=1`, `parallel/maxnthreads=1`, `limits/nodes=50`, `limits/time=3600` and the enabled option above. These checks establish local activation, refusal and disabled-mode equivalence. They make no timing or server-speed claim.

The final local batch record is `baseline-transition-20261028/rebase-plan/ready-local-batch-01-boolean.json`, SHA256 `62a505b4a5cde4906d9674b6912367c6e95a8f53bf86bd0ae0ff6e722ca4de7e`. It binds:

- Author qualification: `feature-requalification-156/A/boolean-lowreach/qualification-receipt-final820.json`, SHA256 `65c1137edeb9f499af69aa4d1c72751ad10e9a70c6120ecf1681a882370aebe6`.
- Required GPT `gpt-6.1-sol` review: `feature-review-sol/boolean-lowreach/receipt.json`, SHA256 `7b5363430b4935297d73d0985cbaf024dc0e09e3fc3251d4ef59a2820607de3a`.
- Separate independent review: `review-independent/feature-rebase/boolean-lowreach/receipt.json`, SHA256 `b5d333a5a3b7a5dd53e7192d5c944b3469eceff86da7a6d69c1e2ab61d971cd0`.

All three paths above are relative to `/home/sgusev/work/minlp-campaign/baseline-transition-20261028/`. The earlier author-qualification status saying that reviews were pending predates these completed review receipts; it is preserved as execution history. The original whole-feature proofs and main-instance scope reviews remain linked in those receipts.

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

The corrected-source performance result and recommendation for `95cd30ed92873f6c6c1423f158eae5623530d985` are **PENDING**. Local source/math approval does not carry the old ON judgment forward. The corrected-source performance comparison is separate from local code qualification; historical measurements are not relabeled as new-source outcomes. Keep the switch disabled by default and the PR unmerged. The [campaign report](https://github.com/sergey-gusev94/minlp-bench/pull/1) preserves the historical evidence and the corrected-baseline transition.
