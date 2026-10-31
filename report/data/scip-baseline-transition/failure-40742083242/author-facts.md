# SCIP old-to-fixed comparison 40742083242: unresolved correctness gate

**Overall result: UNRESOLVED; do not promote the baseline from this audit.** Data identity and recorded parsing/classification checks pass, but the fixed source produces 26 newly wrong reference classifications and two new LP errors. Four historical wrong flags remain; one historical wrong flag becomes reference-solved, giving a net change from 5 to 30 wrong classifications. This is a concrete correctness gate failure, not an ordinary timing tradeoff. No source cause or corrected variant is established here.

## Exact measured source and provenance

Run `40742083242` completed successfully with old BASE `a767087e2e1cc3908eb4fbb9581b2336a9a4529b` and fixed CAND `820448400fca8c211672399974035ce8f2b3eeac`, both with empty options. Actual metadata matches the approved harness `255831890a6a446257916e8f9e2df039976a9456`, full set, 60 seconds, 24 workers, automatic placement (`cpus:null`) and 16000 MB. Every one of the 3218 records explicitly contains `cpu:null`; no physical-placement or identical-execution claim follows. Results recipe is `ec76801e5129`.

All four protocol files are under `/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-baseline-transition-correctness/40742083242/`; all four report copies equal the corresponding retained download bytes. Raw JSONL is `/home/sgusev/work/minlp-campaign/downloads/40742083242/bench-40742083242/results.jsonl`, SHA-256 `607d8cc155c9378d03a8e34890f4322d9a5870ece9048a0a1c02f4172752bfac`. Run metadata SHA-256 is `7c6f991cbe5ce61cd874533624944e803e95ce706474610078f22f23b203fa38`. Coordinator preservation receipt is `2e670be34e15dabc053a675b7e736e002d3a8efc7c3f5bcce4062ee89857fe48`.

All 1609 cached BASE JSON objects and every BASE CSV/reference field match actual origin `40616061160` exactly. That origin is the BASE arm of the resource-band run, originally measured on old a767 with the same 255/24/automatic/full60/16000 profile and empty options, with no reuse at the origin. Its recorded finish `2026-10-27T22:52:58.493943` matches reuse metadata. The one cached BASE is counted once; the old resource-band feature CAND is not another baseline sample. New CAND metadata records `2026-10-28T14:08:08.604587`→`2026-10-28T14:45:13.658217`, retained as written.

Preparation binding `b343f371…` preserves runtime approval `9c7e77ff…`, source envelope `194f2df0…`, final820 root source approval `83ac47c8…`, carried-forward seven-family catalog `b7203e5b…` and the exact matrix/residual roles. This audit uses those existing source qualifications without reopening their proofs or equating qualification with an absence of new benchmark failures. Standing authority `1cac…` requires two independent data PASS reviews with no unresolved new correctness or source-related process finding before promotion. The unresolved findings here do not satisfy that condition. No tag, source, PR, default, freeze or hold state is changed by this auditor.

## Recorded native parser and all classes

The audit extracts pure helpers and `parse_scip` only from recorded Git object `255831890a6a446257916e8f9e2df039976a9456:bench.py`, not the mutable working checker. The archived Git object, pinned full set and reference CSV hash are verified. `SCIP_PARSE=2` reads final statistics or the last complete progress-table row, preserving the original objective sense. Every one of the 3218 computed classes matches its retained CSV class and summary. Every retained raw/CSV scalar/reference field agrees. There are no additional schema, nonfinite-scalar, negative-time, own-incumbent-bound or return-code/class inconsistencies.

All 28 available retained output tails replay to exactly the saved native parsed fields. Ordinary full native output and returned point vectors are absent from the raw JSONL, so this is not a replay of all original stdout or a new original-point feasibility proof. Error/kill tails, actual parsed values and parser limits are retained rather than silently filling missing fields.

| Class | Old BASE | Fixed CAND |
| --- | ---: | ---: |
| solved | 806 | 790 |
| unverified | 1 | 1 |
| limit | 790 | 779 |
| wrong | 5 | 30 |
| error | 7 | 9 |

