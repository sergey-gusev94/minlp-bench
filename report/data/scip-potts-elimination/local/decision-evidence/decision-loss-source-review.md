# Native Potts final result: raw records and source-loss investigation

Run `40562017755`, candidate `f8c8cc074c73e9b658a073ad2ddd51303da1d866`, frozen baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. Reviewer `/root/numerical_summary`, 2026-10-27. Scope is the retained result, recurring loss/control comparison and exact main/copy eligibility. No source, kernel, numerical contract, test, server run or shared report was changed or expanded.

**Recommendation to root: ON by an explicit judgment overriding the numerical OFF default.** The raw full result is 796→795 solved, so the fixed net-solved rule defaults OFF. Retain that result and its two losses. The baseline-only control reproduces every changed class without Potts, and the modest positive evidence is a separate structural target speed effect: six affected cases remove all search nodes and finish in about 0.03 seconds, while both stored and freshly executed unchanged baselines retain positive nodes. The complete prospective cohort improves its shifted mean by about 5.9%, with neutral full performance and no new correctness/process issue or severe slowdown. I judge that bounded benefit sufficient to accept the remaining unmeasured possible integration/copy cost. This is weaker evidence than new clear completions; root owns the final decision, and no default flip or merge follows from this note.

The independent stdlib audit in `raw-classification-review.py/.json/.md` verifies all 3,218 Potts raw records, objective senses/reference values and every CSV class/status/objective/bound/node/rounded-wall field. It also independently classifies all 3,218 control records and checks their CSV. Both mismatch lists are empty. All reused baseline/reference CSV fields equal frozen self run `40077599340`.

| Measure | Result |
| --- | --- |
| Full solved / limit | 796→795 / 801→802 |
| Wrong / error | unchanged 5 / 7 |
| Clear gain / clear loss | 0 / 0 |
| Borderline gain / loss | 1 packing / 2 crude-oil |
| Full CSV shifted-mean ratio | 0.9998716216006869 |
| Common finished ratio, 794 names | 0.9996520578558152 |
| Affected solved / limited, 31 names | unchanged 26 / 5 |
| Affected ratio / common-finished ratio | 0.9408862797637488 / 0.9105162755193446 |
| Frozen self-comparison ratio on the same 31 names | 1.001129049889188 |
| >2× and >5-second slowdown, every actual raw row | none |

Report ratios use CSV-rounded finished times, shift one, and 60-second penalties for every unfinished class. The artifact’s raw-wall full ratio is 0.999972377618223; this is the unrounded convention, not a reconciliation failure. The original self-comparison remains the noise reference. One later baseline control does not create a new noise distribution.

The five inherited wrong names (`emfl050_5_5`, `ex7_3_5`, `hybriddynamic_fixedcc`, `hybriddynamic_varcc`, `sepasequ_convent`) have identical raw status/objective/bound/nodes in both arms and the existing README reference/tolerance qualifications. Seven inherited errors retain the same failure signatures: four unsupported `tanh` models, `fuzzy`’s unsupported vararg reader expression, and unresolved LP numerical errors on `batchs201210m` and `wastewater12m2`. The reader cases have return code 0 and no parsed status; the two LP errors have return code 255 with unchanged last values and node/LP positions. Exactly those 5+7 wrong/error rows have identical semantic CSV tuples `(class,status,objective,bound,nodes)` across the Potts arms. That is not a claim that every semantic row is identical. The same six hard-killed names remain limits. There is no new wrong classification, error signature or process anomaly.

The two losses are proof-completion losses with exactly unchanged incumbents. Crude oil is maximization, so the unfinished bounds are upper bounds. Both Potts processes return code zero, `killed=false`, and solver time 60.00 seconds. Their finished stored-baseline arms exceed 55 seconds, making both flips borderline under the fixed rule.

| Case | Stored base: class, raw wall, nodes | Potts: class, raw wall, nodes | Fresh identical baseline control: class, raw wall, nodes |
| --- | --- | --- | --- |
| `crudeoil_lee2_09` | solved, 59.874130244, 204 | limit, 60.064225398, 119 | limit, 60.061633109, 145 |
| `crudeoil_lee3_05` | solved, 59.774874570, 413 | limit, 60.066165399, 215 | limit, 60.081375126, 225 |
| `p_ball_30b_5p_3d_m` | limit, 60.043149296, 11124 | solved, 59.617078372, 11498 | solved, 59.760875018, 11498 |

Crude-oil2 keeps incumbent 101.174566259022; its Potts upper bound is 102.800238963156 versus control 102.647607564523. Crude-oil3 keeps incumbent 85.4489133394566; both later executions leave upper bound 85.9201176841668. These proof trajectories differ materially from the stored baseline and from each other. Packing keeps incumbent 8.218287544216; both later executions close the proof at that value, while the stored bound is zero. Packing’s finished Potts wall also exceeds 55 seconds. Keep this raw gain, but do not credit it as a clear Potts benefit.

