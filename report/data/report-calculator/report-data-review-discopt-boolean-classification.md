# Discopt Boolean run 40533898819: independent raw/classification audit

PASS. All 3,218 unique raw records (1,609 instances, two arms) match the copied CSV's status, objective, bound and node fields, with zero mismatches. Every raw wall time also matches its CSV value after rounding to two decimals. Reclassifying every raw record independently from the repository README's documented reference rules, pinned CSV primal/dual references and pinned objective senses gives zero classification mismatches, zero wrong results and zero errors.

The base has 604 solved, one unverified and 1,004 limits. The candidate has 615 solved, one unverified and 993 limits. Exactly eleven gains are clear; there are no losses and no borderline flips. All eleven baseline statuses are `feasible` and candidate statuses are `optimal`. Candidate objective equals bound, matches the known feasible reference, and uses zero nodes on every gain. Baseline wall times near 60 seconds do not make gains borderline: the protocol checks the finishing arm, whose times range from 0.97 to 3.62 seconds.

| Gained instance | Base time (s) | Candidate time (s) | Candidate objective = bound |
|---|---:|---:|---:|
| autocorr_bern20-10 | 60.62 | 1.87 | -2936.0 |
| autocorr_bern25-06 | 60.51 | 1.17 | -960.0 |
| autocorr_bern30-08 | 60.61 | 1.97 | -2952.0 |
| autocorr_bern35-04 | 60.47 | 0.97 | -384.0 |
| autocorr_bern35-09 | 60.78 | 2.57 | -5108.0 |
| autocorr_bern40-05 | 60.56 | 1.17 | -936.0 |
| autocorr_bern40-10 | 60.72 | 3.47 | -8248.0 |
| autocorr_bern45-05 | 60.52 | 1.22 | -1068.0 |
| autocorr_bern50-06 | 60.61 | 1.77 | -2160.0 |
| autocorr_bern55-06 | 60.66 | 1.97 | -2400.0 |
| autocorr_bern60-08 | 60.56 | 3.62 | -6792.0 |

The unchanged unverified result is `ball_mk4_15`: both arms claim infeasibility, have zero nodes and no objective/bound, and take 0.67 seconds in the CSV. Its known feasible reference is missing, while its finite known dual is 58.828859, so the infeasibility claim is unverified rather than confirmed or contradicted. This is the same unverified case as the frozen baseline self-comparison 40441271447. Every feature base field and both reference columns on every row exactly match that self-comparison's base/reference fields.

Four raw records per arm were hard killed. The names are identical across arms:

| Instance | Base wall (s) | Candidate wall (s) |
|---|---:|---:|
| acopf_caseactivsg70k_qcqp | 120.45 | 120.32 |
| parabol_p | 120.06 | 120.05 |
| watercontamination0202 | 124.41 | 124.07 |
| watercontamination0303 | 123.34 | 123.19 |

All eight killed records have rc -9, `killed=true`, and missing status, objective, bound and nodes. They correctly remain limits. The other 1,605 records per arm have rc 0. There is no non-killed nonzero return code, non-killed missing status, `error` status, negative/nonfinite observed wall/load/solver time, or negative/nonfinite reported node count. The three killed water/parabol tails contain existing large/infinite-variable-bound warnings; the killed large ACOPF tail is empty. Those are recorded tails, not new crash diagnoses. No additional process anomaly appears in these records.

Raw status totals are base: 598 optimal, 491 feasible, 509 time_limit, seven infeasible, four missing/killed; candidate: 609 optimal, 480 feasible, 509 time_limit, seven infeasible, four missing/killed. These map to the reported class counts under the reference rules.

The independent script uses only Python's standard library and accepts the report root, raw results path and optional output path. It imports neither a solver nor the benchmark harness/report calculator. Reproduce with:

```text
python3 baseline-audit/discopt_boolean_classification_review.py /path/to/report-repository /path/to/40533898819/results.jsonl --out /path/to/review.json
```

The complete records, comparisons and input/script SHA256 hashes are in `report-data-review-discopt-boolean-classification.json`. Reviewer script SHA256: `765db2992be1750cbbdcb213001af95ba200e3142608a2980baeda5ca1eb400c`.

This audit checks reported values and classifications, not original-model feasibility of every returned point, proof generation, server feature activation, aggregate SGM, affected-set statistics or paired-limit changes. Those remain separate source/proof or data reviews. No solver ran and no shared repository file changed.
