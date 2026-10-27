Independent data audit: SCIP grid counts, run 40526309748

Direct CSV calculations confirm four clear new completions in the declared six-instance cohort, one additional borderline gain outside it and two borderline losses outside it. Full finished count rises 796 to 799. There is no qualifying >2x and >5-second slowdown across all 1609 raw pairs or common finished pairs, and no new wrong/error or reference-direction anomaly. The root/author handles the loss-mechanism investigation; this audit does not assign an unobserved cause.

The portable standard-library script is `baseline-audit/scip_grid_review.py`. It imports no report calculator or harness function. Reproduce with:

```
python scip_grid_review.py /path/to/report --output audit.json \
  --raw-jsonl /path/to/40526309748/results.jsonl \
  --cross-run-csv /path/to/scip-boolean-lowreach/40526279754/instances.csv
```

The last two arguments are optional. CSV computations are separate from the original raw-record error diagnostic check and the cross-run observation. Output `report-data-review-scip-grid.json` retains every affected paired row and same-cohort noise row, every completion flip, wrong/error row, every changed paired-limit value, numerical checks and input hashes. No solver, tests, build or shared report edit was performed.

Metadata matches the declaration: candidate `fd6257cc8352f7ed0f103590f9a24d74f1de5227`, branch `feat/grid-counts`, only option `presolving/gridcounts/enabled=TRUE`; frozen base `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`, no options. Full 1609, 60 seconds, 48 workers, 16000 MB, CPUs 0--47, recipe `ec76801e5129`, harness `e8843128c3c362e74ff9658ec190a2cfb4e2a9da`, host dantzig. The run spans 2026-10-27T11:44:12.428377 to 12:03:45.617112. Every base CSV field exactly matches stored self-comparison 40077599340, measured 2026-10-24T05:03:28.471340. The prospective declaration contains exactly six unique full-set names; it is not replaced by a post hoc subgroup.

SGM uses a one-second shift, rounded CSV times for solved/unverified and 60 seconds for every other class:

| View | Finished base/candidate | Gains/losses | SGM base/candidate (s) | Ratio |
|---|---:|---:|---:|---:|
| Full1609 |796/799|5/2|13.4030753135 /13.2321549391|0.9872476748|
| Common finished794 |794/794|--|2.2734375088 /2.2608554827|0.9944656380|
| Affected6 |2/6|4/0|25.1189927247 /0.0596574344|0.0023749931|
| Affected common finished2 |2/2|--|3.7886114898 /0.0300000000|0.0079184683|
| Self full1609 |796/796|0/0|13.4030753135 /13.3964813326|0.9995080248|
| Self common finished796 |796/796|--|2.2975592132 /2.2945083236|0.9986721171|
| Self same affected6 |2/2|0/0|25.1189927247 /25.1339306816|1.0005946877|
| Self affected common2 |2/2|--|3.7886114898 /3.7968322881|1.0021698710|

The artifact's full raw-time SGM 13.4093982201->13.2389709206, ratio 0.9872904588, differs because it uses unrounded times. All generated report metrics match the independent CSV calculations. Full classes are 796 solved/801 limit/5 wrong/7 error versus 799/798/5/7, with no unverified results. All 794 common-finished status/objective/bound fields are exactly identical. Only two common-finished node counts change: graphpart_clique-20 and-30 become zero. Outside the cohort, finished counts 794->793, all three completion flips are borderline, full SGM ratio is 1.0000135471 and common 792 ratio is 1.0000283842. That neutral aggregate does not erase the losses.

Every declared affected row is below. All candidate statuses are optimal, objectives equal bounds, times range 0.03--0.11 seconds, and nodes are zero:

| Instance | Base class/time(s)/nodes | Candidate time(s)/nodes | Base objective/bound | Candidate objective=bound |
|---|---|---|---|---:|
|graphpart_clique-20|solved/0.97/111.0|0.03/0.0|147.0/147.0|147.0|
|graphpart_clique-30|solved/10.64/384.0|0.03/0.0|495.0/495.0|495.0|
|graphpart_clique-40|limit/60.13/601.0|0.06/0.0|1501.0/694.75|1183.0|
|graphpart_clique-50|limit/60.07/425.0|0.06/0.0|3068.0/776.5|2312.0|
|graphpart_clique-60|limit/60.1/138.0|0.07/0.0|6764.0/496.75520582417|3990.0|
|graphpart_clique-70|limit/60.13/118.0|0.11/0.0|12644.0/535.739287378548|6348.0|

The four clear gains remain limits in both baseline self arms. Both earlier solved cases also improve substantially. These are measured current server outcomes; no archived or local timing is reused. The candidate objectives match the pinned feasible values. In graphpart_clique-70 the old known dual is 4925 rather than 6348; a candidate proof at the feasible value 6348 does not conflict with that weaker old bound. Scalar agreement alone is not an independent original-model proof or server activation trace; separate feature mathematics/code and local activation evidence remain necessary.

Every remaining completion flip is borderline:

| Case | Base class/status,time,nodes | Candidate class/status,time,nodes | Candidate objective/bound |
|---|---|---|---|
| p_ball_30b_5p_3d_m |limit/time_limit,60.04s,11124|solved/optimal,59.92s,11498|8.218287544216 /8.218287544216|
| crudeoil_lee2_09 |solved/optimal,59.87s,204|limit/time_limit,60.06s,126|101.174566259022 /102.800238963156|
| crudeoil_lee3_05 |solved/optimal,59.77s,413|limit/time_limit,60.07s,247|85.4489133394566 /85.903516335253|

