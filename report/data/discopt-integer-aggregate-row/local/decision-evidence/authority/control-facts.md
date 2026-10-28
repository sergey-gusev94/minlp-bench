# Discopt baseline control 1: original measurement 40644002760

The fresh baseline finishes one more instance than the cached baseline: 609→610, including the same one unverified case. Its only gained finish is MAXCSP, outside the original 848-member exposure screen. That case also finished in the earlier aggregate-feature run with the same reported objective, bound and node count. Ortez and util, the two borderline aggregate gains, remain limited in this baseline control. These observations are descriptive context; they do not identify a cause or establish a feature effect.

All 3218 classifications match the recorded checker and every CSV class. No wrong result, error or lost finish appears. Every one of the 1609 precise raw wall pairs was checked, including limits and hard kills; none exceeds both twice BASE and a five-second increase. All quality losses and elapsed costs remain recorded below and in the complete machine data. This audit makes no feature ON/OFF, control-gate or hold-release decision.

## Measurement, recovery and immutable roles

Both arms use Discopt baseline `8740242d1688072bd9b444cc106a5b2370ccad86`, with empty options. Actual run metadata records harness `255831890a6a446257916e8f9e2df039976a9456`, the full 1609-instance set, 60 seconds, 24 workers, automatic placement (`cpus:null`) and 16000 MB. Every raw record explicitly contains `cpu:null`; this does not identify actual physical CPU placement. Results recipe is `ef1da1dff85c`.

Original workflow `40644002760` completed the benchmark step successfully and failed during artifact upload. Administrative recovery workflow `40655812264` copied, hashed and uploaded the existing original files; it added zero measurements and consumed no extra control slot. The original workflow failure remains in history. Recovery is not a benchmark rerun or a replacement measurement.

The preserved original four files are `/home/sgusev/worktrees/minlp-campaign-report/report/data/discopt-baseline-control-1/40644002760/{summary.json,instances.csv,report.md,run.json}`. Raw records are at `/home/sgusev/work/minlp-campaign/downloads/40644002760/recovered-by-40655812264/original/results.jsonl`, SHA-256 `8c394d4852e37fa7942b6e7e81827845a40dd40289c5bcf228dce0d6d3a9d5ab`. Original run metadata SHA-256 is `f8584f450348d6a7838c2dab6d26443b7703d7806c8706096add178d92781c97`. All five hashes match the preservation receipt `c7872416d79cb3d7f9a716393ea7d280004e6f5e0ef348b0dd67f2fcd986c31a`; transport receipt `8aeb723b6c170d7b24878abff24384cd3ea1c269dd6477f153f71a97dc438314` records independent artifact/log byte equality. This audit rechecks preserved bytes, rather than repeating the remote transport.

The approved runtime root receipt is `97aea8d9c658b074edc486dc8c37919fdb44d70152a756fdfc8ed55abb172a39`, with root review `011fb550ae597f71a4ebf1c3c28553c563c0d42040120282291308eca098d142` and peer review `3fa453a777139e42013c56de5a42fe30369aac867b0db1b15d6d03b0fc3cc5cf`. Metadata archives preserve these separate approval, dispatch, completion and recovery roles. The approval contains `approved:true` and the parent explicitly authorized its exact hash before dispatch; its stale proposal-state template text remains preserved, not silently rewritten. This is the rescheduled first Discopt slot among the four user-requested controls. It is not the old cross-solver paired window1 release procedure. Global and remaining-slot holds are unchanged.

The exact cached BASE is the BASE arm of frontier run `40616068911`, originally measured with the same profile and empty options, with no reuse at that origin. All 1609 BASE raw objects and every BASE CSV/reference field match the origin exactly; the same BASE fields also match the frozen aggregate dataset. Its recorded finish is `2026-10-28T00:26:20.770985`, matching this control’s reuse metadata. It counts as one original observation, even when copied into multiple reports. The frontier feature CAND is not another baseline sample. The fresh control CAND counts once. The historical 48-worker reference is separate and is not used as a matching-profile noise estimate.

Recorded naive metadata windows are retained as written: aggregate `2026-10-28T01:05:57.507750`→`2026-10-28T01:52:38.202900`, then control `2026-10-28T02:27:59.462790`→`2026-10-28T03:14:32.103649`. They do not make the cached BASE and fresh arms simultaneous or identify intervening machine activity. No statistical independence, confidence interval, variability distribution or unique scheduling/placement cause is inferred.

## Recorded checker, outcomes and process gates

The checker is read from the recorded Git object `255831890a6a446257916e8f9e2df039976a9456:bench.py`, archived as `checker-bench-25583189.py` with SHA-256 `b6f62d6c34399f3d92117fa45e3d64e4a7fd6a53092d4b01c9b1812429a39169`. The mutable working checker is not used. The Git-pinned full set and MINLPLib reference hash are verified. All 22526 raw/CSV scalar fields and all 1609 reference primal/dual pairs also match.

