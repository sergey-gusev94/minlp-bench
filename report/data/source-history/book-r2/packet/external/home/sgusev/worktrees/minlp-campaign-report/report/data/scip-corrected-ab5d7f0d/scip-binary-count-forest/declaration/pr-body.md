Dense binary quadratic objectives can have a small interaction-type forest even when their variable frontier is wide. This default-off exact presolver minimizes the objective on the full binary cube by count-forest dynamic programming, then fixes one optimum only if the reconstructed point satisfies the complete original/current model. The continuous objective carrier remains with ordinary SCIP.

Within a type, sorting individual unary costs gives the minimum unary prefix for each selected count. Uniform within-type and between-type pair coefficients depend only on those counts. For a forest quotient, a leaf message minimizes the type's prefix and within-type cost, its interaction with the parent's count and all child messages. Forest induction proves the global cube minimum; traceback gives an attaining assignment. Ordinary interaction forests are also supported. Original row restrictions can invalidate this relaxed optimizer, in which case the producer refuses rather than claiming infeasibility or fixing a partial candidate.

The source admits 1–128 explicit binary/integer [0,1] coordinates, one free continuous carrier and at most 24 supported original rows. Type compression is limited to eight types with a forest quotient. Complete source/current ownership, domains, metadata and point validation are mandatory. A bounded binary64 replay visits every raw original/live operand, including zero-weighted and canceled children, and checks finite arithmetic, raw row feasibility and the rounded full witness without expression or feasibility callbacks. The exact count theorem and numerical-witness admission are separate checks; a canceled child absent from the polynomial must still be numerically valid.

AB5 performance and recommendation are **PENDING**. Local qualification supplies selected correctness/activation evidence and no representative timing claim.

The AB5 feature head is `b2f13cdfa5f47a6656823b17965effc309f2e13c` on local branch `epoch/ab5/binary-count-forest`, prepared for the published ref `feat/binary-count-forest`. The baseline is `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf` and this PR targets `baseline/corrected-20261028` at that exact source. The complete feature/test patch is byte-identical to the published820 package `18f5263e0be891658cc2cac3b697e9a02c6416cd`; that package was never server-measured. The switch defaults to `FALSE`; the sole enabled candidate option is:

```text
presolving/binarycountforest/enabled=TRUE
```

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

**Historical a767 measurement and judgment.** The following evidence belongs to baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b` and old feature head `2cf0392d952bf755dcb2b094d632c8e49599138f`. Its OFF recommendation remains historical. The AB5 result is pending and requires its own declared comparison; none of these old measurements is a result for AB5. The intervening820 feature package was never server-measured.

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

AB5 performance and recommendation remain **PENDING**. The earlier820 feature package also has no server result. The source remains default-off and this PR stays open and unmerged. Publication of this qualified head does not transfer the old a767 OFF judgment or itself authorize a baseline promotion or a benchmark.

