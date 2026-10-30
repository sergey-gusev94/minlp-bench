Dense binary quadratic objectives can have a small interaction-type forest even when their variable frontier is wide. This default-off exact presolver minimizes the objective on the full binary cube by count-forest dynamic programming, then fixes one optimum only if the reconstructed point satisfies the complete original/current model. The continuous objective carrier remains with ordinary SCIP.

The current corrected-AB5 recommendation is **OFF**, agreeing with the numerical default; there is **no override**. The four declared cases show no completion, rounded-time or node gain. Full finishes fall **798→796**, the full timing ratio is **1.0159419123416271** and paired-limit quality worsens. Both actual borderline proof losses, all three elapsed costs, 314 adverse quality cases and the current new watchdog risk remain in the result. The exact method remains valid within its reviewed scope. The source default stays `FALSE`, and PR #17 remains open and unmerged.

Within a type, sorting individual unary costs gives the minimum unary prefix for each selected count. Uniform within-type and between-type pair coefficients depend only on those counts. For a forest quotient, a leaf message minimizes the type's prefix and within-type cost, its interaction with the parent's count and all child messages. Forest induction proves the global cube minimum; traceback gives an attaining assignment. Ordinary interaction forests are also supported. Original row restrictions can invalidate this relaxed optimizer, in which case the producer refuses rather than claiming infeasibility or fixing a partial candidate.

The source admits 1–128 explicit binary/integer [0,1] coordinates, one free continuous carrier and at most 24 supported original rows. Type compression is limited to eight types with a forest quotient. Complete source/current ownership, domains, metadata and point validation are mandatory. A bounded binary64 replay visits every raw original/live operand, including zero-weighted and canceled children, and checks finite arithmetic, raw row feasibility and the rounded full witness without expression or feasibility callbacks. The exact count theorem and numerical-witness admission are separate checks; a canceled child absent from the polynomial must still be numerically valid.

The measured feature head is `b2f13cdfa5f47a6656823b17965effc309f2e13c` on published ref `feat/binary-count-forest`, qualified locally on `epoch/ab5/binary-count-forest`. The baseline is `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf` and the PR targets `baseline/corrected-20261028` at that exact source. The complete feature/test patch is byte-identical to the published820 package `18f5263e0be891658cc2cac3b697e9a02c6416cd`; that feature package was never server-measured. The sole enabled candidate option is `presolving/binarycountforest/enabled=TRUE`; BASE options are empty.

The unchanged declared cohort is `st_miqp1`, `st_test1`, `st_test5`, `st_test6`. It was selected from source structure before witness/outcome/timing checks; numerical, DP and current-model refusals remain in the set. Qualification activation of `st_test1` does not make all four rows activations. The preserved declaration is `/home/sgusev/work/minlp-campaign/binary-count-forest/scip/affected.txt` (SHA256 `b35372c757ae50a7308f0476665337f01158dc722c9570c0ad66c8adf23c4753`).

**Fresh AB5 qualification.** At exact `b2f13cdfa5f47a6656823b17965effc309f2e13c`, each Release/Debug mode passes 22 committed groups plus one focused retained-domain-marker group. Actual native qualification is **Release only**: `clique32`, `clique64` and `st_test1` activate and finish at zero nodes with objective/bound −34, −119 and the ordinary carrier value near −1e−9. The last value is not an exact mathematical objective improvement or a scalar bound installed by this producer.

Five OFF groups (`nvs03`, `nvs15`, `nvs18`, `st_miqp1`, `st_test1`) each contain two AB5 baseline and two feature-off Release observations. The enable parameter is omitted and uses its source-verified default `FALSE`; no explicit-FALSE setting is claimed. Status, objective, bound, nodes, all nine LP rows/every printed integer column and first/final root iteration summaries agree within each four-arm group. Three groups have nonzero LP work; two have zero LP work. The packet contains 23 native invocations: three enabled and twenty OFF. The committed witness validation and focused owning-parser/recognizer checks retain partial-function domains; the enabled native logs are not represented as a traced cancellation-marker refusal. Read-stage rejected stored candidates remain distinct from final original-best/original-problem feasibility warnings. The final review found no such final warning in this selected packet.

