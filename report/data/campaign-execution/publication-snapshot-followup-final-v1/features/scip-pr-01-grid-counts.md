This adds an exact presolver for complete ordered-grid assignment cliques. It replaces their combinatorial search with exact convex count allocation, constructs an attaining original-model assignment, verifies it against the original and live models, and fixes **one global optimum**. It does not prove that every selected bit is forced in all optima or require a unique optimum.

The current corrected-source recommendation is **ON**, agreeing with the numerical default. Four clear new finishes occur on `graphpart_clique-40` through `graphpart_clique-70`, all inside the unchanged six-instance cohort. All six cohort candidates finish at zero nodes. Full finishes increase 798 → 802 and cohort finishes 2 → 6, with no lost or borderline completion change. The gains and large reductions on already solved targets support ON while retaining the actual watchdog cost, adverse limited-solve quality cases and inherited diagnostic qualifications below. This is a recommendation only: the parameter remains `FALSE` by default, and the PR stays open and unmerged.

Current candidate: `0864c85f396ca42fe2b18ee7e169f6e145972d1f`, branch `feat/grid-counts`. Current baseline: `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf`. The PR targets `baseline/corrected-20261028` at that exact base, keeping core repairs outside the feature diff. The sole candidate option is `presolving/gridcounts/enabled=TRUE`; BASE options are empty.

For a group selecting `k` distinct integer-grid positions, total pair distance is at least `(k^3-k)/6`, attained on consecutive positions. The group cost is `C_g(k)=c_g*k+a_g*(k^3-k)/6+b_g*k*(k-1)/2`. Disjoint consecutive blocks attain all group lower bounds simultaneously. With `a_g,b_g>=0`, the next marginal `c_g+a_g*k*(k+1)/2+b_g*k` is nondecreasing, so repeatedly selecting the smallest next marginal gives an exact count allocation. Signed unary costs, zero slopes, ties and two-position models are supported. Replaying the attained cost then justifies choosing and fixing that complete optimal assignment, not a universal assignment-bit implication.

The whole-model source contract requires minimization, explicit binary/integer `[0,1]` assignment variables, disjoint complete unweighted one-hot rows and one free objective epigraph. Positive pair weights must match one verified common ordered grid, with uniform group unary costs. Coefficients and proof arithmetic are exact bounded integers. Every expression operand is inspected, including under zero multipliers or powers; unsupported or domain-sensitive syntax refuses. Before fixing, the presolver replays the original polynomial, checks exact count-bound equality, binds original source to mapped current rows/expressions/objective/domains and checks original/live SCIP feasibility. Active pricing/Benders, disabled or deleted rows, retained fixed/aggregated extra owners, native cliques, implications, variable-bound stores and holes cause refusal. Ordinary `SCIPcheckSol` alone is not claimed to cover those stores. Limits are 512 original variables, 128 assignment rows, 16 groups, expression depth 64, 200,000 visits per expression pass and integer intermediates within `2^40`. Selected checks provide no comprehensive callback-coverage or model-changing-callback guarantee.

The reviewed main-instance policy uses a private target-owned copied marker and positive public sub-SCIP depth. Either rejects enabled execution before recognition or dynamic buffer allocation; copying parameters cannot clear the nonparameter marker. Three documented routes are tested: ordinary `SCIPcopyOrig`, plugin/parameter copying followed by a fresh depth-zero problem, and independently loaded plugins followed by problem copying at depth one. Enabled copies withhold grid fixes and solution publication; the main control fixes eleven variables to objective three at zero nodes. This does not identify arbitrary external provenance: a manually reconstructed depth-zero problem with independent plugins remains ordinary main-model admission. There is no name filter or new provenance option. The disabled path returns after reading the switch. These guards do not measure every registration, dispatch or copied-work cost and give no exemption from full-run results.

Current qualification belongs to exact 0864/AB5 Release and Debug binaries, logs and GitHash metadata. Each mode passed 15 groups: 14 committed feature groups and one focused domain-marker case. All six clique targets per mode finished at zero nodes with objective equal to bound at 147, 495, 1183, 2312, 3990 and 6348. Across both modes, 12 enabled and 40 OFF records form ten four-run OFF comparisons on `nvs01`, `nvs02`, `nvs03`, `nvs04` and `graphpart_clique-20`. The 52 native records include 28 optimal results and 24 normal node-one limits; rejected initial candidates remain recorded, and limited values are not optimum proofs. ON settings used node limit 100, while OFF settings used one. OFF quartets matched status, primal/dual bounds, nodes, every printed integer column of nine LP rows and first/final root-LP summaries. The focused LOG−LOG cancellation case retains its partial domain and is refused, with a supported positive control accepted.

