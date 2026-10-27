# Nine current measured recommendations

These outcomes are recommendations under the user’s no-merge instruction. All nine PRs remain unmerged and runtime defaults are unchanged. The later integer-quadratic float-helper concern was resolved by two independent exact-arithmetic contract readings; its original ON remains current, with no source change or repeat. Each run uses its solver’s frozen baseline, full 1609, 60 seconds, 48 workers and the exact declared option. Discopt baseline is 8740242d1688072bd9b444cc106a5b2370ccad86 with self-comparison 40441271447; SCIP baseline is a767087e2e1cc3908eb4fbb9581b2336a9a4529b with self-comparison 40077599340. The eight Discopt decisions have no wrong/error result, loss or borderline flip. The native Boolean decision retains its five inherited wrong/seven inherited errors and two unexplained borderline losses; it has no new correctness failure. HiGHS has one explained slowdown exceeding 2× and costing more than 5 seconds; its real cost is retained in the accepted tradeoff.

| Feature | Run | Full finished base/candidate | Full SGM base/candidate (s) | Full ratio | Common-finished ratio | Affected result | Recommendation |
|---|---|---:|---:|---:|---:|---|---|
| integer-energy | 40456908790 | 605/605 | 23.281523/23.295199 | 1.000587 | 1.001850 | 6 cases; 6 → 6 finished; SGM ratio 0.975961 | off |
| grid-counts | 40457246063 | 605/610 | 23.281523/23.035832 | 0.989447 | 0.998658 | 6 cases; 1 → 6 finished; SGM ratio 0.035397 | on |
| diagonal-attainment | 40457775266 | 605/605 | 23.281523/23.294704 | 1.000566 | 1.001783 | nvs09: 9.93 → 0.67 s; 31 → 0 nodes | on |
| integer-quadratic | 40463321645 | 605/605 | 23.281523/23.172714 | 0.995326 | 0.985343 | 15 cases; 15 → 15 finished; SGM ratio 0.379884 | on |
| HiGHS node LP | 40526250898 | 605/607 | 23.281523/23.277282 | 0.999818 | 1.003688 | all 1609; two clear gains; nous1 +27.45 s | on |
| Boolean elimination | 40533898819 | 605/616 | 23.281523/22.707080 | 0.975326 | 0.990086 | 114 cases; 38 → 49 finished; ratio 0.687324 | on |
| Potts elimination | 40537297722 | 605/605 | 23.281523/23.276981 | 0.999805 | 0.999386 | 24 cases; 21 → 21 finished; ratio 0.942211 | on |
| SCIP Boolean quotient | 40540761157; initial 40526279754 also used | 796/810 | 13.403075/12.764432 | 0.952351 | 0.977365 | 55 cases;14 →29 finished; ratio 0.239997 | off; unexplained losses |
| Reflection-section rescue | 40544625075 | 605/610 | 23.281523/23.064243 | 0.990667 | 1.000993 | 6 cases; 1 → 6 finished; ratio 0.052897 | on |

Energy’s six affected candidate times and ratio 0.9759607107 exactly match the unchanged-baseline affected observations. Its numerical on default is overridden to off. Grid’s six-case ratio is 0.0353974444 versus self-noise 1.0011703416; five unfinished cases become solved, with no losses. `graphpart_clique-30` ended feasible at 39.73 s in the base, so it must not be described as a 60-second timeout.

Diagonal’s numerical default is off because one case does not justify an aggregate subset threshold. The accepted on judgment is limited to nvs09: 9.26 s saved, zero search nodes, unchanged 9.93 s self-comparison observations, full ratio 1.000566, no new wrong/loss/qualifying slowdown. It does not establish a broad speedup. Q03’s 15-case ratio is 0.3798836571 versus self-noise 0.9972097894; all 15 remain solved, nine move from positive nodes to zero. Its three inherited sub-tolerance primal/dual inversions are unchanged.

HiGHS adds clear completions on `ex1244` (18.79 s) and `tln6` (22.36 s), with no losses. The accepted on judgment retains `nous1` rising from 20.30 to 47.75 s (2.3522×) and a worse permitted incumbent. Repeated fixed-work local traces establish altered LP outputs/search and extra actual LP/fallback work; they do not apportion server seconds or prove server activation. The full ratio is nearly neutral and common-finished time is 0.37% worse. Its affected cohort is the full set, with every row in Appendix C.

