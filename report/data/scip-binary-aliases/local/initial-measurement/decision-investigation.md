# Native binary aliases: independent measurement investigation

Run `40574992593` measures exact candidate `ada5977a9a83b4dfdf7958ef98eda272444d1eee` against frozen SCIP `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. This investigation reviews the saved raw data and source applicability. It performs no solve, test, source change or new experiment. The root's immutable predecision metrics snapshot is `decision-root-metrics-prejudgment.json`, SHA-256 `6a33462a32e6c182e0d14d0da7bb9e54e97ebd79b9def34af7a3734ec3f6879c`; a performance/default judgment is separate.

The candidate has three clear intended gains and three clear losses inside the declared 57-model cohort. Two further losses are the recurring borderline crude-oil cases. Both MIS losses are severe by the actual-wall 2x-and-5-second rule. No new wrong-result or process classification was found. These distinct facts must all remain visible; an improved aggregate time cannot erase the clear losses.

## Raw classification and process audit

`decision-raw-audit.py` independently reads all 3,218 raw records and pinned MINLPLib references, without importing a solver, harness or report calculator. It implements the published status/reference/tolerance rules, checks every raw class and scalar against the CSV, checks actual process outcomes and retains every changed class and severe actual-wall slowdown. All 1,609 instances have exactly one base and one candidate record. Every class, status, objective, bound, node and numerically rounded wall value matches the CSV. All stored `base_*` fields match the original baseline CSV. The recorded run uses the correct source, exact switch, full/60-second/default-48-worker setup and old baseline reuse, as separately checked by root/coordinator.

Independent class counts are 796/794 solved, 801/803 limited, five/five wrong and seven/seven error. The five wrong cases are the unchanged `emfl050_5_5`, `ex7_3_5`, `hybriddynamic_fixedcc`, `hybriddynamic_varcc` and `sepasequ_convent` reference/tolerance cases documented by the frozen harness. Their class/status/objective/bound/node values are unchanged. The seven error cases are the four unsupported tanh readers, unsupported `fuzzy` vararg reader, and inherited LP numerical errors in `batchs201210m` and `wastewater12m2`. Both arms have identical semantic/process tuples for all twelve cases; error diagnostic lines agree in the retained tails. No new wrong/error name, malformed numeric scalar, unexpected return-code outcome or strict primal/dual inversion is present.

Each arm has 1,601 return-code-zero records, two code-255 inherited LP errors and six code-minus-nine hard kills. The six killed names are identical: `saa_2`, `acopf_caseactivsg25k_qcqp`, `parabol_p`, `arki0018`, `radar-3000-10-a-8_lat_7` and `acopf_case13659pegase_qcqp`. All are correctly limited. This checks recorded classifications and process data, not returned vector feasibility: the artifact does not retain the reported point vectors or full solver activation traces.

## Every gain and loss

All values below are original maximization values; a higher incumbent and lower valid upper bound are preferable.

| Instance | Base wall / nodes | Candidate wall / nodes | Candidate incumbent / upper bound | Outcome |
| --- | --- | --- | --- | --- |
| `chimera_k64maxcut-01` | 60.07 s / 480 | 7.13 s / 1,099 | 23.6 / 23.6 | clear gain |
| `chimera_k64maxcut-02` | 60.07 s / 374 | 6.78 s / 1,116 | 23.6 / 23.6 | clear gain |
| `ising2_5-300_5555` | 60.17 s / 55 | 2.27 s / 20 | 8,579,363 / 8,579,363 | clear gain |
| `chimera_mis-01` | 8.77928 s / 3 | 60.11094 s / 68 | 384.8 / 496.91096 | clear loss; severe |
| `chimera_mis-02` | 10.58849 s / 7 | 60.14206 s / 70 | 395.8 / 512.29936 | clear loss; severe |
| `crudeoil_pooling_ct2` | 44.49455 s / 4,926 | 60.07554 s / 389 | 9,797.00000 / 10,299.18992 | clear loss |
| `crudeoil_lee2_09` | 59.87413 s / 204 | 60.07372 s / 164 | 101.17456626 / 102.64314627 | borderline loss |
| `crudeoil_lee3_05` | 59.77487 s / 413 | 60.07790 s / 247 | 85.44891334 / 85.90351634 | borderline loss |

The MIS candidates lose 51.33166 and 49.55357 seconds, ratios 6.84691 and 5.67995. These are the only actual-wall slowdowns exceeding both twice base time and five seconds. They are not merely time-limit reporting noise: base finishes at 8.78/10.59 seconds, candidate incumbents are 4.6/2.8 worse, upper bounds are 107.51096/113.69936 higher, and final relative gaps are about 22.56%/22.74%. The candidate still provides valid-direction bounds; no reference crossing or false optimum is established.

The pooling candidate loses an incumbent value of 449.21995, has a 52.96997 higher upper bound and a final gap about 4.876%. Its 44.49-second base finish makes this a clear loss, although it does not satisfy the severe-time ratio. The fall from 4,926 to 389 nodes means the available record cannot describe it as identical search with a small uniform overhead. Nor do node totals isolate LP, presolve, propagation, aggregation or branching costs.

Raw line anchors are base/candidate 260/1938 for MIS01, 987/2645 for MIS02, 1061/2705 for pooling ct2, 228/1854 and 711/2335 for the two borderline crude-oil cases. All eight candidate records exit normally: status is either optimal or ordinary time limit, return code zero and no hard kill.

## Source applicability and causal limits

The prospective 57-name list is unchanged and matches the copied declaration byte for byte, SHA-256 `df67b0f0f40eb08f6dfa363adf05953c6011c5013621908ecbead69a7264fb65`. It was fixed before measurement from unconstrained binary-quadratic source structure and exact endpoint-equality recognition, not from gained names. Every new clear gain and clear loss belongs to it. The count finished remains 16→16, but they are not the same sixteen: thirteen are common finished, three are gained, three lost and 38 limited in both arms.

The immutable original headers and pinned metadata put both MIS inputs in the same broad source class as the gained cut/Ising inputs: 2,032 binary variables, no original constraint rows and a quadratic maximization objective, within the domination lane's 2,048-bit bound after the ordinary objective-carrier translation. The pooling ct2 source has 403 variables, 108 binary coordinates, 732 rows and a linear objective; the existing endpoint census marks an eligible endpoint equality. Its many side rows exclude the unconstrained domination lane on that source. This makes a structural effect of the intended reductions plausible; it is not evidence that a specific number of relations was applied on the server.

The measured source first seeks endpoint aliases and otherwise tries strict objective domination. Accepted relations call SCIP's aggregation or fixing API. Valid equivalent/proven-optimum-preserving reductions can change the relaxation representation, variable order and subsequent branching/cut/propagation behavior; mathematical validity does not imply bound dominance or solve-time dominance of the reformulated ordinary solver. The measured data show different final work and solution quality, but retain no presolver relation trace or root LP history. Source eligibility alone cannot identify the exact adverse mechanism. Any separate read/transform-only recognizer observation is diagnostic source evidence, not missing server telemetry.

The two crude-oil Lee losses are different from the three clear losses. A later execution of the identical frozen baseline reproduces their borderline proof failures; that direct control is retained as context, without proving zero feature contribution. In contrast, the same control solves MIS01 at 8.73 seconds/3 nodes, MIS02 at 10.48/7 and pooling ct2 at 44.75/4,926, with unchanged optimal values. It does not reproduce the three new clear losses and cannot be used to dismiss them. The control also does not justify subtracting any gain/loss count or replacing the shared old baseline.

## Bounded read/transform-only structural observation

After the measurement, root separately authorized the feature author to perform one fixed-six diagnostic on the three clear gains and three clear losses. The probe loads and transforms each original NL source using Debug baseline a767, calls the unmodified ada endpoint/domination recognizers and replays their abstract graph changes descriptively. It does not call relation application, presolve or solve. Reviewer read the command/identity and result records and confirmed that the probe's copied producer is byte-identical to the measured ada source (SHA-256 `417ff3869afdfdbef2e47d17fc4fafba4becc29a2550b82f14bfe68a82053956`). No additional execution was performed by this reviewer.

| Source | Recognizer route and proposals | Diagnostic abstract change |
| --- | --- | --- |
| Maxcut01 / Maxcut02 | domination, 1,037 / 1,081 bonds | 1,101 / 1,145 Boolean vertices reduce to 64 each; selected degrees 2–9 |
| Ising2 | domination, 263 bonds | 300 Boolean vertices reduce to 37; selected degrees 33–288 |
| MIS01 / MIS02 | domination, 61 / 37 bonds; no fixes | every selected vertex has degree one and points to the same hub; no new graph edge is created |
| Pooling ct2 | endpoint, one complement | `t_b355+t_b361=1` from transformed row `lc386`, coefficients 1,1 and right side 1 |

These source observations strengthen applicability, but do not prove that every proposal was accepted by native aggregation in the measured server run. They do not recover missing runtime telemetry or establish that graph complexity is the cause of the loss. In particular, a fill-in explanation for the MIS regressions is not supported: the descriptive replay creates zero new edges there. The gains have substantially different reduction depth/structure, while pooling's loss occurs with a simple endpoint complement. The distinctions can inform root's bounded opportunity judgment; they do not validate a new policy, a numerical change or an unmeasured selective variant. Exact runtime causes remain unresolved. Full proposal chains and identities are retained under `opportunity-probe/`.

## Paired-limit quality

On 798 instances limited by both arms, 756 have a reference feasible value. Base/candidate carry incumbents on 632/630. Independently normalized by objective sense and compared with the published absolute/relative tolerance, candidate incumbents improve on 28, worsen on 20, agree on 584, and are missing in both on 166. Bounds improve on 88, weaken on 91, agree on 559 and are missing in both on 60. All counts and the three gap means independently reproduce the saved summary.

| Paired-limit mean | Base | Candidate |
| --- | ---: | ---: |
| Final primal/dual gap | 0.64732117 | 0.64681968 |
| Primal gap to reference | 0.33404168 | 0.33743466 |
| Dual gap to reference | 0.51151654 | 0.51043183 |

The small mean final/dual improvement does not negate worse primal quality or two fewer incumbents. Within the 38 cohort common-limit cases, incumbents improve on 14, worsen on 13, agree on seven and are absent in both on four; bounds improve on 16, weaken on 11, agree on five and are absent in both on six. These are paired diagnostics, not independent causal samples or activation counts.

Material adverse incumbent examples must remain visible: `chimera_selby-c16-01` falls from 187.1 to 64.37120 in maximization, `chimera_selby-c8-onc8-02` from 148.69700 to 86.6, `sonet24v5` worsens from -26,648 to -20,768 in minimization, and `crudeoil_pooling_ct3` from 365,625.33046 to 450,135.60072 in minimization. Candidate loses the base incumbent on `nuclearvb` inside the cohort and `parabol5_2_4` outside it. Improvements also occur, including `chimera_selby-c16-02` from 112 to 175.9 in maximization. Every changed incumbent and bound, with original-sense values and cohort membership, is retained in the audit JSON; a mean alone does not describe these tradeoffs.

## Measurement boundary

This investigation finds no new classified correctness failure, but it establishes material new adverse outcomes on structurally targeted sources. It neither reopens the completed code proofs nor grants a performance recommendation. Root's immutable metrics retain full 796→794 completions and the affected 16→16 count; any final judgment must retain all clear losses, the two severe cases and paired primal deterioration. Old baseline control evidence only addresses its demonstrated borderline cases. No new solver run, fix, scope variant or repeat is proposed or authorized here.

Data were copied promptly into the report's run directory; raw records remain externally preserved. The exact candidate revision and option identify this isolated measurement. Earlier local checks and mathematical certificates are correctness evidence, not timing substitutes. The development corpus has been seen, each arm was measured once, base records came from an earlier run, and interactions with other proposed features remain unmeasured.