Each arm has the same six hard-killed names: `acopf_case13659pegase_qcqp`, `acopf_caseactivsg70k_qcqp`, `arki0018`, `parabol_p`, `radar-3000-10-a-8_lat_7` and `saa_2`. Old process counts are 1601 normal zero returns, two return-code-255 errors and six return-code-minus-nine kills; fixed counts are 1599, four and six respectively. Killed records retain any parsed progress values and remain classified by the recorded checker. The unchanged unverified case remains externally unverified, not a newly proven optimum.

## Every newly wrong classification

All 26 new wrong results return normally with code zero and are not killed. Twenty-five claim optimality with a bound excluding a known feasible reference and an objective worse than that reference under the recorded objective sense and tolerance. Twenty-four are maximization syn/rsyn hfsg cases; the remaining optimal case is minimization portfol_roundlot. St_e32 instead claims infeasibility despite a known feasible reference. These discrepancies are not waived by the catalog of five earlier reference/tolerance flags.

| Instance | Sense | Old class | Fixed native status | Fixed objective / bound | Reference primal / dual | Raw lines |
| --- | --- | --- | --- | --- | --- | --- |
| portfol_roundlot | min | limit | optimal | 0.0303875963159344 / 0.0303875963159344 | 0.02829063486 / 0.02829022029 | [B172/C1757](/home/sgusev/work/minlp-campaign/downloads/40742083242/bench-40742083242/results.jsonl:1757) |
| rsyn0820hfsg | max | solved | optimal | 1061.54980201847 / 1061.54980201847 | 1150.300528 / 1150.300533 | [B125/C1728](/home/sgusev/work/minlp-campaign/downloads/40742083242/bench-40742083242/results.jsonl:1728) |
| rsyn0820m02hfsg | max | solved | optimal | 1070.4916567523 / 1070.4916567523 | 1092.091101 / 1092.091286 | [B994/C2583](/home/sgusev/work/minlp-campaign/downloads/40742083242/bench-40742083242/results.jsonl:2583) |
| rsyn0820m03hfsg | max | limit | optimal | 1988.38982646333 / 1988.38982646333 | 2028.811941 / 2028.812385 | [B1531/C3122](/home/sgusev/work/minlp-campaign/downloads/40742083242/bench-40742083242/results.jsonl:3122) |
| rsyn0820m04hfsg | max | limit | optimal | 2384.72693073595 / 2384.72693073595 | 2450.772201 / 2450.779273 | [B118/C1705](/home/sgusev/work/minlp-campaign/downloads/40742083242/bench-40742083242/results.jsonl:1705) |
| rsyn0830hfsg | max | solved | optimal | 458.949848573766 / 458.949848573766 | 510.0720225 / 510.0720275 | [B968/C2564](/home/sgusev/work/minlp-campaign/downloads/40742083242/bench-40742083242/results.jsonl:2564) |
| rsyn0830m02hfsg | max | solved | optimal | 580.535010559023 / 580.535010559023 | 730.5072012 / 730.5074485 | [B70/C1665](/home/sgusev/work/minlp-campaign/downloads/40742083242/bench-40742083242/results.jsonl:1665) |
| rsyn0830m03hfsg | max | limit | optimal | 1256.92491911252 / 1256.92491911252 | 1543.059322 / 1543.060771 | [B1538/C3120](/home/sgusev/work/minlp-campaign/downloads/40742083242/bench-40742083242/results.jsonl:3120) |
| rsyn0830m04hfsg | max | limit | optimal | 2166.71014452336 / 2166.71014452336 | 2529.073411 / 2529.154834 | [B672/C2247](/home/sgusev/work/minlp-campaign/downloads/40742083242/bench-40742083242/results.jsonl:2247) |
| rsyn0840hfsg | max | solved | optimal | 317.494327496615 / 317.494327496615 | 325.554507 / 325.554588 | [B528/C2124](/home/sgusev/work/minlp-campaign/downloads/40742083242/bench-40742083242/results.jsonl:2124) |
| rsyn0840m02hfsg | max | limit | optimal | 580.535022424989 / 580.535022424989 | 734.9834974 / 734.9846345 | [B265/C1837](/home/sgusev/work/minlp-campaign/downloads/40742083242/bench-40742083242/results.jsonl:1837) |
| rsyn0840m03hfsg | max | limit | optimal | 2571.18750460366 / 2571.18750460366 | 2742.645652 / 2742.647154 | [B100/C1689](/home/sgusev/work/minlp-campaign/downloads/40742083242/bench-40742083242/results.jsonl:1689) |
| rsyn0840m04hfsg | max | limit | optimal | 2166.71014878458 / 2166.71014878458 | 2564.499483 / 2564.501451 | [B160/C1743](/home/sgusev/work/minlp-campaign/downloads/40742083242/bench-40742083242/results.jsonl:1743) |
| st_e32 | min | solved | infeasible | missing / missing | -1.430407283 / -1.430407285 | [B838/C2435](/home/sgusev/work/minlp-campaign/downloads/40742083242/bench-40742083242/results.jsonl:2435) |
| syn20hfsg | max | solved | optimal | 842.242298483252 / 842.242298483252 | 924.2633105 / 924.2633114 | [B670/C2269](/home/sgusev/work/minlp-campaign/downloads/40742083242/bench-40742083242/results.jsonl:2269) |
| syn20m02hfsg | max | solved | optimal | 1730.53374865377 / 1730.53374865377 | 1752.133203 / 1752.133347 | [B1133/C2728](/home/sgusev/work/minlp-campaign/downloads/40742083242/bench-40742083242/results.jsonl:2728) |
| syn20m03hfsg | max | solved | optimal | 2606.52877373264 / 2606.52877373264 | 2646.950917 / 2646.95092 | [B1556/C3147](/home/sgusev/work/minlp-campaign/downloads/40742083242/bench-40742083242/results.jsonl:3147) |
| syn20m04hfsg | max | limit | optimal | 3466.6986283429 / 3466.6986283429 | 3532.743934 / 3532.744514 | [B1101/C2674](/home/sgusev/work/minlp-campaign/downloads/40742083242/bench-40742083242/results.jsonl:2674) |
| syn30hfsg | max | solved | optimal | 22.1169189407301 / 22.1169189407301 | 138.1596024 / 138.1596025 | [B1083/C2676](/home/sgusev/work/minlp-campaign/downloads/40742083242/bench-40742083242/results.jsonl:2676) |
| syn30m02hfsg | max | solved | optimal | 107.605008147648 / 107.605008147648 | 399.6831436 / 399.6833384 | [B611/C2205](/home/sgusev/work/minlp-campaign/downloads/40742083242/bench-40742083242/results.jsonl:2205) |
| syn30m03hfsg | max | limit | optimal | 146.721929414119 / 146.721929414119 | 654.1541816 / 654.1541946 | [B1030/C2613](/home/sgusev/work/minlp-campaign/downloads/40742083242/bench-40742083242/results.jsonl:2613) |
| syn30m04hfsg | max | limit | optimal | 232.210013198786 / 232.210013198786 | 865.7220011 / 865.7246668 | [B1257/C2841](/home/sgusev/work/minlp-campaign/downloads/40742083242/bench-40742083242/results.jsonl:2841) |
| syn40hfsg | max | solved | optimal | 22.1169189065954 / 22.1169189065954 | 67.71325586 / 67.71330285 | [B89/C1686](/home/sgusev/work/minlp-campaign/downloads/40742083242/bench-40742083242/results.jsonl:1686) |
| syn40m02hfsg | max | limit | optimal | 95.2412941680426 / 95.2412941680426 | 388.7723566 / 388.7728521 | [B1221/C2790](/home/sgusev/work/minlp-campaign/downloads/40742083242/bench-40742083242/results.jsonl:2790) |
| syn40m03hfsg | max | limit | optimal | 146.721928452911 / 146.721928452911 | 395.1480469 / 395.1558864 | [B1268/C2842](/home/sgusev/work/minlp-campaign/downloads/40742083242/bench-40742083242/results.jsonl:2842) |
| syn40m04hfsg | max | limit | optimal | 207.482588443542 / 207.482588443542 | 901.7511212 / 901.7686857 | [B978/C2552](/home/sgusev/work/minlp-campaign/downloads/40742083242/bench-40742083242/results.jsonl:2552) |

