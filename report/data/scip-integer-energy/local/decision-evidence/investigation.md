# Native SCIP integer-energy run 40581615311: raw and source audit

The retained records contain no new wrong, error or hard-kill case. All 3218 classifications reproduce the harness result. Finished instances increase from 796 to 797, comprising 796 reference-verified solved instances in each arm and one new unverified finish. The distinction matters: `ball_mk4_15` is mathematically infeasible by the reviewed original-row proof, but the pinned reference does not record infeasibility. It remains `unverified` in the benchmark.

There are two clear declared-family finishes, one borderline packing finish and two borderline crude-oil losses. The crude-oil main problems are excluded from source capture by the immutable original-row cap. Copied SCIP instances can still run this bounded pass, so the cap does not prove absence of all feature work throughout their solves. Their node-throughput differences remain causally unresolved. No raw row exceeds both twice the base wall time and a five-second increase. This note makes no recommendation; root owns the final judgment.

## Bindings and audit boundary

The exact candidate is `9c08daddb3882bd4403ae370ff2480171a8a1e6b`, with `presolving/integerenergy/enabled=TRUE`, against frozen baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. The successful run uses `full`, 60 seconds, 48 workers and the standard recipe. The candidate ran on 2026-10-27; baseline data were reused from run `40077599340`, measured on 2026-10-24. These were not simultaneous paired measurements.

The four report artifacts are under `/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-integer-energy/40581615311/`. The external raw file is `/home/sgusev/work/minlp-campaign/downloads/40581615311/bench-40581615311/results.jsonl`, SHA-256 `ab236f7bfc7a1486cd07e7826ba047f26793ed75fe7c33bb7fe8f1be2ce548fe`. The loss/gain records contain parsed summary fields. Error records additionally retain an `output_tail` with reader or LP diagnostics. There are no complete whole-solve logs, feature certificate messages for the new finishes, full LP/NLP statistics, branch or sub-SCIP histories, or returned point vectors.

The unchanged pre-result binding is `predecision-binding.json`. It binds manifest SHA-256 `021a931a235a22bf0e4fb5e554a8a5254bd5d8212b16fd96dc33ca38208d4467`, source SHA-256 `7fc49cdf597a81df6e05b02bfd0e34be604a2549ea6ef05303cddee64ae4e043`, both exact-head approvals, the original six-member declaration and existing qualification. Root's immutable metric input is `../decision-root-metrics-prejudgment.json`, SHA-256 `62f45811ce4cd334657f0a5ffc8582092376eec8e5c01bcf4f8d7856c453ca66`. It is not modified or replaced by this audit. The mutable final-root decision file is not an input.

Existing qualification is reused: both independent complete code/mathematics reviews, all six actual NL activations at the exact option, and five off-check models with two baseline and two disabled-candidate repetitions. No solve, test suite, source edit, server action, remote action, PR update or shared-report edit was performed for this result audit. New work consists of reading retained data and source, recomputing classifications and quality statistics, and checking the exact literals in one already-qualified original input.

## Every process and correctness outcome

The independent receipt `classification-independent.md` records the all-raw audit. There are exactly 1609 records per arm, one per instance, with matching names. All 1609 baseline raw records exactly match the reused baseline objects retained in the prior final Boolean run. Reclassification against the pinned MINLPLib data reproduces all 3218 CSV classes and the summary gain/loss/wrong lists.

Each arm has 1601 non-killed records with return code zero, two non-killed records with return code 255, and six killed records with return code -9. The five reader errors are among the return-code-zero records; a zero process code does not turn their missing solver status into a successful solve. The two code-255 cases are the inherited LP failures. The six killed cases have null status, objective, bound, nodes and solver time, and are correctly limited rather than finished. Their names are unchanged: `saa_2`, `acopf_caseactivsg25k_qcqp`, `parabol_p`, `arki0018`, `radar-3000-10-a-8_lat_7` and `acopf_case13659pegase_qcqp`.

The inherited five wrong rows have identical status, objective, bound, nodes, return code and killed flag in both arms:

