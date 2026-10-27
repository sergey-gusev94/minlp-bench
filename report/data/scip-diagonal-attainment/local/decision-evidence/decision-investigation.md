# Native diagonal-attainment run 40578050914: measurement investigation

This bounded read-only audit concerns candidate `8386e51a6c3f745a66ec283ad7ab838642eb0eb7` against frozen SCIP baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. Run `40578050914` used `full`, 60 seconds, 48 workers, empty base options and only `presolving/diagonal/enabled=TRUE` in the candidate. The stored baseline was reused from `40077599340`. Root owns the independent CSV/meta calculations and final judgment; this note supplies no recommendation.

No solver, test, build, source/shared-report edit, dispatch or other remote action was performed. The existing local qualification and two whole-feature reviews were inspected, not rerun. Evidence and source inspection are the only actions, with outputs written in this packet.

## All raw records and process outcomes

`decision-audit-40578050914/audit.py` reads all **3,218** raw JSONL records and requires one base/candidate pair for every **1,609** names. It verifies that local `bench.py` bytes equal measured harness commit `e8843128c3c362e74ff9658ec190a2cfb4e2a9da` before importing its classifier. Every raw classification, status, objective, bound, node count and rounded wall time agrees with `instances.csv`. Recomputed class counts, gain/loss names, hard-kill totals and paired-limit quality agree with `summary.json`.

| Class | Base | Candidate |
| --- | ---: | ---: |
| Solved | 796 | 794 |
| Limited | 801 | 803 |
| Wrong | 5 | 5 |
| Error | 7 | 7 |

There are no gains, two borderline losses and no strict primal/dual inversions in any raw result. No actual-wall pair in any class exceeds both twice the base wall time and an additional five seconds. The individual losses remain below that separate slowdown threshold, despite being retained completion losses.

The **26 process events** consist exactly of the seven error records in each arm and six hard-killed records in each arm. The five reader failures return code zero with no solver status, so they are errors under the classifier; return code zero alone does not make those solves successful. Both numerical LP failures return code 255. Every hard kill has return code -9 and remains a limit result. No additional nonzero-return/no-status process record appears.

The hard-killed names are `acopf_case13659pegase_qcqp`, `acopf_caseactivsg25k_qcqp`, `arki0018`, `parabol_p`, `radar-3000-10-a-8_lat_7`, and `saa_2`. Their raw `(rc,killed,status,objective,bound,nodes)` fields agree between arms. The same tuple agrees for all 12 wrong/error names below, and all seven extracted reader/LP error diagnostic lists agree. Timing-bearing progress output need not be byte-identical.

As an additional reuse check, every one of the 1,609 base JSON records equals the corresponding base record in preserved grid run `40526309748`, which reused the same frozen baseline. This is an existing raw witness to reuse, not a newly measured base arm or a contemporaneous self-comparison.

## Every wrong classification

The five inherited wrong names retain exactly the same statuses, objectives, bounds and nodes as the base. Both arms report optimality and objective equal to bound for each. The unchanged classifier uses tolerance `1e-6 + 1e-4*max(1,abs(reference))` and MINLPLib's stored primal/dual references.

| Instance | Both-arm objective/bound | Triggering reference comparison | Difference | Allowed tolerance |
| --- | ---: | --- | ---: | ---: |
| `emfl050_5_5` | 18.9135980590373 | bound/value above primal 18.91165289 | 0.0019451690373 | 0.001892165289 |
| `ex7_3_5` | 1.20593672543405 | value below dual 1.206653048 | 0.00071632256595 | 0.0001216653048 |
| `hybriddynamic_fixedcc` | 1.47352686807125 | value below dual 1.473777778 | 0.00025090992875 | 0.0001483777778 |
| `hybriddynamic_varcc` | 1.53587537971815 | value below dual 1.536415161 | 0.00053978128185 | 0.0001546415161 |
| `sepasequ_convent` | 481.120332550933 | value below dual 482.4997952 | 1.379462649067 | 0.04825097952 |

