# Final main-only Boolean decision: losses, correctness and residual risk

The final main-only revision has a clear measured benefit: run `40540761157` solves 810 of 1609 instances against 796 for the frozen baseline. The same fifteen autocorrelation instances are clear gains in both the initial and final measurements. Two crude-oil instances remain borderline proof-completion losses, and packing remains a borderline gain. No new wrong or error classification appears. The exact cause of the crude-oil throughput differences remains unresolved; the source evidence does not justify calling them random noise or claiming identical whole executions.

The final source excludes Boolean extraction, dynamic programming, point submission and bound publication on both lost crude-oil problems, and on the packing problem, throughout the original main problem and supported copied SCIP instances. This bounds the feature-specific risk more tightly than the initial investigation. It does not establish zero registration or callback cost, exclude budget-dependent ordinary solver behavior, or identify the cause of the observed node changes.

My recommendation is a favorable performance judgment for the main-only deployment policy, **as an explicit root judgment accepting the two retained borderline losses and their unresolved causal attribution**. The evidence supports a substantial, reproducible structural benefit and no new correctness failure. It does not mechanically satisfy a strict interpretation that every loss needs an identified throughput cause. Under that interpretation, the protocol's default remains `off`; an `on` judgment must state its departure and reasoning. This author note does not clear that causal gate, change the code default, merge the PR, or make the decision for root.

## Exact data and audit scope

