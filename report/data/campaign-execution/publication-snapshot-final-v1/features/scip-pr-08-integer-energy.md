Some infeasible integer quadratics have feasible continuous relaxations and can require substantial search. This adds a default-off presolver that decomposes cross terms into nonnegative signed graph squares, exactly minimizes the remaining univariate integer quadratics, and proves an impossible row when their lower bound exceeds its side by more than SCIP's feasibility tolerance.

Accepted AB5 recommendation: **ON**, agreeing with the protocol default **after** an explicit bounded same-source control explanation of both actual cutoff proof losses. The original six-case cohort gains one reference-supported infeasibility finish and one externally UNVERIFIED finish. Full finished count stays 798, verified solves fall by one, and full/common timing and all three paired-limit quality means worsen. These costs and the new watchdog risk remain accepted limitations. The switch stays `FALSE` by default and this PR stays open and unmerged.

The feature independently proves the contradiction in both the retained original row and its current transformed row. It rejects unsupported expressions, nonintegral variables, changed live semantics that invalidate the proof, and exhausted arithmetic or work budgets. Exact bounded dyadic arithmetic preserves source binary64 constants; no new dependency is required.

The current AB5 feature head is `2ff1489366dba2101fb92231215f1ba649f6e163`, prepared on local branch `epoch/ab5/integer-energy` for publication to `feat/integer-energy`. Its source baseline is `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf`. This PR targets `baseline/corrected-20261028` at that baseline, keeping the core fixes outside the feature diff. The complete feature/test patch is byte-identical to the published820 package `4d82035e4b0309f36ff43c0d682108f0d792a3e4`. That820 feature package was never server-measured. The current AB5 comparison and accepted ON recommendation are recorded below; all old a767 observations and the historical ON recommendation remain historical.

The parameter defaults to `FALSE`. The sole enabled candidate option is:

```text
presolving/integerenergy/enabled=TRUE
```

With the option off, the callback reads the switch and returns before inspecting the model. The feature publishes infeasibility only. It publishes no finite objective or bound, fixes no variables and submits no attaining point or incumbent.

For an admitted decomposition `Q(x)=c+sum_e w_e*l_e(x)^2+sum_i u_i(x_i)`, every graph-square weight `w_e` is nonnegative. Hence `Q(x)>=c+sum_i min{u_i(t): t is integral}`. The univariate minima and decomposition identity are computed exactly within the declared arithmetic/work limits. Declared bounds are relaxed for this lower bound; indefinite or nonconstant linear residuals refuse. If this lower bound exceeds the imposed row side by more than SCIP's feasibility tolerance, the row has no feasible integer point. The proof is derived independently from both original and current transformed expressions; a stale original row cannot supply cutoff authority for changed live semantics. Unsupported expressions and exhausted budgets cause refusal.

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

## Current AB5 measurement and recommendation

The [full-set feature run 40822143774](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40822143774) measured exact `2ff1489366dba2101fb92231215f1ba649f6e163` against AB5 `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf`. Inputs were `solver=scip`, `candidate=feat/integer-energy`, `base=baseline`, `set=full`, `time_limit=60`, `workers=24`, blank `cpus`, default 16000 MB, and solely `cand_opts=presolving/integerenergy/enabled=TRUE`. BASE options were empty and `fresh_base` was false. The measured harness was `255831890a6a446257916e8f9e2df039976a9456`, recipe `ec76801e5129`, host `dantzig.ecn.purdue.edu`. Explicit `cpus:null` and raw `cpu:null` request automatic placement; they do not establish observed affinity or core occupancy.

The actual comparison BASE and current noise come from accepted fresh AB5 [self-comparison 40779254550](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40779254550), frozen at ledger row 44. All 1,609 BASE raw objects and original lines, and all 16,090 BASE/reference CSV fields, match that own-BASE measurement. The actual freeze receipt is `promotion-self-ab5-v1/actual-self-freeze-receipt.json` (SHA256 `aefbdd9fcce2c06ed39822a27c10c8a14df4eb18c7e8f1e4a65a0e6584ba4e2f`). No old a767/820 BASE or noise is substituted. Source-transition run 40771432260 is provenance only.

| Current view | BASE → feature | Shifted-time ratio |
| --- | --- | ---: |
| Full 1,609 | 798 verified → 797 verified + 1 UNVERIFIED; 798 → 798 finished | 1.0074368765251687 |
| Common-finished 796 | Same finished set | 1.035858609156046 |
| Original six-case cohort | 4 → 6 finished | 0.008637876444908226 |
| Cohort common four | Same finished set | 0.14199180361010477 |

