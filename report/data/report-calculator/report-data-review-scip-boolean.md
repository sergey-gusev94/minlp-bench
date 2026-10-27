Independent data review: SCIP Boolean lowreach, run 40526279754

The independent calculations match the generated report analysis. The decision comparison has 15 clear new completions in the declared cohort, one additional borderline gain outside it, and three borderline losses outside it. There are no qualifying >2x and >5-second slowdowns, no new wrong/error classifications and no new reference-direction anomaly. The root/author's separate investigation must explain the three losses before the recommendation is settled; this data review does not invent their causes or change the default.

Reproduction uses only Python's standard library and direct CSV calculations, with the pinned `objective-senses.csv`; no report-calculator or harness functions are imported. The portable command is:

```
python scip_boolean_review.py /path/to/report --output audit.json \
  --raw-jsonl /path/to/40526279754/results.jsonl
```

The script is `baseline-audit/scip_boolean_review.py` in the campaign directory. Its JSON output is `report-data-review-scip-boolean.json`; it retains all 55 affected paired rows, the same-cohort noise rows, every gain/loss/wrong/error, every changed paired-limit value, numerical anomaly checks and input hashes. Raw JSONL is optional and used separately only for inherited-error diagnostics and hard-kill counts. No solver, tests, build or shared report edit was performed.

Metadata is correct: candidate `b056113e71052358c3950b30ba12d7ac83f466c3`, branch `feat/boolean-lowreach`, only option `presolving/booleanlowreach/enabled=TRUE`; frozen base `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`, no options. Full 1609, 60 seconds, 48 workers, 16000 MB, CPUs 0--47, recipe `ec76801e5129`, harness `e8843128c3c362e74ff9658ec190a2cfb4e2a9da`. Every base CSV field exactly matches self-comparison 40077599340, reused from its 2026-10-24T05:03:28.471340 measurement. The new run ran 2026-10-27T11:23:54.689537 to 11:43:12.076005 on dantzig. The declaration has 55 unique names, all in full. It is the prospective declaration; no post hoc subgroup replaces it.

SGMs use a one-second shift, rounded CSV times for solved/unverified results and 60 seconds for every other class:

| View | Finished base/candidate | Gains/losses | SGM base/candidate (s) | Ratio |
|---|---:|---:|---:|---:|
| Full1609 |796/809|16/3|13.4030753135 /12.7609856155|0.9520938529|
| Common finished793 |793/793|--|2.2615246561 /2.2085984321|0.9765971050|
| Affected55 |14/29|15/0|27.3331016581 /6.5454263806|0.2394688485|
| Affected common finished14 |14/14|--|1.9989915338 /0.2431979202|0.1216603053|
| Self full1609 |796/796|0/0|13.4030753135 /13.3964813326|0.9995080248|
| Self common finished796 |796/796|--|2.2975592132 /2.2945083236|0.9986721171|
| Self same affected55 |14/14|0/0|27.3331016581 /27.3462369221|1.0004805625|
| Self affected common14 |14/14|--|1.9989915338 /2.0044572791|1.0027342513|

The artifact's unrounded full means 13.4093982201 and 12.7685360510, ratio 0.9522079844, differ only because its raw times retain more precision. Full classes are 796 solved/801 limit/5 wrong/7 error versus 809/788/5/7; no unverified results. All 793 common-finished statuses, objectives and bounds are exactly identical. Only 8 common-finished node counts change, all inside the declared cohort. Outside the cohort, finished counts 782->780 and SGM ratio 0.9995793008; all four completion flips there are borderline. This near-neutral outside view does not erase the losses.

The 15 clear gains are the named autocorr rows in the affected table below, with candidate times 0.03--0.21 seconds and zero B&B nodes. All remain limits in both self-comparison arms. The extra gain and all losses are retained individually:

| Case | Base class/status,time,nodes | Candidate class/status,time,nodes | Self-comparison times/nodes |
|---|---|---|---|
| p_ball_30b_5p_3d_m |limit/time_limit,60.04s,11124|solved/optimal,59.91s,11498|limit60.04/60.07s,11124/11119|
| crudeoil_lee2_09 |solved/optimal,59.87s,204|limit/time_limit,60.07s,115|solved59.87/59.98s,204/204|
| crudeoil_lee3_05 |solved/optimal,59.77s,413|limit/time_limit,60.08s,109|solved59.77/59.73s,413/413|
| wastepaper4 |solved/optimal,57.97s,18671|limit/time_limit,60.03s,18660|solved57.97/58.27s,18671/18671|

