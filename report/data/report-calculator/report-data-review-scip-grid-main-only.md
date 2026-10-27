Independent data audit: SCIP grid main-only repeat 40551787665

The independent CSV audit passes: 796->799 finished, four clear graphpart gains inside the declared six-instance cohort, one borderline packing gain and two borderline crudeoil proof losses outside it. There is no new wrong/error, all-class actual-wall slowdown exceeding both strict thresholds or new reference-direction anomaly. Both initial 40526309748 and main-only repeat 40551787665 remain USED for their exact revisions. The recommendation remains pending the ongoing baseline diagnostic and separate source/loss note. This audit infers no cause, noise attribution, policy change, repeat or ON advice.

Portable standard-library reproduction uses `baseline-audit/scip_grid_main_only_review.py`:

```
python scip_grid_main_only_review.py /path/to/report --output audit.json \
  --raw-jsonl /path/to/40551787665/results.jsonl
```

It reads saved CSV, pinned objective senses and optional original raw records, with no solver, report-calculator or harness imports. Exact Fraction comparisons implement both strict slowdown inequalities. JSON retains all six actual paired rows and noise, every completion flip, wrong/error row, changed limit value, numerical check, initial/repeat comparison and input hash. No solver, tests, build or shared report edit was performed. A separate independent raw classification script/receipt checks all 3218 records.

Metadata matches source `39fdb21f20ab63fe429c2f54166c8f8c42ae90ee`, branch feat/grid-counts, exact option `presolving/gridcounts/enabled=TRUE`; frozen base `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`, empty base options. Full 1609, 60 seconds, 48 workers, 16000 MB, CPUs 0--47, recipe `ec76801e5129`, harness `e8843128c3c362e74ff9658ec190a2cfb4e2a9da`, host dantzig. Run 2026-10-27T14:19:04.338975 to 14:38:36.941426. Every base CSV field exactly matches self-comparison 40077599340, measured 2026-10-24T05:03:28.471340, and initial 40526309748. The six-name declaration is identical in order to the initial list. Outcomes do not enter membership and neither measurement is silently superseded.

SGM uses shift 1 second, rounded CSV times for solved/unverified and 60 seconds for every other class:

| View | Finished base/candidate | Gain/loss | SGM base/candidate(s) | Ratio |
|---|---:|---:|---:|---:|
| Repeat full1609 |796/799|5/2|13.4030753135 /13.2285396050|0.9869779357|
| Repeat common794 |794/794|--|2.2734375088 /2.2592048297|0.9937395776|
| Repeat affected6 |2/6|4/0|25.1189927247 /0.0596574344|0.0023749931|
| Repeat affected common2 |2/2|--|3.7886114898 /0.0300000000|0.0079184683|
| Self full1609 |796/796|0/0|13.4030753135 /13.3964813326|0.9995080248|
| Self same affected6 |2/2|0/0|25.1189927247 /25.1339306816|1.0005946877|
| Self affected common2 |2/2|--|3.7886114898 /3.7968322881|1.0021698710|
| Initial full1609 |796/799|5/2|13.4030753135 /13.2321549391|0.9872476748|
| Initial affected6 |2/6|4/0|25.1189927247 /0.0596574344|0.0023749931|

Raw-time summary full SGM 13.4093982201->13.2357632673, ratio 0.9870512494, differs because it uses unrounded times. Full classes are 796 solved/801 limit/5 wrong/7 error versus 799/798/5/7, no unverified. All 794 common-finished status/objective/bound fields are exactly unchanged; only graphpart_clique20/30 node counts change to zero. Outside the cohort, 794->793 finish with the same three borderline flips, full SGM ratio 0.9997394978 and common 792 ratio 0.9992973588; no uniform gain claim follows.

Every actual affected row is retained below. Candidate statuses are optimal, all nodes are zero and objective=bound equals the listed feasible reference. Actual baseline walls remain literal; the unfinished SGM penalty is 60 seconds and is not substituted into this table.

