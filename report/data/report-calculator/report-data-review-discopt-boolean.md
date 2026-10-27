Independent data audit: Discopt Boolean exact, run 40533898819

PASS. The independent CSV calculations agree with the editor calculator and root audit: 11 clear new completions, all inside the prospective 114-instance cohort; no losses, borderline flips, wrong results, errors or >2x and >5-second slowdown in any result class. Full finished count rises 605 to 616. The data supports the accepted ON recommendation, while the isolated branch remains default-off and unmerged.

Reproduction uses portable standard-library script `baseline-audit/discopt_boolean_review.py`, with no solver-source, report-calculator or harness imports:

```
python discopt_boolean_review.py /path/to/report --output audit.json \
  --raw-jsonl /path/to/40533898819/results.jsonl
```

This calculates directly from copied CSV and pinned `data/baseline-audit/objective-senses.csv`. Strict slowdown thresholds use exact fractions of the serialized wall times; unfinished SGM penalties are separate. JSON retains all 114 affected paired rows, same-cohort noise rows, every gain, differing common-finished field, paired-limit change and numerical check, with input hashes. A separate independent raw-classification script/receipt is described below. No solver, tests, build or shared report edit was performed.

Metadata matches the declared comparison: candidate `4dc4335f362113e7dd4ed5a9726743d08da84e01`, branch `feat/boolean-exact`, only option `DISCOPT_BOOLEAN_EXACT=1`; frozen baseline `8740242d1688072bd9b444cc106a5b2370ccad86`, no base options. Full 1609, 60 seconds, 48 workers, 16000 MB, CPUs 0--47, results recipe `c83b22f43a69`, harness `e8843128c3c362e74ff9658ec190a2cfb4e2a9da`, host dantzig. The run spans 2026-10-27T12:24:50.350311 to 12:48:33.428438. Every base CSV field exactly matches stored self-comparison 40441271447, measured 2026-10-27T00:07:36.205065. The declaration contains 114 unique full-set names; no post hoc smaller cohort is substituted.

SGM uses a one-second shift, rounded CSV times for solved/unverified and 60 seconds for every other class:

| View | Finished base/candidate | Gains/losses | SGM base/candidate (s) | Ratio |
|---|---:|---:|---:|---:|
| Full1609 |605/616|11/0|23.2815226582 /22.7070804870|0.9753262628|
| Common finished605 |605/605|--|4.2648352738 /4.2225517343|0.9900855398|
| Affected114 |38/49|11/0|27.9757200179 /19.2283868776|0.6873241105|
| Affected common finished38 |38/38|--|5.5379717492 /4.3918094678|0.7930357298|
| Self full1609 |605/605|0/0|23.2815226582 /23.2875403559|1.0002584753|
| Self common finished605 |605/605|--|4.2648352738 /4.2683060708|1.0008138174|
| Self same affected114 |38/38|0/0|27.9757200179 /27.9991513283|1.0008375588|
| Self affected common38 |38/38|--|5.5379717492 /5.5538454351|1.0028663356|

The original raw-time full means 23.2735158623 and 22.6990885437, ratio 0.9753184125, differ because their times are unrounded. Classes are 604 solved+1 unverified/1004 limit versus 615+1/993, with zero wrong/error in either arm. The sole unverified result remains ball_mk4_15. Outside the cohort, 567 finished in both arms and no flip occurs, but the full SGM ratio is 1.0017086380 and common-finished ratio 1.0053548355; the result is not a uniform gain on every input.

Every clear gain is below. Baseline status is feasible and class limit on all 11; each candidate is optimal, has zero nodes and equal objective/bound at the listed value. Candidate times 0.97--3.62 seconds are well below 55 seconds. The same inputs remain limited in both self arms.

| Instance | Base time(s)/nodes | Base objective/bound | Candidate time(s)/objective=bound |
|---|---|---|---|
|autocorr_bern20-10|60.62/5020.0|-2936.0/-9800.0|1.87/-2936.0|
|autocorr_bern25-06|60.51/8296.0|-960.0000000000022/-2216.0|1.17/-960.0|
|autocorr_bern30-08|60.61/1808.0|-2952.0/-16844.0|1.97/-2952.0|
|autocorr_bern35-04|60.47/13972.0|-384.00000000000006/-536.0|0.97/-384.0|
|autocorr_bern35-09|60.78/598.0|-5092.0/-47636.0|2.57/-5108.0|
|autocorr_bern40-05|60.56/1601.0|-936.0/-3460.0|1.17/-936.0|
|autocorr_bern40-10|60.72/127.0|-8199.999999990909/-252960.0|3.47/-8248.0|
|autocorr_bern45-05|60.52/1710.0|-1064.0000000000005/-3740.0|1.22/-1068.0|
|autocorr_bern50-06|60.61/695.0|-2160.0000000000073/-10960.0|1.77/-2160.0|
|autocorr_bern55-06|60.66/749.0|-2400.000000000005/-13840.0|1.97/-2400.0|
|autocorr_bern60-08|60.56/659.0|-6759.999999990909/-191648.0|3.62/-6792.0|