For example, syn30hfsg claims a maximum `22.1169189407301` while a feasible reference value `138.1596024` is known. Portfol_roundlot claims minimum `0.0303875963159344`, above reference `0.02829063486`. St_e32 claims infeasibility despite reference `-1.430407283`. These are substantial or direct logical reference conflicts, not time-limit completion flips. Exact gate reasons, tolerances, process fields and references are retained in `early-correctness-issues.json`; all actual values are also in `audit-data.json`. No algebraic defect family, search mechanism or cause has been inferred without further authorized investigation.

Four old wrong flags remain: emfl050_5_5, ex7_3_5, hybriddynamic_fixedcc and hybriddynamic_varcc. Their historical reference/feasibility-tolerance explanations remain cataloged, not converted into fresh point proofs or exemptions. Sepasequ_convent changes from old wrong objective `481.120332550933` to a reference-accepted optimum claim `482.499758369072`, against reference primal/dual `482.4997971/482.4997952`. This changes its checker class to solved; it does not identify which source edit caused that result.

## Every error and retained warning

The five unsupported inputs remain errors: four ann_*_tanh models and fuzzy’s vararg construct. They are native-reader capability limits, not successful solves. The inherited unresolved LP failures batchs201210m and wastewater12m2 also remain errors, with the same reported result tuples and return code 255. Neither is presumed repaired by the seven-family source.

