This adds an exact native presolver for Boolean polynomials whose wide interactions can be reduced by a small reflection group. It verifies that group, chooses a zero-coordinate section, solves the section by exact integer window dynamic programming and reconstructs an attaining original point before submitting an incumbent and whole carrier bound. It makes no individual binary fixing.

The current corrected-source recommendation is **ON**, agreeing with the numerical default. Five clear new finishes all lie inside the original six-instance cohort, and all six cohort candidates finish with zero nodes and equal objective/bound. Full finishes increase 798 → 803 and cohort finishes 1 → 6, without a lost or borderline completion change. These gains support ON while retaining the slightly slower full common-finished timing, mixed limited-solve quality changes, actual watchdog cost and inherited diagnostic qualifications below. This is a recommendation only: the parameter stays `FALSE` by default, and the PR remains open and unmerged.

Current candidate: `fc8cc5ddb83f7badba4db4919b558c117daddb2a`, branch `feat/reflection-rescue`. Current baseline: `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf`. The PR targets `baseline/corrected-20261028` at that exact base, keeping core repairs outside the feature diff. The sole candidate option is `presolving/reflectionrescue/enabled=TRUE`; BASE options are empty.

The source contract admits 25–36 full binary coordinates, one free original continuous variable carrying the sole unit objective coefficient and one unchanged static checked/enforced nonlinear ranged row. Original/current variables, domains, objective and row sides must agree; original coordinates map directly and distinctly to loose transformed coordinates, and current rows must be active and enabled. The integer Boolean polynomial has degree at most four and natural reach greater than 16. Its exact reflection group must have dimension one through three and allow a coordinate section of reach at most 24. Hidden owners or restrictions are refused, including retained fixed/aggregated variables, cliques, implications, variable bounds, holes, counting, unsupported handler/event stores, pricing/Benders and reoptimization. All expression children are audited before cancellation or zero operations; Boolean idempotence applies only to verified binary coordinates.

The Walsh expansion is unique. A bit translation preserves the objective exactly when it is orthogonal, over the two-element field, to every nonzero Walsh support. Gaussian elimination computes this full reflection nullspace, and each basis vector is checked against every support. Full-rank pivot coordinates give exactly one zero-pivot representative per cube orbit, preserving all objective values needed for optimization. The implementation checks allowed pivot tuples, up to 8,192 proposals, choosing minimum reduced reach, term count and then pivot tuple. A complete window DP charges each monomial at its largest coordinate, uses exact subset-zeta cost tables and retains the minimum for every suffix state. Packed traceback reconstructs the binary witness and zero pivots lift it to the original cube.

The finite row side implies a bound on the objective carrier. Its original freedom permits attainment, subject also to the current carrier box. Exact polynomial replay must equal the DP optimum, original/current SCIP checks must accept the full point, and source and hidden stores are recaptured around point checks and incumbent submission before tightening the whole bound. There is no partial lower-bound publication. Source coefficient mass is below `2^30`, dense arithmetic is exact in signed 32-bit integers with 64-bit Walsh normalization, and parsing uses checked 64-bit arithmetic below `2^50`. Caps include 20,000 terms, three million extraction operations, depth 128, fanout 20,000, 400,000 cached records, 150 million proposal units and two billion dense-work units. The 160 MiB limit bounds dense-array payload, not process RSS. Stop checks and an eight-second optional deadline are cooperative, not preemptive within one bounded transform block. Incomplete work publishes no partial/stale bound; a validated incumbent may remain after later cancellation. Refusal is not infeasibility. With the switch disabled, the callback returns after reading it.

Reflection has **no universal copied-instance exclusion**. Copied/internal activity is unmeasured; Boolean/grid main-instance policies are not imported into this feature or used to excuse any measured full-run effect.

Current local qualification uses exact fc8/AB5 Release and Debug binaries, logs and GitHash metadata. Each mode passed nine groups: five feature, three exact-core and one focused domain-marker case. Release enabled `reflection-cycle-25`, `autocorr_bern30-23` and `autocorr_bern35-26`, with objective equal to bound at −25, −30460 and −55288, all zero nodes. Debug enabled the first two only. Across both modes, five ON and 32 OFF records form eight four-run OFF comparisons on `reflection-cycle-25`, `nvs03`, `nvs06` and `autocorr_bern20-03`; all 37 selected runs are optimal. OFF quartets match status, primal/dual values, nodes, all printed integer columns of nine LP rows and root-LP iteration summaries. The focused LOG−LOG cancellation case retains its partial domain and is refused, with a supported positive control accepted.

