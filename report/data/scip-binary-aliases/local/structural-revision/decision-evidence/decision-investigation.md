# Native binary aliases: independent revised-run investigation

Run `40589585949` measures exact SCIP candidate `a2a18d40c2a6bfaa1f5ee6d5ea43f1af605fac0a` against frozen baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. This investigation audits saved measurement records only. It performs no solver run, test, feature edit, remote operation or new variant search. The root's immutable predecision metrics are `decision-root-metrics-prejudgment.json`, SHA-256 `b15072adbba6b70f7bb83e836ffac3ccb99ef1830d238474f6514b658a4fd712`.

The revised run retains all three earlier clear gains and solves all three earlier clear losses. The unchanged 57-instance cohort rises from 16 to 19 finished instances, with no lost instance. There is one full-set loss, the recurring borderline `crudeoil_lee2_09`, and no slowdown exceeding both twice the base's actual wall time and five additional seconds. Paired-limit quality has real costs: two fewer incumbents and slightly worse mean final, primal and dual gaps. These facts belong together in the final judgment.

## Complete raw and process checks

`decision-raw-audit.py` independently processes all 3,218 raw records, the pinned MINLPLib reference data and the copied CSV. It imports no solver, harness or report calculator. Status/reference classification uses the harness's absolute tolerance `1e-6` and relative tolerance `1e-4`, normalized by objective sense. `decision-crossrun-audit.py` checks metadata, all 57 declared instances, the fixed six diagnostic contrasts, baseline-record identity and every saved paired-limit summary field.

There are exactly 1,609 names with one record per arm. All classifications, statuses, objectives, bounds, node counts and numerically rounded wall times agree with the CSV. Every raw reused baseline record is identical to the corresponding record in both the initial alias run and baseline-only control, apart from file position and our derived class. All 11,263 stored `base_*` CSV fields also agree with the original `40077599340` baseline CSV. No malformed finite scalar, unexpected process outcome or strict primal/dual inversion is present.

The independently reconstructed class totals are 796/799 solved, 801/798 limited, five/five wrong and seven/seven error. There are no unverified cases or newly wrong/error names. The five inherited wrong cases are `emfl050_5_5`, `ex7_3_5`, `hybriddynamic_fixedcc`, `hybriddynamic_varcc` and `sepasequ_convent`. Their status/objective/bound/node and process tuples are unchanged. The seven inherited errors are four unsupported tanh readers, the unsupported `fuzzy` vararg reader and LP numerical errors in `batchs201210m` and `wastewater12m2`. The retained diagnostic lines match across the two arms.

Each arm has 1,601 return-code-zero records, two code-255 inherited LP errors and six code-minus-nine hard kills. The killed names are identical: `acopf_case13659pegase_qcqp`, `acopf_caseactivsg25k_qcqp`, `arki0018`, `parabol_p`, `radar-3000-10-a-8_lat_7` and `saa_2`; each is correctly limited. All gained, lost and fixed-six candidate records exit normally. The artifact contains no returned point vectors or full presolver activation traces. This audit establishes agreement of the recorded correctness gate, not an independent vector-feasibility proof.

Metadata assertions confirm the exact candidate and baseline, `presolving/binaryaliases/enabled=TRUE`, empty base options, `full`, 60 seconds, 48 workers, CPUs 0–47 and 16,000 MB. The recipe remains `ec76801e5129`; the host is `dantzig.ecn.purdue.edu`, and harness commit is `e8843128c3c362e74ff9658ec190a2cfb4e2a9da`. Baseline reuse explicitly names `40077599340`, measured on October 24. The candidate was executed on October 27. No fresh baseline, baseline-tag move or cache refresh is inferred.

## All six earlier clear outcomes

These six cases were fixed as diagnostic contrasts after the first run and before the revision. They do not replace the prospective 57-name cohort. Wall times below come from raw records; each cell is seconds / nodes.

