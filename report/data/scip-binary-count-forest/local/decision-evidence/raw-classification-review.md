# Native SCIP binary-count-forest raw audit: run 40596222927

The independent audit reconciles all 3,218 raw records (1,609 instance pairs) with the CSV and local reference table. It finds no new wrong results, errors, killed processes, or actual-wall slowdowns greater than both 2 times baseline and 5 seconds. Class counts remain 796 solved, 801 limited, 5 wrong, and 7 errors in each arm. The one completion loss and one gain are both near the time limit and are also present in the separate unchanged-baseline control.

This note covers raw classifications, scalar/reference consistency, process outcomes, completion changes, wall-time gates, and the original four-instance prospective cohort. The parent owns paired-limit quality and the overall decision. No solver, source, test, variant, or remote action was performed.

## Identity and reconciliation

The saved metadata identifies candidate `2cf0392d952bf755dcb2b094d632c8e49599138f`, baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`, the full set, 60-second solver limit, 48 workers, and the sole candidate option `presolving/binarycountforest/enabled=TRUE`. Baseline results are reused from run `40077599340`. Every baseline CSV field and reference field matches that frozen baseline packet.

The standard-library script independently applies the reference and objective-sense checks, using tolerance `1e-6 + 1e-4 * max(1, abs(reference))`. All raw classifications, statuses, objectives, bounds, node counts, rounded wall times, and reference scalars match the CSV. Summary class counts match the independent counts. There are no missing or duplicate instance/arm records and no scalar/process-shape signals.

| Class | Baseline | Candidate |
|---|---:|---:|
| Solved | 796 | 796 |
| Limit | 801 | 801 |
| Wrong | 5 | 5 |
| Error | 7 | 7 |

## Completion changes and control context

Actual serialized raw walls are shown below, rounded to six decimals only for display. Both completed sides exceed the protocol's 55-second borderline threshold. Neither change is credited as a clear completion change.

| Instance / arm | Class and status | Wall (s) | Solver time (s) | Incumbent | Bound | Nodes |
|---|---|---:|---:|---:|---:|---:|
| `crudeoil_lee2_09` baseline | solved / optimal | 59.874130 | 59.79 | 101.174566259022 | 101.174566259022 | 204 |
| `crudeoil_lee2_09` candidate | limit / time_limit | 60.059897 | 60.00 | 101.174566259022 | 102.647607564523 | 145 |
| `p_ball_30b_5p_3d_m` baseline | limit / time_limit | 60.043149 | 60.00 | 8.218287544216 | 0 | 11,124 |
| `p_ball_30b_5p_3d_m` candidate | solved / optimal | 59.909040 | 59.85 | 8.218287544216 | 8.218287544216 | 11,498 |

The crude-oil model maximizes. The candidate retains the same incumbent, consistent with reference `101.1745663`, but has a weaker upper bound and fails to finish the proof within the limit. The packing model minimizes. Its candidate retains the same incumbent and finishes the proof; that value is within tolerance of reference `8.218290367`. All four processes exit with code 0 and are not killed.

Separate unchanged-baseline control run `40555497107` precedes this feature run. It also limits on `crudeoil_lee2_09`, at wall `60.061633109115064`, with exactly the candidate's incumbent, upper bound, and 145 nodes. It also solves `p_ball_30b_5p_3d_m`, at wall `59.7608750180807`, with exactly the candidate's incumbent, bound, and 11,498 nodes. Thus both observed flips recur without enabling this feature. The actual feature-versus-frozen-baseline flips remain recorded.

The only candidate class differing from that separate control is `crudeoil_lee3_05`: this candidate solves at wall `59.83134011994116`, objective and bound `85.4489133394566`, and 413 nodes; control limits at `60.08137512602843`, the same incumbent, upper bound `85.9201176841668`, and 225 nodes. The frozen baseline also solves this instance, so it is not a feature-versus-baseline completion change.

This comparison does not identify a unique hardware or scheduling cause, establish zero marginal overhead, refresh the noise distribution, or replace the frozen baseline. The raw records contain no feature-activation telemetry and do not establish whether the feature activated on these models.

## Every wrong result and error

All five inherited wrong results are `optimal` reports whose objective equals their bound. Every `(class, status, objective, bound, nodes)` tuple is identical between arms. The table retains the actual reference discrepancy; these remain wrong under the benchmark gate.

| Instance | Reported objective and bound, both arms | Reference primal / dual | Check causing wrong classification |
|---|---:|---|---|
| `emfl050_5_5` | 18.9135980590373 | 18.91165289 / 18.91340776 | Minimization bound exceeds reference primal beyond tolerance |
| `ex7_3_5` | 1.20593672543405 | 1.20687143 / 1.206653048 | Incumbent lies below reference dual beyond tolerance |
| `hybriddynamic_fixedcc` | 1.47352686807125 | 1.473777778 / 1.473777778 | Incumbent lies below reference dual beyond tolerance |
| `hybriddynamic_varcc` | 1.53587537971815 | 1.536415161 / 1.536415161 | Incumbent lies below reference dual beyond tolerance |
| `sepasequ_convent` | 481.120332550933 | 482.4997971 / 482.4997952 | Incumbent lies below reference dual beyond tolerance |

The seven inherited errors have matching causes in the retained output tails:

- `ann_compressor_tanh`, `ann_cumene_tanh`, `ann_fermentation_tanh`, and `ann_peaks_tanh`: the NL reader rejects unsupported `tanh`.
- `fuzzy`: the NL reader rejects an unsupported vararg expression.
- `batchs201210m`: unresolved LP numerical trouble, SCIP error `-6`, at node 688 / LP 2021 in both arms. Both retain incumbent 2,295,891 and bound 2,287,345.
- `wastewater12m2`: unresolved LP numerical trouble, SCIP error `-6`, at node 1,616 / LP 8,016 in both arms. Both retain incumbent 2,354.342 and bound 693.0847.

The five reader failures exit with code 0 and no status; the two LP failures exit with code 255 and no status. These missing-status outcomes are classified as errors. All 12 wrong/error semantic CSV tuples are unchanged.

## Process and slowdown gates

Each arm has 1,601 code-0 exits, two code-255 LP failures, and six code-`-9` killed processes. The same six instances are killed in both arms: `acopf_case13659pegase_qcqp`, `acopf_caseactivsg25k_qcqp`, `arki0018`, `parabol_p`, `radar-3000-10-a-8_lat_7`, and `saa_2`. Their raw walls are approximately 120 seconds, with no reported status, incumbent, bound, nodes, or solver time. They remain limits. No killed process is added or removed.

The slowdown check covers every class, including errors and killed limits. It compares `Decimal` values read directly from serialized raw wall numbers, requiring both `candidate > 2 * baseline` and `candidate - baseline > 5`. No row meets both conditions. A separate check of CSV-rounded walls also finds none. No 60-second scoring penalty is used for these checks.

## Original prospective cohort

All four frozen prospective cases remain solved at CSV wall 0.03 seconds and zero nodes in both arms. No speed or completion improvement is demonstrated in this cohort.

| Instance | Baseline objective / bound | Candidate objective / bound | Reference |
|---|---|---|---:|
| `st_miqp1` | 281 / 281 | 281 / 281 | 281 |
| `st_test1` | 0 / 0 | -1e-9 / -1e-9 | 0 |
| `st_test5` | -110 / -110 | -110 / -110 | -110 |
| `st_test6` | 471 / 471 | 471 / 471 | 471 |

The `st_test1` difference is within the stated reference tolerance. The original cohort is retained unchanged; no measured cases were added to it.

## Evidence binding

The machine receipt is `raw-classification-review.json`, SHA-256 `6f76e798fc1bc8061e36ee720c1cb3c7ef8576fcb25bea2f5dd6826999beffe2`. It records all classifications, exceptional records and output tails, control comparisons, original cohort rows, reconciliation signals, and input hashes. The script SHA-256 is `0c5252317c158ce59520780ee8fe6b2f8cbee817f574efcbf5d5f7797fb319fa`.

| Saved input | SHA-256 |
|---|---|
| External `results.jsonl` | `d79961de9062ab73723f4f397bb37d53a830153352f9d33ca4fc011f35247fba` |
| `instances.csv` | `ec51cdf747fdf36cc80d9192f518fd9544e8eb8c9a80c4bcadff3188afcff890` |
| `summary.json` | `c1127b61ba37df434b8ed9418ebda48f768525fc75b69ad7832a07b78ee1b243` |
| `run.json` | `dfa1bc3ac5ea116f9723f30a866b04d6cb506347bade26c48fc13403492de422` |
| `report.md` | `fe4fee5c0286fdfe0ed87a81beca601a1a6cc1291d749826e1acbd327d6ec3a1` |
| Frozen baseline CSV | `a63d24027d7714dc51f1fad0d4a5863e43bdc1caf6a5c5d69fec3135941bbffe` |
| Local reference table | `0ec2cb1e766f6ee04b5d7e1aa8deee91c5eaab5b2eeb9c7fbaa45bc28dcc8283` |
| Original `affected.txt` | `b35372c757ae50a7308f0476665337f01158dc722c9570c0ad66c8adf23c4753` |
| Control raw | `7e55747e59d9b4d18a5c3b77d0aa650eb188d7d643ae233e11d7346a3c31748e` |
| Control CSV | `cb83018b94ef938db8e39c57c613c11740f919c42ef1021236521c83e5a0c43e` |
| Control metadata | `98c39b2586cd6f55c076f64b723b7a9a5318f9e77d81e16fe96f9374ac2620cb` |
