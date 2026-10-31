# Discopt Potts run 40537297722: independent raw/classification audit

PASS. All 3,218 raw records are unique instance/arm pairs covering 1,609 instances in both arms. Every record matches copied CSV status, objective, bound and nodes, and every wall time matches after rounding to two decimals. Independent reference-rule classification of all 3,218 records gives zero mismatches, wrong results or errors. This uses the repository README rules, pinned CSV primal/dual references and pinned objective senses, without importing the solver, harness or report calculator.

Both arms have 604 solved, one unverified and 1,004 limits: 605 finished each. There are zero gains, zero losses and zero borderline flips. All feature base fields and both reference columns on all 1,609 instances exactly match frozen self-comparison 40441271447. The unchanged unverified instance is `ball_mk4_15`: infeasible status, zero nodes, no objective/bound, 0.67-second CSV times, no known feasible reference and a finite known dual 58.828859. Its infeasibility cannot be confirmed from that finite dual and is correctly unverified.

Four raw records per arm are hard killed, on exactly the same instances. All eight have rc -9, `killed=true`, and missing status/objective/bound/nodes; they correctly remain limits.

| Instance | Base wall (s) | Candidate wall (s) |
|---|---:|---:|
| acopf_caseactivsg70k_qcqp | 120.45 | 120.35 |
| parabol_p | 120.06 | 120.05 |
| watercontamination0202 | 124.41 | 123.98 |
| watercontamination0303 | 123.34 | 123.25 |

The observed process termination is a hard kill, not a non-killed crash. The `watercontamination0202`, `watercontamination0303` and `parabol_p` tails contain large/infinite-bound warnings; the large ACOPF tail is empty. These tails do not establish why optional/model work failed to finish before the hard limit. No stronger internal cause is inferred. All other 1,605 records per arm have rc 0, with no non-killed missing/error status, nonzero return code, negative/nonfinite observed wall/load/solver time, or negative/nonfinite reported nodes.

Raw status counts are base: 598 optimal, 491 feasible, 509 time_limit, seven infeasible, four missing/killed; candidate: 598 optimal, 490 feasible, 510 time_limit, seven infeasible, four missing/killed. Both feasible and time_limit records remain limit classes, so the status totals do not imply a completion gain or loss.

Portable stdlib reproduction:

```text
python3 baseline-audit/discopt_potts_classification_review.py /path/to/report-repository /path/to/40537297722/results.jsonl --out /path/to/review.json
```

Complete raw checks, records and input/script SHA256 hashes are in `report-data-review-discopt-potts-classification.json`. Script SHA256: `df28b63e09889e90e4bbd7db44af3b9d41d8ba4c10893146bcd1e3875da01389`.

Candidate metadata identifies `bb9f4cced732d331468299eac8872596b9d754f8`, option `DISCOPT_POTTS_ELIMINATION=1`, full / 60 seconds / 48 workers, baseline `8740242d1688072bd9b444cc106a5b2370ccad86` reused from 40441271447. This narrow audit checks reported values/classifications/process records. It does not verify every original feasible point, server feature activation, SGM, affected-subset statistics or paired-limit changes. No solver ran and no shared repository file changed.
