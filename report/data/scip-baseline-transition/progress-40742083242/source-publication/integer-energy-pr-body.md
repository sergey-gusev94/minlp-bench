Some infeasible integer quadratics have feasible continuous relaxations and can require substantial search. This adds a default-off presolver that decomposes cross terms into nonnegative signed graph squares, exactly minimizes the remaining univariate integer quadratics, and proves an impossible row when their lower bound exceeds its side by more than SCIP's feasibility tolerance.

The feature independently proves the contradiction in both the retained original row and its current transformed row. It rejects unsupported expressions, nonintegral variables, changed live semantics that invalidate the proof, and exhausted arithmetic or work budgets. Exact bounded dyadic arithmetic preserves source binary64 constants; no new dependency is required.

The qualified corrected-source head is `4d82035e4b0309f36ff43c0d682108f0d792a3e4` on `feat/integer-energy`, based on corrected SCIP source `820448400fca8c211672399974035ce8f2b3eeac`. The feature targets `baseline/corrected-20261028`, keeping the separately reviewed core fixes outside its PR diff. Corrected-source performance and the current recommendation are **PENDING**. All old a767 measurements and the old ON recommendation below are historical.

The parameter still defaults to `FALSE`. The exact candidate option is:

```text
presolving/integerenergy/enabled=TRUE
```

With the option off, the callback reads the switch and returns before inspecting the model. The feature publishes an infeasibility conclusion from an impossible row; it does not fix variables or submit an attaining incumbent.

For an admitted decomposition `Q(x)=c+sum_e w_e*l_e(x)^2+sum_i u_i(x_i)`, every graph-square weight `w_e` is nonnegative. Hence `Q(x)>=c+sum_i min{u_i(t): t is integral in the admitted bounds}`. The univariate minima and decomposition identity are computed exactly within the declared arithmetic/work limits. If this lower bound exceeds the imposed row side by more than SCIP's feasibility tolerance, the row has no feasible integer point. The proof is derived independently from both original and current transformed expressions; a stale original row cannot supply cutoff authority for changed live semantics. Unsupported expressions and exhausted budgets cause refusal.

## Corrected-source qualification and actual execution identities

Both final reviewers approve the exact corrected feature head and its composition with source `820448400fca8c211672399974035ce8f2b3eeac`. The production feature patch is unchanged from the durable historical implementation. Two test-only commits, `e0d4140b38f11bd842b471d7119a92e7365a05f0` and final `4d82035e4b0309f36ff43c0d682108f0d792a3e4`, amend only `tests/src/presol/integerenergy.c`. They correct test-stage calls, infinity construction and the explicit-lock/unchecked-owner fixture lifecycle. The final legal fixture constructs the unchecked owner at PRESOLVING. These amendments do not alter production code or the original graph-square proof.

The final twelve-group basis in each mode preserves the actual source at which each part ran:

| Qualification | Actual feature head | Passing groups per mode |
| --- | --- | ---: |
| Final canonical integration suite | `4d82035e4b0309f36ff43c0d682108f0d792a3e4` | 7 |
| Unchanged arithmetic/source-budget suite plus cancellation-marker case | `37e7d5fb8419fbde4cfa917543c99b719abef1b5` | 4 + 1 |

The earlier canonical seven-group Release results remain historical fixture evidence and are excluded from this final twelve-group count. The five retained groups at `37e7d5fb8419fbde4cfa917543c99b719abef1b5` have identical test sources and complete production `src` tree at the final head; they are not relabeled as new final-binary executions. The native Release activation/OFF runs also retain their actual `37e7d5fb8419fbde4cfa917543c99b719abef1b5` identity. Native Debug runs use exact final `4d82035e4b0309f36ff43c0d682108f0d792a3e4`.

Same-mode approved corrected-core objects are reused, while the feature, registration, truthful GitHash and relevant test objects are rebuilt as recorded in each build receipt. No old a767 core objects or libraries are linked. This is bounded object reuse, not a claim that every feature reran a full SCIP compilation. The source, dependency, object and binary hashes remain recorded with each actual invocation.

Recorded commands for the retained five-group executables and final canonical suites are:

```sh
/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-156/A/integer-energy/release/bin/unittest-integerenergy_marker --jobs=1 --verbose --timeout 120
/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-156/A/integer-energy/debug/bin/unittest-integerenergy_marker --jobs=1 --verbose --timeout 120
/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-156/A/integer-energy/test-api-fixture-presolving/qualified/release/bin/unittest-integerenergy --jobs=1 --verbose --timeout 120
/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-156/A/integer-energy/test-api-fixture-presolving/qualified/debug/bin/unittest-integerenergy --jobs=1 --verbose --timeout 120
```

The focused composition case uses a genuine LOG−LOG cancellation. Before mutable simplification it is invalid at argument zero and equals zero at one; the retained zero-product LOG marker preserves those values. The owning capture accepts an otherwise supported polynomial control and refuses the marked expression before transformation or domain narrowing. Both final reviewers check this interaction with the repaired core; the required-model reviewer independently repeats the changed-fixture and marker groups in both modes.

The test amendment does not resolve two separately retained public-core API assertions: changing CHECK on an active transformed constraint, and replacing a nonlinear row at TRANSFORMED before event-variable storage is initialized. Those failures remain documented with the core owner. The bounded diagnosis has not established a current campaign runtime trigger or a Release wrong answer; this feature qualification does not certify those APIs or erase their failures. The final release index preserves that disposition separately.

All six declared NL targets activate in each native mode, show the exact graph-square infeasibility certificate marker, and return native infeasible status at zero nodes. Five OFF models—`ball_mk3_10`, `ball_mk4_05`, `nvs01`, `nvs18` and `nvs23`—were each solved twice per binary per mode. All four repetitions match status, objective, bound, nodes, every printed integer column in all nine LP rows and first/final root iteration summaries. The reference is the immutable corrected-source `820448400fca8c211672399974035ce8f2b3eeac` snapshot. The reviewers checked all 52 actual native invocation bindings: twelve enabled and forty OFF runs. These local checks support no timing or server-speed claim.

One actual final-head Debug activation command was:

```sh
/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-156/A/integer-energy/test-api-fixture-presolving/qualified/debug/bin/scip -s /home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-156/A/integer-energy/debug/native/activation-ball_mk3_10.set -c 'read /home/sgusev/minlp-bench-data/minlplib/nl/ball_mk3_10.nl' -c optimize -c 'display statistics' -c quit
```

The native settings use the exact enabled option, `lp/threads=1`, `parallel/maxnthreads=1`, `limits/nodes=10` and nonbinding `limits/time=600`. `OPENBLAS_NUM_THREADS`, `OMP_NUM_THREADS`, `MKL_NUM_THREADS` and `BLIS_NUM_THREADS` are all explicitly one. Compiler/link arguments, environments, immutable core-snapshot provenance, test logs and per-invocation binary/settings bindings are in the qualification packet.

The canonical final release index is `baseline-transition-20261028/rebase-plan/final-reviewed-local-release-index-82044840.json`, SHA256 `9cc4b9dc20c396ab6012e4d559b9983931543f54d677dc3be1c6adb2e34995bb`. Its integer-energy row binds:

- Author qualification: `feature-requalification-156/A/integer-energy/qualification-receipt.json`, SHA256 `ac0d2d2a787c06f3c8f9a53b5cc18c72e6f8e7e604f8e9346145d8ac44bb1808`.
- Required GPT `gpt-6.1-sol` review: `feature-review-sol/integer-energy/receipt.json`, SHA256 `2977ddcccb1835fa9d49fad7bf04f2bd9e69fd294e2e768dd6bdae779a830c17`.
- Separate independent review: `review-independent/feature-rebase/integer-energy/receipt.json`, SHA256 `9038a6a3127951455d07384bfc463af5ce73346d0942ae536ebec4ce87c7a0c5`.

These three paths are relative to `/home/sgusev/work/minlp-campaign/baseline-transition-20261028/`. The author's earlier pending-review wording remains execution history; the later two final receipts and release index record the completed approvals.

## Unchanged prospective cohort