The immutable AB5 same-mode core, feature translation units, registration and truthful GitHash are bound by fresh build receipts. No820 core is relabeled. Settings and sidecars declare single-thread work; no independent operating-system environment capture is claimed. Exact input/binary/dependency/settings/log hashes remain in the qualification packet. These gates establish Release native parity and both-mode unit/focused tests, not full Debug native parity, current UBSan coverage, timing or a corpus-wide result.

Both fresh independent exact-head reviews PASS the unchanged proof's AB5 composition and actual local qualification:

- Fresh author qualification: `/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-ab5/C/final-ab5/binary-count-forest/qualification/qualification-receipt.json` (SHA256 `d283b8c600ee9ddd26c5c794d5dd974234c0f01c7772bfb27cfdd841061424e8`).
- Fresh exact-head GPT `gpt-6.1-sol` review: `/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-review-sol-ab5/binary-count-forest/receipt.json` (SHA256 `dee822b6ab25ca5f10f6d1ba19df4a8bc9d21fd0e00092a0fda3d2d400f11d33`).
- Fresh exact-head independent review: `/home/sgusev/work/minlp-campaign/baseline-transition-20261028/review-independent/feature-rebase-ab5/binary-count-forest/receipt.json` (SHA256 `f31e649484d0cdc44e47c4e9e583ef0651a16d5dc6716c4488cfb3c513a0aaaa`).

The final release index is `/home/sgusev/work/minlp-campaign/baseline-transition-20261028/rebase-plan-ab5/final-reviewed-local-release-index-ab5d7f0d.json` (SHA256 `2a5fde3c5380df6c8ae75ef84c7cf0a5c9d51936659ff0d4d37a1891e0bd885c`).

The AB5 core retains three documented inherited numerical LP ERROR outcomes and one normal time limit. Their cause remains unresolved; these selected feature qualifications do not turn those outcomes into PASS or establish identical internal LP data, global bug freedom or repaired backend behavior. The documented clock-assertion history and corrected-core custom-plugin limits also remain. The public checked-status/lock-lifecycle API defects remain unfixed: the bounded investigation established no current campaign trigger or Release wrong answer, but did not prove those paths unreachable in every solve. Local qualification does not establish corpus-wide correctness, comprehensive callback coverage, a speedup or a default recommendation.

## Current corrected-source measurement

The completed [current feature run 40823035585](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40823035585) used harness `255831890a6a446257916e8f9e2df039976a9456`, the full 1,609 instances, 60 seconds, 24 workers, automatic placement (`cpus:null`), 16,000 MB, recipe `ec76801e5129` and no fresh BASE. All 1,609 BASE raw objects, original raw lines and 16,090 CSV/reference fields match the accepted [AB5 self-comparison 40779254550](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40779254550) own BASE exactly. Its freeze receipt `aefbdd9f…`, ledger row 44, acknowledgement `cf7d1adb…` and annotated baseline tag object `b0175d15e49f19ee8fde6ecb7bcd66b28cd6edfb` bind the current source. This self supplies the sole current comparison BASE and corresponding four-case noise; old source scores, controls and noise are historical. Automatic placement is not evidence of observed core affinity, occupancy or isolation.

Official shifted means use rounded CSV wall times, charge unfinished cases at 60 seconds and subtract the one-second shift from each geometric mean before taking ratios. Precise uncapped walls remain separate.

| Scope | Finishes, BASE → CAND | Shifted geometric means, seconds | Ratio | Common-finished ratio |
| --- | ---: | ---: | ---: | ---: |
| Full 1,609 | 798 → 796 | 13.039947504235 → 13.247829204287 | 1.015941912342 | 1.044220999946 over 796 |
| Original four | 4 → 4 | 0.030000000000 → 0.030000000000 | 1.000000000000 | 1.000000000000 over 4 |

