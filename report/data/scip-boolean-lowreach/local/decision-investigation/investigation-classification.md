# Boolean decision run: independent classification and cutoff audit

The three reported losses and the additional `p_ball_30b_5p_3d_m` gain are **borderline proof-completion changes under the protocol**, not new wrong-answer classifications. All four keep exactly the same reported incumbent in both arms. Every one of their eight raw records has `rc=0` and `killed=false`. The crude-oil instances maximize, so their larger candidate bounds are valid upper bounds. The data do not establish that these changes are random noise or quantify any feature overhead; the substantial crude-oil node differences must remain visible in the report.

This is a read-only audit of retained data. No solver was run, no server action was requested, and no solver or shared-report source was changed. A second independent agent checked the reference directions, tolerance calculations and reproduced classifications.

## Data and exact run binding

The audited run is [40526279754/run.json](/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-boolean-lowreach/40526279754/run.json): SCIP `full`, 1609 instances, 60 seconds, 48 workers, candidate `b056113e71052358c3950b30ba12d7ac83f466c3` with `presolving/booleanlowreach/enabled=TRUE`, frozen baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. Stored base results were reused from run `40077599340`, measured on 2026-10-24; the candidate ran on 2026-10-27. These arms were not measured side by side.

The retained [instances.csv](/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-boolean-lowreach/40526279754/instances.csv) rounds wall times to two decimals. The more precise figures below come from [results.jsonl](/home/sgusev/work/minlp-campaign/downloads/40526279754/bench-40526279754/results.jsonl). That artifact contains summary records, not the underlying SCIP progress/output logs. Consequently it supplies no feature-activation message, branching trace, LP-iteration count, subsolver budget history or returned point vector for these instances. Those details cannot be reconstructed from it.

The JSONL SHA-256 is `19c19db7629f4bfc312fb5ff2502cd919e57a6e712cbb5063df0e45d9cb58cf7`; the copied CSV SHA-256 is `0998f869fdbedf6b40e59e660d3daba38a9d147613d4e28ed12a1d2c06d611d1`. The classification implementation in the run's harness commit `e8843128c3c362e74ff9658ec190a2cfb4e2a9da` matches the current local implementation used to recompute these eight classes.

## Times, nodes and completion

| Instance | Base → candidate class | Wall seconds, base → candidate | Solver seconds, base → candidate | Nodes, base → candidate | Node change |
| --- | --- | ---: | ---: | ---: | ---: |
| crudeoil_lee2_09 | solved → limit | 59.874130244 → 60.071510976 | 59.79 → 60.00 | 204 → 115 | −89, −43.63% |
| crudeoil_lee3_05 | solved → limit | 59.774874570 → 60.080295639 | 59.69 → 60.00 | 413 → 109 | −304, −73.61% |
| wastepaper4 | solved → limit | 57.965415062 → 60.029865256 | 57.92 → 60.00 | 18671 → 18660 | −11, −0.0589% |
| p_ball_30b_5p_3d_m | limit → solved | 60.043149296 → 59.912982551 | 60.00 → 59.85 | 11124 → 11498 | +374, +3.36% |

Raw record anchors: crudeoil2 [base line 228](/home/sgusev/work/minlp-campaign/downloads/40526279754/bench-40526279754/results.jsonl:228), [candidate line 1854](/home/sgusev/work/minlp-campaign/downloads/40526279754/bench-40526279754/results.jsonl:1854); crudeoil3 [base line 711](/home/sgusev/work/minlp-campaign/downloads/40526279754/bench-40526279754/results.jsonl:711), [candidate line 2336](/home/sgusev/work/minlp-campaign/downloads/40526279754/bench-40526279754/results.jsonl:2336); wastepaper [base line 327](/home/sgusev/work/minlp-campaign/downloads/40526279754/bench-40526279754/results.jsonl:327), [candidate line 1958](/home/sgusev/work/minlp-campaign/downloads/40526279754/bench-40526279754/results.jsonl:1958); p_ball [base line 200](/home/sgusev/work/minlp-campaign/downloads/40526279754/bench-40526279754/results.jsonl:200), [candidate line 1827](/home/sgusev/work/minlp-campaign/downloads/40526279754/bench-40526279754/results.jsonl:1827).