Ratios use official rounded CSV times and subtract the one-second shift from each geometric mean before division; unfinished cases receive the protocol's 60-second charge. Full SGM increases 13.039947504235268→13.136923983718948 seconds and common-finished SGM 2.1318369435888203→2.2082816513333916 seconds. Corresponding original-six AB5 self ratios are 0.99790749124498 and 0.9860338545668345. The full-set and common-finished results are slower; the cohort result is not a broad or combined-feature speed claim.

All six original declared rows remain:

| Instance | BASE class / time s / nodes | Feature class / time s / nodes |
| --- | --- | --- |
| `ball_mk3_10` | solved infeasible / 0.03 / 0 | solved infeasible / 0.03 / 0 |
| `ball_mk3_20` | solved infeasible / 0.03 / 1 | solved infeasible / 0.03 / 0 |
| `ball_mk3_30` | solved infeasible / 0.03 / 1 | solved infeasible / 0.03 / 0 |
| `ball_mk4_05` | solved infeasible / 0.97 / 3567 | solved infeasible / 0.03 / 0 |
| `ball_mk4_10` | limit / 60.31 / 75395 | solved infeasible / 0.03 / 0 |
| `ball_mk4_15` | limit / 60.15 / 12388 | UNVERIFIED infeasible / 0.03 / 0 |

`ball_mk4_10` is reference-supported infeasible. `ball_mk4_15` remains externally **UNVERIFIED**: its pinned reference has no primal value and finite dual 58.828859. The existing original-row integer contradiction proof is separate mathematical context and does not upgrade its benchmark class. These are two new finished answers but only **one new verified answer**. All six feature outcomes have zero nodes; no server per-callback activation telemetry, finite bound, attainer or fixing is inferred from those scalar records.

### Both actual proof losses and the bounded control explanation

Both outside-cohort proof losses remain in the result. They are borderline because BASE proves each after 55 seconds. Each feature retains the incumbent with an open proof bound:

| Instance / sense | BASE wall s / nodes | Feature wall s / nodes | Shared incumbent | Feature proof bound | Control1 nodes / proof bound |
| --- | ---: | ---: | ---: | ---: | ---: |
| `blend480` / max | 58.991454 / 7357 | 60.049953 / 6878 | 9.2266004024255 | upper 9.62407521297179 | 6766 / upper 9.64136620021135 |
| `fo8` / min | 58.482893 / 65082 | 60.104982 / 60352 | 22.3818959431557 | lower 19.8549499776868 | 60352 / lower 19.8549499776868 |

Completed unchanged-source AB5 [supplementary control1 40817702688](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40817702688) independently loses both proofs. The frozen full join confirms that **all 1,603 outside-cohort feature classes match control1**. `fo8` also has the same recorded nodes and bound; `blend480` has different progress and bound. This is the accepted bounded baseline-level explanation adequate for the loss condition in this decision. It does not identify a unique cause, prove identical execution or zero feature overhead, measure marginal cost, or erase either proof loss.

Control1 keeps the cohort at four finishes, ratio 1.0053913558046104, and leaves both new target cases limited; its `ball_mk4_05` takes 1.02 seconds and 3567 nodes. Its full/common ratios are 1.0137072547810155/1.0379713986314822. This is descriptive unchanged-source context, not a replacement BASE, refreshed noise estimate or statistical independence/variation-distribution claim. The cached BASE is counted once. No second-control outcome is used or assumed.

After that explicit loss assessment, finished change zero, original-cohort ratio below 0.98 and full ratio within 1.01 satisfy the protocol's second default branch. The accepted ON recommendation agrees with that default; it is not a performance-threshold override. The slower common set and all adverse observations remain charged.

### Actual elapsed costs, quality and process risks

All 1,609 uncapped raw wall pairs were checked, regardless of class or cohort. None meets both strict severe conditions, candidate >2×BASE and increase >5 seconds. All three actual increases above five seconds remain material:

| Instance | BASE wall s | Feature wall s | Increase s | Recorded result |
| --- | ---: | ---: | ---: | --- |
| `pedigree_ex485` | 53.433379 | 59.245441 | 5.812062 | solved, same -21931.57 objective/bound and 1205 nodes |
| `telecomsp_nor_sun` | 100.301212 | 105.600861 | 5.299649 | both limited, zero nodes, no finite objective/bound |
| `truck` | 99.254649 | 104.276929 | 5.022280 | both limited, zero nodes, no finite objective/bound |

Their causes remain unknown. Passing the severe threshold does not establish zero cost.

The candidate has a **NEW `acopf_caseactivsg25k_qcqp` watchdog kill** relative to both accepted self kill sets. Normal fixed BASE ends limited at 118.159457 seconds with zero nodes and no incumbent/bound; this candidate is killed at 120.123112 seconds, `rc=-9`, without final parsed status, objective, bound or nodes. Its elapsed increase is below five seconds, but the new process risk and final-field availability loss are retained. The rejected startup candidate precedes presolving and symmetry and is not an accepted final incumbent or infeasibility certificate. Normal self stdout is incomplete, so a newly retained warning is not proof of a first-ever warning. A normal return on `acopf_caseactivsg70k_qcqp` does not offset the new 25k risk.