Boolean elimination adds eleven clear zero-node completions within the predeclared 114 cases, with no loss, wrong/error, borderline flip or qualifying all-class wall-time slowdown. Its affected ratio is 0.687324 versus noise 1.000838. Separate raw classification review matches all 3,218 records; limited progress is mixed, not uniformly better.

A later public-model test of integer-quadratic returned the correct mathematical optimum zero at x=2, while the float64 convenience evaluator returned NaN on a zero-scaled long chain. Two independent contract readings confirmed that 2^1200 is finite within the exact 4096-bit dyadic-real scope and the helper is not certificate authority. No feature defect, code change or repeat follows; the original qualified ON remains current. The concern and resolution are preserved separately.

Potts elimination has no extra finished instances. Its 24-case ratio is 0.942211 versus noise 1.000708, with four named graphpart cases moving to zero nodes. Full time is effectively neutral (0.999805), and moderate increases on two larger cases remain visible. The recommendation concerns a narrow time benefit, not universal improvement.

SCIP Boolean passes the speed/completion thresholds, with 15 clear replicated target gains, 16 total gains and two borderline losses. The accepted OFF follows the separate loss-explanation gate: crudeoil_lee2_09/crudeoil_lee3_05 retain proof losses and 39.22%/40.19% node deficits without an established cause. Unchanged incumbents and near-cutoff finishes do not explain the deficit. It is a correct, beneficial feature, not a wrong-answer or no-benefit rejection. Initial b056 and main-only 964 measurements both remain USED; wastepaper4 recovery and the borderline packing gain receive no causal policy credit. No further identical repeat/source change is required.

Reflection-section rescue adds five clear official completions inside its six-name cohort. Candidate times are 1.32–4.37 seconds at zero nodes, including autocorr_bern35-26 objective/bound −55288. Affected ratio 0.052897 is compared with identical subset noise 1.0. Full ratio 0.990667 improves while common-finished ratio 1.000993 remains effectively neutral. Actual baseline overruns 67.18/104.79/84.96 seconds remain visible; unfinished SGM charges 60 seconds by protocol. No loss, wrong/error, borderline flip or qualifying all-class slowdown occurs.

Each feature chapter contains every affected row, full/common-finished/noise metrics, exact run metadata, local activation and repeated off-check evidence, mathematical proof and code reviews, paired-limit diagnostics, and the accepted default-versus-judgment explanation. The JSON beside this file retains exact figures and artifact/review paths. No feature-combination claim follows from these isolated comparisons.

| Feature | Both limited | Incumbents base/candidate | Better/worse incumbents | Better/worse bounds | Mean final gap base/candidate | Mean primal gap base/candidate | Mean dual gap base/candidate |
|---|---:|---:|---:|---:|---:|---:|---:|
| integer-energy | 1004 | 554/552 | 5/6 | 66/49 | 0.824521/0.823905 | 0.473976/0.475995 | 0.704473/0.704398 |
| grid-counts | 999 | 549/549 | 4/6 | 59/40 | 0.824306/0.823679 | 0.475948/0.476371 | 0.703620/0.702393 |
| diagonal-attainment | 1004 | 554/553 | 4/3 | 51/45 | 0.824521/0.825238 | 0.473976/0.475145 | 0.704473/0.704348 |
| integer-quadratic | 1004 | 554/552 | 8/11 | 52/60 | 0.824521/0.824834 | 0.473976/0.476667 | 0.704473/0.704647 |
| HiGHS node LP | 1002 | 553/556 | 10/6 | 97/40 | 0.825029/0.818317 | 0.473781/0.470905 | 0.705929/0.694297 |
| Boolean elimination | 993 | 543/543 | 3/4 | 49/41 | 0.825321/0.826077 | 0.479440/0.479380 | 0.703921/0.703836 |
| Potts elimination | 1004 | 554/555 | 9/8 | 54/49 | 0.824521/0.824337 | 0.473976/0.474444 | 0.704473/0.704654 |
| SCIP Boolean repeat | 785 | 619/618 | 5/2 | 68/71 | 0.644813/0.645535 | 0.336647/0.337609 | 0.506888/0.506705 |
| Reflection-section rescue | 999 | 550/551 | 7/5 | 61/48 | 0.823757/0.822933 | 0.475387/0.474684 | 0.703048/0.702698 |

Limit-stopped changes are recorded without causal attribution. The declared targets are finished in the candidate; these paired-limit counts include other models and varying time-limited work. The baseline self-comparison itself varies limit incumbents and bounds.