The finished-arm times exceed 55 seconds. Both lost candidates retain the baseline incumbent; both crudeoil models maximize, so their upper bounds are correctly oriented. In self-comparison both finish: crudeoil_lee2_09 takes 59.87/59.98 seconds at 204 nodes in both; crudeoil_lee3_05 takes 59.77/59.73 at 413 nodes. P_ball remains limited in both self arms at 60.04/60.07 seconds and 11124/11119 nodes. The self comparison has no flip; this audit does not classify the new losses as demonstrated baseline noise.

The same crudeoil names also lost completion in SCIP Boolean run 40526279754, but the saved candidate results are not identical across the two feature runs:

| Case | Grid candidate | Boolean candidate |
|---|---|---|
| crudeoil_lee2_09 |60.06s,126nodes, incumbent101.174566259022,bound102.800238963156|60.07s,115nodes, same incumbent and bound|
| crudeoil_lee3_05 |60.07s,247nodes, incumbent85.4489133394566,bound85.903516335253|60.08s,109nodes, same incumbent,bound86.3133863636369|

This is a cross-run observation, not an attribution to noise, feature activity or an exact common search. The independent script retains both entire rows and hashes the compared Boolean CSV. Repeated names alone do not explain the losses.

All five wrong rows and seven errors are inherited unchanged in class/status/objective/bound/nodes across grid base, grid candidate and both self arms. Each wrong result has status optimal and equal objective/bound. The individual known discrepancies remain:

| Case | Objective=bound | Nodes | README explanation |
|---|---:|---:|---|
| emfl050_5_5 |18.9135980590373|1|Listed feasible18.91165289 is below the proven exact optimum; bound/reference difference0.0019451690373 exceeds tolerance0.001892165289.|
| ex7_3_5 |1.20593672543405|6755|Tolerance-feasible point; below known dual1.206653048 by0.00071632256595, tolerance0.0001216653048.|
| hybriddynamic_fixedcc |1.47352686807125|1|Tolerance-feasible point; below dual1.473777778 by0.00025090992875, tolerance0.0001483777778.|
| hybriddynamic_varcc |1.53587537971815|1273|Tolerance-feasible point; below dual1.536415161 by0.00053978128185, tolerance0.0001546415161.|
| sepasequ_convent |481.120332550933|7|README describes a481.12 point with about1.6e-8 constraint violation versus bounds around482.50; below dual482.4997952 by1.379462649067, tolerance0.04825097952.|

The repository README attributes the middle three cases to original constraint violations up to about1e-6 within SCIP's feasibility tolerance. This audit matches those explanations to unchanged scalar results; it does not revalidate the historical points. All beyond-tolerance reference-direction checks are confined to these same five inherited instances. There is no strict primal/dual inversion anywhere in this run.

All seven inherited errors have status=null,nodes=null,killed=false. Original saved raw records show the same diagnostic causes and process return codes in base and candidate:

| Error | Return code and diagnostic | Last parsed objective/bound |
|---|---|---|
| ann_compressor_tanh |0; reader unsupported:tanh, then no problem exists|missing/missing|
| ann_cumene_tanh |0; same tanh reader refusal|missing/missing|
| ann_fermentation_tanh |0; same tanh reader refusal|missing/missing|
| ann_peaks_tanh |0; same tanh reader refusal|missing/missing|
| fuzzy |0; reader unsupported:vararg expression, then no problem exists|missing/missing|
| batchs201210m |255; `(node 688) unresolved numerical troubles in LP 2021 cannot be dealt with`; ends `SCIP Error (-6): error in LP solver`|2295891/2287345|
| wastewater12m2 |255; `(node 1616) unresolved numerical troubles in LP 8016 cannot be dealt with`; same final error(-6)|2354.342/693.0847|

Both numerical messages originate at `[solve.c:4207]`. Numbers 2021/8016 identify LPs, not error codes. Native SCIP error code is -6; process return code is 255. The finite pairs are parsed progress values, not final optimality claims; neither conflicts with references. Raw path is `campaign/downloads/40526309748/bench-40526309748/results.jsonl`, selected by name and arm; complete corresponding records and raw hash are in this audit's JSON. Full output tails differ in paths/progress times and are not claimed byte-identical. Raw hard-kill counts 6/6 match the summary, with none among these seven errors.

Paired-limit counts and gap means recompute exactly:

| Quantity | Base | Candidate |
|---|---:|---:|
| Paired limits |796|796|
| With known feasible reference |754|754|
| Incumbents available |630|629|
| Mean final gap |0.644557370229|0.645247103011|
| Mean primal reference distance |0.333428837351|0.334347766998|
| Mean dual reference distance |0.508381714000|0.508258022618|

Incumbents are 8 better/4 worse/618 same/166 missing in both. Bounds are 70 better/89 worse/577 same/60 missing in both. Final/primal means worsen slightly, while dual mean improves slightly. No affected instance is limited in both candidate and base. On exactly the same 796 names, baseline self-comparison has 630->628 incumbents, 2 better/5 worse, bound 70 better/65 worse, and mean final gaps 0.644557370229->0.645600971044. Changed-value inventories use pinned objective senses and are retained in JSON; reference distance to a known feasible value is not a signed optimality shortfall. These are descriptive clock-limited outcomes, not per-row causal proofs.

Conditional on accepting the separate two-loss investigation, four clear additional completions, no new wrong results and full ratio below 1.01 support the protocol's numerical ON recommendation. The raw net gain is 3; excluding borderline flips leaves 4 clear gains and no clear loss. This audit supplies no runtime-default change or merge authorization. Single measurements, older reused base, exposed development set, no held-out set, scalar rather than full-point reference checks and unmeasured feature interactions remain limitations. No broad claim beyond this isolated measured revision is made.

A separate independent child review agrees on inherited wrong/error identities, available native diagnostics and the noncausal crudeoil cross-run observations; its receipt is `report-data-review-grid-correctness.md/json`.