Initial mechanical screen `8e05138a27d2eda40bd378093ce65e677ba37424fcafbb66ab57c7d0c0aa07ed` remains **UNRESOLVED** and unchanged. Separate current-run author and independent process dispositions, followed by final recorded-DATA reviews, establish saved class/parser/process/provenance consistency only. They do not explain the new kill, waive it as inherited, certify original final points or establish global correctness. The four known WRONG flags and seven errors retain individual same-source tuple/signature checks; unchanged class counts alone provide no exemption. Process counts change from five to six watchdog kills, with the 70k recovery and new 25k case kept separately.

Among 798 paired limits (757 with saved feasible references), incumbent availability is 633→633 and finite-bound availability 738→738, with no paired scalar availability transition. There are **30 worse incumbents and 276 weaker bounds**, no better outcomes in either directional comparison, and 14 overlaps: **292 distinct adverse cases**, all outside the original six. All three full gap means worsen:

| Paired-limit mean | BASE | Feature |
| --- | ---: | ---: |
| Final gap | 0.6458979319738822 | 0.6491690964052319 |
| Primal-reference distance | 0.32606638014396383 | 0.3278934473841683 |
| Dual-reference distance | 0.5105944672215028 | 0.5136640991264217 |

Every adverse name, original sense, reference, scalar and raw anchor remains in `integer-energy/scip-corrected-ab5d7f0d/root-metrics-40822143774/root-adverse-quality-v1.md` (SHA256 `7e472a281424d83ab3ae724ea275ea3c7a1cdc08165ae941b3ff32fec5531ce4`) and the complete 798-row quality JSON (SHA256 `5b482f0b65229e12ab4a0b75bb4166c679983456b95e67f71595e24edeb1b5f7`). Control variation or cohort exclusion does not erase these deficits; saved-reference distances do not independently prove solution validity or identify their cause.

### Bounded implementation assessment and decision evidence

The exact-source assessment and independent static reader found no concrete new mathematical/publication defect or supported substantial speed revision. Capture admits at most 128 row variables, 4096 terms and depth 64 with 50000 shared charged-work units per callback; an enabled original model with more than 1024 rows returns before capture. These finite bounds are not a wall-time guarantee. The producer has no explicit stop/deadline polling, including at entry, and ordinary plugin copying includes this presolver.

The original large 25k, telecom and truck states exceed the entry row cap, while `blend480`, `fo8` and `pedigree_ex485` fit it. Main-state exclusion does not prove zero registration/dispatch/refusal cost or copied-state inactivity. No complete callback/copy trace attributes the losses, overruns or quality deficits to a mechanism. A broader algebra, different caps, stop/copy policy or tolerance change is not supported by this evidence. No source variant or extra experiment is justified by the bounded assessment.

The accepted packet is `campaign-adjudication/scip-integer-energy-scip-corrected-ab5d7f0d-40822143774/accepted-final-packet-v1.json` (SHA256 `d6a721bf89ebcbf60458d36afc374d99c557ccd1275483cc88264b80db30b694`), binding canonical decision `integer-energy/scip-corrected-ab5d7f0d/decision-delegated-final-40822143774-v1.json` (SHA256 `31cc33be301ca1b121ffbaec9a9020388c0e9e294b5b1b6115427d5b5303e469`), final narrative-v2 (SHA256 `f234316b0402dafb37aba2279f6fa4a3a76e440562574c44e62251daa90c7615`) and independent narrow judgment review (SHA256 `cd2938e62ebb1eb5f56a6b5e8ea147c36589829e0f547ddd77085f7b2b85f368`). Complete recorded-DATA and independent numerical reviews bind all 3218 records, BASE identity and all quality/cost/process dispositions. These are bounded evidence and recommendation roles, not a new infeasibility reference or global solver guarantee.

Used run roles are accepted AB5 self 40779254550 (comparison BASE and matching noise), unchanged-source control1 40817702688 (descriptive context), then exact feature 40822143774. Old source/proof/measurement/advice remain historical without rescoring. The [campaign report](https://github.com/sergey-gusev94/minlp-bench/pull/1) retains current and historical evidence. This PR remains **open and unmerged**, with the switch disabled by default. ON is a recommendation only; combined-feature performance and marginal copied-instance cost remain unmeasured.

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

Current AB5 recommendation remains **ON** under the bounded assessment above. The source, default `FALSE` and open, unmerged PR remain unchanged.
