Independent report data review, 2026-10-27.

I recomputed both completed decision runs directly from their `instances.csv` files, without importing or calling `report/tools/analyze_run.py`. The independent calculation is in `baseline-audit/decision_review.py`; complete numeric output is in `report-data-review.json`, both under `/home/sgusev/work/minlp-campaign/`. This review covers data and numerical claims, not a new mathematical or implementation review. No shared report files were changed and no solver was run.

The examined runs are `discopt-integer-energy/40456908790` and `discopt-grid-counts/40457246063`, with baseline self-comparison `discopt-baseline/40441271447`. Every stored base field in both decision-run CSVs exactly matches the corresponding base field of that self-comparison. The affected cohorts are the six names preserved in each feature's pre-run declaration. Both runs contain 1609 unique instances. The following SGMs use a one-second shift and the CSV time for `solved` or `unverified`, with all other classes charged 60 seconds. CSV rounding explains differences from the original unrounded `summary.json` SGMs.

| View | Finished base/candidate | Gained/lost | SGM base/candidate (s) | SGM ratio | Common finished | Common-finished SGM base/candidate (s) | Common ratio |
|---|---:|---:|---:|---:|---:|---:|---:|
| Energy, full | 605/605 | 0/0 | 23.2815226582 / 23.2951985758 | 1.0005874151 | 605 | 4.2648352738 / 4.2727251276 | 1.0018499785 |
| Energy, affected | 6/6 | 0/0 | 0.6865030453 / 0.6700000000 | 0.9759607107 | 6 | 0.6865030453 / 0.6700000000 | 0.9759607107 |
| Grid, full | 605/610 | 5/0 | 23.2815226582 / 23.0358316287 | 0.9894469519 | 605 | 4.2648352738 / 4.2591103716 | 0.9986576499 |
| Grid, affected | 1/6 | 5/0 | 41.7921326343 / 1.4793346918 | 0.0353974444 | 1 | 6.2700000000 / 0.8200000000 | 0.1307814992 |
| Self-comparison, full | 605/605 | 0/0 | 23.2815226582 / 23.2875403559 | 1.0002584753 | 605 | 4.2648352738 / 4.2683060708 | 1.0008138174 |
| Self-comparison, energy cohort | 6/6 | 0/0 | 0.6865030453 / 0.6700000000 | 0.9759607107 | 6 | 0.6865030453 / 0.6700000000 | 0.9759607107 |
| Self-comparison, grid cohort | 1/1 | 0/0 | 41.7921326343 / 41.8410437048 | 1.0011703416 | 1 | 6.2700000000 / 6.3200000000 | 1.0079744817 |

“Finished” includes both `solved` and `unverified`. Energy has 604 solved, one unverified and 1004 limit results in each arm. Grid has 604 solved, one unverified and 1004 limit results in the base, versus 609 solved, one unverified and 999 limit results in the candidate. Both arms of both runs have zero wrong and zero error rows. There are no borderline completion flips. There are no slowdowns exceeding twice the base time and costing more than five seconds, whether checked among common finished instances or across all raw CSV wall times. There are no losses to explain.

The energy subset's apparent gain is exactly the unchanged-build self-comparison movement at CSV precision, instance by instance:

| Instance | Base time | Feature candidate time | Self-comparison candidate time | Both-arm result and nodes |
|---|---:|---:|---:|---|
| `ball_mk3_10` | 0.67 | 0.67 | 0.67 | infeasible, 0 |
| `ball_mk3_20` | 0.67 | 0.67 | 0.67 | infeasible, 0 |
| `ball_mk3_30` | 0.72 | 0.67 | 0.67 | infeasible, 0 |
| `ball_mk4_05` | 0.72 | 0.67 | 0.67 | infeasible, 0 |
| `ball_mk4_10` | 0.67 | 0.67 | 0.67 | infeasible, 0 |
| `ball_mk4_15` | 0.67 | 0.67 | 0.67 | infeasible, 0 |

Five rows are classified solved. `ball_mk4_15` is unverified in every arm because no reference feasible value is available and its finite reference dual bound does not establish infeasibility. It must remain identified as unverified, as the energy draft correctly does. The feature creates no newly completed problem in this run. Its aggregate timing movement does not distinguish a feature benefit from the observed subset noise. The energy draft's reported numerical values and its reason for retaining the feature off are supported by the data. Mechanically applying the affected-ratio threshold would suggest on; the draft correctly explains an override. A small wording refinement would be to say “applying the numerical threshold to this six-instance subset gives on,” because the protocol also conditions subset totals on their being meaningful. The exact match to observed same-build noise makes off a sound judgment regardless of that threshold interpretation.

Grid's five newly finished instances are clear gains, all in the declared cohort. The complete affected table is:

| Instance | Base class/status | Base time (s) | Candidate time (s) | Base final gap | Base nodes | Candidate objective/bound | Candidate nodes |
|---|---|---:|---:|---:|---:|---:|---:|
| `graphpart_clique-20` | solved/optimal | 6.27 | 0.82 | — | 43 | 147/147 | 0 |
| `graphpart_clique-30` | limit/feasible | 39.73 | 1.02 | 0.597980 | 1370 | 495/495 | 0 |
| `graphpart_clique-40` | limit/time_limit | 60.56 | 1.27 | 0.775571 | 203 | 1183/1183 | 0 |
| `graphpart_clique-50` | limit/time_limit | 60.72 | 1.67 | 0.971021 | 77 | 2312/2312 | 0 |
| `graphpart_clique-60` | limit/time_limit | 60.91 | 1.92 | 0.993734 | 49 | 3990/3990 | 0 |
| `graphpart_clique-70` | limit/time_limit | 60.96 | 2.57 | 0.999919 | 23 | 6348/6348 | 0 |

Every grid candidate row is solved/optimal. The baseline self-comparison also leaves the five larger instances unfinished; it produces no comparable completion gain. The `-20` self-comparison movement is 6.27 to 6.32 seconds, versus 0.82 seconds for the feature. Thus the grid gain is materially larger than the observed same-build variation on this cohort. Avoid describing all five base rows as 60-second timeouts: `graphpart_clique-30` returned only feasible at 39.73 seconds and is classified limit. Its missing certificate, rather than its elapsed time, is the distinction.

Grid meets the protocol's default-on condition: no new wrong results, no losses, net five completions, and full SGM ratio 0.989447, below 1.01. The completion gain alone is adequate evidence; the one-instance common-finished subset ratio is best stated as the concrete `-20` comparison rather than promoted as a cohort statistic. The affected six-instance SGM is descriptive and heavily reflects five newly certified problems. It should accompany, rather than replace, the per-instance table and full-set view.

At review time, `discopt-grid-counts.tex` still said the run was queued and its artifact pending. Those statements are stale and should be replaced by the completed-run results, its reused baseline provenance, and an explicit recommendation. The pre-run declaration, run metadata and generated tables are already present. The energy draft's “awaits final independent data review” can now reference this completed review once the report coordinator has checked it. Both PRs must remain described as unmerged unless the user's instruction changes.

Neither run proves the absence of implementation bugs: harness correctness checks only recorded objective values and bounds against the reference, while local tests and the separate proof/code reviews supply different evidence. No server activation log is in these artifacts. The energy draft correctly separates local activation evidence from the server comparison. The grid chapter should preserve that distinction. There is no held-out set, each arm was solved once, base results were measured earlier, and feature interactions remain unmeasured.