The full ratio **1.0159419123416271 exceeds 1.01**; the original four-case ratio **1.0 does not reach 0.98**. Neither numerical timing branch passes, even when borderline flips are separated from clear flips. Actual finish net is −2, with no clear gain or clear loss and two actual borderline losses. No override is proposed. Full classes are 798→796 solved, 800→802 limited, zero unverified in both arms, four reference-classified wrong results and seven errors in both arms.

All four original cases remain solved at **0.03 CSV seconds and zero nodes in both arms**. Original-four and common-four ratios are **1.0**, as are the corresponding four-case self and current-control ratios. Separate full-self/common-798 ratios **1.0002244773630575 / 1.000615502819398** do not replace this cohort calibration.

| Original case | CSV seconds, BASE → CAND | Nodes, BASE → CAND | Objective and bound, BASE → CAND |
| --- | ---: | ---: | ---: |
| `st_miqp1` | 0.03 → 0.03 | 0 → 0 | 281.0 / 281.0 → 281.0 / 281.0 |
| `st_test1` | 0.03 → 0.03 | 0 → 0 | 0.0 / 0.0 → -1e-09 / -1e-09 |
| `st_test5` | 0.03 → 0.03 | 0 → 0 | -110.0 / -110.0 → -110.0 / -110.0 |
| `st_test6` | 0.03 → 0.03 | 0 → 0 | 471.0 / 471.0 → 471.0 / 471.0 |

The `st_test1` difference is explicit: its strict mathematical Boolean-cube minimum is zero, while ordinary native objective/carrier processing reports objective and bound **0→−1e−9** after binary-only fixing. Recorded native/reference tolerances accept this finite difference. It is **not an exact mathematical objective gain**, an installed scalar bound from this producer or a current wrong-answer claim. The continuous carrier stays with ordinary SCIP and need not round-trip exactly to its rational proof value. The other three reported objective/bound tuples match BASE. These four rows are therefore not literally numerically identical; their identical rounded times and zero nodes supply no measured target speed or search gain. Cohort membership is not four activations or evidence of zero outside capture/copy cost.

Both actual proof losses are outside the four and borderline because their BASE proofs finish after 55 seconds:

| Borderline proof loss | Precise wall seconds, BASE → CAND | Nodes, BASE → CAND | Unchanged incumbent | Candidate open bound |
| --- | ---: | ---: | ---: | ---: |
| `blend480`, maximization | 58.991453619907 → 60.049408423947 | 7,357 → 6,427 | 9.2266004024255 | upper 9.75136365066961 |
| `fo8`, minimization | 58.482892645057 → 60.096477275947 | 65,082 → 58,745 | 22.3818959431557 | lower 19.5376935168833 |

Both CAND processes return normally limited. The losses remain in full counts, timing and explanation; their individual causes and feature contribution remain unknown.

Completed [unchanged-AB5 control1 40817702688](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40817702688) also loses these two proof **classes**, with different progress: `blend480` has 6,766 nodes and upper bound 9.64136620021135, while `fo8` has 60,352 nodes and lower bound 19.8549499776868. Its full/common-796 ratios are **1.0137072547810155 / 1.0379713986314822**. This is descriptive temporal context, not scalar, node, process or timing equality, a unique source/hardware/load cause, zero overhead, marginal feature cost, replacement noise or an automatic loss/risk waiver.

Cached BASE counts once: the accepted self has two actual fresh arms, and control1 adds one fresh baseline CAND observation. The feature CAND is not another baseline replicate. No second-control outcome, statistical independence, confidence interval, variation distribution or historical rescore is assumed.

Every one of the 1,609 uncapped raw wall pairs was checked, without class or cohort exemption. All three elapsed costs above five seconds remain, all outside the four:

| Instance | Actual wall seconds, BASE → CAND | Added seconds | Unchanged nodes |
| --- | ---: | ---: | ---: |
| `kriging_peaks-full050` | 44.829637683 → 52.197078324 | 7.367440641 | 3,661 |
| `truck` | 99.254649077 → 105.122051413 | 5.867402336 | 0 |
| `pedigree_ex485` | 53.433378971 → 59.164937946 | 5.731558975 | 1,205 |

Kriging and pedigree remain solved; truck remains limited. None satisfies both strict severe conditions, more than 2× BASE and more than five added seconds. Their causes and marginal integration cost remain unknown. The 60-second score charge does not erase actual overruns.

All **800 paired limits**, including **757 finite saved references**, remain in the audit. **34 incumbents worsen and 296 bounds weaken: 314 distinct adverse cases after 16 overlaps, all outside the original four and none inside.** Incumbents remain **633→633**; there is no incumbent or finite-bound availability change and no better incumbent. Full and outside paired-limit means are the same view:

| Paired-limit mean | BASE | CAND |
| --- | ---: | ---: |
| Final gap | 0.646783187144 | 0.650611255353 |
| Primal-reference distance | 0.326066380144 | 0.328224425475 |
| Dual-reference distance | 0.510594467222 | 0.513667419844 |

All three means worsen. The four solved cohort cases contribute **no paired limits**, so their gap means are **N/A**. The sole improved bound is the outside minimization case `polygon100`, lower bound **−42.8970465295387→−42.8705848271764**, with unchanged incumbent **−0.751840293552297** and one node in both arms. Its final gap improves **0.982473378603476→0.9824625603643342**; this is retained without a feature-cause or completion claim. Every adverse value, sense, saved reference, finite/missing flag, raw line, wall, node and process remains in the complete tables. Completion losses are separate from these paired-limit means.

`acopf_caseactivsg25k_qcqp` has a **genuinely new watchdog kill**, absent from both accepted self kill sets. BASE returns normally limited after **118.159456667025 seconds**, solver time 115.31 and zero nodes, with no objective/bound. CAND is killed after **120.133848476922 seconds** (return code −9), with no parsed final tuple. The +1.974391810-second increase is below five seconds, but the new process/final-field risk remains adverse. It is not inherited or waived by another run or a control occurrence; cause and feature contribution remain unknown.

The stored candidate with linear violation **0.0361582299280353** is rejected **before** four fast presolve rounds and the **21.6-second** symmetry-start marker. It is not a final accepted point or forest certificate. Missing normal full stdout prevents claiming this warning never appeared earlier. Other-case recovery cannot offset this risk.

Initial mechanical screen **`2a6fdd11…` remains UNRESOLVED**, unchanged. Own current author disposition **`0e2d4cfd…`** and independent disposition **`06ffb63a…`**, followed by author raw DATA **`c524e423…`**, independent raw DATA **`04abcb4e…`** and numerical DATA **`03f86c31…`**, settle recorded parser/class/process/provenance consistency only. They do not overwrite the initial screen, waive the new kill, identify its cause, establish global source safety or replay final original points. Both arms retain the same four reference-classified wrong results and seven errors, individually matched to accepted self nonclock tuples/signatures. The result establishes no new saved correctness/parser/provenance contradiction; it does not establish global bug freedom.

The four retained reference-classified wrong results are `emfl050_5_5`, `ex7_3_5`, `hybriddynamic_fixedcc` and `hybriddynamic_varcc`; reference, tolerance and solution responsibility remain unresolved. The seven retained errors are unsupported `tanh` readers in `ann_compressor_tanh`, `ann_cumene_tanh`, `ann_fermentation_tanh`, `ann_peaks_tanh`, unsupported vararg in `fuzzy`, and numerical LP errors in `batchs201210m` and `wastewater12m2`. Final independent DATA checks cover all 3,218 classifications, saved native-parser scalars, references and process records. Accepted finite DATA is not fresh original-point verification or repair of those known limitations.