Two additional cases change from old limits to errors: ex8_4_6 (fixed wall `0.031921770` seconds) and fin2bb (`6.071652049` seconds). Both return 255 without a kill and have no parsed final status. Retained tails show `SoPlex threw an exception: XMAISM14 This should never happen`, a primal-simplex status error and `SCIP Error (-6): error in LP solver`. Fin2bb retains a progress-derived finite bound zero. These are actual new process failures in this comparison; the shared text does not establish their root cause or equivalence to the two inherited numerical failures.

Retained violation messages were reviewed separately in `retained-original-warning-contexts.json`. Available contexts concern supplied solution-candidate storage rejected during initial processing, including a new retained ex8_4_6 message before its LP failure; they do not show a rejected point accepted as the final solution. Full normal stdout is absent, so this scan cannot assert that no other original-feasibility warning occurred. The new reference and process failures remain unresolved regardless.

The checked-status public-API defect recorded by disposition `19c8654d…` remains unfixed at 820. Its existing scope states no established parsed-NL/default-campaign trigger, no full-solve reachability theorem and no Release wrong-answer claim. This audit neither claims to repair it nor assigns these new failures to it. The corrected source is not described as globally bug-free.

## All completions and elapsed costs

Reference-verified solves change 806→790; including the same one unverified case, finishes change 807→791. All four gained and twenty lost finishes are listed with exact status, objective, bound, nodes and raw lines in `all-completion-changes.md`. Twelve losses change solved→wrong; eight change solved→limit. Under the rule that a finished arm above 55 seconds is borderline, only the lost gastrans582_cool14_95 is borderline (old finish 56.183764 seconds). All four gains finish below 55 seconds. The old wrong→solved sepasequ transition is one of the four gains, so all four are not presented as speed gains.

Rounded-CSV one-second-shift scores charge all unfinished classes, including wrong/error, at 60 seconds. Full ratio is `1.018829999168`; the 787 common finishes have ratio `1.000067733842`. These are descriptive measurements, not a speed recommendation. Independent root metrics remain a separate immutable input, bound by `predecision-binding.json` when supplied.

The all-class cost scan uses all 1609 precise uncapped raw wall pairs. Seven exceed both twice old BASE and a five-second increase:

| Instance | Classes | Raw wall seconds, old → fixed | Increase | Ratio | Nodes |
| --- | --- | ---: | ---: | ---: | ---: |
| ex6_2_6 | solved → solved | 6.6730553668458015 → 16.534282223088667 | 9.861226856 | 2.477767876 | 11878.0 → 29377.0 |
| ex8_5_1 | solved → limit | 1.2156874740030617 → 60.08932333998382 | 58.873635866 | 49.428265590 | 1901.0 → 339759.0 |
| ex8_5_2 | solved → limit | 4.369995795888826 → 60.13930828101002 | 55.769312485 | 13.761868681 | 7579.0 → 270210.0 |
| ex8_5_6 | solved → limit | 15.534479256020859 → 60.089112336048856 | 44.554633080 | 3.868112432 | 17827.0 → 78266.0 |
| gastrans582_freezing27 | solved → limit | 13.6809592761565 → 60.09226712095551 | 46.411307845 | 4.392401579 | 1.0 → 9784.0 |
| gastrans582_freezing30 | solved → solved | 11.928289984120056 → 26.999609779100865 | 15.071319795 | 2.263493746 | 21.0 → 740.0 |
| gastrans582_warm15_95 | solved → limit | 8.925529536092654 → 60.09808339900337 | 51.172553863 | 6.733279315 | 15.0 → 2357.0 |

