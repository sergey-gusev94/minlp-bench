Independent data audit: Discopt reflection rescue, run 40544625075

PASS. Independent CSV and raw classification checks confirm 605->610 finished, five clear gains inside the complete six-instance declaration, no losses, borderline flips, wrong results, errors or >2x and >5-second actual-wall slowdown in any result class. The results support the root-accepted ON recommendation. Full SGM improves about 0.93%; the common-finished view is slightly worse, so no uniform per-input speedup is established.

Portable standard-library reproduction is `baseline-audit/discopt_reflection_review.py`:

```
python discopt_reflection_review.py /path/to/report --output audit.json \
  --raw-jsonl /path/to/40544625075/results.jsonl
```

It imports no solver, report calculator or harness. It uses direct CSV, pinned objective senses and exact fractions of CSV wall times for strict slowdown checks. JSON retains all six paired rows and noise rows, every gain, changed common field, paired-limit change, numerical check and input hash. A separate independent raw/classification script is `baseline-audit/discopt_reflection_classification_review.py`; it takes the report-repository root (containing README.md and report/), raw JSONL path and optional `--out`. Its receipts are `report-data-review-discopt-reflection-classification.md/json`. No solver, tests, build, shared report edit or new benchmark was performed.

Metadata matches candidate `2c4d7c3d83949621a95a27d0ed74a74a676c83a2`, branch feat/reflection-rescue, only option `DISCOPT_REFLECTION_RESCUE=1`; frozen baseline `8740242d1688072bd9b444cc106a5b2370ccad86`, no base options. Full 1609, 60 seconds, 48 workers, 16000 MB, CPUs 0--47, results recipe `c83b22f43a69`, harness `e8843128c3c362e74ff9658ec190a2cfb4e2a9da`, host dantzig. The run spans 2026-10-27T13:33:41.777299 to 13:57:30.473380. Every base CSV field exactly matches self-comparison 40441271447, measured 2026-10-27T00:07:36.205065. The prospective declaration contains six unique full-set names and is retained completely.

SGM uses shift 1 second, rounded CSV times for solved/unverified and 60 seconds for every other class:

| View | Finished base/candidate | Gains/losses | SGM base/candidate (s) | Ratio |
|---|---:|---:|---:|---:|
| Full1609 |605/610|5/0|23.2815226582 /23.0642427882|0.9906672827|
| Common finished605 |605/605|--|4.2648352738 /4.2690712937|1.0009932435|
| Affected6 |1/6|5/0|34.5003733266 /1.8249796062|0.0528973872|
| Self full1609 |605/605|0/0|23.2815226582 /23.2875403559|1.0002584753|
| Self same affected6 |1/1|0/0|34.5003733266 /34.5003733266|1.0000000000|

The only affected case finished in both arms is sporttournament08, observed 1.37->0.87 seconds; its arithmetic ratio 0.6350364964 is an individual comparison, not a meaningful multi-instance common-finished aggregate. The raw-time full SGM 23.2735158623->23.0563366931, ratio 0.9906683988, differs because it uses unrounded times. Classes are 604 solved+1 unverified/1004 limit versus 609+1/999, with no wrong/error in either arm. Outside the cohort, 604 finish in both, full ratio 1.0004708828 and common ratio 1.0014792055; no claim that every case becomes faster is made.

All actual affected rows follow. Baseline overruns remain literal observations; they are not clipped to 60 seconds in this table. Only the unfinished SGM penalty uses 60. A baseline feasible status is still a limit classification when optimality is unproved.

| Instance | Base class/status | Actual wall base/cand(s) | Nodes base/cand | Base objective/bound | Candidate objective=bound |
|---|---|---:|---:|---|---:|
|autocorr_bern25-19|limit/feasible|60.66/1.32|63.0/0.0|-14615.999999990909/-508536.0|-14644.0|
|autocorr_bern25-25|limit/feasible|67.18/1.52|3.0/0.0|-10663.999999990909/-375232.0|-10664.0|
|autocorr_bern30-23|limit/feasible|104.79/2.07|7.0/0.0|-30315.99999999091/-1084864.0|-30460.0|
|autocorr_bern35-18|limit/feasible|84.96/1.82|15.0/0.0|-30759.99999999091/-1081728.0|-31168.0|
|autocorr_bern35-26|limit/time_limit|60.86/4.37|3.0/0.0|missing/missing|-55288.0|
|sporttournament08|solved/optimal|1.37/0.87|1.0/0.0|24.0/24.0|24.0|

