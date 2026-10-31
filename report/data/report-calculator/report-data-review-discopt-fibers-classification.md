# Discopt finite-fibers run 40564946748: independent raw/classification audit

PASS. All 3,218 saved raw records are unique instance/arm pairs covering 1,609 instances in both arms. Each raw status, objective, bound and node field matches the copied CSV, and each raw wall time matches after rounding to two decimals. Independent classification from the repository README rules, pinned CSV primal/dual values and pinned objective senses reproduces every class with zero mismatches.

Both arms have 604 solved, one unverified and 1,004 limits: 605 finished each. There are no gains, losses, borderline flips, wrong results or errors. No pair in any class exceeds both strict wall-time thresholds (>2 times and >5 seconds added), whether evaluated from exact decimal CSV times or full-precision saved raw wall values. The standalone audit imports no report calculator.

The existing `ball_mk4_15` remains the only unverified case: both arms report infeasible, zero nodes, no objective/bound and 0.67-second CSV times. There is no known feasible reference and the known dual is finite, 58.828859, which does not certify infeasibility. Its classification is unchanged from frozen self-comparison 40441271447.

Every finite reported objective/bound was checked against the pinned reference in its original objective sense using `1e-6 + 1e-4*max(1,abs(reference))`. No reference-direction or tolerance inconsistency occurs. Three strict primal/dual inversions are inherited with identical objective and bound values in both arms:

| Instance | Objective | Bound | Excess from recorded decimal values |
|---|---:|---:|---:|
| ex1265a | 10.299999999999999 | 10.3 | 1e-15 |
| st_miqp5 | -333.88888887401856 | -333.8888882843637 | 5.8965486e-7 |
| st_testgr1 | -12.811600000000002 | -12.811599999999997 | 5e-15 |

These decimal-text differences can differ slightly from subtracting the binary64 values after parsing; all are far below the applicable tolerance. There is no new inversion and no material inversion. This records scalar consistency, not independent original-model feasibility of every returned point.

Four hard-killed cases have the same names in both arms:

| Instance | Base wall (s) | Candidate wall (s) |
|---|---:|---:|
| acopf_caseactivsg70k_qcqp | 120.45 | 120.35 |
| parabol_p | 120.06 | 120.05 |
| watercontamination0202 | 124.41 | 124.06 |
| watercontamination0303 | 123.34 | 123.19 |

All eight killed records have rc -9, `killed=true`, and no status/objective/bound/nodes, so they remain limits. Each arm's remaining 1,605 records has rc 0. No non-killed nonzero exit, missing/error status, negative/nonfinite observed wall/load/solver time, or negative/nonfinite reported node count occurs. Bound-warning tails or an empty tail do not establish the internal cause of unfinished work. No process anomaly or hard error was found.

Raw status totals are identical across arms: 598 optimal, 491 feasible, 509 time_limit, seven infeasible and four missing/killed. Every base CSV field and both reference fields on all 1,609 rows match original self-comparison 40441271447. Every complete raw base JSON record and every original raw base line byte also matches the frozen-base records retained in prior Discopt run 40544625075 by instance name. This is a provenance identity check, not another baseline measurement.

Portable standard-library reproduction takes the repository root containing `README.md` and `report/data`, the new raw path, a prior raw file retaining the reused Discopt baseline, and optional output:

```text
python3 baseline-audit/discopt_fibers_classification_review.py /path/to/report-repository /path/to/40564946748/results.jsonl /path/to/40544625075/results.jsonl --out /path/to/review.json
```

Complete records, checks and input/script SHA256 hashes are in `report-data-review-discopt-fibers-classification.json`. Script SHA256: `7b9b4a0cee0271af2b2c78b8786b54fedf7ddf75f73e8e5387d31435cc118af6`.

Run metadata identifies candidate `dc4d20007c040d7a93cf1a84fdac92c63e50f671` with only `DISCOPT_FINITE_FIBERS=1`, frozen base `8740242d1688072bd9b444cc106a5b2370ccad86`, full / 60 seconds / 48 workers and original base reuse. No solver, harness or report source was imported, no source tests or solvers ran, no SGM/cohort/paired-limit statistics were recomputed, and no shared repository file changed. This audit supplies no feature-activation, causal or recommendation inference.