| Instance | Common objective and bound | Nodes |
| --- | ---: | ---: |
| emfl050_5_5 | 18.9135980590373 | 1 |
| ex7_3_5 | 1.20593672543405 | 6755 |
| hybriddynamic_fixedcc | 1.47352686807125 | 1 |
| hybriddynamic_varcc | 1.53587537971815 | 1273 |
| sepasequ_convent | 481.120332550933 | 7 |

Their existing reference/tolerance explanations in the harness README remain applicable. In particular, emfl050 has inconsistent reference feasible/proven values; the next three exploit SCIP's feasibility tolerance relative to the reference checker; sepasequ's accepted value near 481.12 has a roughly `1.6e-8` constraint violation despite other-solvers' bounds near 482.50. This audit preserves those inherited flags and does not claim a new feasibility check of their point vectors.

The same seven errors also have identical semantic fields: `ann_compressor_tanh`, `ann_cumene_tanh`, `ann_fermentation_tanh`, `ann_peaks_tanh`, `fuzzy`, `batchs201210m` and `wastewater12m2`. The raw error records retain matching `output_tail` diagnostics: unsupported tanh or variable-argument reader operations for the first five, and error -6 LP numerical failures for the last two. The LP tails identify node 688 / LP sequence 2021 and node 1616 / LP sequence 8016 respectively. These are partial diagnostics rather than complete solver logs. No new error signature or process outcome appears.

## Declared family and the missing-reference finish

All six candidate records are `infeasible` at zero nodes, consistent with the approved pass and previously retained exact-option activation logs. The server summary does not itself contain the feature's certificate message. The other five family references record an infinite minimization dual bound and no feasible point; `ball_mk4_15` has a finite reference dual and no primal.

| Instance | Base status / class | Base wall seconds / nodes | Candidate status / class | Candidate wall seconds / nodes |
| --- | --- | ---: | --- | ---: |
| ball_mk3_10 | infeasible / solved | 0.032411258 / 0 | infeasible / solved | 0.032284132 / 0 |
| ball_mk3_20 | infeasible / solved | 0.032260018 / 1 | infeasible / solved | 0.032334217 / 0 |
| ball_mk3_30 | infeasible / solved | 0.032379992 / 1 | infeasible / solved | 0.032174576 / 0 |
| ball_mk4_05 | infeasible / solved | 0.716201817 / 1795 | infeasible / solved | 0.032228045 / 0 |
| ball_mk4_10 | time limit / limit | 60.312516794 / 45908 | infeasible / solved | 0.032375154 / 0 |
| ball_mk4_15 | time limit / limit | 60.165987282 / 4336 | infeasible / unverified | 0.032184610 / 0 |

The last two are clear finishes because the finished candidate arm is below 55 seconds. Only `ball_mk4_10` is a newly reference-verified solve. Across the six-member cohort, finished cases increase 4→6, while verified solved cases increase 4→5. The cohort ratio in root's CSV snapshot is `0.008894058`, with unchanged-baseline cohort ratio one. The full finished count is 796→797; verified solved remains 796. Root's full and common-finished ratios are approximately `0.994482686` and `0.999777966`. These are the protocol CSV ratios, not local elapsed-time claims or substitutes for the per-instance evidence.

For `ball_mk4_15`, the original NL has 30 explicit integer variables, all with lower bound -100, and one upper row `q(x)<=-1`. Its literal polynomial has diagonal coefficients 100, linear coefficients -98, and coefficient -4 on a matching of 15 cross pairs:

`(0,29), (1,2), (3,4), ..., (27,28)`.

The exact identity is

`q(x) = 98*sum_i x_i*(x_i-1) + 2*sum_(i,j in matching) (x_i-x_j)^2`.

For every integer, `x_i*(x_i-1)>=0`, and each square is nonnegative. Thus `q(x)>=0` and the normalized row residual `q(x)+1>=1`, contradicting `q(x)<=-1`. Bounds are not needed. The reviewed native decomposition gives the same residual diagonal 98 and exact integer minima zero. This explains precisely the existing reviews' residual lower bound one; it is not a claim that the unshifted polynomial's lower bound is one.

