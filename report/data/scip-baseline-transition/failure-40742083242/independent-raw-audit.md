# Independent old-to-fixed SCIP preserved-data audit

Reviewer: `/root/scip_boolean/math_design`. Run `40742083242`, frozen preparation `b343f371890987c66dddfc7be17fbf35e108c0ca2e30a94467ac09efd95b38df`.

**Overall audit gate: UNRESOLVED.** Preserved-data identity, scalar parsing contract, references, classifications and summaries are internally consistent. However, the candidate has **26 newly flagged WRONG instances and two new ERROR instances**. Their cause and correctness disposition are unresolved. A successful workflow, exact artifact copies, or data-integrity PASS cannot waive these findings or approve a baseline transition. This report makes no source-cause attribution, globally bug-free claim, feature/default decision, tag move, freeze, control promotion or hold release.

## Identity and completeness

All 35 core integrity comparisons and all 32 additional preservation/peer-binding comparisons pass. Exact source metadata records old `a767087e2e1cc3908eb4fbb9581b2336a9a4529b` versus candidate `820448400fca8c211672399974035ce8f2b3eeac`, both with empty options. Actual profile is recorded harness `255831890a6a446257916e8f9e2df039976a9456`, SCIP, full1609, 60seconds, 24workers, automatic placement `cpus:null`,16000MB, result recipe `ec76801e5129`. Every raw record explicitly has `cpu:null`; actual physical-core placement cannot be recovered from that field.

There are exactly3218 unique instance/arm records covering the Git-pinned1609-name set twice. The reference CSV matches the checksum pinned in the recorded Git object. Every reclassification and all generated CSV scalar/reference fields match. The four preserved report files are byte-identical to their external downloaded counterparts.

The actual reuse record names origin `40616061160` and its original finish `2026-10-27T22:52:58.493943`. Every one of the1609 BASE raw JSON objects matches that origin exactly; every one of the14481 BASE/reference CSV fields also matches. The origin profile/source/options match, and its BASE was originally fresh. This is one cached BASE observation, not a fresh BASE measurement in40742083242; the origin resource-band feature CAND is not a second baseline sample.

Recorded run hash: `7c6f991cbe5ce61cd874533624944e803e95ce706474610078f22f23b203fa38`.

Raw JSONL hash: `607d8cc155c9378d03a8e34890f4322d9a5870ece9048a0a1c02f4172752bfac`.

## Native parser, scalar and process contract

Only the actual harness Git object supplies `parse_scip`, `fnum`, `classify`, `tol`, `gap`, `compare` and scoring semantics. The constants are `SCIP_PARSE=2`, absolute tolerance1e-6 and relative tolerance1e-4. Native final statistics supply status, primal/dual bounds, solving nodes and solver time; a missing native final status permits primal/dual fallback from the last complete progress-table line. Sentinel magnitude1e20 and nonfinite numeric values become missing. The audit checks every recorded native scalar, schema, missing flag, process status/return code/kill relation, original objective sense, reference pair, CSV value and classification.

**Ordinary full native solver output is absent.** No complete native-log parser replay is claimed. There are28 retained `output_tail` strings, not28 complete logs. Re-running the recorded parser on those partial tails supplies nonnull comparable fields for five tails; all such fields match their recorded scalars. Missing tail fields cannot validate fields parsed earlier from the full output. The standard raw schema does not retain LP-iteration counts or original solution vectors, so neither is independently reconstructed here.

All process/scalar consistency checks pass. Each arm has six SIGKILL records; these remain limited and match the same six original killed names. The BASE has1601 non-killed return-code-zero records and two non-killed return-code255 records; candidate has1599 and four, respectively. Five return-code-zero unsupported-reader cases in each arm are still classified errors, giving seven BASE and nine candidate errors. Exact return-code counts are retained in `classification-reader.json`. A return code zero alone does not make the unsupported-reader records successful, and a killed record cannot count as finished solely because earlier native text printed a status.

## Correctness flags requiring investigation