Both fresh independent whole-feature composition/runtime reviews, including GPT gpt-6.1-sol, approve exact fc8 on AB5. The feature patch equals its preserved 820 package, carrying earlier mathematical/legal-fixture proofs through exact identity; this does not relabel old executions or a census as new AB5 evidence. Same-mode corrected core objects were reused while feature units, registration and metadata were rebuilt. The 435-object inventory is neither a full-build claim per feature nor a claim that every object was reused unchanged. The earlier optional dense Debug diagnostic remains historical 820 evidence: its decline and unknown cause were not rerun on AB5, and the two smaller current Debug activations do not prove dense-Debug activation. Selected native logs have no final original-solution infeasibility warning, without establishing global correctness. Separate core qualification retains three numerical LP ERROR outcomes and one normal TIME/LIMIT; its 62-case batch is not 62 PASS. Public checked-flag/lifecycle API defects remain documented and unfixed, with no current campaign trigger established.

The original six-name cohort remains `autocorr_bern25-19`, `autocorr_bern25-25`, `autocorr_bern30-23`, `autocorr_bern35-18`, `autocorr_bern35-26` and `sporttournament08`. The preserved pre-run source census screened all 1,609 headers, parsed 26 possibilities without reader errors and admitted these six before dense DP. It is not a new corrected-source census or runtime telemetry; point, source, resource and stop guards can still cause fallback. Selection used no timing or solved-status outcome. All 1,609 cases remain primary, including outside-cohort costs and copied/internal work.

The completed [corrected-source decision run 40801619924](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40801619924) used harness `255831890a6a446257916e8f9e2df039976a9456`, the full set, 60 seconds, 24 workers, automatic placement (`cpus:null`), 16,000 MB and no fresh BASE. Its actual cached BASE and current-source calibration come from accepted [AB5 self-comparison 40779254550](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40779254550), frozen at ledger row 44. All 1,609 BASE raw objects/lines and CSV/reference fields match that origin exactly. Freeze receipt `aefbdd9f…` and annotated tag object `b0175d15e49f19ee8fde6ecb7bcd66b28cd6edfb` bind AB5. Cached BASE copies count once. Automatic-placement metadata does not identify observed affinity, occupancy or isolation.

Official scores use rounded CSV wall times, a one-second shift and a 60-second charge for unfinished cases. Ratios are candidate/base after subtracting the shift from each geometric mean; precise-wall auxiliary arithmetic stays separate.

| Scope | Finishes, BASE → CAND | Shifted geometric means, seconds | Ratio | Common-finished ratio |
| --- | ---: | ---: | ---: | ---: |
| Full 1,609 | 798 → 803 | 13.039947504235 → 12.880260048073 | 0.987753980136 | 1.001023105131 over 798 |
| Original six | 1 → 6 | 31.160299047663 → 0.316500882052 | 0.010157183715 | 0.193548387097 over one |
| Outside the six | 797 → 797 | 12.996459132800 → 13.003177218011 | 1.000516916580 | 1.001412972868 over 797 |

The full common-finished ratio is slightly slower. The cohort common ratio describes only `sporttournament08`, falling from 0.31 to 0.06 CSV seconds; it is one-row context, not a broad independent estimate. The same six AB5 self407792 rows retain one finish and both cohort ratios equal 1.0. Full-self ratio `1.000224477363` and common-798 ratio `1.000615502819` are separate, not substitutes for the matching six-row calibration. No old-source noise is used.

| Full-set class | BASE | CAND |
| --- | ---: | ---: |
| Solved | 798 | 803 |
| Unverified | 0 | 0 |
| Limited | 800 | 795 |
| Wrong by recorded reference checker | 4 | 4 |
| Error | 7 | 7 |

All cohort candidates have zero nodes and objective equal to bound. The first five rows are clear gains; the last remains solved. No outside-cohort finish changes. Saved dual references may be weaker than the reported attained bound; reference acceptance does not replace a new per-instance mathematical proof.

| Instance | CSV seconds, BASE → CAND | Nodes, BASE → CAND | Candidate objective = bound |
| --- | ---: | ---: | ---: |
| `autocorr_bern25-19` | 60.09 → 0.16 | 78 → 0 | −14,644 |
| `autocorr_bern25-25` | 60.11 → 0.21 | 21 → 0 | −10,664 |
| `autocorr_bern30-23` | 60.14 → 0.31 | 5 → 0 | −30,460 |
| `autocorr_bern35-18` | 60.09 → 0.26 | 6 → 0 | −31,168 |
| `autocorr_bern35-26` | 60.15 → 1.12 | 1 → 0 | −55,288 |
| `sporttournament08` | 0.31 → 0.06 | 1 → 0 | 24 |

There are no lost or borderline completion flips, new wrong/error names or changed inherited diagnostic signatures. Both arms retain four reference-classified wrong results and seven errors. All 11 nonclock tuples/error signatures and seven startup-warning frames were individually reconciled to accepted AB5 self407792; class equality alone is not a waiver:

| Inherited qualification | Cases and retained limits |
| --- | --- |
| Reference/tolerance discrepancies | `emfl050_5_5`: reported objective/bound 18.9135980590373 exceeds its saved primal threshold; `ex7_3_5`: 1.20596419925727 is below its saved dual threshold; `hybriddynamic_fixedcc` and `hybriddynamic_varcc`: 1.47352686807125 and 1.53587537971815 are below saved dual thresholds. Responsibility between references, tolerances and solutions remains unresolved. |
| Unsupported readers | `ann_compressor_tanh`, `ann_cumene_tanh`, `ann_fermentation_tanh`, `ann_peaks_tanh`: unsupported `tanh`; `fuzzy`: unsupported vararg expression. |
| Numerical LP errors | `batchs201210m`: unresolved LP 2021 at node 688, parsed primal/dual 2295891/2287345; `wastewater12m2`: unresolved LP 8016 at node 1616, parsed primal/dual 2354.342/693.0847. Both return 255. |
| Startup rejections | Seven literal frames: `saa_2`, `arki0018`, `acopf_case13659pegase_qcqp` in both arms, plus `acopf_caseactivsg70k_qcqp` in CAND. These are limited/killed-model startup rejections, not final feasible-point checks or infeasibility certificates. |

All 3,218 recorded classifications/scalars and the retained native-parser data reconcile. Missing full logs, complete callback/copy traces and final original assignments prevent universal output/feasibility replay or a global absence-of-bugs claim. The earlier numerical, reference and API qualifications remain attached to this bounded correctness assessment.

The sole actual wall increase above five seconds is a real process deterioration on `acopf_caseactivsg70k_qcqp`: normal limited BASE return at 68.298676395 seconds becomes watchdog-killed CAND at 120.238657064 seconds, an increase of **51.939980669 seconds**. BASE has parsed time-limit status and zero nodes; CAND has no parsed final status, objective, bound or nodes. Its retained output reaches symmetry processing. Accepted same-source self407792 CAND already has that kill at 120.247884479 seconds, but the context neither erases this cost nor identifies its cause, zero overhead or marginal reflection cost. No pair meets both strict severe thresholds: this ratio is about 1.76048, below 2×.

Both arms also kill `acopf_case13659pegase_qcqp`, `arki0018`, `parabol_p`, `radar-3000-10-a-8_lat_7` and `saa_2`. Actual BASE therefore has five kills and CAND six, matching accepted self CAND. This remains a normal-return-to-kill change against the actual comparison BASE while not a new kill name against self. Copy activity and individual timing causes remain unknown; no universal copy exclusion or blanket noise explanation is inferred.

All 795 paired limits are retained, including 752 with known feasible references:

| Quantity | BASE | CAND |
| --- | ---: | ---: |
| With a parsed incumbent | 628 | 629 |
| Mean final gap | 0.645325187597 | 0.644754071894 |
| Mean primal gap | 0.325139715702 | 0.324435600585 |
| Mean dual gap | 0.508677528843 | 0.508787391799 |

Final and primal means improve slightly; the dual mean worsens. Incumbents improve on five cases and worsen on two; bounds strengthen on 42 and weaken on 75. The worse-incumbent and weaker-bound groups overlap on `kall_circles_c6b`, giving 76 adverse cases, all outside the original cohort and all retained. Every paired row, objective sense, reference, finite/missing flag, gap, node and process remains in the full audit. Outside-cohort membership gives no exemption.

`kall_circles_c6b` has worse incumbent 1.97359951601616 → 2.15826014676347 and weaker lower bound 1.08724038277478 → 1.08169420769976, against saved primal/dual 1.973599702/1.973597167. `slay10h` has worse incumbent 150522.08409196 → 153806.653949535 against reference 129579.8838, with unchanged bound. On the positive side, `topopt-zhou-rozvany_75` gains parsed incumbent 222.33083955464 while keeping lower bound 119.709023026788, against saved primal/dual 124.1263641/121.6745373. This explains 628 → 629 incumbents. No incumbent or finite bound disappears, and no bound availability changes. These positive observations and mean improvements do not erase any adverse row.

Historical a767 measurement [40548556025](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40548556025), diagnostic [40555497107](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40555497107), noise self40077599340 and old ON judgment remain **HISTORICAL**, unchanged and unrescored. They are not current BASE/noise or a bridge comparison. The intervening 820 feature package was never benchmarked; rejected 820 core comparison40742083242 is separate source history. Old-to-AB5 comparison40771432260 supplies transition provenance only. The current recommendation uses exact fc8/AB5 results and the matching self407792 calibration.

The five clear target gains support ON despite mixed limited-solve quality, full-common slowdown, copied-activity uncertainty and the recorded watchdog cost. No new implementation defect or supported substantial revision is exposed; no source variant, copy-policy change or additional experiment is requested. This establishes no unique timing cause, zero overhead, statistical independence, variability distribution, combined-feature speed or global solver correctness. The [campaign report PR](https://github.com/sergey-gusev94/minlp-bench/pull/1) retains current results and historical epochs. Keep the branch default `FALSE` and this PR open and unmerged.