The original input SHA-256 is `6eb378b0a6dd50fc97705ca0bcb03ce7d7fa10e163d504e35eb9c1c40c0ce193`. `original-input-context.json` retains the exact source literals, zero linear Jacobian additions and identity. An independent reader confirms the full source polynomial and integer declaration in `original-input-context-review.md`. Both existing complete reviews had already established this original-row contradiction; the local final-marker `ball_mk4_15.on.log` records an independently proved original and current row contradiction and zero-node infeasibility. No new solve was needed.

The pinned reference has no primal value and finite dual `58.828859`. A finite lower bound is compatible with an infeasible minimization problem; it is not a known feasible objective. With no infinite infeasibility marker, the checker correctly returns `unverified`. The exact source proof and reviewed current-row authority provide mathematical evidence separate from that missing external confirmation. The benchmark class is not changed or inflated into a second externally verified gain.

## Every loss and the borderline outside gain

| Instance | Base → candidate | Wall seconds | Solver seconds | Nodes | Same reported incumbent | Candidate bound |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| crudeoil_lee2_09 | solved → limit | 59.874130244 → 60.072197862 | 59.79 → 60.00 | 204 → 119 | 101.174566259022 | 102.800238963156 |
| crudeoil_lee3_05 | solved → limit | 59.774874570 → 60.082853171 | 59.69 → 60.01 | 413 → 253 | 85.4489133394566 | 85.903516335253 |
| p_ball_30b_5p_3d_m | limit → solved | 60.043149296 → 59.813251934 | 60.00 → 59.74 | 11124 → 11498 | 8.218287544216 | 8.218287544216 |

All six records have return code zero and `killed=false`. Each flip has a finished arm after 55 seconds and is borderline under the fixed rule. They remain in the full totals; neither loss is erased because it is outside the six-member declaration.

Both crude-oil models maximize. Their final bounds are valid-direction upper bounds, with relative gaps about `0.01581390005` and `0.00529201848`. The first completes 85 fewer nodes, a 41.67% reduction; the second completes 160 fewer, a 38.74% reduction. Identical incumbents and a 0.198/0.308-second wall-time change do not explain those material node reductions. The data do not establish an identical search shifted slightly in time, random noise, or the exact cause of the changed throughput.

The pinned primal/dual pairs are `101.1745663/101.1745663`, `85.44891308/85.44891312` and `8.218290367/8.218290367`. The checker uses `1e-6+1e-4*max(1,abs(reference))` with the appropriate objective sense. The small crudeoil3 incumbent crossing above its reference dual and packing's crossing below its reference dual are within tolerance. All six classifications reproduce exactly. Since no point vectors are retained, this does not independently prove primal feasibility.

Packing closes its lower bound at the same incumbent after 374 more nodes. This is a borderline proof-completion gain, not evidence that an integer graph-square contradiction solved this feasible packing formulation. It remains visible in the full results without feature-specific credit from a missing activation trace.

## Source eligibility and copied-instance scope

The approved implementation reads the enabled switch and returns immediately when false. When enabled, it checks the original-row count and declines before row inspection if `SCIPgetNOrigConss(scip)>1024`. The pinned crudeoil2 NL declares 4827 rows; crudeoil3 declares 2786. Existing read-only source censuses of these exact NL hashes confirm those same original SCIP row counts. Under the same fixed original problem, presolve reduction of current rows does not reduce this original count. Both lost main problems therefore return before expression capture, graph-square arithmetic or cutoff at every call.

The relevant input hashes are `24bac9f8e9b905977113d1e883f2a62fa3ca8d83cd7c8323fef9ba7f10808599` and `18edc4d35a45d03efcab5ab7d44d9c9084051fabda4edb63e5f1ef747df06ed3`. This is an actual source/admission argument, not an inference from cohort exclusion. No new source census or solve was run.

The scope limit is important: this plugin has a standard COPY callback and no private copied flag or positive-depth refusal. SCIP can copy the enabled parameter into a fresh heuristic sub-SCIP with a smaller original-row table. Such an instance may inspect rows and use its own bounded pass. The one-round limit and shared 50,000-unit source allowance apply per callback/instance; they are not a cumulative bound over every copied subproblem of one top-level solve. The raw artifacts contain no copied-instance activation, cost or budget history. Consequently main-row refusal cannot be upgraded into a claim of no optional feature work anywhere in either loss, and neither copied work nor its absence is demonstrated as the cause.