Class counts are verified as follows:

| Class | Old BASE | Fixed-source candidate |
| --- | ---: | ---: |
| solved |806|790|
| unverified |1|1|
| limit |790|779|
| wrong |5|30|
| error |7|9|

There are26 newly flagged candidate WRONG names, rather than25: five old flags become30 while `sepasequ_convent` changes from old WRONG to candidate solved. Of the26 new flags,25 claim optimality and report a bound equal to their incumbent that excludes a known reference feasible value beyond the recorded tolerance. Each also claims optimality with a worse objective than that reference. The other case, `st_e32`, newly claims infeasibility despite a known feasible reference value. The24 `syn*hfsg`/`rsyn*hfsg` cases are maximizations: their candidate upper bounds lie **below** the known feasible reference, so the bound direction is checked in its proper objective sense. `portfol_roundlot` is a minimization and its candidate lower bound lies above the known feasible reference.

The following table retains every new flag and its raw anchors. It records scalar/reference conflicts, not a new original-point proof or an established source defect.

| Instance | Sense | Reference feasible / bound | BASE status; objective / bound | Candidate status; objective / bound | BASE / candidate raw line |
| --- | --- | --- | --- | --- | --- |
|portfol_roundlot|min|0.02829063486 / 0.02829022029|time_limit; 0.0294422190766638 / 0.0|optimal; 0.0303875963159344 / 0.0303875963159344|172 / 1757|
|rsyn0820hfsg|max|1150.300528 / 1150.300533|optimal; 1150.30122310253 / 1150.30122310253|optimal; 1061.54980201847 / 1061.54980201847|125 / 1728|
|rsyn0820m02hfsg|max|1092.091101 / 1092.091286|optimal; 1092.0914364504 / 1092.0914364504|optimal; 1070.4916567523 / 1070.4916567523|994 / 2583|
|rsyn0820m03hfsg|max|2028.811941 / 2028.812385|time_limit; 2009.07750768098 / 2705.78630249069|optimal; 1988.38982646333 / 1988.38982646333|1531 / 3122|
|rsyn0820m04hfsg|max|2450.772201 / 2450.779273|time_limit; 2449.03085667427 / 3005.08589604929|optimal; 2384.72693073595 / 2384.72693073595|118 / 1705|
|rsyn0830hfsg|max|510.0720225 / 510.0720275|optimal; 510.072236795279 / 510.072236795279|optimal; 458.949848573766 / 458.949848573766|968 / 2564|
|rsyn0830m02hfsg|max|730.5072012 / 730.5074485|optimal; 730.508232196761 / 730.508232196761|optimal; 580.535010559023 / 580.535010559023|70 / 1665|
|rsyn0830m03hfsg|max|1543.059322 / 1543.060771|time_limit; 1542.34103895277 / 1672.17902999691|optimal; 1256.92491911252 / 1256.92491911252|1538 / 3120|
|rsyn0830m04hfsg|max|2529.073411 / 2529.154834|time_limit; 2527.07505254361 / 2729.35671556306|optimal; 2166.71014452336 / 2166.71014452336|672 / 2247|
|rsyn0840hfsg|max|325.554507 / 325.554588|optimal; 325.554965077632 / 325.554965077632|optimal; 317.494327496615 / 317.494327496615|528 / 2124|
|rsyn0840m02hfsg|max|734.9834974 / 734.9846345|time_limit; 734.985005476594 / 841.142388002749|optimal; 580.535022424989 / 580.535022424989|265 / 1837|
|rsyn0840m03hfsg|max|2742.645652 / 2742.647154|time_limit; 2713.82990028206 / 3045.37991951324|optimal; 2571.18750460366 / 2571.18750460366|100 / 1689|
|rsyn0840m04hfsg|max|2564.499483 / 2564.501451|time_limit; 2497.38994339771 / 4035.50754851848|optimal; 2166.71014878458 / 2166.71014878458|160 / 1743|
|st_e32|min|-1.430407283 / -1.430407285|optimal; -1.43040728333714 / -1.43040728333714|infeasible; missing / missing|838 / 2435|
|syn20hfsg|max|924.2633105 / 924.2633114|optimal; 924.264473366296 / 924.264473366296|optimal; 842.242298483252 / 842.242298483252|670 / 2269|
|syn20m02hfsg|max|1752.133203 / 1752.133347|optimal; 1752.1334329964 / 1752.1334329964|optimal; 1730.53374865377 / 1730.53374865377|1133 / 2728|
|syn20m03hfsg|max|2646.950917 / 2646.95092|optimal; 2646.95169118031 / 2646.95169118031|optimal; 2606.52877373264 / 2606.52877373264|1556 / 3147|
|syn20m04hfsg|max|3532.743934 / 3532.744514|time_limit; 3531.01047929445 / 3810.3840592523|optimal; 3466.6986283429 / 3466.6986283429|1101 / 2674|
|syn30hfsg|max|138.1596024 / 138.1596025|optimal; 138.160193014184 / 138.160193014184|optimal; 22.1169189407301 / 22.1169189407301|1083 / 2676|
|syn30m02hfsg|max|399.6831436 / 399.6833384|optimal; 399.683983629012 / 399.683983629012|optimal; 107.605008147648 / 107.605008147648|611 / 2205|
|syn30m03hfsg|max|654.1541816 / 654.1541946|time_limit; 650.485237215674 / 723.464485372556|optimal; 146.721929414119 / 146.721929414119|1030 / 2613|
|syn30m04hfsg|max|865.7220011 / 865.7246668|time_limit; 855.722093105189 / 1062.04089807155|optimal; 232.210013198786 / 232.210013198786|1257 / 2841|
|syn40hfsg|max|67.71325586 / 67.71330285|optimal; 67.7135046240391 / 67.7135046240391|optimal; 22.1169189065954 / 22.1169189065954|89 / 1686|
|syn40m02hfsg|max|388.7723566 / 388.7728521|time_limit; 387.194251215951 / 474.236470828926|optimal; 95.2412941680426 / 95.2412941680426|1221 / 2790|
|syn40m03hfsg|max|395.1480469 / 395.1558864|time_limit; 355.893115640913 / 733.394837848419|optimal; 146.721928452911 / 146.721928452911|1268 / 2842|
|syn40m04hfsg|max|901.7511212 / 901.7686857|time_limit; 840.982925356966 / 1857.37406587537|optimal; 207.482588443542 / 207.482588443542|978 / 2552|