All four have a finished arm after 55 seconds, meeting [PROTOCOL.md's borderline rule](/home/sgusev/repo/minlp-bench/PROTOCOL.md). The raw solved counts retain these flips, but none should count as a clear gain or loss in the written interpretation. The three loss wall-time increases are 0.197381, 0.305421 and 2.064450 seconds respectively; the p_ball decrease is 0.130167 seconds. None meets the separate “more than 2× and more than 5 seconds” slowdown condition.

For wastepaper4 the candidate processes nearly the same number of nodes but does not finish its proof before the cap. This is consistent with a late proof-completion boundary, although the retained data do not show which remaining node closes the bound. For crudeoil2 and crudeoil3 the time differences are small but node differences are large: describing these as identical searches shifted by 0.2–0.3 seconds would be unsupported. For p_ball the candidate processes 374 more nodes and closes the bound just before the limit; the unchanged incumbent establishes that the recorded gain is proof completion, not an improved feasible value.

The frozen baseline's [self-comparison CSV](/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-baseline/40077599340/instances.csv) has:

| Instance | Two baseline-arm wall times | Two baseline-arm nodes | Two baseline-arm classes |
| --- | ---: | ---: | --- |
| crudeoil_lee2_09 | 59.87 / 59.98 | 204 / 204 | solved / solved |
| crudeoil_lee3_05 | 59.77 / 59.73 | 413 / 413 | solved / solved |
| wastepaper4 | 57.97 / 58.27 | 18671 / 18671 | solved / solved |
| p_ball_30b_5p_3d_m | 60.04 / 60.07 | 11124 / 11119 | limit / limit |

This confirms that these completion boundaries were already close to the cutoff. It does **not** explain the new crude-oil node differences or measure variation between October 24 and October 27. The protocol explicitly distinguishes its within-run self-comparison from unmeasured between-run variation.

## Objective, bound and reference audit

The exact checker uses `tol(v)=1e-6 + 1e-4*max(1,abs(v))` and converts maximization values into minimization orientation before testing wrong results; see [bench.py](/home/sgusev/repo/minlp-bench/bench.py:401). References below are the pinned local [instancedata.csv](/home/sgusev/minlp-bench-data/minlplib/instancedata.csv).

| Instance | Sense | Same reported incumbent in both arms | Base bound | Candidate bound | Candidate final gap |
| --- | --- | ---: | ---: | ---: | ---: |
| crudeoil_lee2_09 | max | 101.174566259022 | 101.174566259022 | 102.800238963156 | 0.0158139000505 |
| crudeoil_lee3_05 | max | 85.4489133394566 | 85.4489133394566 | 86.3133863636369 | 0.0100155150968 |
| wastepaper4 | min | 0.00347914838997159 | 0.00347914838997159 | 0.000239792779951497 | 0.931077162261 |
| p_ball_30b_5p_3d_m | min | 8.218287544216 | 0 | 8.218287544216 | 0 |

Both crude-oil candidate bounds are above their maximization incumbents, so they are valid-direction upper bounds, not invalid minimization lower bounds. Wastepaper4's candidate lower bound is far below its minimization incumbent but does not cut off a known feasible value. P_ball's candidate objective and bound agree; the base retains a zero lower bound and final gap one.

| Instance | Reference primal / dual | Relevant objective-reference difference | Applicable tolerance |
| --- | ---: | ---: | ---: |
| crudeoil_lee2_09 | 101.1745663 / 101.1745663 | objective − reference = −4.0977994e−8 | 0.01011845663 |
| crudeoil_lee3_05 | 85.44891308 / 85.44891312 | objective − dual = +2.1945660e−7 | 0.008545891312 |
| wastepaper4 | 0.003479162687 / 0.00347913949 | objective − dual = +8.8999716e−9 | 0.000101 |
| p_ball_30b_5p_3d_m | 8.218290367 / 8.218290367 | objective − dual = −2.8227840e−6 | 0.0008228290367 |

The crudeoil3 incumbent is slightly above its maximization reference dual, and the p_ball incumbent is slightly below its minimization reference dual. Both crossings are much smaller than the fixed checker tolerance, so neither warrants a wrong classification under this protocol. For wastepaper4, the objective lies between the reference dual and primal. Recomputing `classify` for all eight records reproduces exactly `solved/limit`, `solved/limit`, `solved/limit`, and `limit/solved`. There is no new numerical wrong-answer flag in these four comparisons. The check uses objective and bound values only; without stored point vectors it does not independently certify primal feasibility.

## Structural context and attribution limit

Pinned original-source dimensions are:

| Instance | Variables | Constraints | Binary | Other integer | Continuous |
| --- | ---: | ---: | ---: | ---: | ---: |
| crudeoil_lee2_09 | 2079 | 4827 | 126 | 0 | 1953 |
| crudeoil_lee3_05 | 1280 | 2786 | 70 | 0 | 1210 |
| wastepaper4 | 76 | 38 | 44 | 0 | 32 |
| p_ball_30b_5p_3d_m | 195 | 249 | 150 | 0 | 45 |

These sources differ from the bounded Boolean single-carrier source shape. Original dimensions and exclusion from the 55-member cohort alone do not establish the current transformed row/variable state at a presolver call, prove absence of activation, or explain a time/node change. The feature author's separate guard and source investigation must supply any mechanism-specific conclusion. This classification audit makes none from metadata alone.

The defensible reporting conclusion is: three retained, borderline completion losses and one retained, borderline non-cohort completion gain; identical incumbents; reference-consistent bounds and classes; material crude-oil search-work differences whose exact cause is not in the downloaded artifact. A statement that these are “just noise” would exceed the evidence. A statement that all losses are newly incorrect solver results would also be false. The written decision should distinguish the observed cutoff/proof-completion explanation from any still-unproved causal explanation.
