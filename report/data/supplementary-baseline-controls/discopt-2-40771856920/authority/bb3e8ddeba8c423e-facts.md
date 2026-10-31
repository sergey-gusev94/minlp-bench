# Discopt baseline control 2, 40771856920: complete data facts

Assigned raw/reference/class/scalar/process and provenance checks PASS. All 3218 classifications reconcile with the recorded checker. There are no wrong-result flags, errors or lost finishes. Verified solves change 608→609 and total finishes 609→610, including one unchanged unverified case. The sole clear gained finish is MAXCSP. This run is an unchanged-source temporal control, not a feature ON/OFF comparison or a default recommendation.

All 1609 precise uncapped wall pairs were checked, including limits and kills. None meets both CAND>2×BASE and CAND−BASE>5 seconds. Two increases above five seconds and all 36 directional adverse quality cases remain explicit below and in complete machine records.

## Source, profile and one reused BASE

Both actual arms are Discopt `8740242d1688072bd9b444cc106a5b2370ccad86`, with empty options. Actual metadata records harness `255831890a6a446257916e8f9e2df039976a9456`, full 1609, 60 seconds, 24 workers, automatic placement (`cpus:null`), 16000 MB and no fresh BASE. Every raw record explicitly has `cpu:null`; this does not establish physical placement, occupancy or isolation.

The four report files are `/home/sgusev/worktrees/minlp-campaign-report/report/data/discopt-baseline-control-2/40771856920/{summary.json,instances.csv,report.md,run.json}`. Raw records are `/home/sgusev/work/minlp-campaign/downloads/40771856920/bench-40771856920/results.jsonl`, SHA-256 `398d35111990ff7e977df9896ab0084d57737a2645e8e21b92ad8f09c12766a2`. Metadata SHA-256 is `cc0da2f354a1adc1c027bc9fa44d31f44de48a2cedc2ee6925f6098e754e451a`. All four report copies match their external originals. actual-input-hashes-v1.json freezes all five input hashes before the complete audit.

Every BASE raw object and every BASE CSV/reference field matches origin 40616068911 exactly. The separate identity review also checks all BASE raw lines and all 16090 CSV strings. Host `dantzig.ecn.purdue.edu`, platform, recipe `ef1da1dff85c`, profile and original measured finish `2026-10-28T00:26:20.770985` agree. This is one reused BASE observation. The CAND is a new baseline measurement; repeated BASE copies do not add samples. The current recorded server window `2026-10-28T18:01:48.551920`→`2026-10-28T18:48:23.900345` is retained verbatim, without a time-zone conversion or identical-machine-activity assumption.

The earlier first control remains original run 40644002760. Its administrative recovery 40655812264 copied the original files and added no benchmark measurement or control slot. All first-control facts, metrics and history remain immutable. Historical 48-worker self-comparison 40441271447 remains separate from this actual 24-worker BASE. No statistical independence, confidence interval, distribution, matching noise estimate, unique scheduling cause or feature-effect estimate is inferred from these few observations.

Preparation 97847895 preserves the submitted control plan and before-dispatch plan, actual journal, preparation receipt and existing origin/control1 metadata as separate roles. The submitted run is one of the user-requested temporal controls; it is not a new feature decision, corrected-SCIP freeze or baseline-tag action. SCIP source/tag changes do not change Discopt source 874.

## All cases and descriptive selectors

There is no feature affected cohort or ON/OFF decision for this control. All 1609 cases and 3218 arm records remain primary. The unchanged 848-name aggregate-row exposure screen, SHA-256 `b469677cbc2fb94bfdafe07bc4c052a734964aac16861ae249683a6a3f7a1d83`, is reused only as a descriptive context. It is not an admitted/activated-source list or a new positive control subgroup.

The three fixed contexts—MAXCSP, ortez and util—come from the aggregate measurement’s already observed completion gains. Selector 74c8a87c was fixed before this control and remains explicitly outcome-selected, rather than an original prospective positive cohort. No names were added after seeing this run. All full-set quality and elapsed costs remain primary, regardless of these contexts.