| Instance | Base class/status | Actual wall base/candidate(s) | Nodes base/candidate | Base objective/bound | Candidate objective=bound |
|---|---|---:|---:|---|---:|
|graphpart_clique-20|solved/optimal|0.97/0.03|111.0/0.0|147.0/147.0|147.0|
|graphpart_clique-30|solved/optimal|10.64/0.03|384.0/0.0|495.0/495.0|495.0|
|graphpart_clique-40|limit/time_limit|60.13/0.06|601.0/0.0|1501.0/694.75|1183.0|
|graphpart_clique-50|limit/time_limit|60.07/0.06|425.0/0.0|3068.0/776.5|2312.0|
|graphpart_clique-60|limit/time_limit|60.1/0.07|138.0/0.0|6764.0/496.75520582417|3990.0|
|graphpart_clique-70|limit/time_limit|60.13/0.11|118.0/0.0|12644.0/535.739287378548|6348.0|

The four clear new finishes remain limits in both baseline self arms. Graphpart_clique70's old dual 4925 is weaker than the candidate bound 6348 at a known feasible value and does not contradict it. The actual six candidate times and scalar/node results match the initial run at CSV precision; this preserves the result without claiming a causal explanation or independently proving activation from zero nodes.

All other completion flips remain explicit:

| Case | Frozen base | Initial candidate40526309748 | Main-only candidate40551787665 |
|---|---|---|---|
| crudeoil_lee2_09 |optimal59.87s,204nodes,inc=bound101.174566259022|limit60.06s,126nodes,sameinc,bound102.800238963156|limit60.06s,146nodes,sameinc,bound102.647607564523|
| crudeoil_lee3_05 |optimal59.77s,413nodes,inc=bound85.4489133394566|limit60.07s,247nodes,sameinc,bound85.903516335253|limit60.06s,253nodes,sameinc/bound as initial|
| p_ball_30b_5p_3d_m |limit60.04s,11124nodes,inc8.218287544216,bound0|optimal59.92s,11498nodes,inc=bound8.218287544216|optimal59.51s,11498nodes,sameinc/bound|

Both losses and the packing gain are borderline because their finished-arm times exceed 55 seconds. The crudeoil models maximize, so the retained upper bounds are correctly above their unchanged incumbents. Node deficits in this repeat are 28.43% and 38.74%. The self comparison still finishes both (lee2:59.87/59.98s,204nodes; lee3:59.77/59.73s,413nodes); p_ball remains limited in both self arms. Those observations establish neither random noise nor a feature-specific cause. The repeat/initial candidate class and status fields all agree; exact cross-run differences occur in 15 objectives, 222 bounds, 436 node counts and 938 rounded times. Distinct candidates, execution times and wall-limited stopping prevent treating those as deterministic OFF failures or direct causal evidence. Both original records remain visible.

All five wrong and seven error rows retain identical class/status/objective/bound/nodes across repeat base/candidate, initial and both self CSV arms. The README explanations remain individually applicable:

| Inherited wrong case | Objective=bound | Nodes | Reference discrepancy |
|---|---:|---:|---|
| emfl050_5_5 |18.9135980590373|1|Listed feasible18.91165289 lies below exact optimum; discrepancy0.0019451690373 exceeds tolerance0.001892165289.|
| ex7_3_5 |1.20593672543405|6755|Tolerance-feasible point below dual1.206653048 by0.00071632256595, tolerance0.0001216653048.|
| hybriddynamic_fixedcc |1.47352686807125|1|Tolerance-feasible point below dual1.473777778 by0.00025090992875, tolerance0.0001483777778.|
| hybriddynamic_varcc |1.53587537971815|1273|Tolerance-feasible point below dual1.536415161 by0.00053978128185, tolerance0.0001546415161.|
| sepasequ_convent |481.120332550933|7|README records a481.12 point with about1.6e-8 constraint violation versus bounds around482.50; below dual482.4997952 by1.379462649067, tolerance0.04825097952.|