The bounded whole-source investigation and independent static peer read the **728-line producer and 12-line header**, its own current/original reviews and all current outcomes. They found no concrete new correctness defect or evidence-supported substantial revision. Exact dyadic denominator clearing and the Boolean identity `x²=x` preserve the whole cube objective. Proposed interaction types are accepted only after the full within/between-type pair identity is verified, including absent edges. Sorting unary coefficients gives the cheapest prefix for each count; parent-count conditioning separates forest branches, so exact messages, root minima and traceback give the global cube optimum. Independent objective replay verifies the attainer. Ordinary interaction forests use singleton types; compressed interaction forests use at most eight types.

The cube optimum relaxes original rows. Only a complete original/current attainer with the feature's own ownership, domain, metadata, objective-order and raw row checks can support fixing. Complete **original AND current**, exact and rounded **RAW all-operand replay without expression or feasibility callbacks** precedes **binary-only fixing**. Zero-weighted, canceled and power-zero children remain checked; finite intermediate arithmetic and rounded full-point bounds/rows must pass. The continuous carrier stays native; the producer submits no separate incumbent or scalar objective bound. No imported `SCIPcheckSol`, main-only, public-depth or another feature's copy policy is asserted.

Own source limits are at most **128 explicit binary/integer [0,1] coordinates plus one free ordinary original continuous carrier**, at most **24 original/live rows**, **262,144 charged operations**, **4,096-bit accepted arithmetic**, **8,400 polynomial terms** and **depth 64**. Round-zero, strong-dual, static explicit-row/domain and objective-order guards remain. Original size caps precede source capture; no all-original large map is built. Stop polling is cooperative, not preemptive total-wall or marginal-cost protection. Main-instance exclusions do not establish copied-instance inactivity, and actual first-refusal, runtime admission, copy activity and material registration/capture costs remain unmeasured.

Historical source witnesses show that the other three cases have unique unconstrained cube minimizers violating original rows; these are not a fresh AB5 activity census. A safe tie, cap or witness-guard change cannot repair that relaxed winner. Constrained optimization would be a different method. The locally supported `st_test1` already has a zero-node baseline.

One independently checked bounded work observation is routed separately to the campaign owner: **`SCIPgetNOrigContVars(scip)==0`** rules out the original `CONTINUOUS` variable with `impltypeNONE` required as this wrapper's free objective carrier, yet carrier absence is currently rejected after exact row capture. A constant-time refusal could skip that provably unproductive bounded capture without changing admissions.

The separate bounded materiality check is **complete**, with independent static review. It examined only **49 previously retained census names**. All **12** metadata zero-continuous/linear-objective cases have literal original bounds outside [0,1], so existing guards require refusal before whole-row capture. This is a static implication, not a measured callback or first-refusal trace. Nonlinear-objective examples gain a reader-created carrier. Bundled MP parsing may ignore literal zero objective parts, so catalogue `ncontvars` is not an official SCIP API counter proof. This bounded evidence establishes no eligible saved case or supported substantial campaign benefit from the shortcut; it is not a whole-1,609 census or global absence claim.

This shortcut remains **unimplemented and unmeasured**. Matched current/copy incidence, avoided work, elapsed capture cost and material benefit remain unestablished under the existing 129-original-variable/24-row/operation caps; those caps do not prove negligible wall cost or zero overhead. It does not repair the unique-invalid cube optimizers or explain native carrier tolerance, the new watchdog, elapsed deficits or quality changes. The completed disposition supports no source revision, variant, new probe or extra run from the available evidence. It leaves the accepted current OFF judgment and all saved source, DATA and historical evidence unchanged, and creates no result or queue gate. It does not claim that no future improvement is possible. Any separately justified future implementation needs its own normal exact-head reviews, qualification and comparison; it cannot be reported as measured b2f behavior.