The following score uses rounded CSV times, charges every unfinished case 60 seconds, and subtracts the one-second shift before its ratio. ROOT’s independent numerical snapshot is bound additively.

| Descriptive scope | Verified solves | Finishes | Full ratio | Common finishes / ratio |
| --- | ---: | ---: | ---: | ---: |
| Full 1609 | 608 → 609 | 609 → 610 | 0.999359287314 | 609 / 0.998539335542 |
| Original 848 exposure screen | 267 → 267 | 268 → 268 | 0.999556786986 | 268 / 0.998365934188 |

MAXCSP changes from a normal BASE time_limit return with no incumbent or bound, 61.248663177 seconds and zero nodes, to normal optimal at 44.721387898 seconds and one node. CAND objective 0.0 and bound −1.007105427357608e−12 pass saved primal/dual zero. The finished arm is below 55 seconds, so the gained finish is clear. There are no borderline flips or losses. The gain remains in full totals and lies outside the original 848 exposure screen.

| Fixed prior context | Current status | Incumbent | Bound | Nodes | Actual seconds | D1 fresh CAND seconds |
| --- | --- | --- | --- | --- | --- | ---: |
| maxcsp-geo50-20-d4-75-36 | time_limit → optimal | missing → 0.0 | missing → -1.007105427357608e-12 | 0.0 → 1.0 | 61.24866317701526 → 44.721387898083776 | 44.670272084 |
| ortez | feasible → feasible | -9532.039052964714 → -9532.039052964714 | -9564.043506574411 → -9633.159261379229 | 117.0 → 117.0 | 60.49443694902584 → 60.44764834991656 | 60.446138171 |
| util | feasible → feasible | 1000.7242316556276 → 1000.7242316556276 | 999.553899046543 → 999.553899046543 | 239.0 → 239.0 | 61.657767459983006 → 61.34552867896855 | 61.757321990 |

The D1 fresh CAND also finishes MAXCSP at 44.670272084 seconds with the same reported status, objective, bound and one node. Ortez and util remain paired limits in both controls. Ortez keeps the same incumbent while its current bound is weaker than the reused BASE; util’s displayed incumbent/bound/node tuple matches BASE and D1. These observations are descriptive, without identical-execution, causal or feature-attribution claims. They do not create extra cached BASE samples or new selectors.

## Every raw class, scalar and process

Classification, tolerance, comparison, gap and score definitions are extracted from actual recorded Git object `255831890a6a446257916e8f9e2df039976a9456:bench.py`. The worker contract, full-set list and pinned reference checksum are retained from that same revision; the current working checker is not substituted. All raw classes, CSV scalars, reference pairs, summaries and paired-limit quality entries reconcile. No nonfinite scalar, negative time, invalid node, own-incumbent/bound inconsistency, unexpected version/concurrency marker or process/class issue was found. Valid negative objectives and bounds remain intact.

| Class | BASE | CAND |
| --- | ---: | ---: |
| solved | 608 | 609 |
| unverified | 1 | 1 |
| limit | 1000 | 999 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Each arm has 1605 normal zero-return records and the same four return-code−9 kills: acopf_caseactivsg70k_qcqp, autocorr_bern30-30, watercontamination0202 and watercontamination0303. The acopf record retains a parsed time_limit status, zero nodes and load/solver times before being killed; the other three have no parsed status. All remain limits. Retained declared-bound warnings and dense-LP cap fallback diagnostics are not newly classified errors. Every killed wall remains uncapped in the all-case cost scan.

Ball_mk4_15 remains unverified infeasible in both arms. Its reference primal is absent and its reference dual is finite 58.828859, so the saved references do not confirm infeasibility. Shared Discopt version 0.9.1.dev0 and concurrency marker 0 are consistency markers, not unique source identity. Complete ordinary logs, final original point vectors and whole-call traces cannot be reconstructed from these scalar records. The data PASS is not a new original-point or global solver-correctness proof.