All five comparisons exceed the fixed tolerance; none is silently excused as numerically equal. `emfl050_5_5` also has stored primal 18.91165289 below stored dual 18.91340776. That reference relationship does not change the reported classification. The audit identifies the exact inherited scalar/reference disagreements and confirms no new candidate disagreement. It cannot settle the original reference-versus-solver cause or certify solution vectors from these scalar records. The retained baseline-correctness discussion remains applicable; this feature audit does not move the baseline or change tolerances.

## Every error

| Instance(s) | Retained diagnostic in both arms |
| --- | --- |
| `ann_compressor_tanh`, `ann_cumene_tanh`, `ann_fermentation_tanh`, `ann_peaks_tanh` | AMPL NL reader: `unsupported: tanh` |
| `fuzzy` | AMPL NL reader: `unsupported: vararg expression` |
| `batchs201210m` | unresolved numerical troubles at node 688, LP 2021; SCIP error -6 in LP solver |
| `wastewater12m2` | unresolved numerical troubles at node 1616, LP 8016; SCIP error -6 in LP solver |

The reader/LP diagnostic lists and scalar process tuples are identical across arms. There is no new error classification, diagnostic kind or observed failure node/LP in these records. This does not claim all progress logs or timings are identical.

## Both losses

Both crude-oil models maximize and were finished by the stored base after 55 seconds. Their flips are therefore borderline under the protocol. All four records have return code zero and are not hard-killed.

| Instance | Base wall / nodes | Candidate wall / nodes | Unchanged incumbent | Candidate upper bound |
| --- | --- | --- | ---: | ---: |
| `crudeoil_lee2_09` | 59.874130244018 s / 204 | 60.078628702089 s / 119 | 101.174566259022 | 102.800238963156 |
| `crudeoil_lee3_05` | 59.774874569965 s / 413 | 60.079591896152 s / 225 | 85.4489133394566 | 85.9201176841668 |

The candidate retains the base incumbent but does not finish either proof. Its relative gaps are **1.5813900051%** and **0.5484214377%**. It completes 85 and 188 fewer nodes, deficits of **41.67%** and **45.52%**. Those material work differences cannot be explained by calling the searches identical and shifting only the final 0.204 and 0.305 wall seconds. The artifact has no full node, presolver, subsolver or LP/NLP budget trace that identifies the cause.

The first incumbent differs from its stored reference 101.1745663 by about `4.10e-8`; the second exceeds the stored MAX dual reference 85.44891312 by about `2.19e-7`. Both remain well inside the unchanged classifier tolerances. The candidate upper bounds have the valid MAX direction and do not cross a known feasible reference. These checks reproduce solved-to-limit classifications without claiming independent vector feasibility.

### What the measured source excludes

The companion `decision-audit-40578050914/source-losses.md` binds the exact source and copy API. For the two unchanged main inputs, `SCIPgetObjsense` reads the original MAX sense throughout normal transformed presolve and restarts. `recognize` requires MIN, so main-model eligibility refuses before ownership traversal, expression parsing, diagonal evaluation or fixing. The recognizer does already retrieve current variables/count and clear its plan before that eligibility test. Main-source refusal is not zero callback or zero initialization work.

Unlike main-only grid counts, this diagonal source has **no private copied marker or public sub-SCIP depth guard**. Its copy callback includes the target presolver, and parameter copying can pass enabled TRUE. A transformed copy of a MAX parent can have a MIN child original problem. The child's current inventory may differ from its parent's. The complete-current-model contract still requires one supported nonlinear epigraph, 3–65 active variables, a free continuous carrier, independent matching positive finite declared-integer domains, complete templates/negative product-power terms, supported native ownership and a strictly separated interval winner. The aggregate artifact does not retain child inventories needed to test those premises. Therefore the main MAX refusal cannot establish absence of feature recognition or fixing in every copied solver.

The source uses current-model recognition, so its current variable/row limits cannot be replaced with the original-dimension permanence argument used for grid counts. It also returns `SCIP_DIDNOTRUN` on refusal. A registered one-counted-call limit does not establish one callback dispatch because that result does not consume the call counter. Registration, plan initialization, dispatch/clock work, automatic stack storage, enabled/eligibility branches, copied work and compiler/layout effects are not quantified here. This note makes no universal provenance or whole-solve inactivity claim and proposes no scope or source change.

