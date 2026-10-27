# Native SCIP Potts run 40562017755: independent raw/classification audit

PASS for this narrow audit. All 3,218 raw records are unique instance/arm pairs covering 1,609 instances in both arms. Each raw status, objective, bound and node field matches the CSV; every wall time matches after two-decimal rounding. Independent classification from the repository README rules, pinned CSV primal/dual references and pinned objective senses reproduces every class with zero mismatches.

The base has 796 solved, 801 limits, five wrong and seven errors. The candidate has 795 solved, 802 limits, the same five wrong and seven errors. Neither arm has an unverified result. One unfinished-to-finished change and two reverse changes are all borderline under the 55-second finishing-arm rule:

| Instance | Change | Base wall (s) | Candidate wall (s) | Base nodes | Candidate nodes |
|---|---|---:|---:|---:|---:|
| p_ball_30b_5p_3d_m | gain | 60.04 | 59.62 | 11124.0 | 11498.0 |
| crudeoil_lee2_09 | loss | 59.87 | 60.06 | 204.0 | 119.0 |
| crudeoil_lee3_05 | loss | 59.77 | 60.07 | 413.0 | 215.0 |

Packing retains incumbent 8.218287544216 and closes its bound. Both crude-oil cases retain baseline incumbents; their remaining maximization upper bounds are 102.800238963156 and 85.9201176841668, with the valid bound direction. The flips and their work differences are retained without a causal or recommendation inference. Actual wall times remain reported observations, not substituted statistical penalties.

Every wrong/error row has exactly identical class, status, objective, bound and nodes across the candidate, reused base and both original 40077599340 baseline CSV arms. The five inherited wrong cases minimize, claim optimality and have objective equal to bound:

| Instance | Objective = bound | Nodes |
|---|---:|---:|
| emfl050_5_5 | 18.9135980590373 | 1 |
| ex7_3_5 | 1.20593672543405 | 6755 |
| hybriddynamic_fixedcc | 1.47352686807125 | 1 |
| hybriddynamic_varcc | 1.53587537971815 | 1273 |
| sepasequ_convent | 481.120332550933 | 7 |

The tolerance is `1e-6 + 1e-4*max(1,abs(reference))`. Checking every finite reported objective/bound against known feasible/proven reference values, including the finite error records, yields only the same twelve triggers across both arms on those five inherited cases. `emfl050_5_5` triggers both bound and claimed-optimum checks; each other case triggers one check per arm. All candidate trigger values and types exactly match the reused baseline. No new reference/tolerance inconsistency occurs. Neither arm has any strict finite primal/dual inversion, even before tolerance. The README's historical original-point/reference explanations are attributed; they are not independently re-proven here.

All seven raw error diagnostics also exactly match the reused baseline: scalar records, return code, killed flag and extracted ERROR/terminal lines. Four `ann_*_tanh` cases fail at the .nl reader for unsupported `tanh`; `fuzzy` fails for unsupported `vararg expression`. Those five have rc 0, no final status/objective/bound/nodes and are not killed. `batchs201210m` reports unresolved LP 2021 numerical trouble at node 688 and ends in SCIP Error (-6), rc 255, with retained objective/bound 2295891 / 2287345. `wastewater12m2` has the same failure at LP 8016/node 1616, rc 255, with retained objective/bound 2354.342 / 693.0847. Both are not killed, with missing final status/nodes. The LP sequence numbers are not return codes.

The same six hard-killed cases occur in both arms:

| Instance | Base wall (s) | Candidate wall (s) |
|---|---:|---:|
| acopf_case13659pegase_qcqp | 120.10 | 120.08 |
| acopf_caseactivsg25k_qcqp | 120.23 | 120.15 |
| arki0018 | 120.02 | 120.02 |
| parabol_p | 120.02 | 120.02 |
| radar-3000-10-a-8_lat_7 | 120.02 | 120.02 |
| saa_2 | 120.18 | 120.18 |

All twelve killed records have rc -9, `killed=true` and no final status/objective/bound/nodes, so they remain limits. Each arm has 1,601 rc 0 records, two inherited rc 255 LP errors and six rc -9 hard kills. No new non-killed nonzero-exit or missing-status diagnostic, or negative/nonfinite observed wall/load/solver time or node count, appears. Raw statuses are base: 794 optimal, 795 time_limit, seven infeasible and thirteen missing; candidate: 793 optimal, 796 time_limit, seven infeasible and thirteen missing. In each arm the thirteen missing statuses are seven errors plus six killed limits.

Every base CSV field and both reference fields on all 1,609 rows exactly match original self-comparison 40077599340. Every complete raw base JSON record and every original raw base line byte also matches the frozen-base records retained in diagnostic 40555497107 by name. The diagnostic is used here only as an existing raw-provenance comparison, not a new feature measurement, baseline reference or causal explanation.

Portable standard-library reproduction takes the repository root containing `README.md` and `report/data`, the new raw path, a prior raw file retaining the reused frozen base and optional output:

```text
python3 baseline-audit/scip_potts_classification_review.py /path/to/report-repository /path/to/40562017755/results.jsonl /path/to/40555497107/results.jsonl --out /path/to/review.json
```

Full records, checks and input/script SHA256 hashes are in `report-data-review-scip-potts-classification.json`. Script SHA256: `eeefd6053f3df48ef4643939c7b73bb026b8fbabaf8fc696616d81ff4fff5b1e`.

Run metadata identifies candidate `f8c8cc074c73e9b658a073ad2ddd51303da1d866` with only `presolving/pottselimination/enabled=TRUE`, frozen base `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`, full / 60 seconds / 48 workers and original base reuse. No solver, harness or report source was imported, no original point-feasibility proof or source test was run, no aggregate/cohort/paired-limit statistics were recomputed, and no shared repository file changed. This receipt assigns no cause or ON/OFF recommendation.
