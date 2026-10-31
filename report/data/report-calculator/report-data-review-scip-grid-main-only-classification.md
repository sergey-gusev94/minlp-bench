# Native SCIP Grid run 40551787665: independent raw/classification audit

PASS for this narrow audit. The saved raw file contains exactly 3,218 unique instance/arm pairs covering 1,609 instances in both arms. Every status, objective, bound and node value matches the CSV, and every raw wall time matches after rounding to two decimals. Independent application of the README's reference rules using pinned CSV primal/dual values and objective senses reproduces all classifications with zero mismatches.

The base has 796 solved, 801 limits, five wrong and seven errors; the candidate has 799 solved, 798 limits, the same five wrong and seven errors. Neither has an unverified result. Five gains consist of four clear cohort graphpart completions and a borderline packing completion; both losses are borderline:

| Instance | Change | Base wall (s) | Candidate wall (s) | Candidate status | Candidate nodes |
|---|---|---:|---:|---|---:|
| graphpart_clique-40 | gain | 60.13 | 0.06 | optimal | 0.0 |
| graphpart_clique-50 | gain | 60.07 | 0.06 | optimal | 0.0 |
| graphpart_clique-60 | gain | 60.1 | 0.07 | optimal | 0.0 |
| graphpart_clique-70 | gain | 60.13 | 0.11 | optimal | 0.0 |
| p_ball_30b_5p_3d_m | gain | 60.04 | 59.51 | optimal | 11498.0 |
| crudeoil_lee2_09 | loss | 59.87 | 60.06 | time_limit | 146.0 |
| crudeoil_lee3_05 | loss | 59.77 | 60.06 | time_limit | 253.0 |

The four clear gains finish at zero nodes with objective equal to bound: 1183, 2312, 3990 and 6348. The packing gain finishes after 55 seconds and remains borderline. Both loss baseline completion times exceed 55 seconds. All gains and losses remain counted. These records do not supply a mechanism, policy effect, between-run explanation or recommendation; no such inference is made here.

The twelve wrong/error rows have exactly identical class, status, objective, bound and nodes across new base/candidate, baseline self-comparison base/candidate (40077599340), and initial Grid candidate (40526309748). The five wrong rows are `emfl050_5_5`, `ex7_3_5`, `hybriddynamic_fixedcc`, `hybriddynamic_varcc` and `sepasequ_convent`. All minimize and claim optimality; their common objective/bound and nodes are respectively:

| Instance | Objective = bound | Nodes |
|---|---:|---:|
| emfl050_5_5 | 18.9135980590373 | 1 |
| ex7_3_5 | 1.20593672543405 | 6755 |
| hybriddynamic_fixedcc | 1.47352686807125 | 1 |
| hybriddynamic_varcc | 1.53587537971815 | 1273 |
| sepasequ_convent | 481.120332550933 | 7 |

The independent classifier applies `1e-6 + 1e-4*max(1,abs(reference))` and confirms the inherited reference-direction discrepancies documented by the README. It does not independently repeat the historical original-point or reference-proof audit. No new wrong/error instance appears.

All seven errors also have exactly identical extracted ERROR/terminal lines, return codes, killed flags and diagnostic scalars across new base/candidate and initial base/candidate. The four `ann_*_tanh` reader failures report unsupported `tanh`; `fuzzy` reports unsupported `vararg expression`. Those five have rc 0, missing status/objective/bound/nodes and are not killed. `batchs201210m` reports unresolved LP 2021 numerical trouble at node 688, ending in SCIP Error (-6), rc 255; retained objective/bound is 2295891 / 2287345. `wastewater12m2` reports the same failure at LP 8016/node 1616, rc 255; retained objective/bound is 2354.342 / 693.0847. Both are not killed and have missing final status/nodes. LP sequence numbers are not return codes.

Six hard-killed cases retain the same names in both arms:

| Instance | Base wall (s) | Candidate wall (s) |
|---|---:|---:|
| acopf_case13659pegase_qcqp | 120.10 | 120.08 |
| acopf_caseactivsg25k_qcqp | 120.23 | 120.15 |
| arki0018 | 120.02 | 120.01 |
| parabol_p | 120.02 | 120.01 |
| radar-3000-10-a-8_lat_7 | 120.02 | 120.02 |
| saa_2 | 120.18 | 120.17 |

All twelve killed records have rc -9, `killed=true`, and missing final status/objective/bound/nodes, so they remain limits. Return-code totals per arm are 1,601 rc 0, two inherited rc 255 LP errors and six rc -9 hard kills. No new non-killed nonzero exit or missing-status diagnostic, or negative/nonfinite observed wall/load/solver time or node count, was found. This is absence of a new saved-record process anomaly, not an internal causal diagnosis.

Raw status counts are base: 794 optimal, 795 time_limit, seven infeasible and thirteen missing; candidate: 797 optimal, 792 time_limit, seven infeasible and thirteen missing. The thirteen missing statuses consist of seven errors and six killed limits in each arm. All new base CSV fields and both reference fields exactly match frozen self-comparison 40077599340 across all 1,609 rows. All new raw base records are also exactly equal to the corresponding raw base records retained in 40526309748.

Portable standard-library reproduction takes the repository root containing `README.md` and `report/data`, the new raw path, the initial raw path and optional output path:

```text
python3 baseline-audit/scip_grid_main_only_classification_review.py /path/to/report-repository /path/to/40551787665/results.jsonl /path/to/40526309748/results.jsonl --out /path/to/review.json
```

Complete records, checks and input/script hashes are in `report-data-review-scip-grid-main-only-classification.json`. Script SHA256: `1ae9ce87b3eda4117fdf487ae446f18898b94fb745acf51c46f346354d3face0`.

Metadata identifies candidate `39fdb21f20ab63fe429c2f54166c8f8c42ae90ee` with only `presolving/gridcounts/enabled=TRUE`, frozen base `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`, full / 60 seconds / 48 workers and base reused from 40077599340. This audit imports no solver, harness or report source, recomputes no aggregate/cohort/paired-limit statistics, and changes no shared repository file. It establishes no causal, policy, noise or enablement conclusion.