Control `40555497107` executes unchanged frozen baseline code with empty options and the same recorded source/build recipe, host, full set, 60-second limit and 48-worker setup, against the same stored October 24 comparator. The retained independent diagnostic reviews establish the metadata/source correspondence and preserve the old harness-commit distinction; this note does not reopen that investigation. Every one of the 1,609 Potts candidate classes equals the newly executed control candidate class. Thus both observed losses and the packing gain occur without Potts. This supplies a concrete shared-baseline explanation for the recurring class pattern at the level needed for the engineering decision. It does not identify a unique hardware, scheduling or solver-internal cause, measure Potts’s marginal cost, prove zero overhead/identical search, or subtract these flips from the official totals. It neither replaces/rebases the official comparator nor manufactures adjusted counts or ratios.

The exact producer SHA-256 is `3a9e90cae8ef4f07784f1f803ac7e6589045ee82910004dfcaf59b3d13f4f79d`, computed from the pinned Git object. The first callback gate (`src/scip/presol_pottselimination.cpp:181–187`) requires at most 1,025 current variables and equality of current and original variable counts, plus at most 129 current rows and no fixed owners. The original crude-oil dimensions are 2079 variables/4827 rows and 1280 variables/2786 rows. If current variables remain equal to those original counts, they exceed 1025; if ordinary presolve reduces the count, equality fails. These main models therefore cannot reach polynomial extraction or elimination/publication under this source. This is a source-scope fact, not a measurement of callback/registration cost or an explanation of the exact 119/215-node trajectories.

Packing initially has 195 variables and 249 rows, so its initial row count exceeds the current-row gate. Potts has no original-row-count cap, and this bounded read supplies no whole-lifecycle exclusion after ordinary presolve. I do not transfer Boolean/grid’s main-only exclusion policy or infer an unobserved Potts admission from the packing gain.

The copy callback reincludes the plugin (`164–167`), and this head has no private copied-instance marker or public subSCIP-depth exclusion. Standard copying copies plugins and parameter values (`scip_copy.c:2688`, `2726`; `paramset.c:4359–4382`), so an enabled source can enable the copied producer despite its initial default false. A copy must still meet its own complete source/resource contract. No copied-instance admission/refusal/call telemetry is retained here. Global absence of copied work is unproved, and possible marginal copied/integration cost remains a limitation accepted by the recommendation. The unchanged-code control is evidence that Potts is unnecessary for the class pattern, not proof that Potts contributes none of a particular run’s timing difference.

The target speed evidence is deliberately modest. Six cases retain optimal objective/bound pairs and go from positive nodes to zero, against both stored and freshly executed baselines:

| Affected case | Stored seconds / nodes | Unchanged control seconds / nodes | Potts seconds / nodes |
| --- | --- | --- | --- |
| `graphpart_2g-0044-1601` | 0.06 / 1 | 0.06 / 1 | 0.03 / 0 |
| `graphpart_2g-0055-0062` | 0.36 / 1 | 0.36 / 1 | 0.03 / 0 |
| `graphpart_2pm-0044-0044` | 0.06 / 1 | 0.06 / 1 | 0.03 / 0 |
| `graphpart_2pm-0055-0055` | 0.51 / 3 | 0.52 / 3 | 0.03 / 0 |
| `graphpart_3g-0234-0234` | 0.62 / 7 | 0.57 / 7 | 0.03 / 0 |
| `graphpart_3pm-0234-0234` | 0.41 / 3 | 0.42 / 3 | 0.03 / 0 |

This node contrast supports an intended structural speed effect rather than relying only on tiny aggregate timing shifts. The run artifact does not contain activation messages, so zero nodes are not described as direct publication telemetry. The six CSV reductions total about 1.84 seconds, with each saving at most 0.59 seconds. They provide no new solved class and are not claimed to scale to larger limited cases. Their combined cohort ratio is materially below the old within-run self-comparison value, but that reference does not estimate all between-execution variation.

Retain all 31 prospective cohort rows, including eleven adverse CSV time changes, rather than reporting only the six successes. `graphpart_clique-30` changes 10.64→10.08 seconds at the same 384 nodes (control 10.73, also 384). It contributes to the reported cohort statistic, but I do not attribute its time-only change to the Potts method. The five limited rows remain limited; all their incumbents/bounds and complete raw records are retained in the JSON audit.