| Class | Cached BASE | Fresh baseline control |
| --- | ---: | ---: |
| solved | 608 | 609 |
| unverified | 1 | 1 |
| limit | 1000 | 999 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Each arm has 1605 non-killed return-code-zero records and four return-code-minus-nine hard kills. The same names are killed: `acopf_caseactivsg70k_qcqp`, `autocorr_bern30-30`, `watercontamination0202` and `watercontamination0303`. The acopf record retains parsed `time_limit`, zero nodes and load/solver times before the kill, and correctly remains limited. The other three killed records have no parsed status. No process inconsistency or nonfinite/negative scalar issue was found.

All non-killed records contain the expected Discopt version and disabled MILP-concurrent-cross marker. That common version string is not unique source identification; source identity is bound through run metadata. The only unverified instance remains `ball_mk4_15`, reported infeasible in both arms. Reference primal is absent and reference dual is finite `58.828859`, so external reference data do not confirm infeasibility. It is not promoted to a verified solve. Scalar/reference checks are not newly performed original-point feasibility proofs.

## Full set and fixed exposure context

The following ratios use the one-second shift and rounded CSV times, charging unfinished cases at 60 seconds. Root’s separately frozen numerical snapshot is bound in `predecision-binding.json`; this author computation is a crosscheck, not a replacement root decision.

| Scope | Verified solves | Finishes | Full ratio | Common-finished ratio |
| --- | ---: | ---: | ---: | ---: |
| Full, 1609 | 608 → 609 | 609 → 610 | 0.999074414508 | 0.997624373750 over 609 |
| Original exposure screen, 848 | 267 → 267 | 268 → 268 | 0.998821053469 | 0.995656726057 over 268 |

The 848-member set is the original aggregate exposure screen, not a set of admissions or activations. Its existing source-only census found zero original admissions. It remains fixed, with no gained or lost finish in this control. The prior aggregate source-path note and all aggregate facts/root metrics remain unchanged. This control has no aggregate feature enabled and supplies no additional feature activation trace.

## Three fixed aggregate-outcome-selected cases

These three cases were selected from the already frozen aggregate gains before the control ID existed. They are descriptive outcome-selected context, not a prospective positive cohort. Each table row compares the one cached BASE with the earlier aggregate CAND and this fresh baseline CAND; it does not create three baseline samples.

| Instance | In 848 | Cached BASE: status / wall / nodes | Aggregate feature: status / wall / nodes | Fresh baseline control: status / wall / nodes |
| --- | --- | --- | --- | --- |
| maxcsp-geo50-20-d4-75-36 | no | time_limit / 61.248663177 / 0.0 | optimal / 44.873690388 / 1.0 | optimal / 44.670272084 / 1.0 |
| ortez | yes | feasible / 60.494436949 / 117.0 | optimal / 56.937088632 / 113.0 | feasible / 60.446138171 / 117.0 |
| util | yes | feasible / 61.657767460 / 239.0 | optimal / 60.392366880 / 505.0 | feasible / 61.757321990 / 239.0 |

MAXCSP is the sole control gained finish and is clear under the 55-second rule. Both aggregate CAND and fresh baseline CAND report objective `0.0`, bound `-1.007105427357608e-12` and one node, passing reference primal/dual zero. The unchanged baseline can therefore produce this finished outcome in the same nominal profile. This observation prevents treating the earlier gained finish as uniquely diagnostic of the aggregate feature; it does not prove the feature had no effect, or identify what changed between measurements. Matching result tuples do not establish identical whole execution.

Ortez retains the same incumbent `-9532.039052964714` in all three arms. Its fresh baseline control remains limited and has a weaker lower bound `-9633.159261379229`, versus cached `-9564.043506574411`; both record 117 nodes. The earlier aggregate result remains a valid borderline finish at `56.937088632` seconds, with bound `-9532.039149088097` and 113 nodes. Its references are `-9532.039053/-9532.039057`.

Util’s fresh baseline control remains limited at `61.757321990` seconds with exactly the cached incumbent `1000.7242316556276`, lower bound `999.553899046543` and 239 nodes. The earlier aggregate result remains its valid borderline finish at `60.392366880` seconds, incumbent `999.5787503299025`, bound `999.5538990471599` and 505 nodes, against reference `999.5787502`. No control result erases or reclassifies that observation. Neither these comparisons nor the earlier source-path assessment supplies missing aggregate call/cut/phase telemetry or a causal explanation.

## Every actual elapsed cost

The severe scan uses all precise uncapped raw times and finds no row satisfying `fresh_wall>2*BASE_wall` and `fresh_wall-BASE_wall>5`. The only increases over five seconds are:

| Instance | Actual wall, BASE → fresh control | Increase | Ratio | Classes |
| --- | ---: | ---: | ---: | --- |
| crudeoil_li06 | 60.600055967 → 67.400004109 | 6.799948142 | 1.112210262 | limit / limit |
| rsyn0810m04m | 60.547112626 → 66.354203540 | 5.807090914 | 1.095910286 | limit / limit |
| mpbp_07 | 60.794509189 → 66.051493302 | 5.256984113 | 1.086471364 | limit / limit |

