# SCIP grid run 40526309748: narrow correctness audit

All five wrong and seven error rows have exactly identical class, status, objective, bound and nodes across grid base, grid candidate, self-comparison base and self-comparison candidate (40077599340). All 1609 feature base fields exactly reuse self base. Times differ and are excluded from scalar identity. There is no new wrong/error row and no new numerical result among those twelve rows.

The five wrong rows are `emfl050_5_5`, `ex7_3_5`, `hybriddynamic_fixedcc`, `hybriddynamic_varcc`, and `sepasequ_convent`. Their exact values and the unchanged reference/tolerance explanations are already recorded in `report-data-review-boolean-correctness.md`; this audit checked the grid CSV independently and confirms the same scalars.

Saved raw records additionally establish unchanged process diagnostics for all seven errors. The four `ann_*_tanh` cases report the .nl reader's unsupported `tanh`; `fuzzy` reports unsupported `vararg expression`. These five have rc 0, missing status/objective/bound/nodes, and `killed=false`. `batchs201210m` reports unresolved numerical trouble in LP 2021 at node 688; `wastewater12m2` reports unresolved numerical trouble in LP 8016 at node 1616. Both end with SCIP Error (-6), rc 255, missing final status/nodes, and `killed=false`. Their retained last-table objective/bound pairs remain 2295891 / 2287345 and 2354.342 / 693.0847 respectively. The extracted ERROR/terminal lines, return codes and scalar records match exactly across grid base/candidate and Boolean base/candidate. The self-comparison candidate raw file was unavailable at the standard campaign download path; its CSV identity was checked, while raw base is the reused self base.

The two crudeoil losses also occur in the separate Boolean run 40526279754. Both are maximization instances. This is a cross-run observation, without a causal attribution:

| Instance | Frozen base | Grid candidate | Boolean candidate |
|---|---|---|---|
| crudeoil_lee2_09 | optimal, 59.87 s, 204 nodes, obj=bound 101.174566259022 | time_limit, 60.06 s, 126 nodes, obj 101.174566259022, bound 102.800238963156 | time_limit, 60.07 s, 115 nodes, same obj and bound as grid |
| crudeoil_lee3_05 | optimal, 59.77 s, 413 nodes, obj=bound 85.4489133394566 | time_limit, 60.07 s, 247 nodes, obj 85.4489133394566, bound 85.903516335253 | time_limit, 60.08 s, 109 nodes, same obj, bound 86.3133863636369 |

All loss candidate statuses are time limits, not crashes or hard kills. Grid raw records give rc 0, `killed=false`, and solver time 60.0 seconds on each. Their incumbents agree with their baseline incumbents; the upper bounds have not closed. Base completion times above 55 seconds make these borderline losses under the fixed protocol, but the losses remain in the accounting. These records do not explain the different search trajectories or establish feature activation/refusal on either model.

Reproduction: `baseline-audit/grid_correctness_review.py`; complete values and source-file SHA256 hashes: `report-data-review-grid-correctness.json`. No solver ran, no harness or calculator was imported, and no shared report file changed. Metadata identifies candidate `fd6257cc8352f7ed0f103590f9a24d74f1de5227` with only `presolving/gridcounts/enabled=TRUE`, full / 60 seconds / 48 workers, frozen base `a767087e2e1cc3908eb4fbb9581b2336a9a4529b` reused from 40077599340.