| Instance | Reused baseline | Initial ada run | Revised a2a run | Empty-options baseline control |
| --- | ---: | ---: | ---: | ---: |
| `chimera_k64maxcut-01` | 60.06962 / 480 | 7.12591 / 1,099 | 7.02705 / 1,099 | 60.10861 / 480 |
| `chimera_k64maxcut-02` | 60.07085 / 374 | 6.77523 / 1,116 | 6.77889 / 1,116 | 60.11270 / 374 |
| `ising2_5-300_5555` | 60.17123 / 55 | 2.26818 / 20 | 2.31792 / 20 | 60.16979 / 63 |
| `chimera_mis-01` | 8.77928 / 3 | 60.11094 / 68 | 9.07874 / 3 | 8.72790 / 3 |
| `chimera_mis-02` | 10.58849 / 7 | 60.14206 / 70 | 10.73131 / 7 | 10.48328 / 7 |
| `crudeoil_pooling_ct2` | 44.49455 / 4,926 | 60.07554 / 389 | 44.88614 / 4,926 | 44.74604 / 4,926 |

The first three remain clear limit-to-optimal gains. Their revised original maximization objectives and bounds agree at 23.6, 23.6 and 8,579,363 respectively. The last three now finish with the same objective, bound and node count as baseline: 389.4, 398.6 and 10,246.21995625. Their wall increases versus reused base are still visible: 0.29946, 0.14282 and 0.39159 seconds. Equal final node totals do not prove identical runtime work or zero overhead.

The initial run `40574992593` at `ada5977a9a83b4dfdf7958ef98eda272444d1eee` remains **USED**. Its three clear losses, including both severe MIS slowdowns and worse incumbent/bound values, are valid measured results. No wrong mathematical optimum was established in that source, and the initial run is not superseded as invalid evidence. There was no earlier OFF decision event to reverse. The first-run investigation and receipt remain unchanged outside this directory and are also preserved under `initial-ada-evidence/`.

The source revision is structurally defined: require at least three distinct nonzero endpoint-row participants, and omit publication of stored-degree-one domination bonds while retaining their complete internal proof replay. It contains no instance-name condition or new order/cap/family policy. These are the only production changes from ada to a2a. The renewed whole-source reviews bind a2a independently; this measurement audit does not reopen their kernels or substitute for them.

Exact-options local node-one controls record zero optional fixings/aggregations on MIS01, MIS02 and pooling ct2. The local gained-source activations retain 1,037/1,081/263 aggregations. Those are **local** observations. The server artifact has no relation-publication trace; copied-instance activity, later transformed source states and other runtime work remain unresolved. The recovery is consistent with the intended structural restrictions, but this single repeat does not isolate a unique runtime mechanism. It does not prove zero feature activity throughout the server solve.

## Every current gain, loss and severe check

The four full-set gains are the three clear cohort gains above and `p_ball_30b_5p_3d_m`. The latter finishes at 59.81760 seconds/11,498 nodes, versus a reused-base limit at 60.04315 seconds/11,124 nodes. It is outside the declared cohort and is a borderline result. The empty-options baseline control also finishes it at 59.76088 seconds/11,498 nodes, with the same objective and proof. Its official gained classification remains in the full counts, without treating it as demonstrated feature benefit.

The sole current loss is `crudeoil_lee2_09`, outside the cohort. Base finishes at 59.87413 seconds/204 nodes; revised candidate stops normally at 60.06916 seconds/159 nodes. Its incumbent remains 101.174566259022, with valid-direction upper bound 102.647607564523. The final gap is about 1.435%. This is a proof loss near the cutoff, not a degraded incumbent or an invalid optimum claim. Raw base/candidate anchors are lines 228/1854.

The empty-options frozen-baseline control `40555497107` independently has this same loss: 60.06163 seconds/145 nodes, the identical incumbent and identical upper bound 102.647607564523. The direct control establishes that this borderline proof loss occurs without any feature. It supports a baseline-level between-execution variation explanation; it does not identify a unique system cause, establish zero feature contribution, refresh the frozen noise estimate or justify subtracting the loss from official counts. The source declaration does not admit the original Lee2 model, but that alone does not establish absence of all copied/transformed activity.

`crudeoil_lee3_05`, lost by the initial candidate and by the control, now finishes with the base's objective/bound and 413 nodes. Its raw wall is 60.01154 seconds and solver time is 59.92 seconds: correct optimal classification depends on the reported completed solve, not an artificial raw-wall cutoff. It is not a new gain against the reused baseline, which already finishes it. Outside the cohort, it is the only class difference between the revised execution and baseline control; that observation earns no causal credit.

