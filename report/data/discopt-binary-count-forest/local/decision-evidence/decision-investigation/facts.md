# Discopt binary-count-forest run 40593625949: result facts

All 3218 raw classifications agree with the retained report. Both arms finish the same 605 instances: 604 reference-verified solves and one unverified infeasibility result. There are no finished gains, losses, wrong results or errors. No actual raw wall time exceeds both twice the base time and a five-second increase.

The full four-member prospective cohort remains optimal with exactly the same reported objectives and bounds. `st_test1` changes from seven nodes to zero and from 1.216524 to 0.665172 wall seconds. The other three retain their node counts. Paired-limit quality is mixed, with seven better and six worse incumbents, and 54 better and 49 worse bounds. These are report facts, not an outcome recommendation or a claim of broad solver-speed improvement.

## Bindings and scope

Candidate: `a153e65970b4efbbc4879a59fcd1a76bfe98cc06`, option `DISCOPT_BINARY_COUNT_FOREST=1`. Frozen baseline: `8740242d1688072bd9b444cc106a5b2370ccad86`. The successful run uses `full`, 60 seconds and 48 workers. Its candidate ran on 2026-10-27 at 18:57–19:21; baseline records were reused from `40441271447`, measured earlier that day at 00:07. These are not simultaneous paired measurements.

The four validated report files are `/home/sgusev/worktrees/minlp-campaign-report/report/data/discopt-binary-count-forest/40593625949/{summary.json,instances.csv,report.md,run.json}`. Raw records are `/home/sgusev/work/minlp-campaign/downloads/40593625949/bench-40593625949/results.jsonl`, SHA-256 `3029ed823b30dc4a59800f8d7e01edbc938b167a7f51ac1c48a96237f53945a2`.

`predecision-binding.json` preserves the exact approved packet before results: final manifest hash `9c47f90afc3727e39bd85850df167727d810e6836e74828f0811e75b8dae26f1`, both exact-head approvals, activation/OFF evidence and the four-member declaration. Existing qualification is reused without a new solve or test. The source policy is not reopened. No source, default, PR, server, remote or shared-report change is made by this audit.

The metadata-only `publication-metadata-addendum.json` explains stale pending-review prose in the preserved pre-run declaration and original PR text. The actual approved candidate, reviews, cohort and option already matched authorization. That clarification changes neither measurement nor source and does not justify removing or repeating this run. The immutable pre-run declaration remains unchanged. Root separately owns run metadata, the protocol CSV metrics and final judgment. This fact packet binds its immutable `../decision-root-metrics-prejudgment.json`, SHA-256 `ae27161dd862195491b4b13535ec4cb488db7c80ed9cd811d036a2598653882f`, rather than a mutable final-decision file. The input remains unchanged.

## Every classification and process outcome

There are 1609 records per arm, with one record for every name. The independent `classification-independent.md` receipt recomputes all 3218 classes using the run's checker and pinned references. The CSV and summary counts and empty gain/loss/wrong lists all agree. Reused baseline objects are compared with their retained copy from the earlier finite-cover run; identity is exact.

Each arm contains 1605 non-killed, return-code-zero records and four hard-killed records with return code -9. The same four instances are killed in both arms: `watercontamination0303`, `watercontamination0202`, `acopf_caseactivsg70k_qcqp` and `parabol_p`. They remain limited, not finished or erroneous. No new kill, error or process anomaly appears. Every non-killed raw record reports `discopt_version=0.9.1.dev0` and `milp_concurrent_cross=0`; exact source identity comes from the validated run/build metadata, rather than that shared version string.

The one unverified instance is `ball_mk4_15`, reported infeasible at zero nodes in both arms. The pinned reference has no primal value and finite dual `58.828859`, so it does not externally confirm infeasibility. The retained unverified class is correct and unchanged. This audit does not rederive that model's mathematical proof or turn the class into a reference-verified solve.

The ordinary result records contain status, objective, bound, nodes, wall/load/solver time and version fields. They do not contain original point vectors, the binary-count-forest route, certificate provenance, hook timing or a complete solve trace. The retained local activation records contain those route/provenance details for their own qualification runs; they are not a server activation trace. Classification agreement is a reference-value audit, not an independent feasibility certificate for all returned point vectors.

## Full prospective cohort

All four originally declared inputs remain present. None is selected or removed by timing. The cohort includes structural/witness/resource refusals and cases that earlier ordinary solve routes may finish; it is not a declaration that every member must activate the hook.

