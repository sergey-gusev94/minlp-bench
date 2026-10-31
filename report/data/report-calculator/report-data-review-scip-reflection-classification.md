# Native SCIP Reflection run 40548556025: independent raw/classification audit

PASS for this narrow audit. All 3,218 saved raw records are unique instance/arm pairs covering 1,609 instances in both arms. Raw status, objective, bound and nodes exactly match the CSV, and every wall time matches after two-decimal rounding. Independent reference-rule classification using the repository README, pinned CSV primal/dual references and pinned objective senses reproduces every row with zero mismatches.

The base has 796 solved, 801 limits, five wrong and seven errors; the candidate has 799 solved, 798 limits, the same five wrong and seven errors. Neither arm has an unverified result. Five gains are clear, while both losses are borderline:

| Instance | Change | Base wall (s) | Candidate wall (s) | Candidate objective = bound on gains | Candidate nodes |
|---|---|---:|---:|---:|---:|
| autocorr_bern25-19 | gain | 60.07 | 0.16 | -14644.0 | 0.0 |
| autocorr_bern25-25 | gain | 60.13 | 0.26 | -10664.0 | 0.0 |
| autocorr_bern30-23 | gain | 60.13 | 0.36 | -30460.0 | 0.0 |
| autocorr_bern35-18 | gain | 60.12 | 0.31 | -31168.0 | 0.0 |
| autocorr_bern35-26 | gain | 60.18 | 1.32 | -55288.0 | 0.0 |
| crudeoil_lee2_09 | loss | 59.87 | 60.06 | -- | 126.0 |
| crudeoil_lee3_05 | loss | 59.77 | 60.06 | -- | 385.0 |

All gains finish below 55 seconds with optimal status, exact-equal reported objective and bound, and zero nodes. Both losses have baseline finishing times above 55 seconds and candidate time_limit statuses. These losses remain in the accounting; this raw/classification audit does not explain them or infer an ON recommendation. Actual wall times are retained as reported, without substituting a statistical penalty.

Each of the twelve wrong/error rows has identical class, status, objective, bound and nodes in candidate, base and both baseline self-comparison CSV arms (40077599340). All five wrong rows minimize, claim optimality and have objective equal to bound:

| Instance | Objective = bound | Nodes |
|---|---:|---:|
| emfl050_5_5 | 18.9135980590373 | 1 |
| ex7_3_5 | 1.20593672543405 | 6755 |
| hybriddynamic_fixedcc | 1.47352686807125 | 1 |
| hybriddynamic_varcc | 1.53587537971815 | 1273 |
| sepasequ_convent | 481.120332550933 | 7 |

The unchanged README reference/tolerance explanations match those rows. The independent classifier uses `1e-6 + 1e-4*max(1,abs(reference))`; it confirms the inherited reference-direction contradictions rather than reclassifying them as new correct results. Original historical solution feasibility and reference proofs are not independently repeated here. No new wrong/error name occurs.

The seven raw errors also retain exact scalar records, return codes, killed flags and extracted ERROR/terminal diagnostic lines against the reused baseline raw records. Four `ann_*_tanh` inputs are rejected by the .nl reader for unsupported `tanh`; `fuzzy` is rejected for unsupported `vararg expression`. Each of those five has rc 0, no final status/objective/bound/nodes and is not killed. `batchs201210m` reports unresolved numerical trouble in LP 2021 at node 688 and ends in SCIP Error (-6), rc 255, with retained objective/bound 2295891 / 2287345. `wastewater12m2` has the same diagnostic at LP 8016/node 1616, rc 255, with retained objective/bound 2354.342 / 693.0847. Both are not killed and have missing final status/nodes. The LP sequence numbers are not error codes.

The six hard-killed cases have the same names in both arms:

| Instance | Base wall (s) | Candidate wall (s) |
|---|---:|---:|
| acopf_case13659pegase_qcqp | 120.10 | 120.07 |
| acopf_caseactivsg25k_qcqp | 120.23 | 120.15 |
| arki0018 | 120.02 | 120.02 |
| parabol_p | 120.02 | 120.01 |
| radar-3000-10-a-8_lat_7 | 120.02 | 120.02 |
| saa_2 | 120.18 | 120.23 |

All twelve killed records have rc -9, `killed=true`, and no final status/objective/bound/nodes, so they remain limits. Last observed output stages are not a complete explanation of pre-kill work. Return-code totals in each arm are 1,601 rc 0, two inherited rc 255 LP errors and six rc -9 kills. There is no new non-killed nonzero exit, missing-status diagnostic or negative/nonfinite observed wall/load/solver time or node count. No new process anomaly appears relative to the inherited errors.

Raw status totals are base: 794 optimal, 795 time_limit, seven infeasible and thirteen missing; candidate: 797 optimal, 792 time_limit, seven infeasible and thirteen missing. The thirteen missing statuses in each arm consist of seven inherited errors and six killed limits. Every feature base CSV field and both reference fields on all 1,609 rows exactly match frozen self-comparison 40077599340.

Portable standard-library reproduction takes the repository root containing `README.md` and `report/data`, followed by the downloaded raw path and optional output path:

```text
python3 baseline-audit/scip_reflection_classification_review.py /path/to/report-repository /path/to/40548556025/results.jsonl --out /path/to/review.json
```

Complete records, checks and input/script hashes are in `report-data-review-scip-reflection-classification.json`. Script SHA256: `47a66cafa93cd8581807bd0a53fb538d759c15fd134b4b580b0239c3bb40bb5b`.

Run metadata identifies reviewed candidate `881467871d671a92c080dd09b3836329cf4a0a43`, option `presolving/reflectionrescue/enabled=TRUE`, full / 60 seconds / 48 workers, frozen base `a767087e2e1cc3908eb4fbb9581b2336a9a4529b` reused from 40077599340. No solver, harness or report source was imported, no SGM/cohort/paired-limit statistics were recomputed, and no shared repository file changed. The recommendation, loss mechanism and feature activation authority remain separate root/source reviews.