The affected subset is the six `ball_mk3` and `ball_mk4` models whose integer rows have positive weighted `t(t-1)` terms and nonnegative graph squares below a negative side: `ball_mk3_10`, `ball_mk3_20`, `ball_mk3_30`, `ball_mk4_05`, `ball_mk4_10` and `ball_mk4_15`. This source-structural declaration uses no timing or solved-status selection. The exact list is `/home/sgusev/work/minlp-campaign/integer-energy/scip/affected.txt`, SHA256 `261659b5282109b9210a17d9ff0b79fd2995c5467c180ce7bc0acdcaae68f57c`. The full-set comparison also retains effects outside this small cohort.

## Historical a767 measurement and ON judgment

Every result, comparison and recommendation in this section belongs to old baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. None measures corrected-source head `4d82035e4b0309f36ff43c0d682108f0d792a3e4`. The historical feature run [40581615311](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40581615311) measured `9c08daddb3882bd4403ae370ff2480171a8a1e6b`, using full-set, 60-second, 48-worker pinned-CPU settings with the enabled option, no base options and no `fresh_base`. Stored old baseline [40077599340](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40077599340) was reused with identical base CSV fields. The earlier [baseline-only diagnostic 40555497107](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40555497107) supplies context, not a replacement baseline or new noise reference. Both historical roles remain USED in chronological order: diagnostic, then feature.

Root accepted the historical recommendation **ON**, agreeing with the numerical default after correctness and loss investigations. The six declared cases improved from four to six finished. Both new targets returned infeasible in 0.03 seconds at zero nodes, with materially different external classifications:

- `ball_mk4_10`: reference-supported infeasible.
- `ball_mk4_15`: externally **UNVERIFIED** infeasible, with no reference primal and finite reference dual 58.828859.

The latter's original 30-integer NL row was independently decoded as `q(x)<=-1`, where `q(x)=98*sum_i x_i*(x_i-1)+2*sum_matching(x_i-x_j)^2`. Every term is nonnegative on integers, so the row is contradictory. This source proof does not replace the missing external infeasibility reference or upgrade the UNVERIFIED benchmark class. The historical `ball_mk4_05` result also improved 0.72→0.03 seconds and 1795→0 nodes. No per-instance server activation message is inferred from the CSV.

All six historical cohort rows remain reported. Affected SGM ratios were 0.00889406 for all six and 0.175568 for common-finished cases. Full finished count increased 796→797, comprising 796 reference-supported solved outcomes plus one unverified outcome; full/common ratios were 0.994483/0.999778. These small-family results do not establish broad or combined-feature benefit.

Both recurring borderline proof losses remain in the historical accepted result:

| Instance | Old stored baseline seconds / nodes | Old feature class / seconds / nodes |
| --- | ---: | --- |
| `crudeoil_lee2_09` | 59.87 / 204 | limit / 60.07 / 119 |
| `crudeoil_lee3_05` | 59.77 / 413 | limit / 60.08 / 253 |

Their incumbents were unchanged and open upper bounds remained valid. The historical unchanged-source diagnostic reproduced both losses and the incidental borderline packing gain while both new targets remained limited in that diagnostic. Every outside-cohort feature class matched the control. This supplies a bounded baseline-level explanation between executions, without identifying a unique runtime cause or quantifying marginal dispatch/copied-instance cost. Main Lee capture is excluded by original-row caps; copied activity remains uncertain. Packing receives no clear feature-gain credit.

Historical limited-solve quality retained accepted adverse outcomes: three worse incumbents (`nuclearvb`, which lost its report, `slay10h` and `toroidal3g7_6666`) and 78 weaker bounds. Slightly better final/dual mean gaps did not erase the worse primal mean or lower incumbent availability. Their causes remained unknown; no uniform quality or algebraic bound-strengthening claim was made.

All 3218 historical raw classifications and process records reconciled, with unchanged semantic records for five inherited wrong cases and seven errors, no new anomaly, and no all-class actual-wall slowdown above both 2× and five seconds. That audit belongs to the old source and execution profile. The [campaign report](https://github.com/sergey-gusev94/minlp-bench/pull/1) retains its cohort, losses, proof/reference distinctions and limits.

## Corrected-source disposition remains pending

The corrected-source performance result and recommendation are **PENDING**. Source and local-qualification approval do not transfer the historical ON judgment. Benchmark comparison, baseline tag/freeze and server dispatch follow their separate recorded protocol gates. The switch remains disabled by default and the PR remains unmerged. No additive feature result, unique timing cause or zero marginal overhead is claimed.
