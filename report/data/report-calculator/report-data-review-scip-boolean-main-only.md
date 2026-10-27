Independent data audit: SCIP Boolean main-only repeat 40540761157

The independent CSV calculations pass and match the generated main-only analysis: 15 clear affected gains, one borderline gain outside the cohort and two borderline losses outside it; 796->810 finished overall. There is no new wrong/error, beyond-tolerance reference anomaly or >2x and >5-second slowdown in any result class. The two crudeoil losses remain for the root's decision and separate mechanism assessment. The initial wastepaper4 loss is absent in the repeat. This data review does not assign a cause to that change.

The portable standard-library script is `baseline-audit/scip_boolean_main_only_review.py`:

```
python scip_boolean_main_only_review.py /path/to/report --output audit.json \
  --raw-jsonl /path/to/40540761157/results.jsonl
```

It reads saved CSV, pinned objective senses and optional original raw records, with no solver, report-calculator or harness imports. Exact Fraction wall-time comparisons implement both strict slowdown thresholds. JSON retains all 55 affected paired rows and same-cohort noise, every gain/loss/wrong/error, changed limit value, numerical check, initial/repeat comparison and input hash. No solver, tests, build or shared report edit was performed. Raw classification is independently checked by a separate portable script/receipt.

Metadata matches the repeat: candidate `96437b4f9dcb5e05418536c51bac909112791655` on feat/boolean-lowreach, exact option `presolving/booleanlowreach/enabled=TRUE`; frozen base `a767087e2e1cc3908eb4fbb9581b2336a9a4529b` with no options. Full 1609, 60 seconds, 48 workers, 16000 MB, CPUs 0--47, recipe `ec76801e5129`, harness `e8843128c3c362e74ff9658ec190a2cfb4e2a9da`, host dantzig. It ran 2026-10-27T13:13:58.171760 to 13:33:14.989361. Every base CSV field exactly matches reused self-comparison 40077599340, measured 2026-10-24T05:03:28.471340, and the retained initial 40526279754. The 55-name declaration is identical, in order, to the initial declaration. Source revisions and measurements remain distinct; the original run is not replaced by a favorable subset.

SGM uses a one-second shift, rounded CSV times for solved/unverified and 60 seconds for every other class:

| View | Finished base/candidate | Gains/losses | SGM base/candidate (s) | Ratio |
|---|---:|---:|---:|---:|
| Repeat full1609 |796/810|16/2|13.4030753135 /12.7644321852|0.9523510005|
| Repeat common794 |794/794|--|2.2734375088 /2.2219793320|0.9773654756|
| Repeat affected55 |14/29|15/0|27.3331016581 /6.5598699377|0.2399972758|
| Repeat affected common14 |14/14|--|1.9989915338 /0.2484561923|0.1242907677|
| Self full1609 |796/796|0/0|13.4030753135 /13.3964813326|0.9995080248|
| Self same affected55 |14/14|0/0|27.3331016581 /27.3462369221|1.0004805625|
| Self affected common14 |14/14|--|1.9989915338 /2.0044572791|1.0027342513|
| Initial full1609 |796/809|16/3|13.4030753135 /12.7609856155|0.9520938529|
| Initial affected55 |14/29|15/0|27.3331016581 /6.5454263806|0.2394688485|

The repeat raw-time summary full SGM 13.4093982201->12.7716617910, ratio 0.9524410851, differs only because it uses unrounded times. Classes are 796 solved/801 limit/5 wrong/7 error versus 810/787/5/7, with no unverified result. All 794 common-finished statuses, objectives and bounds match exactly; only eight node counts differ, all in the affected set. Outside the 55 cohort, 782->781 finish, all flips are borderline, and full SGM ratio 0.9997855160/common 780 ratio 0.9994252952 is near neutral. The 15 clear gains have candidate times 0.03--0.21 seconds, zero nodes and equal integer objective/bound at the pinned feasible values.