| Affected instance | Class both arms | Base → Potts seconds | Base → Potts nodes | Base → Potts reported gap |
| --- | --- | --- | --- | --- |
| `graphpart_2g-0044-1601` | solved | 0.06 → 0.03 | 1.0 → 0.0 | 0 → 0 |
| `graphpart_2g-0055-0062` | solved | 0.36 → 0.03 | 1.0 → 0.0 | 0 → 0 |
| `graphpart_2g-0066-0066` | solved | 0.41 → 0.46 | 3.0 → 3.0 | 0 → 0 |
| `graphpart_2g-0077-0077` | solved | 3.57 → 3.67 | 1.0 → 1.0 | 0 → 0 |
| `graphpart_2g-0088-0088` | solved | 0.97 → 0.97 | 5.0 → 5.0 | 0 → 0 |
| `graphpart_2g-0099-9211` | solved | 3.17 → 3.22 | 34.0 → 34.0 | 0 → 0 |
| `graphpart_2g-1010-0824` | solved | 1.25 → 1.27 | 4.0 → 4.0 | 0 → 0 |
| `graphpart_2pm-0044-0044` | solved | 0.06 → 0.03 | 1.0 → 0.0 | 0 → 0 |
| `graphpart_2pm-0055-0055` | solved | 0.51 → 0.03 | 3.0 → 0.0 | 0 → 0 |
| `graphpart_2pm-0066-0066` | solved | 0.62 → 0.62 | 4.0 → 4.0 | 0 → 0 |
| `graphpart_2pm-0077-0777` | solved | 0.97 → 1.02 | 5.0 → 5.0 | 0 → 0 |
| `graphpart_2pm-0088-0888` | solved | 0.92 → 0.97 | 6.0 → 6.0 | 0 → 0 |
| `graphpart_2pm-0099-0999` | solved | 2.22 → 2.27 | 15.0 → 15.0 | 0 → 0 |
| `graphpart_3g-0234-0234` | solved | 0.62 → 0.03 | 7.0 → 0.0 | 0 → 0 |
| `graphpart_3g-0244-0244` | solved | 0.62 → 0.62 | 7.0 → 7.0 | 0 → 0 |
| `graphpart_3g-0333-0333` | solved | 0.57 → 0.51 | 5.0 → 5.0 | 0 → 0 |
| `graphpart_3g-0334-0334` | solved | 2.32 → 2.37 | 90.0 → 90.0 | 0 → 0 |
| `graphpart_3g-0344-0344` | solved | 2.87 → 2.92 | 9.0 → 9.0 | 0 → 0 |
| `graphpart_3g-0444-0444` | solved | 14.09 → 13.94 | 532.0 → 532.0 | 0 → 0 |
| `graphpart_3pm-0234-0234` | solved | 0.41 → 0.03 | 3.0 → 0.0 | 0 → 0 |
| `graphpart_3pm-0244-0244` | solved | 0.72 → 0.72 | 7.0 → 7.0 | 0 → 0 |
| `graphpart_3pm-0333-0333` | solved | 0.92 → 0.92 | 22.0 → 22.0 | 0 → 0 |
| `graphpart_3pm-0334-0334` | solved | 2.47 → 2.47 | 48.0 → 48.0 | 0 → 0 |
| `graphpart_3pm-0344-0344` | solved | 8.88 → 8.78 | 530.0 → 530.0 | 0 → 0 |
| `graphpart_3pm-0444-0444` | limit | 60.24 → 60.2 | 1388.0 → 1401.0 | 0.090114 → 0.090114 |
| `graphpart_clique-20` | solved | 0.97 → 0.97 | 111.0 → 111.0 | 0 → 0 |
| `graphpart_clique-30` | solved | 10.64 → 10.08 | 384.0 → 384.0 | 0 → 0 |
| `graphpart_clique-40` | limit | 60.13 → 60.12 | 601.0 → 601.0 | 0.537142 → 0.537142 |
| `graphpart_clique-50` | limit | 60.07 → 60.08 | 425.0 → 423.0 | 0.746904 → 0.746904 |
| `graphpart_clique-60` | limit | 60.1 → 60.11 | 138.0 → 143.0 | 0.926559 → 0.886587 |
| `graphpart_clique-70` | limit | 60.13 → 60.1 | 118.0 → 120.0 | 0.957629 → 0.957629 |

The recommendation accepts a narrow improvement, not a broad solved-count or uniform-performance win. Numerical default OFF remains stated because raw net solved is -1. An explicit ON judgment is defensible because the unchanged control establishes a feature-independent counterpart to every class flip, the target improvement has a positive-to-zero-node contrast absent from that control, the full result is neutral, and all adverse cases remain accounted for. A conservative OFF choice could still be made if root values the absolute subsecond gains below the residual maintenance/integration uncertainty; the data do not compel ON. My engineering recommendation weighs the bounded structural benefit as sufficient under the already reviewed correctness/resource contract. Root records the choice and reason; this audit changes no state and requests no further experiment or source policy.

`decision-loss-source-review.json` binds source/core Git objects, original NL headers, the independent raw note/script/receipt, protocol/README, diagnostic evidence and all cohort rows. No kernel review, new solve, source/test change, server action, merge or default change was performed. Stop this bounded audit here.