The two new ERROR cases are `ex8_4_6` and `fin2bb`. Both return255 without final native status, and both retained tails contain SoPlex exception `XMAISM14`, an unknown/error primal-simplex LP status and `SCIP Error (-6): error in LP solver`. These establish actual error diagnostics, not their source-level cause. Original and candidate scalar records, diagnostics and reference pairs for every wrong/error case are preserved in `classification-reader.json`.

## Historical residuals remain actual comparisons

All five historical reference/tolerance flags were compared, not exempted. `emfl050_5_5`, `ex7_3_5`, `hybriddynamic_fixedcc` and `hybriddynamic_varcc` remain flagged WRONG in the candidate; `sepasequ_convent` becomes scalar-reference solved. Existing explanations remain documented context, not fresh point-vector checks and not permission to waive new flags.

All five historical unsupported readers remain errors: four `ann_*_tanh` inputs retain the unsupported-tanh diagnostic, and `fuzzy` retains the unsupported-vararg-expression diagnostic. Both historical unresolved LP numerical failures, `batchs201210m` and `wastewater12m2`, remain errors with their actual unresolved-numerical-LP diagnostics. None is presumed repaired by the source patch or relabeled as a successful solve.

The six originally killed cases—`acopf_case13659pegase_qcqp`, `acopf_caseactivsg70k_qcqp`, `arki0018`, `parabol_p`, `radar-3000-10-a-8_lat_7` and `saa_2`—are killed again in the candidate and remain limited. Their retained output tails and reported scalars remain visible; no killed case is silently dropped.