| Clear gained instance | Candidate time(s) | Objective=bound | Nodes |
|---|---:|---:|---:|
|autocorr_bern20-15|0.06|-5960.0|0.0|
|autocorr_bern25-13|0.06|-8148.0|0.0|
|autocorr_bern30-08|0.06|-2952.0|0.0|
|autocorr_bern30-15|0.11|-15744.0|0.0|
|autocorr_bern35-09|0.06|-5108.0|0.0|
|autocorr_bern40-05|0.03|-936.0|0.0|
|autocorr_bern40-10|0.06|-8248.0|0.0|
|autocorr_bern45-05|0.03|-1068.0|0.0|
|autocorr_bern45-11|0.11|-12748.0|0.0|
|autocorr_bern50-06|0.06|-2160.0|0.0|
|autocorr_bern50-13|0.16|-23792.0|0.0|
|autocorr_bern55-06|0.06|-2400.0|0.0|
|autocorr_bern55-14|0.16|-33272.0|0.0|
|autocorr_bern60-08|0.11|-6792.0|0.0|
|autocorr_bern60-15|0.21|-45232.0|0.0|

Every noncohort completion flip and the resolved initial loss remains explicit:

| Case | Frozen base | Initial candidate40526279754 | Main-only candidate40540761157 |
|---|---|---|---|
| crudeoil_lee2_09 |optimal59.87s,204nodes,obj=bound101.174566259022|limit60.07s,115nodes,sameobj,bound102.800238963156|limit60.08s,124nodes,sameobj/bound as initial|
| crudeoil_lee3_05 |optimal59.77s,413nodes,obj=bound85.4489133394566|limit60.08s,109nodes,sameobj,bound86.3133863636369|limit60.07s,247nodes,sameobj,bound85.903516335253|
| p_ball_30b_5p_3d_m |limit60.04s,11124nodes,obj8.218287544216,bound0|optimal59.91s,11498nodes,obj=bound8.218287544216|optimal59.76s,11498nodes,sameobj/bound|
| wastepaper4 |optimal57.97s,18671nodes,obj=bound0.00347914838997159|limit60.03s,18660nodes,sameobj,bound0.000239792779951497|optimal58.31s,18671nodes,sameobj/bound as base|

The two current losses and p_ball gain are borderline because their finished-arm times exceed 55 seconds. The crudeoil models maximize, so their upper bounds above the retained incumbents are correctly oriented. Both crudeoil cases still finish in self-comparison (59.87/59.98s at204nodes and59.77/59.73s at413nodes); p_ball remains limited in both self arms, and wastepaper4 finishes both at57.97/58.27s and18671nodes. These paired observations do not establish whether feature code, changed branch state, scheduling, time-budget sensitivity or another cause produced the differences.

The initial/repeat candidate class and status each change on only wastepaper4. Exact cross-run differences occur in nine objective fields, 212 bounds, 420 node counts and 957 rounded times. Such differences across two exposed clock-limited runs and different revisions are not deterministic OFF-check failures or a causal attribution. They are retained separately from each candidate-versus-frozen-base comparison. No cross-run timing ratio is used as a new feature speed claim.

All five inherited wrong rows and seven errors retain identical class/status/objective/bound/nodes across repeat base/candidate, initial base/candidate and both self arms. The original README explanations still apply individually:

| Inherited wrong case | Objective=bound | Nodes | Reference explanation |
|---|---:|---:|---|
| emfl050_5_5 |18.9135980590373|1|Listed feasible18.91165289 lies below exact optimum; scalar discrepancy0.0019451690373 exceeds check tolerance0.001892165289.|
| ex7_3_5 |1.20593672543405|6755|Tolerance-feasible point; below known dual1.206653048 by0.00071632256595, tolerance0.0001216653048.|
| hybriddynamic_fixedcc |1.47352686807125|1|Tolerance-feasible point; below dual1.473777778 by0.00025090992875, tolerance0.0001483777778.|
| hybriddynamic_varcc |1.53587537971815|1273|Tolerance-feasible point; below dual1.536415161 by0.00053978128185, tolerance0.0001546415161.|
| sepasequ_convent |481.120332550933|7|README records a481.12 point with about1.6e-8 constraint violation versus bounds around482.50; below dual482.4997952 by1.379462649067, tolerance0.04825097952.|

