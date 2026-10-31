# Native SCIP integer-quadratic run 40558754978: raw/classification audit

PASS for this narrow audit. All 3,218 saved raw records are unique instance/arm pairs covering 1,609 instances in both arms. Raw status, objective, bound and nodes exactly match the copied CSV, and every raw wall time matches after rounding to two decimals. An independent classifier using the repository README rules, pinned CSV primal/dual references and pinned objective senses reproduces every class with zero mismatches.

The base has 796 solved, 801 limits, five wrong and seven errors. The candidate has 795 solved, 802 limits, the same five wrong and seven errors. Neither has an unverified result. There are no gains and one borderline loss, `crudeoil_lee2_09`: base optimal at 59.87 seconds and 204 nodes, candidate time_limit at 60.06 seconds and 131 nodes. Its incumbent remains 101.174566259022 while the candidate upper bound is 102.800238963156, reported gap 0.015814. The instance maximizes; its remaining upper bound has the valid direction. This audit retains the loss without assigning a mechanism, policy effect or enablement judgment.

Every wrong/error row has exactly identical class, status, objective, bound and nodes across new base/candidate, both original baseline self-comparison CSV arms (40077599340), and initial Q03 candidate CSV (40530506259). The five inherited wrong rows minimize, claim optimality, and have common objective equal to bound:

| Instance | Objective = bound | Nodes |
|---|---:|---:|
| emfl050_5_5 | 18.9135980590373 | 1 |
| ex7_3_5 | 1.20593672543405 | 6755 |
| hybriddynamic_fixedcc | 1.47352686807125 | 1 |
| hybriddynamic_varcc | 1.53587537971815 | 1273 |
| sepasequ_convent | 481.120332550933 | 7 |

The unchanged tolerance is `1e-6 + 1e-4*max(1,abs(reference))`. Checking every finite reported value against its known feasible/proven-bound reference, including the finite error records, yields twelve reference-check triggers across both arms: the same six checks per arm on those five inherited wrong instances (`emfl050_5_5` triggers both bound and claimed-optimum checks). Candidate trigger types and values exactly match baseline. No new reference/tolerance inconsistency occurs. There is no strict finite primal/dual inversion in either arm, even before tolerance. The README's historical original-point/reference explanations are attributed rather than independently re-proven here.

All seven raw errors retain exact scalar records, return codes, killed flags and extracted ERROR/terminal lines against the reused baseline. The four `ann_*_tanh` inputs report unsupported `tanh` at the .nl reader; `fuzzy` reports unsupported `vararg expression`. Each of those five has rc 0, missing status/objective/bound/nodes and is not killed. `batchs201210m` reports unresolved LP 2021 numerical trouble at node 688 and ends in SCIP Error (-6), rc 255, with retained objective/bound 2295891 / 2287345. `wastewater12m2` has the same diagnostic at LP 8016/node 1616, rc 255, with retained objective/bound 2354.342 / 693.0847. Both have missing final status/nodes and are not killed. LP sequence numbers are not return codes.

Six hard-killed cases retain the same names in both arms:

| Instance | Base wall (s) | Candidate wall (s) |
|---|---:|---:|
| acopf_case13659pegase_qcqp | 120.10 | 120.08 |
| acopf_caseactivsg25k_qcqp | 120.23 | 120.15 |
| arki0018 | 120.02 | 120.02 |
| parabol_p | 120.02 | 120.02 |
| radar-3000-10-a-8_lat_7 | 120.02 | 120.02 |
| saa_2 | 120.18 | 120.17 |

All twelve killed records have rc -9, `killed=true` and no final status/objective/bound/nodes, so they remain limits. Return-code totals per arm are 1,601 rc 0, two inherited rc 255 LP errors and six rc -9 hard kills. No new non-killed nonzero-exit or missing-status diagnostic, or negative/nonfinite observed wall/load/solver time or node count, appears. Raw statuses are base: 794 optimal, 795 time_limit, seven infeasible and thirteen missing; candidate: 793 optimal, 796 time_limit, seven infeasible and thirteen missing. Each arm's thirteen missing statuses consist of seven errors and six killed limits.

Every base CSV field and both reference fields on all 1,609 rows exactly match original 40077599340. In addition, every complete raw base JSON record and every original raw base line byte matches the frozen-base records retained in shared diagnostic 40555497107 by instance name. This is an identity/provenance comparison, not a new baseline measurement or causal attribution.

Portable standard-library reproduction takes the repository root containing `README.md` and `report/data`, the new raw path and a prior raw file carrying the reused baseline, plus optional output:

```text
python3 baseline-audit/scip_integer_quadratic_repeat_classification_review.py /path/to/report-repository /path/to/40558754978/results.jsonl /path/to/40555497107/results.jsonl --out /path/to/review.json
```

Complete raw records, reference checks, invariants and input/script SHA256 hashes are in `report-data-review-scip-integer-quadratic-repeat-classification.json`. Script SHA256: `8ce8ced5471d603332a86655fbf62a43f0de3f8789957e22f7161f9084202f6c`.

Metadata identifies candidate `e7656bcdfcac49d6eeed20e714bc23d7b609976e` with only `presolving/integerquadratic/enabled=TRUE`, frozen base `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`, full / 60 seconds / 48 workers and original base reuse. No solver, harness or report source was imported, no original point feasibility proof was repeated, no aggregate/cohort/paired-limit statistics were recomputed, and no shared repository file changed. Initial Q03 and the shared baseline diagnostic are context/provenance only; this receipt assigns no cause, policy conclusion or ON/OFF recommendation.
