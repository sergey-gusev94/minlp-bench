# SCIP baseline diagnostic 40555497107: independent raw/classification audit

PASS for saved-record consistency and classification. Both metadata arms identify exact frozen source `a767087e2e1cc3908eb4fbb9581b2336a9a4529b` with empty options. The stored base is reused from 40077599340; every base CSV field and both reference fields on all 1,609 rows exactly match that original comparison. This is a separate diagnostic execution of the same frozen source. It creates no feature result, new freeze, replacement self-comparison, noise reference or decision event.

All 3,218 raw records are unique instance/arm pairs covering 1,609 instances in both arms. Raw status, objective, bound and nodes exactly match the copied CSV, and every raw wall time matches after rounding to two decimals. Independent reference-rule classification using the repository README, pinned CSV primal/dual references and pinned objective senses reproduces every class with zero mismatches.

The stored base has 796 solved, 801 limits, five wrong and seven errors. The measured baseline arm has 795 solved, 802 limits, the same five wrong and seven errors. Neither arm has an unverified result. One instance changes from unfinished to finished and two in the reverse direction; all three flips are borderline:

| Instance | Stored base status / wall (s) | Measured baseline status / wall (s) | Measured nodes |
|---|---|---|---:|
| p_ball_30b_5p_3d_m | time_limit / 60.04 | optimal / 59.76 | 11498.0 |
| crudeoil_lee2_09 | optimal / 59.87 | time_limit / 60.06 | 145.0 |
| crudeoil_lee3_05 | optimal / 59.77 | time_limit / 60.08 | 225.0 |

The named inspection targets are not an affected feature subset or an activation list. Their source, wall times, values and classifications remain observations rather than a unique causal explanation or recommendation. Actual wall times are preserved; this audit does not substitute SGM penalties or recompute SGM.

Every wrong/error row has exactly identical class, status, objective, bound and nodes in the diagnostic's two arms and both original 40077599340 CSV arms. The five wrong rows all minimize, claim optimality and have common objective equal to bound:

| Instance | Objective = bound | Nodes |
|---|---:|---:|
| emfl050_5_5 | 18.9135980590373 | 1 |
| ex7_3_5 | 1.20593672543405 | 6755 |
| hybriddynamic_fixedcc | 1.47352686807125 | 1 |
| hybriddynamic_varcc | 1.53587537971815 | 1273 |
| sepasequ_convent | 481.120332550933 | 7 |

The independent classifier applies the unchanged `1e-6 + 1e-4*max(1,abs(reference))` tolerance and confirms those inherited reference-direction discrepancies. The README documents the historical reference/feasibility-tolerance explanations. This audit neither repeats those original-point proofs nor reclassifies inherited wrong rows as correct.

The seven raw errors have identical extracted ERROR/terminal lines, return codes, killed flags and scalar records against the reused baseline. Four `ann_*_tanh` inputs fail at the .nl reader for unsupported `tanh`; `fuzzy` fails for unsupported `vararg expression`. Those five have rc 0, no final status/objective/bound/nodes and are not killed. `batchs201210m` reports unresolved numerical trouble in LP 2021 at node 688 and ends in SCIP Error (-6), rc 255, with retained objective/bound 2295891 / 2287345. `wastewater12m2` has the same error at LP 8016/node 1616, rc 255, with retained objective/bound 2354.342 / 693.0847. Both are not killed, with missing final status/nodes. LP sequence numbers are not error codes.

Six hard-killed cases have the same names in both arms:

| Instance | Stored base wall (s) | Measured baseline wall (s) |
|---|---:|---:|
| acopf_case13659pegase_qcqp | 120.10 | 120.08 |
| acopf_caseactivsg25k_qcqp | 120.23 | 120.14 |
| arki0018 | 120.02 | 120.02 |
| parabol_p | 120.02 | 120.02 |
| radar-3000-10-a-8_lat_7 | 120.02 | 120.02 |
| saa_2 | 120.18 | 120.21 |

All twelve killed records have rc -9, `killed=true` and no final status/objective/bound/nodes; they remain limits. Return-code totals per arm are 1,601 rc 0, two inherited rc 255 LP errors and six rc -9 hard kills. There is no new non-killed nonzero-exit or missing-status diagnostic, nor negative/nonfinite observed wall/load/solver time or reported node count. No new saved-record process anomaly was found; this does not identify the internal cause of the cutoff changes.

Raw statuses are stored base: 794 optimal, 795 time_limit, seven infeasible and thirteen missing; measured baseline: 793 optimal, 796 time_limit, seven infeasible and thirteen missing. In each arm the thirteen missing statuses consist of seven errors and six killed limits.

Portable standard-library reproduction takes the repository root containing `README.md` and `report/data`, followed by this diagnostic's raw path and optional output path:

```text
python3 baseline-audit/scip_baseline_diagnostic_classification_review.py /path/to/report-repository /path/to/40555497107/results.jsonl --out /path/to/review.json
```

Complete checks, raw records and input/script SHA256 hashes are in `report-data-review-scip-baseline-diagnostic-classification.json`. Script SHA256: `20a469d5497a1e2c5176b32b44045bb4660a61d67efd6a73cbed14c502c6ffd3`.

The plan in `baseline-diagnostic-plan.json` was read for scope only. All comparisons use saved artifacts; no solver, harness or report source was imported, no full/cohort/paired-limit statistics were recomputed, and no shared repository file changed. The original baseline tags, cached reference, original self-comparison and all feature measurements remain untouched. No causal or enablement conclusion follows from this audit.

## Exact raw inspection targets

The four predeclared targets have rc 0 and `killed=false` in both arms. Exact retained raw fields are below and in the JSON; these values are not rounded CSV timing summaries.

| Instance | Arm | Status | Wall (s) | Solver (s) | Nodes | Objective | Bound |
|---|---|---|---:|---:|---:|---:|---:|
| crudeoil_lee2_09 | base | optimal | 59.87413024401758 | 59.79 | 204.0 | 101.174566259022 | 101.174566259022 |
| crudeoil_lee2_09 | cand | time_limit | 60.061633109115064 | 60.0 | 145.0 | 101.174566259022 | 102.647607564523 |
| crudeoil_lee3_05 | base | optimal | 59.774874569964595 | 59.69 | 413.0 | 85.4489133394566 | 85.4489133394566 |
| crudeoil_lee3_05 | cand | time_limit | 60.08137512602843 | 60.0 | 225.0 | 85.4489133394566 | 85.9201176841668 |
| p_ball_30b_5p_3d_m | base | time_limit | 60.0431492960779 | 60.0 | 11124.0 | 8.218287544216 | 0.0 |
| p_ball_30b_5p_3d_m | cand | optimal | 59.7608750180807 | 59.68 | 11498.0 | 8.218287544216 | 8.218287544216 |
| wastepaper4 | base | optimal | 57.965415061917156 | 57.92 | 18671.0 | 0.00347914838997159 | 0.00347914838997159 |
| wastepaper4 | cand | optimal | 58.0498522950802 | 57.98 | 18671.0 | 0.00347914838997159 | 0.00347914838997159 |