Both fresh independent whole-feature composition/runtime reviews, including GPT gpt-6.1-sol and the final independent receipt-v2, approve this exact candidate/base pair. Original mathematics and legal-fixture proofs carry through exact feature-patch identity with the preserved 820 package; current binaries and runs remain explicitly AB5, not relabeled old evidence. Same-mode corrected core objects were reused while feature units, registration and metadata were rebuilt. The 435-object inventory is neither a full-build claim per feature nor a claim that every object was reused unchanged. Selected native logs contain no final original-solution infeasibility warning, without establishing corpus-wide correctness or timing. Separate core qualification retains three numerical LP ERROR outcomes and one normal TIME/LIMIT; its 62-case batch is not 62 PASS. Public checked-flag/lifecycle API defects remain documented and unfixed, with no current campaign trigger established.

The original cohort remains `graphpart_clique-20`, `graphpart_clique-30`, `graphpart_clique-40`, `graphpart_clique-50`, `graphpart_clique-60` and `graphpart_clique-70`. The structural declaration is unchanged and includes possible refusals; it is not runtime activation telemetry or selected by timing. All 1,609 cases remain primary, including outside-cohort effects. The main/copy policy does not establish zero overhead, no copied work or a cost/correctness exemption.

The completed [corrected-source decision run 40806296755](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40806296755) used harness `255831890a6a446257916e8f9e2df039976a9456`, the full set, 60 seconds, 24 workers, automatic placement (`cpus:null`), 16,000 MB and no fresh BASE. Its actual cached BASE and current-source calibration come from accepted [AB5 self-comparison 40779254550](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40779254550), frozen at ledger row 44. All 1,609 BASE raw objects/lines and CSV/reference fields match that origin exactly. Freeze receipt `aefbdd9f…` and annotated tag object `b0175d15e49f19ee8fde6ecb7bcd66b28cd6edfb` bind AB5. Cached BASE copies count once. Automatic-placement metadata does not identify observed affinity, occupancy or isolation.

Official scores use rounded CSV wall times, a one-second shift and a 60-second charge for unfinished cases. Ratios are candidate/base after subtracting the shift from each geometric mean; precise-wall auxiliary arithmetic stays separate.

| Scope | Finishes, BASE → CAND | Shifted geometric means, seconds | Ratio | Common-finished ratio |
| --- | ---: | ---: | ---: | ---: |
| Full 1,609 | 798 → 802 | 13.039947504235 → 12.886508342153 | 0.988233145721 | 0.997272409852 over 798 |
| Original six | 2 → 6 | 24.216513081745 → 0.052949955501 | 0.002186522697 | 0.009065668461 over two |
| Outside the six | 796 → 796 | 13.009207581266 → 13.021222878225 | 1.000923599449 | 1.002530673276 over 796 |

The same six rows of current AB5 self407792 retain two finishes, cohort ratio `0.997361759166` and common-two ratio `0.990127310594`. These are the matching-cohort calibration, not full-self ratios. The separate full-self/common-798 ratios are `1.000224477363 / 1.000615502819`; no old-source noise or full-self substitution is used.

| Full-set class | BASE | CAND |
| --- | ---: | ---: |
| Solved | 798 | 802 |
| Unverified | 0 | 0 |
| Limited | 800 | 796 |
| Wrong by recorded reference checker | 4 | 4 |
| Error | 7 | 7 |

All cohort candidates have zero nodes and objective equal to bound. The last four rows are clear gains; the first two remain solved. No outside-cohort finish changes. Scalar results and saved activations are consistent with the intended reduction but are not complete per-instance presolver/copy traces or a new mathematical replay of every original assignment.

| Instance | CSV seconds, BASE → CAND | Nodes, BASE → CAND | Candidate objective = bound |
| --- | ---: | ---: | ---: |
| `graphpart_clique-20` | 0.87 → 0.03 | 111 → 0 | 147 |
| `graphpart_clique-30` | 8.93 → 0.03 | 384 → 0 | 495 |
| `graphpart_clique-40` | 60.09 → 0.03 | 636 → 0 | 1,183 |
| `graphpart_clique-50` | 60.10 → 0.06 | 456 → 0 | 2,312 |
| `graphpart_clique-60` | 60.14 → 0.06 | 162 → 0 | 3,990 |
| `graphpart_clique-70` | 60.09 → 0.11 | 160 → 0 | 6,348 |

There are no lost or borderline completion flips, new wrong/error names or changed inherited diagnostic signatures. Both arms retain four reference-classified wrong results and seven errors. All eleven nonclock tuples/error signatures and seven startup-warning frames were individually reconciled to accepted AB5 self407792; class equality is not a waiver:

| Inherited qualification | Cases and retained limits |
| --- | --- |
| Reference/tolerance discrepancies | `emfl050_5_5`: objective/bound 18.9135980590373 exceeds its saved primal threshold; `ex7_3_5`: 1.20596419925727 is below its saved dual threshold; `hybriddynamic_fixedcc` and `hybriddynamic_varcc`: 1.47352686807125 and 1.53587537971815 are below saved dual thresholds. Responsibility between references, tolerances and solutions remains unresolved. |
| Unsupported readers | `ann_compressor_tanh`, `ann_cumene_tanh`, `ann_fermentation_tanh`, `ann_peaks_tanh`: unsupported `tanh`; `fuzzy`: unsupported vararg expression. |
| Numerical LP errors | `batchs201210m`: unresolved LP 2021 at node 688, parsed primal/dual 2295891/2287345; `wastewater12m2`: unresolved LP 8016 at node 1616, parsed primal/dual 2354.342/693.0847. Both return 255. |
| Startup rejections | Seven literal frames: `saa_2`, `arki0018`, `acopf_case13659pegase_qcqp` in both arms, plus `acopf_caseactivsg70k_qcqp` in CAND. These are limited/killed-model startup rejections, not final feasible-point checks or infeasibility certificates. |

All 3,218 recorded classifications/scalars and retained native-parser data reconcile. Missing full logs, complete callback/copy traces and final original assignments prevent universal output/feasibility replay or a global absence-of-bugs claim. Numerical, reference and API qualifications remain attached to this bounded correctness assessment.

The sole actual wall increase above five seconds is a real process deterioration on `acopf_caseactivsg70k_qcqp`: normal limited BASE return at 68.298676395 seconds becomes watchdog-killed CAND at 120.225416143 seconds, an increase of **51.926739748 seconds**. BASE has parsed time-limit status and zero nodes; CAND has no parsed final status, objective, bound or nodes. Accepted same-source self407792 CAND already has that kill at 120.247884479 seconds. This context does not erase the paired cost, identify its cause or prove zero overhead or marginal feature cost. No pair meets both strict severe thresholds: this ratio is about 1.76029, below 2×.

Both arms also kill `acopf_case13659pegase_qcqp`, `arki0018`, `parabol_p`, `radar-3000-10-a-8_lat_7` and `saa_2`. Actual BASE therefore has five kills and CAND six, matching accepted self CAND. This remains a normal-return-to-kill change against the actual comparison BASE while not a new kill name against self. Copy/source restrictions and selected counters do not explain the cause or exempt the cost.

All 796 paired limits are retained, including 753 with known feasible references:

| Quantity | BASE | CAND |
| --- | ---: | ---: |
| With a parsed incumbent | 629 | 629 |
| Mean final gap | 0.646160417070 | 0.646060897834 |
| Mean primal gap | 0.326074530872 | 0.325995201210 |
| Mean dual gap | 0.509662483480 | 0.509594975179 |

All three aggregate means improve slightly. Incumbents improve on four cases and worsen on three; bounds strengthen on 56 and weaken on 67. The groups overlap on `autocorr_bern35-09` and `pb351555`, giving 68 adverse cases, all outside the original six and all retained. No incumbent or bound availability changes. Every paired row, objective sense, reference, finite/missing flag, gap, node and process remains in the full audit. Mean improvements do not erase the individual deficits:

| Worse incumbent, minimization | Objective, BASE → CAND | Lower bound, BASE → CAND |
| --- | ---: | ---: |
| `autocorr_bern35-09` | −4,856 → −4,828 | −15,004 → −15,288 |
| `pb351555` | 4,821,246 → 5,062,162 | 1080866.39619515 → 1071711.36052843 |
| `slay09h` | 126386.760507496 → 127038.223909841 | 104522.038426779 → 104522.038426779 |

All three retain finite incumbents; none is discarded because it lies outside the cohort. Finite zero, missing bounds and gap one remain distinct. Individual elapsed and quality causes are unknown from scalar records.

Historical a767 measurements [40526309748](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40526309748) and [40551787665](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40551787665), diagnostic [40555497107](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40555497107), old noise self40077599340 and old judgments remain **HISTORICAL**, unchanged and unrescored. They are not current BASE/noise or a bridge comparison. The intervening 820 feature package was never benchmarked; rejected 820 core comparison40742083242 is separate source history. Old-to-AB5 comparison40771432260 supplies transition provenance only. The current recommendation uses exact 0864/AB5 data and matching self407792 calibration.

The four clear target gains and large cohort reductions support ON despite adverse individual quality and the watchdog cost. No new implementation defect or supported substantial revision is exposed; no source variant, arithmetic/admission/main-copy policy change or additional experiment is requested. This establishes no unique timing cause, zero overhead, statistical independence, variability distribution, combined-feature speed or global solver correctness. The [campaign report PR](https://github.com/sergey-gusev94/minlp-bench/pull/1) retains current results and historical epochs. Keep the branch default `FALSE` and this PR open and unmerged.