## Historical evidence only

**Historical a767 measurement and judgment.** The following evidence belongs to baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b` and old feature head `2cf0392d952bf755dcb2b094d632c8e49599138f`. Its OFF recommendation remains historical. None of these old measurements supplies the current AB5 result. The intervening820 feature package was never server-measured.

The earlier unmeasured c890 source was held for a numerical-witness admission gap; its ordinary reproducer did not demonstrate a wrong optimum or status. That source and failed controls remain preserved separately from the completed 2cf0392d measurement.

The historical recommendation was **OFF**, agreeing with the numerical default. Used runs in chronological order are [baseline control 40555497107](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40555497107) and [first feature run 40596222927](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40596222927). The control supplies context, not another forest measurement or a replacement baseline/noise reference. Historical head `2cf0392d952bf755dcb2b094d632c8e49599138f` was measured on the full set for 60 seconds with 48 workers, `base=baseline`, `cand_opts=presolving/binarycountforest/enabled=TRUE`, all other defaults, no base options and no `fresh_base`. Stored baseline 40077599340 was reused unchanged.

All four declared cases already finish at 0.03 CSV seconds and zero nodes in both arms. There is no demonstrated target speed or completion gain; full/common-finished SGM ratios 1.000551/1.001491 are neutral/slightly slower. A borderline packing gain balances this recurring borderline proof loss in full counts:

| Instance | Baseline seconds / nodes | Feature class / seconds / nodes |
| --- | ---: | --- |
| `crudeoil_lee2_09` | 59.87 / 204 | limit / 60.06 / 145 |

Their final objective/bound/node tuples are independently reproduced by the unchanged-baseline control and receive no clear feature credit. This bounded explanation does not establish a unique timing cause or zero cost. All 3218 raw records reconcile, with no new wrong/error/process anomaly or strict actual-wall slowdown above both 2x and 5 seconds.

Paired-limit quality retains five worse incumbents and 100 weaker bounds, with 104 distinct adverse cases in their union. Three incumbent reports disappear and are not reproduced by the control; they are not explained away by that baseline context. Final and incumbent/reference mean gaps worsen while bound/reference mean gap improves slightly. With no measured target gain, these mixed outcomes supply no ON override.

The other three source cases have unique unconstrained cube optima violating original rows. No safe tie, cap, ownership or witness-guard correction repairs that witness; constrained optimization would be a different method. Locally supported `st_test1` already has a zero-node baseline. Its exact source cube optimum is zero, while ordinary native objective/bound changes 0→−1e−9 within existing tolerance after binary-only fixing. That is not an exact mathematical objective gain or an installed scalar bound from this producer.

The [campaign report](https://github.com/sergey-gusev94/minlp-bench/pull/1) retains the valid exact method, all four rows, raw losses, adverse quality and source limits. No source variant, new probe, repeated qualification or extra run is justified. Earlier held c890 never ran. Keep this PR open and **unmerged**, with the switch disabled by default; tags/caches/noise reference were unchanged by that historical decision and combined-feature performance is unmeasured.

The current **OFF** judgment applies only to exact `b2f13cdfa5f47a6656823b17965effc309f2e13c` in run40823035585 against AB5. Earlier OFF advice, held-source evidence, source packages, bodies, canonical decisions and raw measurements remain immutable history. No old score/noise/control is promoted or silently rescored. The intervening820 feature package was never server-measured; rejected820 core comparison40742083242 and old-to-AB5 core comparison40771432260 remain separate transition provenance.

The [campaign report PR](https://github.com/sergey-gusev94/minlp-bench/pull/1) retains the exact method, all four declared rows, both actual losses, all elapsed costs, all adverse quality and the new process uncertainty. The switch stays **`FALSE`** and PR #17 stays **open and unmerged**. This body changes no source, tests, qualification, default, cohort, old history, baseline/noise, ready/registry or queue state; unrelated qualified work does not wait for this publication.