Every candidate row is optimal with zero nodes and equal objective/bound at the pinned feasible value. The five gained candidates finish 1.32--4.37 seconds, far below 55; baseline elapsed 67.18, 104.79 and 84.96 seconds do not make them borderline because the rule examines the finishing arm. In the original 35-variable target, the candidate value is -55288; the old listed dual -83272.25588 is weaker and does not conflict with a new bound at the known feasible value. The same logic applies to the other gains with weaker old duals. All five remain limited in both self arms. These scalar records are consistent with the separate exact proof and original-point qualification, but do not independently expose server feature activation counters or reconstruct each proof.

All objective/bound/reference-direction checks pass at tolerance 1e-6+1e-4*max(1,abs(reference)), using original minimization/maximization senses. No bound excludes a known feasible value, incumbent beats a known dual, or optimality/infeasibility claim conflicts with references beyond tolerance. All 605 common-finished statuses agree; four objective, five bound and 18 node fields differ exactly, but no common objective/bound change exceeds comparison tolerance. Only three tiny strict primal/dual inversions remain, identically inherited in both arms: ex1265a 1.7764e-15, st_miqp5 5.8965e-7, st_testgr1 5.3291e-15. They are not new wrong classifications. Scalar reference checks are not independent validation of every returned original MINLP point.

Paired limits are independently computed on 999 names, 957 with known feasible references. Every summary count and mean gap matches:

| Quantity | Base | Candidate |
|---|---:|---:|
| Incumbents available |550|551|
| Mean final gap |0.823756825404|0.822932509137|
| Mean primal reference distance |0.475386960860|0.474684084896|
| Mean dual reference distance |0.703048116914|0.702697980377|

Incumbents are 7 better/5 worse/541 same/446 missing in both; bounds 61 better/48 worse/623 same/267 missing in both. All three mean gaps improve slightly, but adverse rows remain inventoried in JSON. There are no affected paired limits because all six candidates finish. On exactly the same 999 names, self comparison has 550->553 incumbents, 9 better/4 worse, bounds 28 better/32 worse and mean final gap 0.823756825404->0.821513562744. Known feasible reference distances are not signed optimality shortfalls, and these clock-limited scalar changes do not supply a per-row causal account.

The separate independent raw audit compares all 3218 status/objective/bound/node fields and rounded wall times with CSV and classifies every record from the documented reference rules; all match. Four identical names are hard killed in both arms: acopf_caseactivsg70k_qcqp, parabol_p, watercontamination0202 and watercontamination0303. Each has return code -9 and missing final status/objective/bound/nodes; all other 1605 records per arm return 0. No new process anomaly or hard error occurs. Ball_mk4_15 remains the same unverified infeasibility claim with zero nodes, missing scalar results and no feasible reference; its finite known dual cannot confirm infeasibility. Raw source: `campaign/downloads/40544625075/bench-40544625075/results.jsonl`. Full process records and hashes are in the separate classification JSON.

The accepted ON recommendation is consistent with five clear completions, no loss/correctness/qualifying-slowdown issue and full ratio below 1.01. The public six-case list and all baseline overruns are retained. No local or archived timing becomes new evidence, and no server counter is inferred. This remains one exposed comparison per arm, an older reused base, no held-out set, scalar reference checks and unmeasured feature interactions. The isolated branch remains default-off and its PR unmerged.

Portable script SHA256 `baseline-audit/discopt_reflection_review.py`: `9997af5bc2cce3c76c348f8a1a06f79d94784ac0d8dc1555daec2d33076a3dcf`.

Portable script SHA256 `baseline-audit/discopt_reflection_classification_review.py`: `7a5aa7b8acafc5f4fb2723aa57e9c4dcec8a9a897dc988f0f047ed687088ab75`.
