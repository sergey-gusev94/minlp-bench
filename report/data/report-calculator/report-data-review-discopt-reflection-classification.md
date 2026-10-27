# Discopt Reflection run 40544625075: independent raw/classification audit

PASS. All 3,218 saved raw records are unique instance/arm pairs covering 1,609 instances in both arms. Every raw status, objective, bound and node field matches its copied CSV value; every wall time matches after rounding to two decimals. Independent classification of all records using the repository README rules, pinned CSV primal/dual references and pinned objective senses gives zero classification mismatches, wrong results or errors.

The base has 604 solved, one unverified and 1,004 limits; the candidate has 609 solved, one unverified and 999 limits. Thus finishes rise from 605 to 610 through five clear gains, with zero losses or borderline flips. Candidate status is optimal and objective equals bound at zero nodes for every gain:

| Instance | Base status / actual wall (s) | Candidate wall (s) | Candidate objective = bound |
|---|---|---:|---:|
| autocorr_bern25-19 | feasible / 60.66 | 1.32 | -14644.0 |
| autocorr_bern25-25 | feasible / 67.18 | 1.52 | -10664.0 |
| autocorr_bern30-23 | feasible / 104.79 | 2.07 | -30460.0 |
| autocorr_bern35-18 | feasible / 84.96 | 1.82 | -31168.0 |
| autocorr_bern35-26 | time_limit / 60.86 | 4.37 | -55288.0 |

The base wall times include observed overruns of the nominal 60-second setting and are retained exactly as reported. They are not clipped in this raw audit or described as exactly 60 seconds. The finishing candidate arms are all below 55 seconds, so these are clear gains. SGM's unfinished-work penalty is a separate parent calculation. These records alone do not establish which internal route, calls or publication trace ran on the server.

The same `ball_mk4_15` remains unverified: both arms claim infeasibility with no objective/bound, zero nodes and 0.67-second CSV times. Its known feasible reference is missing and its finite known dual is 58.828859, which does not certify infeasibility. This is unchanged from baseline self-comparison 40441271447. Every new base CSV field and both reference fields on all 1,609 rows exactly match that frozen self-comparison.

Four hard-killed instances occur in both arms:

| Instance | Base wall (s) | Candidate wall (s) |
|---|---:|---:|
| acopf_caseactivsg70k_qcqp | 120.45 | 120.33 |
| parabol_p | 120.06 | 120.05 |
| watercontamination0202 | 124.41 | 124.05 |
| watercontamination0303 | 123.34 | 123.32 |

All eight killed records have rc -9, `killed=true` and missing status/objective/bound/nodes; they correctly remain limits. Three bound-warning tails and the empty large-ACOPF tail provide no further internal cause. Each arm's other 1,605 records has rc 0. There are no non-killed nonzero return codes, missing/error statuses, negative/nonfinite observed wall/load/solver times, or negative/nonfinite reported node counts. No process anomaly or new hard error was found.

Raw status counts are base: 598 optimal, 491 feasible, 509 time_limit, seven infeasible, four missing/killed; candidate: 603 optimal, 487 feasible, 508 time_limit, seven infeasible, four missing/killed. These reproduce the class counts under the reference rules.

The portable standard-library script accepts the repository root containing `README.md` and `report/data`, the downloaded raw file and an optional output path:

```text
python3 baseline-audit/discopt_reflection_classification_review.py /path/to/report-repository /path/to/40544625075/results.jsonl --out /path/to/review.json
```

Complete checks, raw kill records and input/script hashes are in `report-data-review-discopt-reflection-classification.json`. Script SHA256: `7a5aa7b8acafc5f4fb2723aa57e9c4dcec8a9a897dc988f0f047ed687088ab75`.

Run metadata identifies candidate `2c4d7c3d83949621a95a27d0ed74a74a676c83a2`, option `DISCOPT_REFLECTION_RESCUE=1`, full / 60 seconds / 48 workers, frozen base `8740242d1688072bd9b444cc106a5b2370ccad86` reused from 40441271447. This narrow audit imports no solver, harness or report source, recomputes no SGM or paired-limit statistics, and does not independently verify every original returned point. No solver ran and no shared repository file changed.
