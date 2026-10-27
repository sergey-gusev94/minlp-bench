# Native reflection decision: raw records and loss source scope

Run `40548556025`, candidate `881467871d671a92c080dd09b3836329cf4a0a43`, frozen baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. Reviewer `/root/numerical_summary`, 2026-10-27. This is a bounded read-only decision investigation, not a new source/numerical audit. No solver source, shared report, ready record, PR, parameter policy, test suite or server state was changed.

**Recommendation: retain the measurement and its five clear target gains; keep the final decision pending.** The raw data pass independent classification and add no wrong/error result. Both crude-oil losses are borderline proof-completion losses with unchanged incumbents, but their cause is not established. The reflection source excludes their main models from extraction/DP, while copied instances are not categorically excluded. Root will weigh the already separately assigned baseline-only diagnostic `40555497107`; this note does not inspect or infer its result, authorize another repeat, move the baseline, or refresh the noise reference.

All 3,218 raw records for 1,609 names were independently classified using local MINLPLib objective senses/reference bounds, without importing harness/report code. Status, objective, bound, node count, rounded wall time, reference and class agree with every CSV record. Every reused baseline CSV field matches frozen self run `40077599340`. The report-rule shifted-geometric-mean ratios from CSV times are full `0.9868378854527874`, common finished `0.9980440755452746` over 794 names, and declared six-name affected cohort `0.011900653218405877`. The artifact summary instead uses unrounded raw wall times; its full ratio `0.9869071685942633` is the corresponding convention, not a discrepancy.

| Classification | Reused base | Reflection |
| --- | ---: | ---: |
| Solved | 796 | 799 |
| Limit | 801 | 798 |
| Wrong | 5 | 5 |
| Error | 7 | 7 |

Five clear gains are all declared affected targets: `autocorr_bern25-19`, `autocorr_bern25-25`, `autocorr_bern30-23`, `autocorr_bern35-18`, and `autocorr_bern35-26`. Their candidate raw wall times are respectively 0.164608, 0.264755, 0.364846, 0.314920 and 1.316552 seconds; all report optimal at zero nodes with objective equal to bound. The affected cohort goes from one to six solved. The sixth member, `sporttournament08`, remains optimal at 24 and improves 0.36 to 0.11 CSV seconds (one to zero nodes). No gain lies near 55 seconds. No common-finished slowdown exceeds both 2× and 5 seconds.

The five wrong classifications are the same names in both arms, with identical raw statuses, objectives, bounds and nodes: `emfl050_5_5`, `ex7_3_5`, `hybriddynamic_fixedcc`, `hybriddynamic_varcc`, and `sepasequ_convent`. README.md records the inherited reference/tolerance qualifications for these cases. This data check finds no new candidate wrong classification; it does not relitigate those prior qualifications.

The seven inherited errors retain the same raw failure signatures: four `ann_*_tanh` reader failures, `fuzzy`’s unsupported vararg expression, and unresolved LP numerical trouble (`SCIP Error (-6)`) for `batchs201210m` and `wastewater12m2`. The five reader failures have return code 0 but no parsed status; the two LP errors have return code 255 and the same last objective/bound pairs and node/LP counts in both arms (688/2021 and 1616/8016). The same six names are hard-killed with return code -9 and remain limits, not errors. There is no new raw process anomaly. Per-name evidence is retained in `raw-classification-review.md/.json`.

The two observed losses are listed separately rather than subtracted from the clear target gains. Both finished baseline arms exceed the protocol’s 55-second borderline boundary. These are maximization models, so the unfinished candidate bounds below are upper bounds.

| Instance | Base raw wall / solver seconds | Candidate raw wall / solver seconds | Nodes base → candidate | Identical incumbent | Candidate upper bound / relative gap |
| --- | --- | --- | ---: | ---: | --- |
| `crudeoil_lee2_09` | 59.874130244 / 59.79 | 60.064566779 / 60.00 | 204 → 126 | 101.174566259022 | 102.800238963156 / 0.0158139001 |
| `crudeoil_lee3_05` | 59.774874570 / 59.69 | 60.062733553 / 60.00 | 413 → 385 | 85.4489133394566 | 85.5618875 / 0.00132037948 |

Both candidate processes return code 0, `killed=false`, and time-limit status. The observed change is incomplete proof at the time limit, not a worsened incumbent. Candidate raw walls exceed the reused baseline by about 0.190 and 0.288 seconds, but that alone cannot explain the 78- and 28-node differences or identify where time/search changed. In particular, there is no basis to convert the small wall difference directly into measured reflection overhead.

For context only, `native-repeated-flips-context.md/.json` records the same two crude-oil proof losses under four other feature heads against the same old stored baseline. Several candidates share the crude-oil2 upper bound; crude-oil3 partial bounds/nodes vary. Those runs are different candidate programs sharing one reused baseline, not independent noise measurements or proof of a common mechanism. Reflection supplies no packing gain: `p_ball_30b_5p_3d_m` remains a limit in both arms, with identical incumbent 8.218287544216 and lower bound 0; nodes change 11124 to 11331 and raw walls 60.043149296 to 60.061654595. Earlier packing gains must not be carried into this run’s totals.

The exact reflection producer SHA-256 is `bac648adb48c42bdbe5c7752da8a631ab9a5b97916c67aa2fc5c98518907f38c`, computed from the pinned Git object. Its first `capture` gate (`src/scip/presol_reflectionrescue.cpp:224–227`) requires 26–37 original variables, equal current/original counts, one original and current row, and no fixed owners. The unchanged local original NL headers give:

| Loss model | NL variables | NL rows | Binary / continuous columns |
| --- | ---: | ---: | --- |
| `crudeoil_lee2_09` | 2079 | 4827 | 126 / 1953 |
| `crudeoil_lee3_05` | 1280 | 2786 | 70 / 1210 |

These original dimensions exceed the gate independently of later transformed presolve reductions. The main problems therefore cannot reach reflection polynomial extraction, reflection search, DP allocation, point submission, or carrier-bound tightening. This is an exact source exclusion of the main model’s substantive optional work. The enabled callback still enters, starts its optional clock, evaluates the count gate, and handles refusal (`321–333`, `368–371`); no measured zero-overhead claim follows.

**Reflection is not the Boolean main-only deployment.** Its data contains only the enable flag; its copy callback reincludes the plugin (`315–318`), and it has no private copied-instance marker or `SCIPgetSubscipDepth` exclusion. Standard SCIP copying first copies plugins and then parameter values (`scip_copy.c:2688`, `2726`; `paramset.c:4359–4382`), so the copied enable flag is not guaranteed to stay at its default false. A copied instance would still have to satisfy all reflection capture and arithmetic/resource checks. The artifact has scalar result records and retained error tails, but no per-instance reflection call/refusal or copied-instance telemetry. It establishes neither a copied admission nor absence of copied attempts on these two runs. Original-size exclusion must not be promoted to global feature absence, identical search, or a causal explanation of the losses.

The declared target gains are large and consistent with the measured method’s purpose. They should remain separate evidence in the final decision. The two borderline losses remain visible and causally unresolved in the present evidence, so the recommendation here is to keep that decision pending. The authorized baseline-only diagnostic is the next isolation evidence already assigned, not an assumed explanation. Do not infer a diagnostic outcome, rebaseline, supersede this feature measurement, merge, or flip a default from this note.

The companion `decision-loss-source-review.json` binds the exact producer and unchanged copy core, both original NL files, retained context, protocol/README, and the independent raw-review note/script/receipt. All source claims here come from read-only inspection of the exact candidate; the generic copy core has no delta from its frozen baseline. No new solver execution was used. Stop this investigation here.
