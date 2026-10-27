Independent data audit: Discopt Potts elimination, run 40537297722

PASS. The independently recomputed CSV and raw results agree with the root/editor metrics. Both arms finish 605 instances, with no gains, losses, borderline flips, wrong results, errors or qualifying >2x and >5-second slowdown in any result class. The 24-instance declared cohort improves its shifted geometric mean by about 5.78%, with four already-finished graphpart cases moving to zero nodes. The full-library time ratio is nearly neutral; adverse cohort rows remain visible. These observations support the accepted ON recommendation without asserting a broad speedup or additional completed instances.

The portable standard-library script is `baseline-audit/discopt_potts_review.py`:

```
python discopt_potts_review.py /path/to/report --output audit.json \
  --raw-jsonl /path/to/40537297722/results.jsonl
```

It imports no solver, report calculator or harness. It reads direct CSV plus pinned objective senses; exact fractions of CSV wall times enforce strict slowdown thresholds, separately from SGM penalties. JSON retains all 24 paired rows and same-cohort noise, every changed common-finished field, paired-limit change, numerical check and input hash. Separate raw/classification receipts and portable script are `report-data-review-discopt-potts-classification.md/json` and `baseline-audit/discopt_potts_classification_review.py`. That script takes the report-repository root, raw JSONL path and optional `--out`. No solver, tests, build or shared report edit was performed.

Metadata matches: reviewed candidate `bb9f4cced732d331468299eac8872596b9d754f8`, branch `feat/potts-elimination`, only option `DISCOPT_POTTS_ELIMINATION=1`; frozen baseline `8740242d1688072bd9b444cc106a5b2370ccad86`, empty base options. Full 1609, 60 seconds, 48 workers, 16000 MB, CPUs 0--47, results recipe `c83b22f43a69`, harness `e8843128c3c362e74ff9658ec190a2cfb4e2a9da`, host dantzig. The new run spans 2026-10-27T12:49:00.456917 to 13:12:56.527463. Every base CSV field exactly matches self-comparison 40441271447, measured 2026-10-27T00:07:36.205065. The declaration contains 24 unique full-set names; all remain in the cohort, including slow or unchanged rows.

SGM uses shift 1 second, rounded CSV times for solved/unverified and 60 seconds for every other class:

| View | Finished base/candidate | SGM base/candidate (s) | Ratio |
|---|---:|---:|---:|
| Full1609 |605/605|23.2815226582 /23.2769813835|0.9998049408|
| Common finished605 |605/605|4.2648352738 /4.2622169707|0.9993860717|
| Affected24 |21/21|7.5021086422 /7.0685657986|0.9422105352|
| Affected common21 |21/21|5.4160693923 /5.0435422240|0.9312181692|
| Self full1609 |605/605|23.2815226582 /23.2875403559|1.0002584753|
| Self common605 |605/605|4.2648352738 /4.2683060708|1.0008138174|
| Self same affected24 |21/21|7.5021086422 /7.5074227718|1.0007083515|
| Self affected common21 |21/21|5.4160693923 /5.4206527724|1.0008462558|

Raw-time full SGM 23.2735158623->23.2688911711, ratio 0.9998012895, differs because raw times are unrounded. Classes are 604 solved+1 unverified+1004 limits in both arms. Outside the cohort, 584 finish in both; the full ratio is 1.0006282796 and common ratio 1.0020241047. There is no uniform per-input improvement claim.

Every affected row is retained below. All class/status/objective values match between arms. Four improved cases have zero candidate nodes; their equal integer objective/bound values agree with references. Other cases can slow: graphpart_2g-0088-0088 rises 14.29->15.04 seconds at 106 nodes, and graphpart_2g-0099-9211 rises 15.44->16.14 at 104 nodes. Neither crosses the qualifying slowdown thresholds, but both are real adverse observations. The final three cohort entries remain limits; none is silently removed from the aggregate.