Five severe rows lose a finish; ex6_2_6 and gastrans582_freezing30 remain common finishes but take materially longer and more nodes. Heatexch_spec2 and sssd15-08 also lose finishes with actual increases about 27.49 and 22.18 seconds, although their ratios remain below 2. Their absence from the conjunction list does not remove those costs. All wall pairs and all completion result values are retained. Fast wrong results are charged as unfinished, not credited as gains.

## Original semantic exposure partitions

The original matrix remains byte-identical and provides 503 potentially affected, 1101 semantic-trigger-excluded-under-default-closure and 5 unknown reader-error instances. These are original read-stage semantic classifications, not actual activation traces, code-traversal exclusions, timing guarantees or any benchmark exemptions. New shared domain queries and marker DAG walks may run outside the 503 set. All1609 remain primary.

| Original matrix class | Finished old → fixed | Wrong old → fixed | Error old → fixed | Full ratio |
| --- | ---: | ---: | ---: | ---: |
| potentially_affected | 266 → 250 | 1 → 26 | 0 → 2 | 1.061222429557 |
| semantic_trigger_excluded_under_default_closure | 541 → 541 | 4 → 4 | 2 → 2 | 0.999909741855 |
| unknown_reader_error | 0 → 0 | 0 → 0 | 5 → 5 | 1.000000000000 |

All 26 newly wrong and both new error classes fall within the 503 original exposure set. That is a recorded membership fact, not identification of a specific source path or causal explanation. The1101 set still carries four historical wrong flags and two historical LP errors; its near-unit timing ratio is not a universal no-overhead statement. The five unknown inputs remain unsupported reader errors.

## Paired-limit quality and every adverse row

There are 771 paired limits and 730 known feasible references. All retained quality summary entries recompute exactly:

| Quantity | Old BASE | Fixed CAND |
| --- | ---: | ---: |
| With incumbent | 607 | 605 |
| Mean final gap | 0.652028683773 | 0.656275492305 |
| Mean primal gap | 0.336957115622 | 0.338455260683 |
| Mean dual gap | 0.515108172896 | 0.518371172024 |

Incumbents improve/worsen/match/are missing in both on 6/14/587/164. Bounds do so on 56/82/574/59. Fourteen worse incumbents and 82 worse bounds overlap on 6 models, yielding 90 distinct adverse rows. All 771 paired records and all 90 adverse cases retain original objective senses, finite/missing flags, gaps, nodes, process values and references in the machine data and `all-adverse.md`. Mean gaps worsen and two fewer cases have incumbents; these costs are not hidden behind completion counts.

Deb7 and heatexch_gen2 actually lose incumbents. None of the 82 worse bounds disappears: every worsening is between two finite values, even when a reference gap becomes 1. Eighty-one have a known reference primal; the remaining case is preserved without inventing a reference gap. For example ex6_2_12 weakens its lower bound `0.276969082594905→-10.0092557504205`, changing the reference dual gap about 0.04227→1. St_e35 worsens both incumbent `64868.0752831924→68413.1884522549` and lower bound `59930.8025271162→37467.0514126121` against reference `64868.07684`. A gap of 1 is not used to infer missing data.

## Gate receipt and limits

Provenance/data shape, source/profile/options, actual BASE identity, recorded parser/scalar/class consistency and retention gates PASS. **The overall correctness/promotion gate remains UNRESOLVED because of 26 new wrong results and two new errors.** Both independent audit and root metrics are kept separately, with no automatic transition from a provenance PASS to promotion. Root/coordinator must investigate the affected source under the standing hold rule; this auditor performs no tag, freeze, source/default, PR or server action.

The seven reviewed repair-family contracts, historical records, reference/tolerance explanations, unsupported capabilities, inherited numerical failures, kills and unfixed API disposition remain visible. This report does not reprove local theory, retest source, solve any model, establish a common cause, claim a measured speed benefit or claim global correctness. It preserves this exact measured source and outcome as evidence for the next authorized investigation.
