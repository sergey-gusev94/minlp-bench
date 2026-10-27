# Native finite-energy-cover run 40590313958: measurement investigation

This bounded read-only audit concerns exact candidate `ca411b9e6de604987a26d475722998e64a11ca29` against frozen SCIP baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. Run `40590313958` used `full`, 60 seconds, 48 workers, empty base options and only `presolving/finiteenergycover/enabled=TRUE` in the candidate. Base results were reused from `40077599340`. Root owns independent CSV/meta calculations and final judgment; this note supplies no recommendation.

This is the first server measurement of this feature. The earlier source's numerical-witness scope hold had no server run. The final raw-witness correction, qualification and two renewed whole-feature approvals are existing accepted inputs to this audit. Their numerical policy and implementation are not reopened here.

No solver, test, build, source/shared-report edit, dispatch or other remote action was performed. The existing local qualification and reviews were inspected, not rerun. Only audit evidence files are written.

## All raw records and process outcomes

`decision-audit/audit.py 40590313958` reads all **3,218** JSONL records, requiring exactly one base/candidate pair for each of **1,609** names. Before importing the classifier it verifies that local `bench.py` bytes match measured harness commit `e8843128c3c362e74ff9658ec190a2cfb4e2a9da`. Every classification, status, objective, bound, node count and rounded wall time agrees with `instances.csv`. Recomputed class totals, gain/loss names, hard-kill totals and all paired-limit quality fields agree with `summary.json`.

| Class | Base | Candidate |
| --- | ---: | ---: |
| Solved | 796 | 794 |
| Limited | 801 | 803 |
| Wrong | 5 | 5 |
| Error | 7 | 7 |

There are no gains, two borderline losses, no new wrong/error classification and no strict primal/dual inversion in any raw record. No actual-wall pair in any result class exceeds both twice its base wall time and an additional five seconds. The completion losses remain in the totals despite not meeting that separate slowdown threshold.

The **26 process events** are exactly seven errors in each arm and six hard kills in each arm. Five reader failures per arm return code zero but no solver status, which correctly classifies them as errors. The two numerical LP failures per arm return code 255. The six hard kills per arm return code -9 and remain limit results. Return code zero alone is not treated as successful solving.

The hard-killed names are `acopf_case13659pegase_qcqp`, `acopf_caseactivsg25k_qcqp`, `arki0018`, `parabol_p`, `radar-3000-10-a-8_lat_7`, and `saa_2`. Their raw `(rc,killed,status,objective,bound,nodes)` tuples agree armwise. The same tuple agrees for all 12 inherited wrong/error names below; the seven extracted reader/LP error diagnostic lists also agree. Timing-bearing progress tails need not be identical.

All 1,609 base records also equal the corresponding base records in preserved grid run `40526309748`, which reused the same baseline. This is an additional raw witness of stored-base reuse, not a new baseline measurement or simultaneous self-comparison.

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

Both crude-oil models maximize and were finished by the stored base after 55 seconds. Their solved-to-limit flips are therefore borderline under the fixed protocol. All four focus records have return code zero and are not hard-killed.

| Instance | Base wall / nodes | Candidate wall / nodes | Unchanged incumbent | Candidate upper bound |
| --- | --- | --- | ---: | ---: |
| `crudeoil_lee2_09` | 59.874130244018 s / 204 | 60.064212257043 s / 119 | 101.174566259022 | 102.800238963156 |
| `crudeoil_lee3_05` | 59.774874569965 s / 413 | 60.065156042110 s / 253 | 85.4489133394566 | 85.903516335253 |

The candidate keeps both incumbents but does not close their proofs. Relative gaps are **1.5813900051%** and **0.5292018478%**. It completes 85 and 160 fewer nodes, deficits of **41.67%** and **38.74%**. Those material work differences cannot be described as identical searches shifted only by the final 0.190 and 0.290 wall seconds. The artifact contains no complete node, presolver, copied-source or LP/NLP budget trace identifying the cause.

The first incumbent differs from reference 101.1745663 by about `4.10e-8`; the second exceeds stored MAX dual reference 85.44891312 by about `2.19e-7`. Both remain within the unchanged classifier tolerance. Candidate upper bounds retain the MAX direction and do not cut off a known feasible reference. Scalar checks reproduce the classifications but cannot independently certify missing point vectors.

### Main source exclusion and copied-source limits

The companion `decision-audit/source-losses.md` binds exact source and lifecycle anchors. `capture` reads **original** dimensions and requires at most **256 variables and 128 constraints**. The two main inputs have original dimensions **2079/4827** and **1280/2786** (variables/constraints), so each fails both caps. These getters read the original problem, which normal transformed presolve and restarts retain. Reduced current dimensions cannot remove this main-source exclusion. Unlike diagonal attainment, this feature supports both objective senses by normalization; MAX is not the refusal reason.

The size gate is not the first enabled operation. The callback reads the switch, sets `SCIP_DIDNOTFIND`, constructs a `Model`/`Budget`, and capture checks solver/time budget, strong dual permission, active pricing/Benders, event-handler names and solution-counting state before the original-size test. The vectors holding captured original/current coordinates are populated only after that test. Main-model polynomial parsing, resource/network construction, exact cover optimization, point publication and fixing are excluded, while setup and eligibility work remain.