These explanations are attributed to the prior repository audit, not independently re-proved here. Every beyond-tolerance reference-direction anomaly is confined to these inherited cases; there is no new one and no strict primal/dual inversion.

The seven inherited native errors have the same diagnostics/return codes: ann_compressor_tanh,ann_cumene_tanh,ann_fermentation_tanh andann_peaks_tanh reader unsupported:tanh; fuzzy unsupported:vararg expression. Each returns 0 with missing status/objective/bound/nodes. Batchs201210m and wastewater12m2 return 255, ending `SCIP Error (-6): error in LP solver`; solve.c:4207 identifies `(node 688) unresolved numerical troubles in LP 2021 cannot be dealt with` and `(node 1616) unresolved numerical troubles in LP 8016 cannot be dealt with`. The LP numbers are identifiers, not return codes. Their last parsed objective/bound remain 2295891/2287345 and 2354.342/693.0847. All seven have missing final status/nodes and killed=false. Full error records and diagnostic checks are in JSON.

Paired-limit statistics on 796 names, 754 with feasible references, match every summary count and all three means exactly:

| Quantity | Base | Candidate |
|---|---:|---:|
| Incumbents available |630|627|
| Mean final gap |0.644557370229|0.646103012613|
| Mean primal reference distance |0.333428837351|0.335388503217|
| Mean dual reference distance |0.508381714000|0.508173026450|

Incumbents are 12 better/5 worse/613 same/166 missing in both; bounds 84 better/63 worse/588 same/61 missing in both. Mean final/primal gaps worsen slightly; mean dual distance improves slightly. There are no affected paired limits because every cohort candidate finishes. All changed values are retained with original senses. These clock-limited outcomes are not per-row causal explanations, and distance to known feasible reference is not a signed optimality shortfall.

Raw source is `campaign/downloads/40551787665/bench-40551787665/results.jsonl`. Separate independent full raw/classification checks compare all 3218 records and inherited diagnostics; six hard kills per arm agree with the summary. Original/base raw records are exactly reused. The completed audit finds no new correctness/reporting problem, but it does not clear the separate loss-explanation gate or supply a recommendation. Source/code proof reviews remain separate, no server activation counter is inferred, and no new policy/repeat/default/merge action is requested. The corpus is exposed, base measurements precede the candidate, each arm is measured once, no held-out set exists and interactions remain unmeasured.

Final raw/classification binding

All 3218 raw records match CSV status/objective/bound/nodes, rounded walls and independently recomputed documented classes. The separate receipt is `report-data-review-scip-grid-main-only-classification.md/json`, reproduced by portable standard-library `baseline-audit/scip_grid_main_only_classification_review.py`. Its positional arguments are repository root containing README.md and report/, new raw JSONL path and initial raw JSONL path, with optional `--out`. This differs from the aggregate script's report/ root and is stated explicitly.

Six hard-killed names match in both arms: acopf_case13659pegase_qcqp, acopf_caseactivsg25k_qcqp, arki0018, parabol_p, radar-3000-10-a-8_lat_7 and saa_2. Each has killed=true, return code -9 and no final scalar result. The five wrong/seven errors are unchanged across all checked arms and their inherited diagnostics remain exact. No new process anomaly is found. The native source/loss note and pending baseline diagnostic remain independent requirements; no recommendation is inferred here.

Portable script SHA256 `baseline-audit/scip_grid_main_only_review.py`: `eef7e5310fdcaf9281443d7f2aeaa1b756f64e4d6c15fa3fe42fb53142ddce79`.

Portable script SHA256 `baseline-audit/scip_grid_main_only_classification_review.py`: `1ae9ce87b3eda4117fdf487ae446f18898b94fb745acf51c46f346354d3face0`.