## Every actual elapsed cost

The severe scan uses all precise uncapped wall pairs across every result class, with both conditions CAND>2×BASE and CAND−BASE>5 seconds. None qualifies. These two increases above five seconds remain visible:

| Instance | Actual seconds | Increase | Ratio | Nodes | Class |
| --- | ---: | ---: | ---: | --- | --- |
| edgecross24-057 | 60.79427027399652 → 75.81139812292531 | 15.017127849 | 1.247015513 | 2.0 → 2.0 | limit → limit |
| mpbp_07 | 60.79450918920338 → 66.09868598915637 | 5.304176800 | 1.087247629 | 3.0 → 3.0 | limit → limit |

Both are normal limited returns and have ratios below two. Matching displayed node counts does not establish identical whole execution. The scoring cap does not remove these actual elapsed costs, and no timing or scheduling cause is assigned.

## Complete paired-limit quality and adverse cases

All 999 paired limits and 957 cases with a known reference feasible value remain in the machine record. Every summary entry recomputes exactly:

| Quantity | BASE | CAND |
| --- | ---: | ---: |
| Parsed incumbents | 564 | 562 |
| Mean final gap | 0.818454774004 | 0.818632943087 |
| Mean primal gap | 0.463066207814 | 0.463584493677 |
| Mean dual gap | 0.700763295198 | 0.699862008784 |

Incumbents improve/worsen/match/are absent in both on 8/4/553/434 cases. Bounds do so on 53/33/654/259. Four worse incumbents and 33 weaker bounds overlap on oil, giving 36 distinct directional adverse cases. Every one appears in all-adverse.md with direct original-sense values, references and raw anchors. All 999 rows retain finite/missing flags, gaps, process fields and nodes. Mean dual-reference gap improves, while final and primal-reference gaps worsen, and two fewer cases have parsed incumbents. This is not uniform quality improvement.

| Worse incumbent | BASE → CAND | Nodes | Reference primal |
| --- | ---: | ---: | ---: |
| kan_r3_h1_n4 | 26.75165269993721 → missing | 3.0 → 3.0 | 0.002781237224 |
| oil | -0.8513762064704307 → missing | 15.0 → 3.0 | -0.9325081663 |
| sfacloc1_3_80 | 8.532742949476514 → 8.77202191785124 | 31.0 → 15.0 | 8.523067051 |
| sfacloc1_4_80 | 11.249390697207176 → missing | 31.0 → 7.0 | 7.879100964 |

Kan_r3_h1_n4, oil and sfacloc1_4_80 actually lose parsed incumbents; sfacloc1_3_80 retains a worse finite value. Faclay35 gains an incumbent. The three disappearances and one appearance explain 564→562. The first three lost-incumbent cases still retain finite bounds, including zero for sfacloc1_4_80. Oil also weakens its finite bound; this is the only incumbent/bound directional overlap.

Two finite bounds actually disappear: autocorr_bern35-35fix loses −1479592.0000000007 and chp_shorttermplan2d loses −1877077.0502644856. Other weaker values remain distinguished from absence. In particular qap’s newly available near-zero bound is finite. A finite zero or a reference gap of one is never treated as a missing bound. Every weaker-bound row and its reference status remains in the complete adverse table.

## Data result and boundaries

The assigned recorded-data checks PASS with no unresolved correctness or provenance finding. Independent full raw and ROOT numerical reviews retain separate receipts. This is descriptive control evidence, not a feature ON/OFF recommendation, freeze/cache acceptance, source claim, tag move, hold release, global gate judgment or extra measurement request. Root/coordinator retain their standing authority.

No source/proof/census/test/solver/probe/variant/remote/server operation was performed. D1 original/recovery evidence, failed source 820, repaired-source 407714 and all feature packets remain immutable. Supporting prose/index packaging binds the same completed data additively and is not an extra dispatch gate.