## Independent full-set quality peer

A separate child reviewer independently extracted the recorded checker helpers and recomputed all1609 uncapped wall pairs, every finish flip and all771 paired-limit rows. Its data-quality receipt is PASS with zero discrepancies, bound to `quality-peer/receipt.json` SHA-256 `2fc7ac3cb4a489e2f9f9533a85747ba1b88fc097cc4a1dddc93af30c46dc85b2`. The peer PASS concerns saved-data consistency; it explicitly does not waive wrong/error flags.

There are four candidate-only finishes and20 old-only finishes. Under the protocol's **finished after55seconds** rule, none of the four gains is borderline; only the lost `gastrans582_cool14_95`, whose old finished solve exceeded55seconds, is borderline. A limited arm spending60seconds does not by itself make a finish flip borderline. Earlier exploratory counts using any arm wall>55 were corrected before final peer receipts; final lists preserve both actual elapsed times and the proper finish condition.

Seven full-set cases exceed both twice the old actual wall time and a five-second increase: `ex6_2_6`, `ex8_5_1`, `ex8_5_2`, `ex8_5_6`, `gastrans582_freezing27`, `gastrans582_freezing30` and `gastrans582_warm15_95`. They are computed from precise uncapped walls across every class, including losses, wrong/error outcomes and hard kills. The protocol time score's60-second unfinished cap does not hide these costs. The peer retains all actual pairs and complete severe-regression records.

On the771 paired limits,730 have a known feasible reference. Incumbent availability changes607→605; there are six better,14 worse,587 equal and164 missing in both. Bounds are56 better,82 worse,574 equal and59 missing in both. All three mean gaps worsen: final0.6520286837725809→0.6562754923053755, primal0.3369571156216435→0.33845526068283405, dual0.5151081728962077→0.5183711720236251. Every original-sense scalar and finite/missing flag remains available; a gap of one never establishes absence. The directional paired-limit adverse set has90 distinct instances:14 worse incumbents plus82 worse bounds minus six overlapping cases. The peer's175-name adverse union is broader: it includes all candidate wrong/error/kill outcomes, finished losses, severe elapsed regressions, and paired-limit scalar **or any final/primal/dual gap** deterioration. Those175 are not claimed to be90 directional paired-limit losses; category overlaps and both sets are retained explicitly.

Raw shifted-time verification gives all-set ratio1.0188397351875769 and common-finished ratio1.0000903997318142 across787 common finishes. These verify the saved scoring contract. They are not a source-transition recommendation and cannot supersede the unresolved correctness gate.

## Scope and authority boundary

The seven-family approved fix catalog is retained through its final820 production-source identity rebind. This data audit does not reprove any family or infer causal repair. The checked-flag API disposition `19c8654dd96b4f3563cc2f6c1e9e7f402bcb991d13f0c8d53a0e58a2e5dc95ed` remains an **UNFIXED** bounded public-API issue. No current parsed-NL/default-campaign trigger, full-solve reachability theorem, or release wrong-answer claim is established by that disposition. No attribution of these new measured flags to that residual is made.

The503 potentially affected,1101 semantic-trigger-excluded and five reader-unknown original-read-stage labels cover all1609 names. They are semantic exposure context only. They are not runtime activation, changed-function traversal exclusions, timing-equality claims or benchmark exemptions. All26 new wrong flags and both new errors happen to carry the potentially-affected label; that co-occurrence does not establish a cause.

The source/run identity, exact cached BASE and complete scalar report are internally consistent. **The combined transition gate remains UNRESOLVED because the26 new candidate WRONG flags and two new errors lack a correctness disposition.** Root/coordinator retain all tag, self-comparison, baseline freeze, global hold and subsequent pipeline authority. No source, local test, solve, probe, original proof, remote/server action, solver default, PR or canonical decision artifact was changed by this audit.