| Instance | Class | Time base/candidate(s) | Nodes base/candidate | Candidate objective/bound |
|---|---|---:|---:|---|
|graphpart_2g-0044-1601|solved|1.47/0.72|1.0/0.0|-954077.0/-954077.0|
|graphpart_2g-0055-0062|solved|2.12/0.92|7.0/0.0|-1484348.0/-1484348.0|
|graphpart_2g-0066-0066|solved|3.67/3.72|11.0/11.0|-2865560.0/-2865560.000000003|
|graphpart_2g-0077-0077|solved|4.42/4.67|17.0/17.0|-3282435.0/-3282435.000000011|
|graphpart_2g-0088-0088|solved|14.29/15.04|106.0/106.0|-5935341.0/-5935826.0|
|graphpart_2g-0099-9211|solved|15.44/16.14|104.0/104.0|-5070020.0/-5070524.0|
|graphpart_2pm-0044-0044|solved|1.47/0.67|1.0/0.0|-13.0/-13.0|
|graphpart_2pm-0055-0055|solved|2.17/0.92|3.0/0.0|-20.0/-20.0|
|graphpart_2pm-0066-0066|solved|2.47/2.57|1.0/1.0|-29.0/-29.000000000000227|
|graphpart_2pm-0077-0777|solved|3.62/3.77|15.0/15.0|-40.0/-40.0|
|graphpart_2pm-0088-0888|solved|4.87/4.97|5.0/5.0|-55.0/-55.0|
|graphpart_2pm-0099-0999|solved|18.64/18.7|554.0/554.0|-64.0/-64.0|
|graphpart_3g-0234-0234|solved|2.87/3.07|27.0/27.0|-1952753.0/-1952753.0000000012|
|graphpart_3g-0244-0244|solved|3.42/3.62|19.0/19.0|-2725383.0/-2725572.0|
|graphpart_3g-0333-0333|solved|4.37/4.52|15.0/15.0|-1882389.0/-1882422.0|
|graphpart_3g-0334-0334|solved|11.98/12.23|93.0/93.0|-3410696.0/-3410696.0|
|graphpart_3g-0344-0344|solved|19.45/19.6|221.0/221.0|-5301516.0/-5301516.0000000065|
|graphpart_3pm-0234-0234|solved|3.27/3.52|17.0/17.0|-19.999999999999808/-19.99999999999981|
|graphpart_3pm-0244-0244|solved|7.73/7.93|258.0/258.0|-28.0/-28.0|
|graphpart_3pm-0333-0333|solved|8.53/8.73|410.0/410.0|-25.99999999999999/-25.99999999999999|
|graphpart_3pm-0334-0334|solved|13.59/13.73|750.0/750.0|-36.0/-36.0|
|graphpart_3pm-0344-0344|limit|39.72/39.78|2576.0/2601.0|-46.0/-61.0|
|graphpart_clique-40|limit|60.56/60.51|203.0/200.0|1183.0/265.4999999996722|
|graphpart_clique-50|limit|60.72/60.71|77.0/77.0|2312.0/66.9999999898773|

All reported objectives/bounds were checked in the original objective sense against pinned primal/dual references and tolerance 1e-6+1e-4*max(1,abs(reference)). There is no beyond-tolerance reference-direction, optimality or infeasibility inconsistency. Common-finished statuses match; exact differences occur in five objectives, eight bounds and 20 node counts. Those objective/bound differences are below the comparison tolerance. The only strict primal/dual inversions are the same inherited ex1265a 1.7764e-15, st_miqp5 5.8965e-7 and st_testgr1 5.3291e-15 in both arms, all below tolerance. Scalar reference checks do not independently validate every original MINLP point or prove internal feature activation.

Paired-limit statistics match every summary count and all three gap means exactly:

| Quantity | Base | Candidate |
|---|---:|---:|
| Paired limits |1004|1004|
| With known feasible reference |962|962|
| Incumbents available |554|555|
| Mean final gap |0.824521441235|0.824337229574|
| Mean primal reference distance |0.473976144958|0.474443576710|
| Mean dual reference distance |0.704472911993|0.704654077555|

Incumbents are 9 better/8 worse/541 same/446 missing in both. Bounds are 54 better/49 worse/632 same/269 missing in both. Mean final gap improves slightly; mean primal/dual reference distances worsen slightly. All three affected paired-limit incumbents and bounds are identical. Full changed-row inventories remain in JSON. These clock-limited scalar differences establish no unobserved per-row cause, and distance to a known feasible reference is not a signed optimality shortfall.

Independent raw checks compare all 3218 records with CSV status/objective/bound/nodes and two-decimal wall time and reclassify from documented reference rules; every field and classification matches. Four identical names are hard killed in each arm: acopf_caseactivsg70k_qcqp, parabol_p, watercontamination0202 and watercontamination0303. Each killed record has return code -9 and no final scalar result; the other 1605 records per arm have return code 0. No new process anomaly occurs. Ball_mk4_15 remains the existing infeasible/unverified case with zero nodes, missing primal/bound and no feasible reference; its finite known dual alone cannot confirm infeasibility. The raw source is `campaign/downloads/40537297722/bench-40537297722/results.jsonl`; complete hashes and process records are in the separate classification JSON.

The source declaration, current server comparison and noise are kept distinct. The accepted ON recommendation targets the affected speed benefit, with full time essentially neutral and no completion-count gain. No local or archived timing is reused. Each arm is measured once, the baseline was reused from an earlier run, the corpus is exposed, no held-out set or combined-feature result is supplied, and scalar checks are not full-point verification. The branch remains off by default and its PR unmerged.

Portable script SHA256 `baseline-audit/discopt_potts_review.py`: `51970d42483750b7c72b1c15937ad5f7f05f0bdf52848e93c76ec503931279da`.

Portable script SHA256 `baseline-audit/discopt_potts_classification_review.py`: `df28b63e09889e90e4bbd7db44af3b9d41d8ba4c10893146bcd1e3875da01389`.