The available loss explanation is therefore narrow: unchanged incumbents, unfinished proofs close to the cutoff, permanent main MAX ineligibility, and unresolved whole-solve attribution, including possible copied-source work. Proximity to the cutoff and cross-feature recurrence do not prove random noise. No cause is assigned to any copied heuristic or time budget.

## The declared instance

The prospective structural cohort contains only `nvs09`. It remains solved in both arms. Its raw wall times are **0.115465961979 → 0.064346440136 seconds**, and nodes are **37 → 0**. The candidate objective/bound is **-43.1343369180353**; base reports **-43.134337711686**. The candidate's value is higher by about `7.94e-7` in minimization, far below the fixed check tolerance. Both classify solved against reference -43.13433692. This audit retains the difference and does not claim a different exact optimizer.

The raw result supplies final status/scalars/nodes, not a presolver activation counter. The retained exact-option local qualification independently established ten coordinates fixed to 9; it was not rerun for this audit. The result is reported individually. With **one** member, an affected-set geometric-mean ratio is not meaningful aggregate evidence. The stored baseline self-comparison's rounded time is 0.12 → 0.11 seconds for this same case, while this run is rounded 0.12 → 0.06 seconds. Neither comparison alone supports a general speed claim.

## Paired-limit solution and bound quality

All **801** cases limited in both arms are retained instance by instance in `raw-audit.json`, including their original reference sense/primal/dual, minimization-normalized incumbents/bounds and comparison signs. Of those cases, **759** have a finite reference feasible value. The reconstruction exactly matches the harness summary:

| Measure | Base | Candidate |
| --- | ---: | ---: |
| Cases with an incumbent | 635 | 632 |
| Mean final gap | 0.645737702944 | 0.647349316181 |
| Mean primal gap to reference | 0.333032506949 | 0.335142955752 |
| Mean dual gap to reference | 0.510128831124 | 0.509992240050 |

Incumbents improve on **9**, worsen on **5**, agree on **621**, and are absent in both on **166** cases. Bounds improve on **61**, worsen on **82**, agree on **598**, and are absent in both on **60**. `mpbp_31`, `parabol5_2_4`, and `telecomsp_njlata` lose an incumbent present in the base, with no transition in the reverse direction. `rocket200` gains a reported bound where the base has none. These availability transitions contribute to the reported comparisons; they are not hidden by means.

Higher is better for a MAX incumbent and lower for its bound; all comparisons first convert to minimization. A finite incumbent is better than missing, and a finite bound is better than missing. The harness gap is `abs(a-b)/max(abs(a),abs(b))`, returns zero within its comparison tolerance, and returns one for a missing value or opposite signs. Primal/dual gaps compare with the best known feasible reference, not a proven optimum in every case. Counts and means describe mixed quality changes without attributing each change to diagonal mathematics.

## Provenance and decision boundary

The reused baseline was measured October 24. The candidate ran October 27 from `17:11:42.640629` to `17:31:19.635972` according to `run.json`, on the same named host with 48 workers and different per-instance worker assignments. This is not a simultaneous paired measurement. The audit identifies conditions and residual uncertainty, not a measured cause for the node deficits.

Root's immutable pre-judgment metrics snapshot is `decision-root-metrics-prejudgment.json`, SHA-256 `927371e20b26938f58a3d8adb788ab4965f3530e21f50c70338a62ad57678390`. It records full/common-finished CSV time ratios **0.9997265759912972** and **0.99924697559691**. The frozen full-set self-comparison ratio is **0.999508024785508**. This audit binds that snapshot, not the mutable root file that may later receive the final judgment. It agrees with root's gain/loss names and process/class totals. The singleton is kept as an individual observation.

There is no recommendation in this note. Root owns the final protocol judgment after considering both retained borderline losses, the source/copy limitations, individual target result, unchanged correctness exceptions, paired-limit quality and maintenance cost. The default remains off and the PR remains unmerged. `decision-investigation-receipt.json` binds the notes, immutable snapshot, audit scripts/outputs, source and all run inputs; the shared report editor owns incorporation.