Every candidate objective matches the pinned feasible value; some pinned dual bounds are weaker, which does not conflict with a new bound at that feasible value. Full scalar reference-direction checks use tolerance 1e-6+1e-4*max(1,abs(reference)) and original objective sense. They find no dual excluding a known feasible value, incumbent beating a known dual, inconsistent optimality/infeasibility claim or material primal/dual inversion. This is reference checking, not independent verification of every returned MINLP point or its proof. The saved four protocol files contain no internal activation counters; zero nodes alone does not provide those missing counters. Separate source/mathematical and local activation reviews remain part of the feature qualification.

Common-finished statuses are identical. Five objectives, ten bounds and 26 node counts differ exactly, but no common-finished objective or bound change exceeds the same comparison tolerance. Three strict floating-point primal/dual inversions are inherited identically: ex1265a by 1.7764e-15, st_miqp5 by 5.8965e-7, and st_testgr1 by 5.3291e-15. All are below the harness tolerance and are not new wrong classifications.

Paired limits use exactly 993 names, of which 951 have a known feasible reference. All summary counts and mean gaps recompute exactly:

| Quantity | Base | Candidate |
|---|---:|---:|
| Incumbents available |543|543|
| Mean final gap |0.825321340455|0.826076648917|
| Mean primal reference distance |0.479440213220|0.479379547460|
| Mean dual reference distance |0.703921416966|0.703835649313|

Incumbents are 3 better/4 worse/537 same/449 missing in both. Bounds are 49 better/41 worse/633 same/270 missing in both. Mean final gap worsens slightly while primal and dual reference-distance means improve slightly; these observations do not imply that every unfinished solve progresses better. On the exact same 993 names, self comparison has 543->546 incumbents, 9 better/4 worse, bounds 27 better/31 worse and mean final gap 0.825321340455->0.823065273622. All changed rows are retained. The 65 affected paired limits have 46->47 incumbents, one newly available incumbent and otherwise equal incumbents; bounds worsen on two and otherwise remain equal or missing. Their final gaps 0.768302165865->0.768126353362 improve slightly, while their mean dual reference distance worsens slightly. A known feasible reference distance is not a signed optimality shortfall, and these clock-limited scalar changes supply no per-row causal explanation.

The accepted ON recommendation is consistent with 11 clear additional completions, no losses or correctness issue, and a full time ratio below 1.01. It does not change the runtime default or merge the PR. This remains one exposed comparison per arm, an older reused base, no held-out set, scalar reference checks and unmeasured feature interactions. No local or historical timing is used as new evidence.

Independent raw classification and process check

A separate reviewer independently compared all 3218 original raw records with CSV status, objective, bound, nodes and two-decimal wall time, then classified every record using only the documented reference rules and pinned objective senses. All comparisons and classifications match; there is no candidate process anomaly. Its receipts are `report-data-review-discopt-boolean-classification.md/json`. The portable standard-library script is `baseline-audit/discopt_boolean_classification_review.py`; it takes the report-repository root (the directory containing README.md and report/), the raw JSONL path, and optional `--out`.

Four names are hard killed in both arms: acopf_caseactivsg70k_qcqp, parabol_p, watercontamination0202 and watercontamination0303. All eight killed records have return code -9, killed=true and no final status/objective/bound/nodes; they remain limits. Every other 1605 record per arm has return code 0. There is no non-killed missing status, nonzero return code, invalid wall/load/solver time or invalid node count. Raw status totals are 598 optimal/491 feasible/509 time_limit/7 infeasible/4 missing in base and 609/480/509/7/4 in candidate. Raw files contain no complete original MINLP solution, so this classification check does not replace original-point or proof validation.

The inherited unverified case ball_mk4_15 is infeasible in both arms, zero nodes, no objective/bound and 0.67 seconds. Its known feasible reference is absent and finite known dual is 58.828859. Thus the scalar reference data neither confirms nor contradicts infeasibility; it remains unverified, as in self-comparison 40441271447. Both reference columns on every feature row also match the frozen self-comparison.

Original raw path: `campaign/downloads/40533898819/bench-40533898819/results.jsonl`. Both independent scripts read saved data only and import no solver, harness or report calculator. Aggregate/reference and raw-classification evidence agree with the root audit and current generated analysis.

Script SHA256 `baseline-audit/discopt_boolean_review.py`: `529c593642fd5c3e346b7bb369051a39e1c3dd6020cff3ff3bc7c55db8476d04`.

Script SHA256 `baseline-audit/discopt_boolean_classification_review.py`: `765db2992be1750cbbdcb213001af95ba200e3142608a2980baeda5ca1eb400c`.