All four satisfy the >55-second finished-arm borderline rule. The three lost candidates retain the baseline's incumbent, but no longer close its gap. Their candidate bounds are 102.800238963156, 86.3133863636369 and 0.000239792779951497 respectively. The first two are maximization models, so upper bounds above their incumbents are correctly oriented; the last is minimization. The raw paired values are valid under reference checks. The self comparison has no flip, so this review does not simply label the losses measured baseline noise. Numerical gate ON would be supported by 15 clear gains and the full ratio once the root accepts the separate loss explanations.

All five wrong rows are inherited unchanged in class/status/objective/bound/nodes across feature base, feature candidate and both self arms. Their status is optimal and objective equals bound in all four records. The repository root README explains each historical reference/tolerance discrepancy; this audit attributes those explanations rather than rechecking the original solution points:

| Case | Objective=bound | Nodes | Reference issue recorded in README |
|---|---:|---:|---|
| emfl050_5_5 |18.9135980590373|1|Listed feasible18.91165289 lies below the proven exact optimum; bound exceeds it by0.0019451690373, above tolerance0.001892165289.|
| ex7_3_5 |1.20593672543405|6755|Tolerance-feasible point; objective below reference dual1.206653048 by0.00071632256595, tolerance0.0001216653048.|
| hybriddynamic_fixedcc |1.47352686807125|1|Tolerance-feasible point; below dual1.473777778 by0.00025090992875, tolerance0.0001483777778.|
| hybriddynamic_varcc |1.53587537971815|1273|Tolerance-feasible point; below dual1.536415161 by0.00053978128185, tolerance0.0001546415161.|
| sepasequ_convent |481.120332550933|7|README records a481.12 point with about1.6e-8 constraint violation versus bounds around482.50; below dual482.4997952 by1.379462649067, tolerance0.04825097952.|

The three middle README cases allow original constraint violations up to about1e-6 within SCIP's feasibility tolerance. Every beyond-tolerance reference-direction check is confined to those same five inherited wrong instances; there is no new one. There is no strict primal/dual inversion anywhere in this run. An independent child reviewer also reproduced all 12 inherited wrong/error identities and the exact decimal tolerance checks in `report-data-review-boolean-correctness.md/json`.

All seven errors also retain identical class/status/objective/bound/nodes in all four CSV arms. The original server JSONL separately confirms the same process causes in feature base and candidate. Each has status=null,nodes=null,killed=false. Full output tails are retained in this audit's JSON under `raw_error_diagnostic_check`, keyed by instance and arm; they are not asserted byte-identical because paths and progress timings differ.

| Error | Process return code, diagnostic | Last parsed objective/bound |
|---|---|---|
| ann_compressor_tanh |0; reader `unsupported: tanh`, then `no problem exists`|missing/missing|
| ann_cumene_tanh |0; same tanh reader refusal|missing/missing|
| ann_fermentation_tanh |0; same tanh reader refusal|missing/missing|
| ann_peaks_tanh |0; same tanh reader refusal|missing/missing|
| fuzzy |0; reader `unsupported: vararg expression`, then `no problem exists`|missing/missing|
| batchs201210m |255; `(node 688) unresolved numerical troubles in LP 2021 cannot be dealt with`; ends `SCIP Error (-6): error in LP solver`|2295891/2287345|
| wastewater12m2 |255; `(node 1616) unresolved numerical troubles in LP 8016 cannot be dealt with`; same final error(-6)|2354.342/693.0847|

For both numerical failures the diagnostic is emitted at `[solve.c:4207]`. The numbers 2021/8016 identify LPs in that message; they are not error return codes. The native SCIP error code is -6 and the process return code is 255. The finite objective/bound pairs are parsed progress values, not a final optimality claim; neither conflicts with references. Raw path: `campaign/downloads/40526279754/bench-40526279754/results.jsonl`, records selected by name and arm. Raw hard-kill counts are 6 in each arm, agreeing with the summary; none of these seven error records was killed.

Paired limits are independently computed on the same 785 names; they match every summary count and all three mean gaps exactly at the recorded precision:

| Quantity | Base | Candidate |
|---|---:|---:|
| Instances |785|785|
| With known feasible reference |743|743|
| Incumbents available |619|616|
| Mean final gap |0.644812970726|0.646528245541|
| Mean primal reference distance |0.336647413289|0.338959077526|
| Mean dual reference distance |0.506887954291|0.506806000907|

