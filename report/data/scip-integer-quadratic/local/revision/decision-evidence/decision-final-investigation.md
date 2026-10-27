# Native Q03 qualified repeat: final raw and source audit

Final run `40558754978` measures `e7656bcdfcac49d6eeed20e714bc23d7b609976e`. The audit passes: all 3,218 raw records agree with the copied CSV, the strong declared-cohort timing result persists, and the only raw completion loss is the borderline `crudeoil_lee2_09` proof loss. The separate unchanged-baseline control reproduces that loss without Q03. This supports a written ON judgment if root accepts the remaining possible integration contribution; it does not identify a unique cause or prove zero overhead. The raw net solved change is −1, so ON would explicitly override the protocol's numerical default. Root owns that judgment; this note changes no recommendation record, source switch or PR state.

Initial b670 run `40530506259` remains **USED initial evidence**. It measures its own broader copy/numerical admission policy. Neither run is erased or relabeled as a wrong-answer measurement. Crudeoil3's completion in the final run is not credited to the qualification, and the initial packing gain is not imported into the final result.

## Provenance and complete raw checks

The download is `campaign/downloads/40558754978/bench-40558754978`; its four report files are byte-identical to `report/data/scip-integer-quadratic/40558754978`. Metadata binds frozen baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`, sole candidate option `presolving/integerquadratic/enabled=TRUE`, full set, 60 seconds, 48 workers, 16,000 MB and harness `e8843128c3c362e74ff9658ec190a2cfb4e2a9da`. The candidate ran October 27, 14:59:25–15:19:02 in the recorded local timestamps. Its base records were reused from the October 24 self-comparison, not executed alongside it.

`audit-final-decision.py` executes no solver. It loads the classifier from the exact measured harness commit, requires exactly one base and candidate raw record for every one of 1,609 names, and independently checks every class, status, objective, bound, node count, gap and rounded wall time against `instances.csv`. Class totals and gain/loss names match `summary.json`. Every parsed reused base object equals the corresponding initial-run and baseline-control base object; every base CSV field equals the original self-comparison. The audit output and input hashes are in `decision-final-audit.json`.

| Class | Reused base | Final Q03 |
| --- | ---: | ---: |
| Solved | 796 | 795 |
| Limit | 801 | 802 |
| Wrong | 5 | 5 |
| Error | 7 | 7 |

All twelve inherited wrong/error rows retain the same semantic CSV fields `(class,status,objective,bound,nodes)` across the original self-comparison, initial Q03 run, final run and baseline control. Their raw `(rc,killed,status,objective,bound,nodes)` fields also match between the initial, final and control runs. These are unchanged existing cases, not new errors or a new explanation of their historical correctness findings. The six hard-killed names are unchanged between final arms. No instance exceeds both twice its base time and five additional seconds, using either actual raw wall times or actual rounded CSV times across every class.

## Measured benefit and retained loss

These protocol shifted means use shift 1 second, CSV-rounded finished times and 60 seconds for every unfinished, wrong or error result. They are distinct from the raw-time values in `summary.json`.

| View | Base / final solved | SGM seconds, base / final | Ratio |
| --- | ---: | ---: | ---: |
| Full, 1,609 | 796 / 795 | 13.403075313482 / 13.352237992245 | 0.996207040545 |
| Common solved, 795 | 795 / 795 | 2.285487997031 / 2.262051482658 | 0.989745509754 |
| Declared 15 cases | 15 / 15 | 0.771646541546 / 0.041110124183 | 0.053275848422 |

The cohort's original self-comparison ratio is 1.001267076808. Every cohort candidate rounded time and semantic result field equals the initial run. Eleven final cohort cases have zero nodes; nine move from positive baseline nodes to zero and two were already zero. In particular, `nvs23` changes from 6.22 seconds and 343 nodes to 0.06 seconds and zero nodes, and `nvs24` from 13.34 seconds and 986 nodes to 0.06 seconds and zero nodes. Both retain their optimum values. These are substantial timing gains on already solved instances, not additional solved cases. Local activation evidence and the exact mechanism are documented separately; a terminal zero-node record alone is not a server activation trace.

The raw focus observations are:

| Instance | Base → final class | Raw wall seconds, base → final | Solver seconds, base → final | Nodes, base → final | Final bound |
| --- | --- | ---: | ---: | ---: | ---: |
| `crudeoil_lee2_09` | solved → limit | 59.874130244 → 60.061344862 | 59.79 → 60.00 | 204 → 131 | 102.800238963156 |
| `crudeoil_lee3_05` | solved → solved | 59.774874570 → 59.630854729 | 59.69 → 59.56 | 413 → 413 | 85.4489133394566 |
| `p_ball_30b_5p_3d_m` | limit → limit | 60.043149296 → 60.054733554 | 60.00 → 60.00 | 11,124 → 11,319 | 0 |

All six raw records have return code zero and `killed=false`; their base/candidate raw line anchors are respectively 228/1854, 711/2334 and 200/1819. No point vectors are retained, so this audit does not independently check their vector feasibility.

Both crude-oil problems maximize. Their unchanged incumbents are 101.174566259022 and 85.4489133394566. The remaining loss leaves a valid-direction open upper bound and gap 0.0158139000505. It concerns proof completion, not a worse reported incumbent. Its node count falls by 73 (35.78%); total LP/NLP effort per node is unavailable. The 0.187215-second wall difference does not justify describing identical search delayed by a small constant. The stored finish is after 55 seconds, so this is borderline under the fixed rule. Packing retains incumbent 8.218287544216 and bound zero in both final arms.

Initial b670 instead limited crudeoil3 at 202 nodes with upper bound 85.9201176841668 and solved packing at 11,498 nodes. Those earlier observations remain in the initial table. The final policy changes raw replay and ordinary-copy eligibility together; the runs are neither identical-treatment replicates nor isolated tests of either change. Their class differences establish no causal recovery or regression from the qualification.

## Main and copied SCIP scope

`source-final-audit.md` independently checks the exact e765 producer and pinned SCIP lifecycle APIs. Under its reviewed static stock-handler contract, all three main inputs fail the permanent original-count gate before handler capture, LDL or search: crudeoil2 has 2,079 variables/4,827 rows, crudeoil3 1,280/2,786 and packing 195/249, versus Q03 caps of 11 original variables and 24 rows. Q03 supports both senses, so maximization is not its decisive refusal.

The final enabled callback also rejects its private copied-plugin marker or positive public sub-SCIP depth before source/proof work. Parameter copying cannot clear the private marker, which survives transformations until plugin destruction. This covers the reviewed copied-plugin and ordinary problem-copy routes, including independently registered plugins in a positive-depth copy.

The fresh LP-row neighborhood factory remains an explicit limitation: it can independently include default plugins, copy settings and create a depth-zero problem with `copied=false`. Its affine source cannot pass Q03's positive-definite quadratic contract and refuses at the first LDL pivot before sphere enumeration. Cheap capture/refusal may still occur. These guards do not establish global absence of optional work in arbitrary custom auxiliary factories, or zero registration, dispatch, layout or clock overhead.

Normal admitted round-zero attempts set `DIDNOTFIND` before source recognition, so a reached size, exact-search, live or raw-witness refusal consumes the default one counted attempt. Earlier disabled, copy/depth, later-round or strong-dual refusals return `DIDNOTRUN` and may be dispatched again without consuming it. The default `maxrounds=1` is not a promise of one dispatch over a whole solve or across independent lifecycles.

The final raw replay checks original and current expressions before fixing, including operands erased by exact simplification. The retained b670 sentinel probe demonstrated a native numerical-attainer qualification gap, not a wrong exact polynomial optimum or final solve status. The exact minimization kernel is byte-identical. The final run measures the combined qualified source; it supplies no new mathematical defect or reason for another revision or repeat.

## Baseline control and bounded judgment

Separate diagnostic `40555497107` executed the identical frozen baseline with empty options. It itself lost both crude-oil proofs and gained packing against the same stored base. Its crudeoil2 result has 145 nodes, unchanged incumbent and upper bound 102.647607564523; crudeoil3 has 225 nodes and upper bound 85.9201176841668; packing solves at 11,498 nodes. These are observed feature-free proof-work changes, stronger evidence than similar flips among several changed feature binaries.

Outside the fixed 15-case cohort, final Q03 classes differ from the control only on crudeoil3 (Q03 solved, control limited) and packing (Q03 limited, control solved), both near the cutoff. They remain descriptive context, not an adjusted feature score. Do not subtract the control's losses, replace reused baseline rows, divide ratios or refresh the original noise reference. The two independent methodology reviews—`baseline-diagnostic-methodology-independent.md` (SHA256 prefix `bcd46174`) and `baseline-diagnostic-decision-review.md` (`9e49a564`)—support this bounded control interpretation. Their existing feature recommendations do not automatically decide Q03.

The control demonstrates that the remaining crudeoil2 loss can occur without Q03. It does not identify a unique cause, establish random noise, estimate Q03's marginal cost or prove that Q03 contributed nothing. There is one fresh negative control, not a contemporaneous randomized comparison or an updated variation distribution. Retained successful records contain no complete presolver/copy/node/LP/NLP histories that would resolve the causal split.

I consider the evidence sufficient for root to make an explicit ON judgment: accept this documented borderline risk and unresolved possible integration cost in exchange for the large, repeated cohort timing improvement. The raw numerical default remains OFF because full solved count falls by one, despite the cohort ratio. The report must state that departure and its reason. No further source policy or experiment is justified by this bounded audit. The code remains off by default and the PR remains unmerged unless separately authorized; the user forbids merging.

This audit wrote only its own evidence script, output, source note, investigation and receipt. It performed no build, test, solver/timing/server run, feature edit, shared-report edit or remote action. The shared report editor owns final incorporation and root owns the decision.
