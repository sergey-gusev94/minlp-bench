# SCIP Boolean main-only run 40540761157: raw/classification audit

PASS. All 3,218 raw records are unique instance/arm pairs covering the full 1,609 instances in both arms. Each raw status, objective, bound and node field exactly matches its copied CSV field; every wall time matches after rounding to two decimals. An independent application of the repository README's documented reference rules to every raw record, using pinned CSV primal/dual references and objective senses, reproduces all classes with zero mismatches.

The base has 796 solved, 801 limits, five wrong and seven errors; the candidate has 810 solved, 787 limits, the same five wrong and the same seven errors. Neither arm has an unverified result. There are sixteen gains: fifteen clear autocorrelation completions plus the borderline `p_ball_30b_5p_3d_m` completion at 59.76 seconds. Both losses are borderline: `crudeoil_lee2_09` and `crudeoil_lee3_05` finished in the base at 59.87 and 59.77 seconds. This classification audit retains those losses; their mechanisms, affected views and aggregate metrics are separate parent reviews.

Every one of the twelve wrong/error rows has exactly the same class, status, objective, bound and nodes in the new base/candidate, baseline self-comparison base/candidate (40077599340), and initial Boolean candidate (40526279754). The five inherited wrong rows all minimize, claim optimality, and have objective equal to bound:

| Instance | Objective = bound | Nodes |
|---|---:|---:|
| emfl050_5_5 | 18.9135980590373 | 1 |
| ex7_3_5 | 1.20593672543405 | 6755 |
| hybriddynamic_fixedcc | 1.47352686807125 | 1 |
| hybriddynamic_varcc | 1.53587537971815 | 1273 |
| sepasequ_convent | 481.120332550933 | 7 |

The repository README's reference/feasibility-tolerance explanations remain the same as in the initial Boolean audit. This independent classification uses `1e-6 + 1e-4*max(1,abs(reference))` and confirms those same five reference-direction contradictions. It does not independently recheck historical returned points against original constraints or re-prove the historical bound audit. No new wrong result appears.

All seven errors have missing final status and node count. The four `ann_*_tanh` rows fail at the .nl reader with unsupported `tanh`, and `fuzzy` with unsupported `vararg expression`; all five have rc 0, are not killed, and have no objective/bound. `batchs201210m` has rc 255 and unchanged unresolved numerical trouble in LP 2021 at node 688, ending in SCIP Error (-6); its retained objective/bound is 2295891 / 2287345. `wastewater12m2` has rc 255 and the same error at LP 8016/node 1616, with retained objective/bound 2354.342 / 693.0847. Both are not killed. Extracted ERROR/terminal lines, return codes and scalar diagnostic records are exactly identical across new base/candidate and initial base/candidate. The self-comparison candidate raw file was not needed for that statement; its CSV scalars were checked.

Six hard-killed cases occur in both arms:

| Instance | Base wall (s) | Candidate wall (s) |
|---|---:|---:|
| acopf_case13659pegase_qcqp | 120.10 | 120.08 |
| acopf_caseactivsg25k_qcqp | 120.23 | 120.14 |
| arki0018 | 120.02 | 120.02 |
| parabol_p | 120.02 | 120.02 |
| radar-3000-10-a-8_lat_7 | 120.02 | 120.02 |
| saa_2 | 120.18 | 120.17 |

All twelve killed records have rc -9, `killed=true`, and missing status/objective/bound/nodes; they correctly remain limits. Recorded tails show symmetry computation as the last message on the two large ACOPF cases, `arki0018`, and `radar-3000-10-a-8_lat_7`; `saa_2` ends in presolving and `parabol_p` after its presolved-model summary. Those are the last observed stages, not proof of the internal operation responsible for the whole overrun.

Return-code counts per arm are 1,601 rc 0, two rc 255 inherited LP errors, and six rc -9 hard kills. There is no new non-killed nonzero-exit or missing-status diagnostic, and no negative/nonfinite observed wall/load/solver time or reported node count. Raw status counts are base: 794 optimal, 795 time_limit, seven infeasible, thirteen missing (seven errors and six kills); candidate: 808 optimal, 781 time_limit, seven infeasible, thirteen missing. No new process anomaly was found relative to the inherited errors.

Every new base CSV field and both reference fields on all 1,609 rows exactly match frozen self-comparison 40077599340. Every new raw base record is also exactly equal to the corresponding raw base record copied in initial run 40526279754. This confirms the reused provenance; it is not another baseline measurement.

Portable standard-library reproduction (the first argument is the repository root containing `README.md` and `report/data`, not its `report` directory):

```text
python3 baseline-audit/scip_boolean_main_only_classification_review.py /path/to/report-repository /path/to/40540761157/results.jsonl /path/to/40526279754/results.jsonl --out /path/to/review.json
```

Complete records, checks and input/script hashes are in `report-data-review-scip-boolean-main-only-classification.json`. Script SHA256: `885a65bc4227ed12b1a0fe66f2e6b35021fdc84c71b114cf14f042b9c39a77fd`.

Metadata identifies candidate `96437b4f9dcb5e05418536c51bac909112791655` with only `presolving/booleanlowreach/enabled=TRUE`, frozen SCIP baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`, full / 60 seconds / 48 workers, base reused from 40077599340. This audit imports no solver, harness or report source and makes no aggregate speed, activation or full solution-feasibility claim. No solver ran and no shared repository file changed.