All three are normal limited returns; no severe cost is hidden by the scoring cap. Crudeoil_li06 retains its bound and three nodes; mpbp_07 retains its bound and three nodes. Rsyn0810m04m retains its maximization incumbent but changes nodes `1980→1113` and gains a finite upper bound; unchanged source does not imply identical work. Every raw wall pair and all result fields are retained in `audit-data.json`.

The largest increase among common finishes is ex8_5_3, `36.412454179→37.468023589` seconds, about 1.056 seconds, with the same objective, bound and 219 nodes. Actual summed wall costs across all model/arm executions are `66528.299373605→66462.533021624` seconds. These sums include overlapping worker execution and are not end-to-end benchmark duration or an independent timing estimate.

Each arm has 970 raw wall times above 60 seconds, including two normal reference-verified finishes, camcns and squfl020-150. The latter finishes at `67.309728666→67.755295024` seconds. Soft-limit wall overrun is retained; a normal optimal return is not reclassified as a hard kill. Both scoring and the separate uncapped-cost scan preserve their respective definitions.

## Paired-limit quality and all adverse rows

There are 999 paired limits, 957 with a known feasible reference value. The recomputation matches every retained summary quality entry:

| Quantity | Cached BASE | Fresh baseline control |
| --- | ---: | ---: |
| With an incumbent | 564 | 565 |
| Mean final gap | 0.818454774004 | 0.818016470332 |
| Mean primal gap to reference | 0.463066207814 | 0.462171257238 |
| Mean dual gap to reference | 0.700763295198 | 0.700269406423 |

Incumbents improve on 6, worsen on 4, match on 556 and are missing in both on 433. Bounds improve on 41, worsen on 34, match on 665 and are missing in both on 259. One more paired limit has an incumbent and all three mean gaps improve slightly, while individual losses remain. These means do not establish uniform quality improvement or a variability distribution.

All 38 distinct adverse rows are listed in `all-adverse.md`, with all 999 paired-limit records, original objective senses, finite/missing scalar flags, references, raw lines, process fields and gaps in `audit-data.json`. The four worse-incumbent cases are:

| Instance | Incumbent, BASE → fresh control | Nodes | Reference primal |
| --- | ---: | ---: | ---: |
| kan_r3_h1_n4 | 26.75165269993721 → 27.546245324101633 | 3.0 → 3.0 | 0.002781237224 |
| sfacloc1_2_80 | 12.752063087923302 → 12.861258766775896 | 63.0 → 63.0 | 12.75206232 |
| sfacloc1_3_80 | 8.532742949476514 → 8.77202191785124 | 31.0 → 15.0 | 8.523067051 |
| sfacloc1_4_80 | 11.249390697207176 → missing | 31.0 → 7.0 | 7.879100964 |

Sfacloc1_4_80 actually loses its incumbent while keeping a finite zero lower bound; its primal gap changes about `0.29960→1`. Sfacloc1_2_80 weakens its incumbent with a finite zero bound in both arms, changing primal gap `0→0.00849034`. Kan and sfacloc1_3_80 also retain finite bounds. These are individual quality losses even though the paired-limit mean primal gap improves.

Thirty-three of the 34 worse-bound rows have a known reference primal. The exception is maximization case gabriel07, whose finite upper bound worsens `2130.768916668799→2140.340000000001`; its reference primal is absent and dual is `227.9645034`. Its bound-change comparison is retained without inventing a primal-reference gap. Netmod_dol1 weakens a finite lower bound `-0.7806734883745805→-0.8333333333350539`, increasing reference dual gap about `0.28266→0.32799`. Graphpart_clique-50 weakens `241.49999999970484→157.9999999997482` against reference `2312.0`. Autocorr_bern35-35fix and chp_shorttermplan2d actually lose bounds; the latter already had gap one before loss. A gap of one alone is never used to infer absence.

Within the fixed 848 exposure screen there are 580 paired limits, 544 with a known feasible reference, and incumbent availability 275→276. Its mean final/primal/dual gaps are respectively `0.846926827014→0.846042579827`, `0.557475156210→0.555984554560` and `0.677246199312→0.676197864930`. Incumbents improve/worsen/match/are missing in both on 4/4/269/303; bounds on 27/16/424/113. Those are exposure-screen summaries, not positive-source performance.

## Scope and decision boundary

Frozen aggregate facts `7467a709…`, evidence index `21d6883a…` and root predecision metrics `df75cfda…` are rehashed unchanged. No source/proof policy, cohort, recorded outcome, solver default, PR, historical decision or old control plan is rewritten. This audit performs data reads and writes only in its separate external packet. It runs no solver, qualification test, probe, source variant, server job or remote action.

This is one additional baseline observation against one reused earlier BASE. It provides unchanged-source temporal context, including the repeated clear MAXCSP finish and mixed per-case quality. It does not prove that the aggregate gain is causal or spurious, that its common-finished cost is noise, or that any placement or scheduling mechanism explains the differences. Root separately weighs the frozen aggregate evidence, this descriptive context, proof/maintenance evidence and costs. No feature ON/OFF judgment, automatic control gate or global hold release follows from this receipt.
