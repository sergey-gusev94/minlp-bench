Some infeasible integer quadratics have feasible continuous relaxations and can require substantial search. This adds a default-off presolver that decomposes cross terms into nonnegative signed graph squares, exactly minimizes the remaining univariate integer quadratics, and proves an impossible row when their lower bound exceeds its side by more than SCIP's feasibility tolerance.

The feature independently proves the contradiction in both the retained original row and its current transformed row. It rejects unsupported expressions, nonintegral variables, changed live semantics that invalidate the proof, and exhausted arithmetic or work budgets. Exact bounded dyadic arithmetic preserves source binary64 constants; no new dependency is required.

The current AB5 feature head is `2ff1489366dba2101fb92231215f1ba649f6e163`, prepared on local branch `epoch/ab5/integer-energy` for publication to `feat/integer-energy`. Its source baseline is `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf`. This PR targets `baseline/corrected-20261028` at that baseline, keeping the core fixes outside the feature diff. The complete feature/test patch is byte-identical to the published820 package `4d82035e4b0309f36ff43c0d682108f0d792a3e4`. That820 package was never server-measured. AB5 performance and recommendation are **PENDING**; all old a767 observations and the historical ON recommendation below remain historical.

The parameter defaults to `FALSE`. The sole enabled candidate option is:

```text
presolving/integerenergy/enabled=TRUE
```

With the option off, the callback reads the switch and returns before inspecting the model. The feature publishes an infeasibility conclusion from an impossible row; it does not fix variables or submit an attaining incumbent.

For an admitted decomposition `Q(x)=c+sum_e w_e*l_e(x)^2+sum_i u_i(x_i)`, every graph-square weight `w_e` is nonnegative. Hence `Q(x)>=c+sum_i min{u_i(t): t is integral in the admitted bounds}`. The univariate minima and decomposition identity are computed exactly within the declared arithmetic/work limits. If this lower bound exceeds the imposed row side by more than SCIP's feasibility tolerance, the row has no feasible integer point. The proof is derived independently from both original and current transformed expressions; a stale original row cannot supply cutoff authority for changed live semantics. Unsupported expressions and exhausted budgets cause refusal.

## AB5 qualification and actual execution

Fresh exact-head Release and Debug builds use the AB5 same-mode immutable core snapshot. Registration, feature translation units, truthful GitHash and relevant tests are rebuilt; no820 core objects are relabeled. All feature and test files are unchanged from the preserved820 package. Earlier legal-stage fixture corrections remain part of that unchanged patch; they make no general public API repair claim.

At exact `2ff1489366dba2101fb92231215f1ba649f6e163`, **12 relevant groups pass in each mode**, including the focused retained-domain-marker check. All six declared NL targets activate in each native mode, report the graph-square contradiction certificate, and finish infeasible at zero nodes. Five OFF instances (`ball_mk3_10`, `ball_mk4_05`, `nvs01`, `nvs18`, `nvs23`) each have two AB5 baseline and two explicit-FALSE feature observations per mode. The ten four-arm groups agree on status, objective, bound, nodes, all nine LP rows/every printed integer column and first/final root iteration summaries. The full native packet contains 52 actual invocations: twelve enabled and forty OFF. Infeasible sentinels, normal node-limit controls and initial candidate rejections are preserved as those outcomes, not finite objectives or optimum proofs. The final review found no original-final feasibility warning in this selected native packet.

The focused owning-source controls preserve a genuine LOG−LOG domain marker, including its invalid-at-zero and valid-at-one evaluations, and otherwise-supported positive recognizer controls. They establish the recorded feature-consumer gate, without claiming a traced production parser branch. Native settings declare single-thread LP/solver work and nonbinding time limits; exact commands, source/object/dependency/binary identities and per-input settings/log hashes are retained in the author receipt. These checks make no local timing claim.

Both fresh independent exact-head reviews PASS the unchanged feature proof's composition with AB5 and this actual qualification. The author's original pending-review status is historical execution wording; the later final reviews and all20 release index record completed approvals.

- Fresh author qualification: `/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-ab5/A/integer-energy/qualification-receipt.json` (SHA256 `274fcf0f1203db399b5d90aee35fe6974389716c58b72be99740012c30921beb`).
- Fresh exact-head GPT `gpt-6.1-sol` review: `/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-review-sol-ab5/integer-energy/receipt.json` (SHA256 `631fd4b81cbd4cf2a6a6d163147ee54c2e0992834db8c00360c576f626d2c178`).
- Fresh exact-head independent review: `/home/sgusev/work/minlp-campaign/baseline-transition-20261028/review-independent/feature-rebase-ab5/integer-energy/receipt.json` (SHA256 `5b5fc3d29c0e1093be61695425d1161f15519259ba10db331d991b560bbf60c6`).

The final release index is `/home/sgusev/work/minlp-campaign/baseline-transition-20261028/rebase-plan-ab5/final-reviewed-local-release-index-ab5d7f0d.json` (SHA256 `2a5fde3c5380df6c8ae75ef84c7cf0a5c9d51936659ff0d4d37a1891e0bd885c`).

The AB5 core retains three documented inherited numerical LP ERROR outcomes and one normal time limit. Their cause remains unresolved; these selected feature qualifications do not turn those outcomes into PASS or establish identical internal LP data, global bug freedom or repaired backend behavior. The documented clock-assertion history and corrected-core custom-plugin limits also remain. The public checked-status/lock-lifecycle API defects remain unfixed: the bounded investigation established no current campaign trigger or Release wrong answer, but did not prove those paths unreachable in every solve. Local qualification does not establish corpus-wide correctness, comprehensive callback coverage, a speedup or a default recommendation.

## Unchanged prospective cohort

The six-name affected subset is `ball_mk3_10`, `ball_mk3_20`, `ball_mk3_30`, `ball_mk4_05`, `ball_mk4_10` and `ball_mk4_15`. Its source-structural definition uses positive weighted integer `t(t-1)` terms and nonnegative graph squares below a negative side, without timing or solved-status selection. The declaration remains `/home/sgusev/work/minlp-campaign/integer-energy/scip/affected.txt` (SHA256 `261659b5282109b9210a17d9ff0b79fd2995c5467c180ce7bc0acdcaae68f57c`). Current selected local activation is recorded separately from the unchanged declaration; full-set comparisons retain effects outside this cohort.

## Historical a767 measurement and ON judgment

Every result, comparison and recommendation in this section belongs to old baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. None measures the AB5 head or the earlier820 package. The historical feature run [40581615311](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40581615311) measured `9c08daddb3882bd4403ae370ff2480171a8a1e6b`, using full-set, 60-second, 48-worker pinned-CPU settings with the enabled option, no base options and no `fresh_base`. Stored old baseline [40077599340](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40077599340) was reused with identical base CSV fields. The earlier [baseline-only diagnostic 40555497107](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40555497107) supplies context, not a replacement baseline or new noise reference. Both historical roles remain USED in chronological order: diagnostic, then feature.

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

## AB5 disposition

AB5 performance and recommendation remain **PENDING**. The earlier820 feature package also has no server result. Fresh local correctness/activation approval does not transfer the old a767 ON recommendation. Any AB5 decision requires its own recorded comparison after the corrected-baseline protocol gates. The switch stays disabled by default and this PR stays open and unmerged. Combined-feature performance and marginal copied-instance cost remain unmeasured.

