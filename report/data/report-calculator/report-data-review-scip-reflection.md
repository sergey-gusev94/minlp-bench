Independent data audit: native SCIP reflection rescue, run 40548556025

The independent CSV checks pass: 796->799 solved, five clear gains inside the complete six-instance cohort, two borderline crudeoil proof-completion losses outside it, and no new wrong/error, qualifying all-class actual-wall slowdown or beyond-tolerance numerical anomaly. The root recommendation remains pending its separate source/loss assessment and baseline diagnostic. This audit neither infers ON nor requests a repeat or policy change.

Portable standard-library reproduction uses `baseline-audit/scip_reflection_review.py`:

```
python scip_reflection_review.py /path/to/report --output audit.json \
  --raw-jsonl /path/to/40548556025/results.jsonl
```

It reads direct CSV and pinned objective senses, with exact Fraction wall-time threshold checks and no solver, report-calculator or harness imports. JSON retains all six paired rows and noise, every gain/loss/wrong/error, changed limit value, numerical check and input hash. A separate independent raw/classification script and receipts are `baseline-audit/scip_reflection_classification_review.py` and `report-data-review-scip-reflection-classification.md/json`. No solver, tests, build, shared report edit or new benchmark was performed.

Metadata matches candidate `881467871d671a92c080dd09b3836329cf4a0a43`, branch feat/reflection-rescue, only option `presolving/reflectionrescue/enabled=TRUE`; frozen baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`, empty base options. Full 1609, 60 seconds, 48 workers, 16000 MB, CPUs 0--47, recipe `ec76801e5129`, harness `e8843128c3c362e74ff9658ec190a2cfb4e2a9da`, host dantzig. Run 2026-10-27T13:58:32.580734 to 14:18:04.475563. Every base CSV field exactly matches stored self-comparison 40077599340, measured 2026-10-24T05:03:28.471340. The declared six full-set names are unique and retained completely.

SGM uses shift 1 second, rounded CSV times for solved/unverified and 60 seconds for every other class:

| View | Finished base/candidate | Gains/losses | SGM base/candidate (s) | Ratio |
|---|---:|---:|---:|---:|
| Full1609 |796/799|5/2|13.4030753135 /13.2266625009|0.9868378855|
| Common finished794 |794/794|--|2.2734375088 /2.2689908368|0.9980440755|
| Affected6 |1/6|5/0|31.3617014660 /0.3732247335|0.0119006532|
| Self full1609 |796/796|0/0|13.4030753135 /13.3964813326|0.9995080248|
| Self same affected6 |1/1|0/0|31.3617014660 /31.3617014660|1.0000000000|

The sole affected common-finished case sporttournament08 takes 0.36->0.11 seconds, an individual comparison rather than a meaningful multi-instance common aggregate. The raw-time summary full means 13.4093982201 and 13.2338312300, ratio 0.9869071686, differ because raw times are unrounded. Full classes are 796 solved/801 limit/5 wrong/7 error versus 799/798/5/7, with no unverified results. Outside the cohort, 795->793 finish, full SGM ratio 0.9994166161 and common 793 ratio 0.9984107468 are near neutral; the losses remain explicit.

Every actual affected row follows. The base time-limit walls are60.07,60.13,60.13,60.12 and 60.18 seconds, not uniformly 60; these actual observations are retained. Only the SGM unfinished penalty uses 60. All candidate rows are optimal, zero-node, objective=bound at the pinned feasible value.

| Instance | Base class/status | Actual wall base/candidate(s) | Nodes base/candidate | Base objective/bound | Candidate objective=bound |
|---|---|---:|---:|---|---:|
|autocorr_bern25-19|limit/time_limit|60.07/0.16|28.0/0.0|-13388.0/-49850.0|-14644.0|
|autocorr_bern25-25|limit/time_limit|60.13/0.26|15.0/0.0|-6220.0/-56264.8888888889|-10664.0|
|autocorr_bern30-23|limit/time_limit|60.13/0.36|4.0/0.0|0.0/-178657.916666666|-30460.0|
|autocorr_bern35-18|limit/time_limit|60.12/0.31|6.0/0.0|-5768.0/-180516.888888889|-31168.0|
|autocorr_bern35-26|limit/time_limit|60.18/1.32|1.0/0.0|0.0/-398229.333333333|-55288.0|
|sporttournament08|solved/optimal|0.36/0.11|1.0/0.0|24.0/24.0|24.0|

The five clear gains finish 0.16--1.32 seconds, far below 55. All remain limited in both self-comparison arms. For 35-26 the candidate value -55288 matches the pinned feasible value; the weaker known dual -83272.25588 does not contradict a new bound at -55288. The other rows with weaker known duals are likewise reference-consistent. These scalar checks are separate from exact proof/original-point qualification and do not create missing server feature-activation telemetry.

The two losses are retained in full:

| Case | Base status,time,nodes | Candidate status,time,nodes | Same incumbent | Candidate MAX upper bound/gap |
|---|---|---|---:|---|
| crudeoil_lee2_09 |optimal59.87s,204|time_limit60.06s,126|101.174566259022|102.800238963156 /0.015814|
| crudeoil_lee3_05 |optimal59.77s,413|time_limit60.06s,385|85.4489133394566|85.5618875 /0.001320|

Both are borderline because the baseline finishing times exceed 55 seconds. They retain their incumbents but fail to close the proof; both maximize, so upper bounds above incumbents are correctly oriented. Node deficits are 38.24% and 6.78%, respectively. In self-comparison, both still finish at 59.87/59.98 seconds with 204 nodes and 59.77/59.73 with 413 nodes. These observations need the separate root/source loss explanation; near-cutoff times or recurrence in other feature runs do not establish noise or cause. P_ball_30b_5p_3d_m remains limited in both arms (60.04/60.06 seconds, 11124/11331 nodes), with identical incumbent 8.218287544216 and bound 0. There is no incidental packing completion gain in this run.

All five wrong and seven error rows are inherited unchanged in class/status/objective/bound/nodes across this run and both self arms. The root README's individual historical reference/tolerance explanations remain applicable; this audit does not re-prove original solution feasibility:

| Inherited wrong case | Objective=bound | Nodes | Reference discrepancy |
|---|---:|---:|---|
| emfl050_5_5 |18.9135980590373|1|Listed feasible18.91165289 lies below exact optimum; discrepancy0.0019451690373 exceeds tolerance0.001892165289.|
| ex7_3_5 |1.20593672543405|6755|Tolerance-feasible point below dual1.206653048 by0.00071632256595, tolerance0.0001216653048.|
| hybriddynamic_fixedcc |1.47352686807125|1|Tolerance-feasible point below dual1.473777778 by0.00025090992875, tolerance0.0001483777778.|
| hybriddynamic_varcc |1.53587537971815|1273|Tolerance-feasible point below dual1.536415161 by0.00053978128185, tolerance0.0001546415161.|
| sepasequ_convent |481.120332550933|7|README's481.12 point violates constraints by about1.6e-8 versus bounds around482.50; below dual482.4997952 by1.379462649067, tolerance0.04825097952.|

Every beyond-tolerance reference-direction anomaly is confined to these five cases. All 794 common-finished statuses/objectives/bounds are exactly identical; the only node change is sporttournament08 from 1 to 0. There is no strict primal/dual inversion anywhere in this run.

The inherited errors are ann_compressor_tanh,ann_cumene_tanh,ann_fermentation_tanh andann_peaks_tanh (reader unsupported:tanh) and fuzzy (unsupported:vararg expression), each return code 0/no final result. Batchs201210m and wastewater12m2 return 255 with `SCIP Error (-6): error in LP solver`; at solve.c:4207 the exact fatal fragments identify `(node 688) unresolved numerical troubles in LP 2021 cannot be dealt with` and `(node 1616) unresolved numerical troubles in LP 8016 cannot be dealt with`. LP numbers are identifiers, not error return codes. Their last parsed objective/bound remain 2295891/2287345 and 2354.342/693.0847, respectively. All seven have missing status/nodes and killed=false; diagnostics agree between base and candidate, while full tails vary in paths/progress times. Full raw evidence is retained separately.

Paired-limit statistics on 796 names, 754 with feasible references, match all summary counts and mean gaps exactly:

| Quantity | Base | Candidate |
|---|---:|---:|
| Incumbents available |630|628|
| Mean final gap |0.644028852965|0.644426093779|
| Mean primal reference distance |0.330841162172|0.331778997251|
| Mean dual reference distance |0.508160562209|0.507864736327|

Incumbents are 9 better/4 worse/617 same/166 missing in both. Bounds are 80 better/68 worse/588 same/60 missing in both. Mean final/primal gaps worsen slightly, while dual distance improves slightly. Every changed value remains in JSON with the original objective sense; there are no affected paired limits because all six candidates finish. These clock-limited changes supply no per-row causal account, and known feasible reference distances are not signed optimality shortfalls.

The raw source is `campaign/downloads/40548556025/bench-40548556025/results.jsonl`. The full independent raw-classification receipt checks 3218 records, six hard kills per arm and inherited error diagnostics. The source/mathematical proof reviews remain separate. Scalar/reference and classification checks establish no new wrong result but do not resolve the two lost proofs, authorize a recommendation, change defaults, request a rerun or merge the PR. One measurement per arm, older reused base, exposed corpus, no held-out set and unmeasured interactions remain limitations.

Final raw-classification check

The separate classification receipt passes all 3218 status/objective/bound/node/rounded-wall and documented class comparisons. It verifies every inherited wrong/error row against both self CSV arms and all seven native error diagnostics against reused raw baseline. Return-code totals in each arm are 1601 zero, two inherited 255 and six killed -9. Killed names are acopf_case13659pegase_qcqp, acopf_caseactivsg25k_qcqp, arki0018, parabol_p, radar-3000-10-a-8_lat_7 and saa_2; all have killed=true and no final scalar result. These remain limits. No new process anomaly is present.

The classification script takes the report-repository root containing README.md and report/, the raw JSONL path and optional `--out`; the aggregate script takes the report/ directory. Both use saved data only. The independent data/classification audit is complete with no new correctness finding; the final decision still requires root's separate loss/source judgment.

Portable script SHA256 `baseline-audit/scip_reflection_review.py`: `7ab5a8e927165e83c4da9a123ad8c6e61e636ee98cb510edb4e0af93f12c70ef`.

Portable script SHA256 `baseline-audit/scip_reflection_classification_review.py`: `47a66cafa93cd8581807bd0a53fb538d759c15fd134b4b580b0239c3bb40bb5b`.