Within an admitted callback, proof requires an imposed checked/enforced, nondeleted, nonmodifiable original nonlinear row and an active/enabled checked/enforced current counterpart. It captures explicit integer variables and exact binary64 coefficients, proves an original contradiction, then independently captures and proves the current row contradiction against current sides. Source bounds are deliberately relaxed. Unsupported syntax, nonintegral variables, finite-arithmetic failures or resource exhaustion decline. A genuine impossible row suffices despite other constraints; no feasible witness, finite objective, binary fixing or invented finite objective bound is published.

Packing's 249 original rows are inside the outer cap, so metadata alone does not prove complete main-source refusal. Recognition may inspect its rows and decline. The downloaded record reports optimality of a feasible-value calculation, not a main-row infeasibility cutoff. The summary is insufficient to reconstruct all recognition work or sub-SCIP behavior.

Registration, parameter lookup, callback scheduling/clock accounting, enabled guards and supported copied-instance work remain possible sources of overhead. Ordinary time-budget behavior, build/execution differences and between-run conditions are also not separated. None is asserted as the demonstrated cause. The loss explanation therefore records the proof-completion outcomes, valid values, exact main-source refusal and remaining causal uncertainty.

## Paired-limit quality and every adverse row

There are 798 instances limited by both arms, 758 with a known reference feasible value. The raw recomputation matches every entry of the retained quality summary:

| Quantity | Base | Candidate |
| --- | ---: | ---: |
| With a reported incumbent | 634 | 633 |
| Mean final gap | 0.644405889797 | 0.643995998366 |
| Mean primal gap to reference | 0.333471863818 | 0.334447660884 |
| Mean dual gap to reference | 0.509482563092 | 0.509286573284 |

Incumbents improve on 10, worsen on 3, match on 621 and are absent in both on 164. Bounds improve on 66, worsen on 78, match on 594 and are absent in both on 60. Thus the quality changes are mixed: the mean final and dual gaps decrease slightly, but the mean primal gap increases and one fewer model has a reported incumbent. The raw data do not support a monotonic bound or incumbent improvement claim.

All 81 distinct rows with a worse incumbent or bound are retained with raw line anchors, objective sense, reference values, nodes and gap calculations in `raw-quality-audit.json`; all 798 paired-limit rows are also retained. Correctness classification was rechecked for every one. None has a newly invalid-direction bound or reference violation under the protocol. These checks do not explain the search differences or independently certify point vectors.

| Worse incumbent | Base → candidate incumbent | Base → candidate nodes | Bound context |
| --- | ---: | ---: | --- |
| nuclearvb, min | -1.01424487535746 → absent | 3510 → 3241 | absent in both |
| slay10h, min | 153806.653949535 → 157894.833562768 | 456 → 443 | unchanged 119090.305790266 |
| toroidal3g7_6666, max | 32495433 → 32445388 | 400 → 394 | unchanged upper bound 35903475.5861111 |

Nuclearvb's reference feasible value is `-1.031335855`; its primal gap changes from about 0.01657 to the missing-value gap one. Slay10h's reference is `129579.8838`; its primal gap rises about 0.15751→0.17933. Toroidal's maximization reference is `33611981`; its primal gap rises about 0.03322→0.03471. These adverse outcomes remain explicit despite no finished-class loss.

Among the 76 of 78 worse-bound rows with a known reference feasible value, the largest increase in the dual gap to reference is `graphpart_clique-40`, about 0.41272→0.42815; next are `sfacloc2_3_80`, 0.53688→0.54666, and `graphpart_clique-50`, 0.66414→0.67150. The complete list is retained rather than selected away. Ten of the worse-bound rows have more than 1024 original metadata constraints and are outside the main row cap, but that does not establish absence of copied work. Other metadata counts, especially zero explicit constraints in an objective-only model, are not treated as exact reader-generated original-row counts.

These are budget-limited quality observations, not evidence that the exact infeasibility pass algebraically strengthens bounds on feasible models. Root can weigh them with the two declared-family finishes, the inherited numerical gate, both recorded losses and the existing maintenance/proof burden. This audit does not choose the outcome or authorize any change to the default or PR.