Those historical explanations are attributed to the repository README, not independently re-proved from original points here. Every beyond-tolerance reference-direction discrepancy is confined to these same inherited cases. There is no strict primal/dual inversion in the repeat.

The raw inherited error records have the same diagnostics in base/candidate: ann_compressor_tanh,ann_cumene_tanh,ann_fermentation_tanh andann_peaks_tanh refuse unsupported:tanh; fuzzy refuses unsupported:vararg expression, each process return 0 with no final result. Batchs201210m and wastewater12m2 return 255 and `SCIP Error (-6): error in LP solver`; exact fatal fragments at solve.c:4207 are `(node 688) unresolved numerical troubles in LP 2021 cannot be dealt with` and `(node 1616) unresolved numerical troubles in LP 8016 cannot be dealt with`, respectively. The LP numbers are identifiers, not error codes. Their last parsed objective/bound values remain 2295891/2287345 and 2354.342/693.0847. All seven have missing status/nodes and killed=false; these errors are not new feature failures. Full raw tails differ in paths/progress timing and are not asserted byte-identical.

Paired limits use 785 instances, 743 with a feasible reference. Every summary count and all gap means match exactly:

| Quantity | Base | Repeat candidate |
|---|---:|---:|
| Incumbents available |619|618|
| Mean final gap |0.644812970726|0.645535327062|
| Mean primal reference distance |0.336647413289|0.337608882521|
| Mean dual reference distance |0.506887954291|0.506705068601|

Incumbents are 5 better/2 worse/612 same/166 missing in both. Bounds are 68 better/71 worse/586 same/60 missing in both. Final/primal means worsen slightly while dual mean improves slightly. All 26 affected paired-limit incumbents agree; one affected bound improves, 24 agree and one is missing. Every changed value is retained with original objective sense. Reference distances to known feasible values are not signed optimality shortfalls; no per-row cause is inferred.

The raw source is `campaign/downloads/40540761157/bench-40540761157/results.jsonl`. Six kills in each arm match the summary. A separate independent full raw/classification receipt supplies all 3218 comparisons and process checks. This audit checks reported values against scalar references, not every original MINLP point or certificate. Zero nodes alone does not provide missing activation telemetry. Root retains decision authority after considering the loss investigation. Default-off/unmerged status and limitations remain: old reused base, exposed corpus, no held-out set and unmeasured feature interactions. Neither original nor repeat run is silently discarded.

Final raw/classification receipt

The separate independent raw review passes all 3218 status/objective/bound/node/rounded-wall comparisons and independent classifications. It retains the full raw process records, all inherited wrong/error rows and native diagnostic checks in `report-data-review-scip-boolean-main-only-classification.json`, with concise text in the corresponding `.md`. Portable reproduction is `baseline-audit/scip_boolean_main_only_classification_review.py`; its positional root is the report-repository root containing README.md and report/, followed by the repeat raw JSONL path, the initial raw JSONL path and optional `--out`. This differs from the aggregate script's positional report/ directory and is stated explicitly to avoid path ambiguity.

Six hard-killed names match in both arms: saa_2, acopf_caseactivsg25k_qcqp, parabol_p, arki0018, radar-3000-10-a-8_lat_7 and acopf_case13659pegase_qcqp. Each killed record has return code -9 and missing status/objective/bound/nodes; none is reclassified as an error or wrong result. The seven inherited non-killed errors remain separately inventoried above. No new process anomaly is found. Entire base raw records exactly match the initial run's reused raw base records. These observations do not identify the cause of any stopped or slower solve.

The independent data audit has no unresolved correctness or reporting finding. Acceptance of the two current borderline losses and the final feature recommendation remains with the root after its separate source/loss-mechanism assessment. No default change, merge or additional benchmark is authorized by this review.

Portable script SHA256 `baseline-audit/scip_boolean_main_only_review.py`: `352b4e62eab3e3be899ecd8683f8b1c8134451df75b3f8bec2b8f568b8ed0414`.

Portable script SHA256 `baseline-audit/scip_boolean_main_only_classification_review.py`: `885a65bc4227ed12b1a0fe66f2e6b35021fdc84c71b114cf14f042b9c39a77fd`.