The final run binds candidate `96437b4f9dcb5e05418536c51bac909112791655`, baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`, `presolving/booleanlowreach/enabled=TRUE`, `full`, 60 seconds, 48 workers and the standard build recipe. Its candidate ran on 2026-10-27. Baseline records are reused from run `40077599340`, measured on 2026-10-24. The arms were not measured simultaneously.

The four report artifacts are under `report/data/scip-boolean-lowreach/40540761157/` in the report worktree. The precise external raw records are `/home/sgusev/work/minlp-campaign/downloads/40540761157/bench-40540761157/results.jsonl`. They contain parsed summary fields, not full SCIP output, feature activation messages, LP/NLP traces, subsolver budgets, branch histories or point vectors. No such missing information is inferred here.

The read-only script `main-only/decision-investigation/audit-results.py` reclassifies all 3218 final raw records using the pinned reference data and harness checker. All classes match the retained CSV. It also verifies that all 1609 reused baseline raw records are exactly equal to the first measurement's baseline records. Detailed records, raw line numbers and input hashes are in `decision-investigation/results-audit.json`. The independent classification receipt is `main-only/decision-review-classification.md`.

| Statistic | Baseline | Final main-only candidate |
| --- | ---: | ---: |
| Solved on full set | 796 | 810 |
| Limited on full set | 801 | 787 |
| Wrong / error | 5 / 7 | 5 / 7 |
| Solved in predeclared 55-member cohort | 14 | 29 |
| Full shifted-mean ratio | — | 0.952351000548 |
| Common-solved shifted-mean ratio, 794 cases | — | 0.977365475577 |
| Cohort shifted-mean ratio | — | 0.239997275821 |
| Unchanged-baseline cohort noise ratio | — | 1.000480562512 |

The ratios use the protocol's one-second shift and CSV wall times, with unfinished instances charged at 60 seconds. The full result is sixteen gains minus two losses: fifteen clear autocorrelation gains, one borderline packing gain and two borderline crude-oil losses. No row in the full raw data is slower by both more than 2× and more than five seconds. The noise ratio comes from the baseline's within-run self-comparison; it does not measure variation between October 24 and October 27 or explain any particular flip.

## Every final loss and the borderline packing gain

All records below have process return code zero and `killed=false`. In each model, the baseline, first candidate and final candidate report exactly the same incumbent. Equality of reported values does not independently establish equality or feasibility of point vectors, which were not retained.

| Instance / arm | Class | Wall seconds | Solver seconds | Nodes | Reported bound |
| --- | --- | ---: | ---: | ---: | ---: |
| crudeoil_lee2_09, base | solved | 59.874130244 | 59.79 | 204 | 101.174566259022 |
| crudeoil_lee2_09, first b056 | limit | 60.071510976 | 60.00 | 115 | 102.800238963156 |
| crudeoil_lee2_09, final 96437 | limit | 60.075917051 | 60.00 | 124 | 102.800238963156 |
| crudeoil_lee3_05, base | solved | 59.774874570 | 59.69 | 413 | 85.4489133394566 |
| crudeoil_lee3_05, first b056 | limit | 60.080295639 | 60.00 | 109 | 86.3133863636369 |
| crudeoil_lee3_05, final 96437 | limit | 60.067619526 | 60.00 | 247 | 85.903516335253 |
| p_ball_30b_5p_3d_m, base | limit | 60.043149296 | 60.00 | 11124 | 0 |
| p_ball_30b_5p_3d_m, first b056 | solved | 59.912982551 | 59.85 | 11498 | 8.218287544216 |
| p_ball_30b_5p_3d_m, final 96437 | solved | 59.760663352 | 59.70 | 11498 | 8.218287544216 |

**crudeoil_lee2_09.** Both arms maximize and retain incumbent `101.174566259022`. The final candidate stops with a valid-direction upper bound `102.800238963156` and relative gap `0.0158139000505`. It processes 124 rather than 204 nodes: 80 fewer, or 39.22% fewer. The final policy does not recover this loss. A 0.202-second wall-time difference is not an explanation for the material throughput change. The raw data cannot distinguish different per-node work, a different search path, ordinary time-budget decisions or between-run conditions.

**crudeoil_lee3_05.** Both arms maximize and retain incumbent `85.4489133394566`. The final candidate's upper bound is `85.903516335253`, with relative gap `0.00529201847829`. It processes 247 rather than 413 nodes: 166 fewer, or 40.19% fewer. It gets farther than the initial candidate's 109 nodes and improves that candidate's bound, but still fails to finish. Those observations do not establish that the new scope policy caused the changed progress. The exact throughput mechanism is unresolved here too.

**p_ball_30b_5p_3d_m.** Both arms minimize and retain incumbent `8.218287544216`. The baseline ends with lower bound zero; the final candidate closes the bound at 59.761 wall seconds after 11498 nodes, 374 more than the baseline. This is a borderline proof-completion gain, not evidence that the Boolean method optimizes this packing formulation. Its original main source is permanently outside the variable cap, and supported sub-SCIPs skip the feature.

Each flip has a finished arm after 55 seconds, so each is borderline under the predeclared protocol rule. All remain in the solved totals. None is counted as a clear structural gain or loss.

Pinned reference primal/dual values are `101.1745663/101.1745663` for crudeoil2, `85.44891308/85.44891312` for crudeoil3, and `8.218290367/8.218290367` for packing. The checker uses `1e-6 + 1e-4*max(1,abs(reference))` with maximization orientation applied before comparison. The small crudeoil3 incumbent crossing above its reference dual, and packing's crossing below its reference dual, are within that fixed tolerance. Their reported bounds point in the correct direction and all six final classifications reproduce exactly. This is a reference/classification audit, not a new original-point feasibility proof.

## Main-source exclusion and copied-instance policy

A new minimal observer was compiled against the already built clean `96437b4f9d` library. It reads the actual pinned NL files, brackets the unchanged Boolean callback with read-only presolvers at priorities 100000001 and 99999999, and interrupts immediately afterward. Default initialization and initial heuristics remain enabled. It performs no remaining ordinary presolve or branch-and-bound experiment. All four runs return zero and report the matching final marker. Commands, input hashes and complete logs are retained under `main-only/decision-investigation/`; no local timing claim is made.

| Instance | Current / original variables | Current / original rows | Binary / continuous | Boolean call / changes |
| --- | ---: | ---: | ---: | --- |
| crudeoil_lee2_09 | 2079 / 2079 | 4827 / 4827 | 126 / 1953 | 0→1 / no changes |
| crudeoil_lee3_05 | 1280 / 1280 | 2786 / 2786 | 70 / 1210 | 0→1 / no changes |
| p_ball_30b_5p_3d_m | 195 / 195 | 249 / 249 | 150 / 45 | 0→1 / no changes |
| wastepaper4 | 76 / 76 | 38 / 38 | 44 / 32 | 0→1 / no changes |

All observations are at round zero and depth zero. The maximum other presolver priority is 9999999 and the maximum propagator presolve priority is 8000000, so neither precedes the Boolean callback. Each main callback returns at `SCIPgetNConss(scip)!=1`, before a source object, variable scan or expression access. Bounds, fixings, aggregations and deleted rows all remain zero in its counters.

For both crude-oil models and packing, the exclusion is stronger than a first-call observation. An accepted callback requires both `SCIPgetNVars(scip)<=121` and `SCIPgetNVars(scip)==SCIPgetNOrigVars(scip)`. The original counts are respectively 2079, 1280 and 195. In the same fixed original problem these conditions cannot both hold, even if later presolve shrinks the transformed model to one row or fewer variables. Thus the original main problem cannot enter expression extraction, DP or publication at any later call or reinitialized lifecycle. This argument uses the actual admission condition and original counts, not just exclusion from the 55-member cohort.

The main-only revision first checks the enabled switch, then returns if the private `copied` flag is true or `SCIPgetSubscipDepth(scip)>0`. The private flag is initialized false on plugin inclusion and set true by the COPY callback; parameter copying cannot reset it. Public problem-copy APIs set target depth to source depth plus one. The committed fixture separately covers standard problem copy, plugin-only copy at depth zero, and a problem copy into independently installed plugins. Every target inherits `enabled=TRUE`, publishes no incumbent or bound, while the eligible original still activates. Both independent exact-head delta reviews inspected those API contracts and reran the fixture.

Consequently supported SCIP copy routes cannot turn a reduced crude-oil or packing subproblem into an optimization opportunity for this feature. The policy makes no claim to identify an arbitrary external model manually reconstructed in a fresh SCIP using neither the COPY callback nor public copy-depth metadata. No evidence shows that such an unmarked route occurred in these runs. The static-problem and valid-presolve scope of the approved feature is unchanged.

This excludes optional mathematical work on the final crude-oil losses and packing gain. It does **not** exclude plugin allocation/registration, parameter and copy bookkeeping, callback scheduling/clock accounting, or the cheap enabled/copy/depth/count checks. It does not prove those costs are zero or show that baseline and candidate execute identical ordinary solver work. Their magnitude and any indirect interaction with a wall-clock budget are not quantified by the retained records. Ordinary solver timing, build layout and between-run execution conditions are also not separated. None is asserted as the demonstrated cause.

## Initial measurement and wastepaper4

Initial b056 run `40526279754` remains retained and used evidence for that revision: 796→809 solved, fifteen clear cohort gains, the borderline packing gain and three borderline losses. The full and cohort ratios were `0.952093852871` and `0.239468848522`. The final run measures the narrower deployment policy; it is not a second measurement of identical code and should not be pooled with the first as such. Both measurements retain all original gains and losses. Any ledger supersession is root's explicit reporting decision.

Wastepaper4 changes from the initial candidate's limit at `60.029865256` seconds and 18660 nodes to final optimal at `58.312307408` seconds and 18671 nodes. The reused baseline is optimal at `57.965415062` seconds and 18671 nodes. All three report incumbent `0.00347914838997159`; the final proof bound equals it. Its pinned reference primal/dual pair is `0.003479162687/0.00347913949`, and all values remain within the protocol check.

The fresh final observer records 38 rows and 32 continuous variables at the first main call, so that call refuses before extraction. Its original count of 76 alone does not give the permanent greater-than-121 exclusion used for the other three models. The existing one-call presolver limit prevents reconsideration during ordinary later rounds of that same lifecycle; a distinct lifecycle is not a global call-limit guarantee. Supported copied instances now skip regardless of shape. There is no server trace showing whether b056 did Boolean work in a wastepaper subproblem, or linking that work to the initial loss. The observed recovery must not be credited to the scope policy as an established mechanism.

The revision was justified as a bounded main-instance deployment policy, whether or not copied work caused any initial loss. The final run confirms that it retains the fifteen clear target gains. It does not demonstrate that the policy cured either crude-oil loss or caused wastepaper's recovery.

## All inherited wrong and error rows

The raw audit finds exactly the same five wrong names and seven error names in both final arms. For every one, status, reported objective, bound, node count, return code and killed flag exactly match the reused baseline. There are no new wrong/error names or differing semantic tuples. Timings are not asserted equal.

| Inherited wrong row | Common objective and bound | Nodes |
| --- | ---: | ---: |
| emfl050_5_5 | 18.9135980590373 | 1 |
| ex7_3_5 | 1.20593672543405 | 6755 |
| hybriddynamic_fixedcc | 1.47352686807125 | 1 |
| hybriddynamic_varcc | 1.53587537971815 | 1273 |
| sepasequ_convent | 481.120332550933 | 7 |

These are the inherited reference/tolerance cases documented in the harness README and prior baseline audit: emfl050's listed feasible value is below its proven exact optimum; ex7_3_5 and the two hybriddynamic cases exploit SCIP's feasibility tolerance relative to the reference checker; sepasequ's accepted value near 481.12 has a roughly `1.6e-8` constraint violation despite bounds near 482.50 from other solvers. This audit records that they remain identical; it neither calls them new feature failures nor upgrades them into fresh feature correctness certificates.

The seven errors are the four `ann_*_tanh` inputs, `fuzzy`, `batchs201210m` and `wastewater12m2`. The prior baseline diagnostics identify unsupported tanh reader operations, a variable-argument reader operation, and inherited LP numerical failures for the final two. The summary raw fields match the baseline exactly in each row, including the two final LP-error return codes 255. The existing diagnostics are inherited evidence; the downloaded summary records are not a new full-output reproduction of their error messages. All six hard-killed records in each arm retain their class as well; the independent classification audit lists them.

The numerical correctness gate therefore has no newly flagged failure in this final run. This conclusion is limited to the protocol's retained result/reference checks and the separately reviewed proof/code. It is not an independent feasibility audit of all 1609 output vectors.

## Decision boundary

The strong benefit is concentrated where the exact source theorem applies: the same fifteen formerly limited autocorrelation instances are solved in both retained measurements, and the 55-member cohort improves 14→29 with a ratio about 0.240. The final full-set net gain is fourteen and its time ratio is about 0.952. No new wrong/error result or qualifying severe slowdown is recorded. Those facts support retaining this solver-speed development.

The residual cost is explicit: two recorded proof-completion losses on crude-oil instances, with material node reductions and no exact throughput explanation. Their source/copy guards exclude the optional mathematical optimization path, not all execution effects of including and enabling a presolver. A strict causal-loss gate therefore remains unmet. A favorable root judgment can instead accept that bounded residual deployment risk against the fifteen clear gains; it must say so, preserve both losses and the first run, and avoid a claim that all losses were proven noise or cured. No additional server run, source edit, suite rerun, PR change, default flip or merge is proposed by this investigation.