| Instance | Same objective / bound | Nodes, base → candidate | Wall seconds, base → candidate | Solver seconds, base → candidate |
| --- | ---: | ---: | ---: | ---: |
| st_miqp1 | 281 / 281 | 3 → 3 | 1.116104359 → 1.166324739 | 0.766046904 → 0.768884404 |
| st_test1 | 0 / 0 | 7 → 0 | 1.216523516 → 0.665172057 | 0.824010780 → 0.278517471 |
| st_test5 | -110 / -110 | 0 → 0 | 1.166470511 → 1.166303689 | 0.764525022 → 0.764947094 |
| st_test6 | 471 / 471 | 1 → 1 | 1.116184183 → 1.166106605 | 0.738618807 → 0.755383137 |

All eight records are optimal, return code zero and not killed. Their common values exactly match the pinned primal/dual references. `cohort-context.json` retains raw line anchors, complete records and differences.

The clear observed change is `st_test1`: 0.551351459 fewer wall seconds and seven fewer nodes, with the same zero optimum. It is consistent with the separately qualified exact hook, which activated on that original model at zero nodes with exact-search provenance. Because the server record lacks the route, it is not labeled a directly logged server activation. The other three show no node reduction, and their small wall changes are preserved without a causal attribution.

Root's immutable CSV metrics give full shifted-mean ratio `1.000026211269`, common-finished ratio `1.000082511743`, and four-row cohort ratio `0.892286985146` against cohort self-comparison ratio `1.0`. These use the protocol one-second shift and rounded CSV times; limited cases count at 60 seconds. They do not replace the raw per-instance elapsed times below.

The cohort has only four easy instances, and there is no new finished case. Its timing ratio must therefore be read alongside all four records and the full-set result, rather than described as a broad or high-impact solve-count gain. Constructed clique32/clique64 qualification inputs demonstrate an admitted count-compression class, but they are not members of this official full-set measurement and supply no server speed claim here.

## Bounded source assessment of the other three cohort members

Root requested one bounded read-only check of whether a simple admission, ownership, resource or tie-handling issue explains the other three unchanged node counts. The separate `bounded-source-note.md` checks their original NL literals, the accepted source/witness contract and existing evidence without a new solve, test, variant or source change.

All three have small explicit Boolean domains and objectives with no cross-variable interactions after `x_i^2=x_i`. Their interaction graphs are ordinary edgeless forests. The ordinary-forest route admits singleton types directly, so ten variables in st_test5/st_test6 do not hit the separate eight-type limit for compressed dense interactions. No obvious cap or ownership defect is exposed.

- `st_miqp1` has positive Boolean unary coefficients `[92,94,95,97,97.5]`. Its unique cube minimizer is zero, which violates the original row `20*x0+12*x1+11*x2+7*x3+4*x4>=40`.
- `st_test5` has unary coefficients `[-15,-75,-15,-45,-55,-85,5,10,10,10]`. Its unique cube minimizer is `(1,1,1,1,1,1,0,0,0,0)`, with objective -290. Original row 2 has left side 9 and upper side -6, so that point is infeasible. The note retains the other row checks too.
- `st_test6` has strictly positive unary coefficients. Its unique zero minimizer violates original upper rows with sides -4, -6, -23 and -12.

The complete unconstrained objective minimum is only a lower bound for each constrained model. This feature closes a model only when its unconstrained attainer also satisfies every original row. These three inputs therefore correctly fail the successful feature contract. The existing handoff already records those original-witness refusals. Because the cube minima are unique, trying a different tie cannot repair them. Removing the original-row guard would be unsound; finding a different feasible constrained optimum would require a different constrained-optimization method, not a simple cap or guard correction.

This is a mathematical source barrier, not a claim that the server reached a particular helper. Without a route or refusal trace, an earlier ordinary route may also explain a finished result before this hook. No concrete simple safe implementation improvement within the measured unconstrained-attainer contract is exposed. Unknown runtime attribution remains explicit, and no further experiment is proposed.

## Loss and elapsed-time checks

No instance changes finished class, so there is no finished loss to explain. The severe-slowdown check uses every raw elapsed time, including limited and killed records; it does not restrict itself to common finished cases or cap times at 60 seconds. It finds no candidate satisfying both `candidate_wall > 2*base_wall` and `candidate_wall-base_wall > 5`.

That conjunction does not mean every elapsed time is unchanged. The largest increases are retained explicitly:

| Instance | Actual wall seconds, base → candidate | Increase | Outcome context |
| --- | ---: | ---: | --- |
| super3t | 60.661184 → 74.943704 | 14.282520 | limited in both; same absent incumbent, bound and 3 nodes |
| rsyn0810m04m | 60.618188 → 70.989074 | 10.370885 | limited in both; same incumbent, 1088→1089 nodes, candidate gains a reported bound |
| oil | 60.608878 → 68.772351 | 8.163474 | limited in both; candidate finds an incumbent, improves bound and processes 3→15 nodes |
| crudeoil_li03 | 60.711392 → 66.867621 | 6.156229 | limited in both; same absent incumbent, bound and 3 nodes |

All four have return code zero and are not killed. Each ratio is below two. The protocol's shifted mean charges limited cases at 60 seconds, but these longer actual elapsed times remain visible. The summaries do not supply the phase-specific or time-budget traces needed to attribute the overruns to optional recognition, ordinary solver work or execution conditions.

The report's common-finished relative slowdowns also remain below the severe threshold: `ex7_2_1` changes 11.333658→13.035444 wall seconds with the same objective, bound and five nodes; `syn05m02hfsg` changes 0.715284→0.915625 with the same objective, bound and three nodes. No claim of identical execution or proven random noise follows from those matching result tuples.

## Paired-limit quality and references

All 1004 limited instances are paired limits; 962 have a known reference feasible value. Independent raw recomputation matches every retained quality statistic:

| Quantity | Base | Candidate |
| --- | ---: | ---: |
| With a reported incumbent | 554 | 555 |
| Mean final gap | 0.824521441235 | 0.824232397452 |
| Mean primal gap to reference | 0.473976144958 | 0.473160460288 |
| Mean dual gap to reference | 0.704472911993 | 0.704187509316 |

Incumbents improve on 7, worsen on 6, match on 544 and are missing in both on 447. Bounds improve on 54, worsen on 49, match on 632 and are missing in both on 269. Thus all three mean gaps fall slightly and one more model has an incumbent, while individual outcomes remain mixed. This is not a monotonic improvement claim.

Every one of the 55 distinct rows with a worse incumbent or bound is retained in `raw-quality-audit.json`, together with all 1004 paired-limit rows, raw line anchors, objective sense, reference values, nodes and gap calculations. There is no newly wrong reference classification or bound-above-incumbent inconsistency beyond the check tolerance in those adverse records. Point-vector feasibility remains outside this summary-data audit.

| Worse incumbent | Sense | Base → candidate incumbent | Nodes, base → candidate |
| --- | --- | ---: | ---: |
| autocorr_bern30-30 | min | -22703.99999999091 → absent | 7 → 3 |
| cesam2cent | min | -163.6568537373094 → -90.43187171205824 | 125 → 157 |
| kissing2 | min | 155.58775912020053 → 163.0295992571711 | 0 → 0 |
| knp4-24 | max | 0.9999991302031833 → 0.9660433988720769 | 15 → 15 |
| ringpack_20_3 | min | -0.8622108191340749 → -0.57480721275605 | 93 → 91 |
| watertreatnd_flow | min | 360420.09712604573 → absent | 3 → 3 |

Two previously reported incumbents are absent in the candidate. For autocorr30-30, the reference primal/dual values are `-22888/-37192`; for watertreatnd_flow they are `348337.0417/348337.04`. Both bounds remain exactly unchanged, so the deterioration is in reported feasible-value availability.

Cesam2cent has a reference feasible value `0.5079604248` and no finite reference dual. Both reported negative objectives lie below that known feasible value; this alone is not a wrong-result condition for minimization, and no finite dual is available to contradict them. The sign-based gap measure is one in both arms despite the worse incumbent. It must not be used to assert an exact optimum, a new feasible point certificate or an unchanged numerical solution.

Kissing2's reference is 100 and knp4-24's primal/dual references are `1/3.676074738`; their worse incumbents remain on the valid side of those references. Ringpack's references are `-40.13298689/-41.71643531`; both poor incumbents remain above the minimization reference feasible value and retain the same bound. Their limited classes remain unchanged.

All 49 worse-bound rows have a known reference feasible value. The largest increases in the dual gap to that reference are `fo9_ar3_1`, 0.393817→0.536407; `o9_ar4_1`, 0.834842→0.948469; and `netmod_kar1`, 0.343417→0.440281. These material individual bound changes are retained despite the slightly improved mean. Their exact causes cannot be inferred from summary records or attributed to the forest method merely because its switch is enabled.

The accepted source policy and local qualification remain unchanged. Root can combine these facts with the immutable CSV/noise metrics and the existing proof/maintenance evidence when choosing the outcome. This packet does not rewrite a solver chapter, select the decision, or authorize a default or PR change.