Incumbents: 6 better, 6 worse, 607 same, 166 missing in both. Bounds: 72 better, 81 worse, 571 same, 61 missing in both. Final/primal means worsen slightly; dual mean improves slightly. On exactly the same 785 names the baseline self-comparison has 619->617 incumbents, 2 better/5 worse, bounds 69 better/64 worse, and mean final gaps 0.644812970726->0.645883793159. These are descriptive clock-limited diagnostics, not deterministic off-check failures or independently proven per-row causes. On the 26 affected paired limits all 26 incumbents agree; bounds are 4 better/1 worse/20 same/1 missing. Full changed-row inventories and original objective senses are in JSON.

Every declared affected row follows. Times, node counts, objectives and bounds are the original CSV values; S/L mean solved/limit. A prospective cohort includes attempted refusals and unchanged cases. Zero nodes alone does not supply a server activation log.

| Instance | Class base/cand | Time base/cand(s) | Nodes base/cand | Objective base/cand | Bound base/cand |
|---|---|---:|---:|---|---|
|autocorr_bern20-03|S/S|0.03/0.03|1.0/0.0|-72.0/-72.0|-72.0/-72.0|
|autocorr_bern20-05|S/S|2.07/0.03|1400.0/0.0|-416.0/-416.0|-416.0/-416.0|
|autocorr_bern20-10|S/S|22.55/0.06|3630.0/0.0|-2936.0/-2936.0|-2936.0/-2936.0|
|autocorr_bern20-15|L/S|60.06/0.06|2783.0/0.0|-5952.0/-5960.0|-8622.0/-5960.0|
|autocorr_bern25-03|S/S|0.03/0.03|1.0/0.0|-92.0/-92.0|-92.0/-92.0|
|autocorr_bern25-06|S/S|38.73/0.03|16929.0/0.0|-960.0/-960.0|-960.0/-960.0|
|autocorr_bern25-13|L/S|60.09/0.06|650.0/0.0|-7992.0/-8148.0|-15170.6666666667/-8148.0|
|autocorr_bern25-19|L/L|60.07/60.11|28.0/28.0|-13388.0/-13388.0|-49850.0/-49850.0|
|autocorr_bern25-25|L/L|60.13/60.12|15.0/15.0|-6220.0/-6220.0|-56264.8888888889/-56264.8888888889|
|autocorr_bern30-04|S/S|5.42/0.03|2083.0/0.0|-324.0/-324.0|-324.0/-324.0|
|autocorr_bern30-08|L/S|60.1/0.06|3109.0/0.0|-2952.0/-2952.0|-6120.57142857143/-2952.0|
|autocorr_bern30-15|L/S|60.11/0.11|23.0/0.0|-13960.0/-15744.0|-62299.9999999999/-15744.0|
|autocorr_bern30-23|L/L|60.13/60.13|4.0/4.0|0.0/0.0|-178657.916666666/-178657.916666666|
|autocorr_bern30-30|L/L|60.18/60.17|2.0/2.0|-4475.0/-4475.0|-162380.0/-162380.0|
|autocorr_bern35-04|S/S|12.49/0.03|2563.0/0.0|-384.0/-384.0|-384.0/-384.0|
|autocorr_bern35-09|L/S|60.08/0.06|567.0/0.0|-4828.0/-5108.0|-15700.0/-5108.0|
|autocorr_bern35-18|L/L|60.12/60.11|6.0/6.0|-5768.0/-5768.0|-180516.888888889/-180516.888888889|
|autocorr_bern35-26|L/L|60.18/60.22|1.0/1.0|0.0/0.0|-398229.333333333/-398229.333333333|
|autocorr_bern35-35fix|L/L|60.22/60.22|1.0/1.0|0.0/0.0|-305917.333333333/-305185.444444444|
|autocorr_bern40-05|L/S|60.08/0.03|13423.0/0.0|-936.0/-936.0|-1410.80649526588/-936.0|
|autocorr_bern40-10|L/S|60.08/0.06|209.0/0.0|-7816.0/-8248.0|-31296.0/-8248.0|
|autocorr_bern40-20|L/L|60.18/60.17|1.0/1.0|-8208.0/-8208.0|-349381.338096314/-349381.338096314|
|autocorr_bern40-30|L/L|60.28/60.22|1.0/1.0|0.0/0.0|-829293.333333342/-829293.333333342|
|autocorr_bern40-40|L/L|60.32/60.27|1.0/1.0|0.0/0.0|-753657.777777775/-753657.777777775|
|autocorr_bern45-05|L/S|60.08/0.03|11837.0/0.0|-1064.0/-1068.0|-1742.59487179487/-1068.0|
|autocorr_bern45-11|L/S|60.12/0.11|40.0/0.0|-5780.0/-12748.0|-65779.6615757664/-12748.0|
|autocorr_bern45-23|L/L|60.22/60.22|1.0/1.0|0.0/0.0|-690091.333333332/-690091.333333332|
|autocorr_bern45-34|L/L|60.31/60.33|1.0/1.0|0.0/0.0|-2277122.66666667/-2277122.66666667|
|autocorr_bern45-45|L/L|60.32/60.32|1.0/1.0|0.0/0.0|-2064416.0/-2041984.0|
|autocorr_bern50-06|L/S|60.04/0.06|894.0/0.0|-2128.0/-2160.0|-5688.23327982878/-2160.0|
|autocorr_bern50-13|L/S|60.13/0.16|5.0/0.0|-14736.0/-23792.0|-151132.0/-23792.0|
|autocorr_bern50-25|L/L|60.24/60.24|1.0/1.0|0.0/0.0|-1226554.88888889/-1316195.88944724|
|autocorr_bern50-38|L/L|60.34/60.38|1.0/1.0|-2664.0/-2664.0|-8708688.0/-8708688.0|
|autocorr_bern50-50|L/L|60.46/60.49|1.0/1.0|0.0/0.0|-6177600.0/-6177600.0|
|autocorr_bern55-06|L/S|60.07/0.06|730.0/0.0|-2288.0/-2400.0|-6959.81692469064/-2400.0|
|autocorr_bern55-14|L/S|60.12/0.16|3.0/0.0|-20904.0/-33272.0|-197762.2425305/-33272.0|
|autocorr_bern55-28|L/L|60.33/60.32|1.0/1.0|0.0/0.0|-3159803.68754426/-3096506.49777494|
|autocorr_bern55-41|L/L|60.47/60.49|1.0/1.0|-3120.0/-3120.0|-12678080.0/-12678080.0|
|autocorr_bern55-55|L/L|60.57/60.57|1.0/1.0|-5724.0/-5724.0|-8900712.0/-8900712.0|
|autocorr_bern60-08|L/S|60.07/0.06|140.0/0.0|-6088.0/-6792.0|-33188.1578947369/-6792.0|
|autocorr_bern60-15|L/S|60.17/0.21|2.0/0.0|-2993.38666666666/-45232.0|-296235.50958908/-45232.0|
|autocorr_bern60-30|L/L|60.32/60.32|1.0/1.0|-1624.0/-1624.0|-9600080.0/-9600080.0|
|autocorr_bern60-45|L/L|60.68/60.64|1.0/1.0|0.0/0.0|-18114432.0/-18114432.0|
|autocorr_bern60-60|L/L|60.81/60.82|1.0/1.0|-6844.0/-6844.0|-12980560.0/-12980560.0|
|hadamard_4|S/S|0.16/0.16|15.0/15.0|3.0/3.0|3.0/3.0|
|hadamard_5|S/S|2.52/2.47|875.0/875.0|5.0/5.0|5.0/5.0|
|hadamard_6|L/L|60.06/60.09|177.0/174.0|4.0/4.0|107.507179626971/107.507179626971|
|hadamard_7|L/L|60.22/60.53|1.0/1.0|0.0/0.0|1453.66666666669/1444.00000000002|
|hadamard_8|L/L|61.53/61.52|1.0/1.0|0.0/0.0|20160.000000001/20160.000000001|
|hadamard_9|L/L|105.96/105.44|0.0/0.0|0.0/0.0|missing/missing|
|sporttournament06|S/S|0.06/0.03|1.0/0.0|12.0/12.0|12.0/12.0|
|sporttournament08|S/S|0.36/0.36|1.0/1.0|24.0/24.0|24.0/24.0|
|sporttournament10|S/S|0.36/0.31|7.0/7.0|44.0/44.0|44.0/44.0|
|sporttournament12|S/S|0.31/0.31|3.0/3.0|68.0/68.0|68.0/68.0|
|sporttournament16|S/S|0.72/0.72|7.0/7.0|130.0/130.0|130.0/130.0|

The comparison remains one exposed run per arm, with an older reused base. No held-out or combined-feature result is supplied. CSV checks compare scalar answers to pinned references; they do not independently validate every returned original MINLP point. Local or archived timings are not used in this audit. The feature remains off on its isolated branch and its PR is unmerged; a report recommendation is a separate recorded root decision.