Every one of the 1,609 raw wall pairs was checked against the conjunction `candidate > 2 * base` **and** `candidate - base > 5` seconds. None qualifies. No remaining clear loss or severe slowdown requires an additional run or source investigation for this audit.

## Prospective cohort and aggregate boundary

All 57 declarations are byte-identical to the original list and copied premeasurement declaration, SHA-256 `df67b0f0f40eb08f6dfa363adf05953c6011c5013621908ecbead69a7264fb65`. The independent crossrun JSON retains every cohort record. It confirms 16→19 finished, three gained, no lost, 16 common finished and 38 common limited. Every first-run clear gain and clear loss belongs to that same cohort.

Root's separate protocol CSV calculation reports full 796→799, full shifted-geometric-mean ratio 0.9941547804 and common-finished ratio 0.9967901328 on 795 cases. The cohort ratio is 0.8485538626 and its common-finished ratio is 0.8613635078. These are bound to the immutable predecision snapshot, not recalculated from a selected recovery set. The initial cohort's common-finished set has only 13 cases; its ratio and the revised 16-case ratio must not be described as a same-set speed comparison.

## Paired-limit quality, including adverse cases

The independent raw calculation exactly matches every saved summary quality field. There are 797 cases limited by both current arms; 755 have a reference feasible value. Incumbents are present on 631/629 cases. Candidate incumbents improve on 14, worsen on eight, agree on 609, and are absent in both on 166. Bounds improve on 82, weaken on 87, agree on 568, and are absent in both on 60.

| Paired-limit mean | Base | Candidate |
| --- | ---: | ---: |
| Final primal/dual gap | 0.64687867 | 0.64772802 |
| Primal gap to reference | 0.33448412 | 0.33758478 |
| Dual gap to reference | 0.51086954 | 0.51116456 |

All three means are slightly worse. Within the 38 common-limit cohort cases, incumbents improve on six, worsen on four, agree on 24 and are absent in both on four; bounds improve on 12, weaken on five, agree on 15 and are absent in both on six. These are diagnostics, not independent causal samples or activation counts. The full paired-limit set differs from the first run's 798-case set, so its before/after mean changes are not a fixed-set longitudinal comparison.

Material adverse incumbent outcomes persist inside the cohort: maximization `chimera_selby-c16-01` falls from 187.1 to 64.37120; `chimera_selby-c8-onc8-02` from 148.69700 to 86.6; `chimera_selby-c8-onc8-01` from 157.7 to 142; and `chimera_lga-02` from 129.5 to 122.9. The second and third have weaker upper bounds as well. Improvements also remain, including `chimera_selby-c16-02` from 112 to 175.9 and `chimera_lga-01` from 134.2 to 141.8, with tighter upper bounds.

Outside the cohort, `parabol5_2_4` and `powerflow2736spp` lose the base incumbent, explaining the net two-incumbent reduction. Minimization `pb302095` worsens from 5,973,778 to 6,719,410 with a weaker lower bound, while `sonet22v4` improves from 3,408,192 to 2,746,206. `elec200` and `torsion100` retain their incumbents but lose finite reported lower bounds. Every changed incumbent and bound, original sense, raw-line anchor and cohort flag is preserved in `decision-raw-audit.json`. No point or activation telemetry permits attributing every outside-cohort difference to this feature.

## Bounded conclusion

No new recorded correctness/process failure, severe slowdown or unexplained clear loss remains. The sole borderline loss has the direct empty-options baseline-control explanation described above. The three substantial cohort gains survive while all three prior clear regressions recover; the aggregate criteria therefore support root considering ON under the protocol, with the paired-limit costs and causal limits stated explicitly. I find no remaining measurement-audit blocker to that explicit root judgment. This receipt itself changes no default, decision ledger, ready state, PR or merge state.

The original and revised candidates are different policies measured once each against the same older baseline. Development and the revision used the seen corpus; there is no held-out set. The repeat is not an independent validation of broad generalization. Local correctness checks, review approvals and optional-reduction controls are distinct from server timing evidence. Combinations with other proposed features remain unmeasured. The user forbids merging.