The enabled refusal uses `SCIP_DIDNOTFIND`, which consumes the presolver's configured one counted call under the pinned driver. This differs from the `DIDNOTRUN` refusal paths in grid and diagonal audits. It does not establish one global callback across fresh copied SCIP instances, and it does not quantify registration, clock/dispatch, budget/setup, event scans, branch, stack, allocation or compiler/layout cost. The source has no explicit `nrounds` guard.

There is **no private copy marker or public sub-SCIP depth guard**. The copy callback includes a fresh target plugin and parameter copying can inherit enabled TRUE. A child's original inventory is its own, possibly compressed copied problem, so the parent's original-size refusal is not a global child-size refusal. Children still have to pass the complete original/current equivalent scalar-model, deterministic resource/arithmetic and native publication gates; the aggregate artifact does not retain the inventories needed to decide their applicability. No actual copied activation or whole-solve inactivity is asserted. No source scope change or numerical-policy reconsideration is proposed.

The available explanation is therefore narrow: unchanged incumbents, unfinished borderline proofs, permanent main-size exclusion of cover mathematics, and unresolved whole-solve attribution including possible copied-source work. Proximity to the cutoff and recurrence in other feature runs do not prove random noise or identify a cause. The source audit does not assign the node deficits to a heuristic or time budget.

## Both declared affected instances

The prospective cohort is `ball_mk2_10` and `ball_mk2_30`. The declaration is the retained structural source census, with all deterministic caps and algebraic guards; native numerical point checks are separate publication gates. This audit does not redefine the cohort from observed speed or treat census membership as server activation.

| Instance | Raw base wall (s) | Raw candidate wall (s) | Base → candidate nodes | Both-arm objective/bound |
| --- | ---: | ---: | ---: | ---: |
| `ball_mk2_10` | 0.032139380928 | 0.032263704110 | 1 → 0 | 0 |
| `ball_mk2_30` | 0.032282604952 | 0.032112476183 | 1 → 0 | 0 |

Both remain solved, with no new completion. Each arm rounds to **0.03 seconds** in the CSV, and solver-reported time is zero. The raw difference is approximately **+0.000124 seconds** for the first and **-0.000170 seconds** for the second. These very short observations do not establish a meaningful timing improvement. The two node reductions are retained as individual results; they are not server activation counters. Existing exact-option local qualification supplies separate feature activation evidence and was not rerun. Root's affected-set calculation should be read with these two individual observations and the measurement floor in view.

## Paired-limit solution and bound quality

All **801** cases limited in both arms are retained instance by instance in `decision-audit/raw-audit.json`, with original sense, primal/dual references, minimization-normalized incumbents/bounds and comparison signs. **759** have a finite reference feasible value. Independent reconstruction exactly matches the harness:

| Measure | Base | Candidate |
| --- | ---: | ---: |
| Cases with an incumbent | 635 | 634 |
| Mean final gap | 0.645737702944 | 0.645436458906 |
| Mean primal gap to reference | 0.333032506949 | 0.334068659150 |
| Mean dual gap to reference | 0.510128831124 | 0.509981457045 |

Incumbents improve on **5**, worsen on **3**, agree on **627**, and are absent in both on **166** cases. Bounds improve on **66**, worsen on **97**, agree on **577**, and are absent in both on **61**. `parabol5_2_4` loses an incumbent present in the base; no incumbent becomes newly present in the candidate. There is no bound present/missing transition in either direction. These availability facts are included in the comparison counts rather than hidden by the means.

All values first normalize objective sense to minimization. A lower incumbent and a higher bound are better, including a finite value replacing a missing one. The harness gap uses `abs(a-b)/max(abs(a),abs(b))`, zero within its comparison tolerance and one for missing values or opposite signs. Primal and dual gaps compare with the best known feasible reference, not necessarily a proved optimum. Mixed counts and means are retained without attributing each change to the optional cover method.

## Provenance and decision boundary

The baseline was measured October 24. The candidate ran October 27 from `18:37:50.501301` to `18:57:28.204937` according to `run.json`, on the same named host with 48 workers and different per-instance assignments. These are noncontemporaneous measurements. Their conditions do not identify the cause of the proof losses.

Root's immutable pre-judgment metrics snapshot is `decision-root-metrics-prejudgment.json`, SHA-256 `0449ff762a5901b3964d8a06c85ba378593ecac93278c4eb7b65d1e4e2795d7c`. It records full/common-finished CSV time ratios **1.0001631019495678** and **1.0004321704579027**. Both declared cases have unchanged rounded 0.03-second times and zero candidate nodes; their raw values are reported individually above. This audit agrees with root's flip names and class totals and binds that immutable snapshot, not a mutable root file that may later receive judgment.

No recommendation is made here. Root owns the final judgment after considering the inherited correctness exceptions, both retained borderline losses, source/copy limits, two already-fast cohort cases, paired-limit quality and maintenance cost. The feature remains off by default and the PR unmerged. `decision-investigation-receipt.json` binds the final notes, audit scripts/outputs, immutable pre-decision metrics, source and run inputs. The shared report editor owns incorporation.
