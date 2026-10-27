# Q03 native SCIP decision investigation

Measured candidate: `b67082bb0c61ccc71269f28c00b6e3eb228eb4c1`, run `40530506259`. The initial investigation read retained records and the exact source without solver edits or timing experiments. A separately requested bounded raw-expression witness probe is documented below. Root subsequently authorized a combined numerical-witness/deployment qualification; that later implementation work is separate from this initial-run audit. No baseline, decision, server run or remote state was changed by this investigation. Feature line references below mean the retained exact source in `raw-witness/measured-producer.cpp` (copied from git at b670), rather than the later edited branch.

The two crude-oil flips are borderline proof-completion losses at the 60-second cutoff with unchanged incumbents. The packing flip is a borderline proof-completion gain with the same incumbent. Q03 cannot apply its exact optimization/fixing to any of these three **main models**, because their immutable original dimensions exceed its cap. That does not prove absence of work in copied SCIP instances. The large node differences cannot honestly be described as an identical search shifted by a fraction of a second, and the artifact cannot attribute them to a particular feature or ordinary-solver mechanism.

## Record binding and independent checks

The copied report directory is `report/data/scip-integer-quadratic/40530506259`; the raw download is `campaign/downloads/40530506259/bench-40530506259`. `run.json` binds the candidate above, baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`, `presolving/integerquadratic/enabled=TRUE`, `full`, 60 seconds, 48 workers, and harness `e8843128c3c362e74ff9658ec190a2cfb4e2a9da`. Candidate measurements were made on 2026-10-27; baseline records were reused from the October 24 self-comparison `40077599340`. They are not simultaneously paired solves. The reuse key's matching host/build recipe does not measure between-day variation.

[decision-investigation/audit.py](decision-investigation/audit.py) independently reads all 3,218 raw records and reclassifies them with the classifier loaded from that exact harness commit. All classes and copied CSV values match. The four copied summary files are byte-identical to the download. Every reused base CSV field matches the self-comparison base. Its complete machine-readable output is [audit.json](decision-investigation/audit.json). It executes no solver.

The run retains the same five wrong and seven error classes as baseline/self-comparison, with identical class, status, objective, bound and nodes on all twelve names. This is unchanged baseline evidence, not a new explanation or dismissal of those existing correctness issues. No instance meets the combined greater-than-2-times and greater-than-5-seconds slowdown threshold.

| View | Base / candidate solved | Shifted geometric mean seconds, base / candidate | Candidate/base ratio |
| --- | ---: | ---: | ---: |
| Full, 1,609 instances | 796 / 795 | 13.4030753135 / 13.3299367045 | 0.9945431472 |
| Common solved, 794 instances | 794 / 794 | 2.2734375088 / 2.2398212834 | 0.9852134817 |
| Declared 15-instance subset | 15 / 15 | 0.7716465415 / 0.0411101242 | 0.0532758484 |

The 15-instance self-comparison ratio is 1.0012670768; full self-comparison is 0.9995080248. These are the protocol's shifted means using rounded CSV times, not ordinary unshifted speed ratios. Eleven subset candidates end with zero nodes; nine change from positive baseline nodes to zero, while two were already zero. Zero-node output alone is not a server activation trace. The strong subset result should be reported separately from the three off-subset borderline changes.

## Precise raw losses and gain

The CSV rounds wall times to 0.01 seconds. The table uses the retained raw JSON values. All six records have return code zero and `killed=false`.

| Instance | Base → Q03 class | Wall seconds, base → Q03 | Solver seconds, base → Q03 | Nodes, base → Q03 | Node change |
| --- | --- | ---: | ---: | ---: | ---: |
| `crudeoil_lee2_09` | solved → limit | 59.874130244 → 60.083930194 | 59.79 → 60.00 | 204 → 127 | −37.75% |
| `crudeoil_lee3_05` | solved → limit | 59.774874570 → 60.064737616 | 59.69 → 60.01 | 413 → 202 | −51.09% |
| `p_ball_30b_5p_3d_m` | limit → solved | 60.043149296 → 59.933296053 | 60.00 → 59.87 | 11,124 → 11,498 | +3.36% |

Raw anchors in `results.jsonl`: crudeoil2 base line 228 / candidate 1854, crudeoil3 711 / 2334, packing 200 / 1813. The wall differences are +0.209799950, +0.289863046 and −0.109853243 seconds. Both crude-oil base finishes and the packing candidate finish occur after 55 seconds; all three flips are borderline by the fixed protocol rule. Raw full totals retain one gain and two losses; they are not erased or presented as clear feature-specific effects.

| Instance | Sense | Unchanged incumbent | Q03 final bound | Q03 relative gap |
| --- | --- | ---: | ---: | ---: |
| `crudeoil_lee2_09` | max | 101.174566259022 | 102.800238963156 | 0.0158139000505 |
| `crudeoil_lee3_05` | max | 85.4489133394566 | 85.9201176841668 | 0.00548421437739 |
| `p_ball_30b_5p_3d_m` | min | 8.218287544216 | 8.218287544216 | 0 |

The crude-oil candidates retain valid-direction upper bounds but do not close them before the limit. The losses concern proof completion rather than worse feasible values. The packing candidate closes the previously zero lower bound, without finding a better point. The unchanged harness tolerances reproduce all six classes against the pinned references. Small reference crossings remain within those tolerances. No returned point vector is retained, so this audit does not independently recheck vector feasibility.

## Cross-run context without causal attribution

The Boolean (`40526279754`), grid (`40526309748`) and Q03 runs reuse exactly identical raw base records for these three names. They are different feature candidates, not replicates of one candidate binary.

| Instance | Boolean: wall / nodes / bound | Grid: wall / nodes / bound | Q03: wall / nodes / bound |
| --- | ---: | ---: | ---: |
| crudeoil2 | 60.071510976 / 115 / 102.800238963156 | 60.058190998 / 126 / 102.800238963156 | 60.083930194 / 127 / 102.800238963156 |
| crudeoil3 | 60.080295639 / 109 / 86.3133863636369 | 60.066420380 / 247 / 85.903516335253 | 60.064737616 / 202 / 85.9201176841668 |
| packing | 59.912982551 / 11,498 / 8.218287544216 | 59.918807644 / 11,498 / 8.218287544216 | 59.933296053 / 11,498 / 8.218287544216 |

The same class flips recur across all three candidates. Crudeoil2 has the same open bound and nearby candidate node counts. Crudeoil3 has materially different work and bounds across candidates. Packing reaches the same terminal node count and bound. These similarities are useful context but establish neither random noise, a shared cause, identical search, nor feature inactivity in copied instances.

The self-comparison already places all three near the cap: crudeoil2 59.87/59.98 seconds and 204 nodes in both arms; crudeoil3 59.77/59.73 and 413 in both; packing 60.04/60.07 and 11,124/11,119 nodes. The raw Q03 base/candidate worker CPUs are 34/29, 40/10 and 41/1 respectively. The host, core assignment and between-day conditions are recorded context, not measured explanations. The candidate artifact contains only final records and aggregate summaries: it lacks full SCIP logs, presolver/heuristic counts, copy dimensions, LP/NLP work and node histories. The causes of the material node reductions remain unresolved.

## Exact Q03 main-source and callback scope

This section concerns the measured Q03 source, rather than borrowing the distinct Boolean/grid guards. The complete independent source read is [source-decision-audit.md](source-decision-audit.md).

`source()` at `presol_integerquadratic.cpp:221–223` checks `SCIPgetNOrigVars`: it must be between 1 and 11, with at most 24 original constraints. This precedes handler scanning, variable/constraint capture, LDL factorization, sphere enumeration and live publication validation. The pinned NL headers and metadata give:

| Main source | Original variables | Original constraints | Decisive Q03 refusal |
| --- | ---: | ---: | --- |
| crudeoil2 | 2,079 | 4,827 | original variables >11; rows independently >24 |
| crudeoil3 | 1,280 | 2,786 | original variables >11; rows independently >24 |
| packing | 195 | 249 | original variables >11; rows independently >24 |

All three are therefore outside exact Q03 optimization in the main model. Unlike grid, Q03 supports either original objective sense, so maximization is not its decisive crude-oil exclusion. Ordinary shrinkage of transformed main arrays does not remove an original-count guard. The NL hashes and complete headers are recorded in `audit.json`.

The callback at lines 501–520 first reads the enabled setting and sets `DIDNOTRUN`. Its disabled, later-round and disallowed-strong-dual returns keep that result and do not consume a counted call. After those checks, line 508 sets `DIDNOTFIND` **before** calling `source()`. Thus an eligible round-zero size refusal consumes the registered one-call limit: `presol.c:439–441` checks `ncalls`, and lines 519–521 increment it for every result other than `DIDNOTRUN`. This is a real source-specific distinction from grid's uncounted early size refusal.

The correct bounded statement is conditional: after Q03 reaches this source attempt once, it cannot repeat that attempt within the same counted-call initialization. It is not correct to infer exactly one dispatch over a whole solve, to exclude repeated early `DIDNOTRUN` returns from the setting alone, or to exclude fresh copied-instance lifecycles. The artifact has no callback trace. Each copied presolver has its own limits/counters; initialization/reset behavior is part of the ordinary SCIP lifecycle.

## Copied-instance behavior and a scope option

The measured Q03 code has no `SCIPgetSubscipDepth` check or private copy marker. Its copy callback (`presol_integerquadratic.cpp:534–538`) includes a fresh presolver. Standard plugin copying followed by parameter copying can transfer `enabled=TRUE`; constructor default FALSE does not exclude child work. A child's own original source may be smaller or different than the main source. If it passes the same guards, source capture and the bounded exact search can run before live validation accepts or refuses publication. The work cap is 200,000 rational operations, and the sphere-enumeration node cap is 16,384 **per attempt**, not a whole-parent-solve budget across arbitrary copies.

Ordinary copied-source routes are not interchangeable. A compressed constraint-copy neighborhood may retain a small quadratic epigraph and use FAST presolving, so its possible Q03 attempt is not excluded by the main dimensions. A mixed sub-NLP fixes discrete transformed coordinates after copying; Q03 can still do source/enumeration work before the live-point checks. Unlike grid's exact bound-equality guard, Q03 permits narrowed boxes if its winner is inside them, so one cannot transfer grid's blanket publication refusal to this route. An all-continuous sub-NLP disables presolving. These are possible source paths, not observations that these runs exercised an eligible child.

There is a further limit on the name “main-only”: the LP-row LNS factory calls `SCIPincludeDefaultPlugins`, copies parameters, and creates a fresh problem rather than necessarily incrementing copied-instance depth through `SCIPcopyProb`. A depth check alone is not a universal auxiliary-instance detector. However, this factory's source objective/rows are affine. Q03's positive-definite quadratic LDL check then refuses before sphere enumeration; zero optional work is still not implied. The independent source note cites the specific API paths rather than treating all sub-SCIPs as equivalent.

## Bounded recommendation

The evidence supports the strong measured benefit on the declared 15-instance subset and excludes direct Q03 mathematics in these three main models. It does not demonstrate a causal performance defect in the copied path, or establish that dispatch overhead, copied enumeration, ordinary NLP budgets, compilation/layout or execution conditions caused the crude-oil losses. No equal-priority reorder bug or quantified copied cost is inferred.

A restriction of actual proof/search work to intended main instances is technically justified **as scope containment** before an ON decision if root wants to qualify only the directly exercised small-model use case. It is not a proven repair for these losses. Such a revision would need a precise contract for ordinary depth-tracked copies versus fresh auxiliary factories, the usual exact-source review and local checks, and measurement of the revised candidate under the protocol. It could discard useful unmeasured child reductions. The present run cannot be relabeled as a measurement of that narrower implementation.

My bounded recommendation is to keep the copied scope explicit in the current report and prefer a deliberately qualified main-proof scope over relying on an unmeasured copied-search benefit when choosing a future default. I do not recommend a broad heuristic rewrite, a speculative sorting fix, or erasing the observed class changes. If root judges the already measured candidate, its written reasoning must retain both borderline losses, the packing gain and the unresolved whole-solve attribution. Root decides whether that residual uncertainty warrants a scope revision before its final ON judgment. No ON/default/merge decision is made here.

## Additional raw-witness boundary probe

Root requested one bounded adaptation of the Resource-band zero-scaled-overflow example to the pinned Q03 source. It reproduces an acceptance difference on the small main model `x in [0,4]` integer, free objective carrier `e`, minimize `e`, with the nonlinear row `(x-2)^2-e+0*H<=0`. Here `H` is 30 nested SUM nodes, each multiplying its child by `2^40`, starting at 1. The exact value `2^1200` fits the 4,096-bit rational cap but its raw native evaluation is `SCIP_INVALID`.

The exact `source`, `minimize` and `validateLive` accept the attainer x=2/e=0 in 538 rational operations. Raw H, the original row and transformed live row all return the native invalid sentinel. An early legal presolver invokes the actual pinned publication callback before ordinary simplification; it returns SUCCESS and fixes x to 2. The same-grammar finite control uses factors `2^10`, giving `H=2^300`: its raw row is finite zero and publication succeeds. With the switch off, the actual callback returns DIDNOTRUN and performs no fixing.

All three complete ordinary solves report optimal objective/bound about -1e-9, within native tolerance of the mathematical optimum zero. Thus the probe establishes a missing **raw finite-expression attainer qualification at publication**, not a demonstrated wrong final optimum/status. Over exact real arithmetic, H is finite and `0*H=0`, so the exact polynomial theorem remains valid. The admitted model lies within the old declared rational source/bit scope; it is not excluded merely by the supported polynomial grammar. Ordinary simplification can erase the zero term before later solve evaluation. It would be misleading either to call the initial code mathematically wrong or to claim canonical exact validation already checked the raw native attainer.

The complete packet is [raw-witness/interpretation.md](raw-witness/interpretation.md), `observations.json`, exact retained `measured-producer.cpp`, `probe.cpp`, build/source/log hashes and ON/control/OFF logs. The observer directly invokes the callback; a later success message from the ordinary registered callback is observer bookkeeping, not evidence of repeated native dispatch under its normal call counter. The observation compares no timings and supplies no causal explanation of the three benchmark flips.

Root accepted this narrower scope finding and authorized one combined revision: callback-free replay of raw original/live witness expressions, including zero-erased operands and explicit numeric/work limits, plus a copied/depth scope gate before optional proof work. The exact LDL kernel is to remain unchanged. That revision requires its own fresh whole-code/math reviews, complete local checks and one combined-scope correction decision run after root approval. Initial run `40530506259` remains a USED initial measurement of b670; it is not relabeled as a wrong-code run, silently discarded, or treated as a measurement of the revised scope. A main-only gate alone would not address this depth-zero raw-expression example. Final ON/default judgment remains with root after the qualified candidate's evidence.
