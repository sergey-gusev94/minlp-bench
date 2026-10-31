This adds an exact presolver for Boolean polynomial objectives whose interactions fit a short ordered window. It solves a complement quotient by dynamic programming, submits a separately checked attaining point and tightens the continuous objective carrier's implied bound. It makes no individual Boolean fixing.

The current corrected-source recommendation is **ON**, agreeing with the numerical default. Against the corrected AB5 baseline, all 15 new finishes are clear, belong to the unchanged original 55-instance cohort and report zero candidate nodes. Full finishes increase 798 → 813, with no lost finish or borderline completion change. The substantial cohort gains support this recommendation despite the retained elapsed cost, adverse limited-solve quality changes and inherited diagnostic qualifications below. This is a recommendation only: the parameter remains `FALSE` by default, and the PR stays open and unmerged.

Current candidate: `b43cf2e1cf650ac5e81b76803c2dbfb9706415a6`, publication branch `feat/boolean-lowreach`. Current baseline: `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf`. The PR targets `baseline/corrected-20261028` at that exact base, keeping the core repairs outside the feature diff. The sole candidate option is `presolving/booleanlowreach/enabled=TRUE`; BASE options are empty.

With the option off, the callback returns before source recognition, allocation, random draws or model mutation. With it enabled, optimization runs only in a main instance under SCIP's ownership APIs: a private COPY marker or positive public sub-SCIP depth returns before recognition, allocation or publication. The marker is not a parameter, so copying the enabled setting cannot clear it. Independently loaded plugins also observe public copy depth. No instance-name filter is used. External manual clones using neither mechanism are outside this identification policy; the policy does not exempt any measured full-run cost. Registration is independent of PaPILO, and both CMake and Make include the plugin.

The admitted live model has one imposed nonlinear row `L <= p(x) + a*z <= U`, full-domain binaries and one continuous carrier `z` with the sole nonzero transformed objective coefficient `c`, where `a,c` are each exactly ±1. The row must be global, nonmodifiable, active, enabled, checked, enforced and nondeleted. The reader checks current variables, objective, expression, sides and bounds. Extra rows, active pricers/Benders, mismatched original/current variable counts, retained fixed or aggregated owners, native cliques, domain holes, implications and variable lower/upper bounds are conservatively refused, including metadata on the carrier. Unsupported children are inspected even under zero coefficients or powers. Supported syntax is finite integral constants, sums, products and integer powers zero through four; the continuous carrier never receives Boolean idempotence. The contract is one static mathematical problem with semantics-preserving presolve transformations; arbitrary model-changing publication callbacks are outside it.

Choosing `side=U` when `c*a<0` and `side=L` otherwise, the live row implies `c*z >= c*a*(side-p(x))`. Its exact minimum gives the carrier bound. Integer-scaled Walsh expansion must have no odd-cardinality terms. The quotient uses `y_i=x_i XOR x_(i+g)`, with `g=2` for separate even/odd-position symmetry and `g=1` otherwise. Exact local Walsh-Hadamard cost tables and sliding-window DP yield the minimum and traceback; zero final anchors reconstruct an attaining `x` without losing objective values. The original integer polynomial is replayed, the scaled value must divide exactly, carrier bounds must hold, and both `SCIPcheckSol` and `SCIPcheckSolOrig` must accept the point before submission. The bound derives from the imposed live row, independently of original-row syntax; the original checker validates the incumbent and supplies no bound authority. Cancellation is polled during recognition, DP and publication, including after solution submission and before tightening. SCIP owns objective offsets and conversion to the original sense.

Limits include 2–120 binaries, degree at most four, natural source reach at most 16, quotient width at most 15, source coefficient absolute sum below `2^46`, 30 million estimated DP operations and 8 MiB of DP arrays. Checked integer arithmetic and source depth, edge, expansion, cache and copied-term caps refuse before overflow or exhausted work. Refusal leaves the model unchanged.

Current qualification belongs to exact `b43cf2e1` on AB5, with its own Release/Debug binaries, logs and GitHash metadata. Each mode passed 17 groups: 12 integration, four exact-core and one focused domain-marker group. Three enabled targets per mode—`autocorr_bern20-05`, `autocorr_bern25-06`, `autocorr_bern30-08`—finished at zero nodes and zero LP iterations with objective equal to bound at −416, −960 and −2952. Across both modes, six enabled and 32 OFF records form eight four-run OFF comparisons on `nvs03`, `nvs06`, `autocorr_bern20-03` and `autocorr_bern25-06`. Status, primal/dual values, nodes, all nine LP-row integer columns and root-LP iteration summaries matched. Eight OFF records stopped honestly at node 50; their limited primal values are not optimum proofs. The focused LOG−LOG cancellation case retains its partial domain and is refused, with a supported positive control accepted.

Both fresh independent whole-feature composition/runtime reviews, including GPT gpt-6.1-sol, approve this exact candidate/base pair. The feature patch equals its preserved 820 package; earlier mathematical and legal-fixture proofs are retained through that identity, while current executions are labeled AB5. Same-mode corrected core objects were reused and feature units, registration and metadata rebuilt; the 435-object inventory is neither a full-build claim per feature nor a claim that all objects were reused unchanged. No old library was relabeled as AB5. Local checks establish no whole-corpus correctness or timing claim. The separate core qualification retains three numerical LP ERROR outcomes and one normal TIME/LIMIT; its 62-case batch is not called 62 PASS. Public checked-flag/lifecycle API defects remain documented and unfixed, with no current campaign trigger established. Selected feature tests do not clear these limits.

The original prospective cohort remains all 55 metadata matches: 44 `autocorr_bern`, six `hadamard` and five `sporttournament` models with 2–120 declared binaries and a sole explicit or reader-generated continuous objective epigraph. Coefficients, grammar, symmetry, reach, carrier bounds or budgets can still refuse a member. The list includes those refusals and is not selected by timing or activation. All 1,609 instances remain primary, including effects outside the cohort and any copied/internal work.

The completed [corrected-source decision run 40799722530](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40799722530) used harness `255831890a6a446257916e8f9e2df039976a9456`, full set, 60 seconds, 24 workers, automatic placement (`cpus:null`), 16,000 MB and no fresh BASE. Its actual cached BASE and current-source calibration are from the accepted [AB5 self-comparison 40779254550](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40779254550), frozen at ledger row 44. All 1,609 BASE raw objects/lines and CSV/reference fields match that origin exactly. The freeze receipt is `aefbdd9f…`; the annotated baseline tag object is `b0175d15e49f19ee8fde6ecb7bcd66b28cd6edfb`, peeled to AB5. Cached BASE copies count once. Automatic-placement metadata does not identify observed affinity, occupancy or isolation.

Official scores use rounded CSV wall times, a one-second shift and a 60-second charge for unfinished cases. Ratios are candidate/base after subtracting the shift from each geometric mean; precise-wall auxiliary arithmetic remains separate.

| Scope | Finishes, BASE → CAND | Shifted geometric means, seconds | Ratio | Common-finished ratio |
| --- | ---: | ---: | ---: | ---: |
| Full 1,609 | 798 → 813 | 13.039947504235 → 12.431011282317 | 0.953302248976 | 0.980214821971 over 798 |
| Original 55 | 14 → 29 | 26.909367569625 → 6.508920922288 | 0.241883087941 | 0.122401661959 over 14 |
| Outside the 55 | 784 → 784 | 12.702660559507 → 12.710283423412 | 1.000600099788 | 1.001613317299 over 784 |

| Full-set class | BASE | CAND |
| --- | ---: | ---: |
| Solved | 798 | 813 |
| Unverified | 0 | 0 |
| Limited | 800 | 785 |
| Wrong by recorded reference checker | 4 | 4 |
| Error | 7 | 7 |

The same 55 rows of current AB5 self407792 retain 14 → 14 finishes, cohort ratio `1.000747783699` and common-14 ratio `1.004387756476`. These are the matching-source cohort calibration, separate from full-self ratio `1.000224477363` and common-798 ratio `1.000615502819`. No old-source noise or full-self ratio is substituted for the cohort calibration.

All 15 gains below are clear reference-accepted finishes inside the original cohort, with candidate objective equal to bound and zero nodes. Candidate CSV times are 0.03–0.21 seconds; the scalar records are consistent with the qualified presolve mechanism but do not provide complete per-instance callback traces or final original assignments.

| Instance | CSV seconds, BASE → CAND | Nodes, BASE → CAND | Candidate objective = bound |
| --- | ---: | ---: | ---: |
| `autocorr_bern20-15` | 60.09 → 0.06 | 5,596 → 0 | −5,960 |
| `autocorr_bern25-13` | 60.09 → 0.06 | 1,087 → 0 | −8,148 |
| `autocorr_bern30-08` | 60.05 → 0.06 | 3,845 → 0 | −2,952 |
| `autocorr_bern30-15` | 60.09 → 0.11 | 58 → 0 | −15,744 |
| `autocorr_bern35-09` | 60.09 → 0.06 | 646 → 0 | −5,108 |
| `autocorr_bern40-05` | 60.05 → 0.03 | 16,563 → 0 | −936 |
| `autocorr_bern40-10` | 60.09 → 0.06 | 228 → 0 | −8,248 |
| `autocorr_bern45-05` | 60.09 → 0.03 | 13,331 → 0 | −1,068 |
| `autocorr_bern45-11` | 60.09 → 0.11 | 52 → 0 | −12,748 |
| `autocorr_bern50-06` | 60.04 → 0.06 | 1,014 → 0 | −2,160 |
| `autocorr_bern50-13` | 60.09 → 0.11 | 6 → 0 | −23,792 |
| `autocorr_bern55-06` | 60.05 → 0.06 | 794 → 0 | −2,400 |
| `autocorr_bern55-14` | 60.10 → 0.16 | 4 → 0 | −33,272 |
| `autocorr_bern60-08` | 60.09 → 0.06 | 183 → 0 | −6,792 |
| `autocorr_bern60-15` | 60.14 → 0.21 | 2 → 0 | −45,232 |

There are no lost or borderline completion flips and no new wrong/error names or changed inherited diagnostic signatures. Both arms retain four reference-classified wrong results and seven errors; these are not waived by class equality. All 11 nonclock tuples/error signatures and seven retained startup-warning frames were individually reconciled to accepted AB5 self407792:

| Inherited qualification | Cases and retained limits |
| --- | --- |
| Reference/tolerance discrepancies | `emfl050_5_5`: reported objective/bound 18.9135980590373 exceeds the saved primal threshold; `ex7_3_5`: 1.20596419925727 is below the saved dual threshold; `hybriddynamic_fixedcc` and `hybriddynamic_varcc`: 1.47352686807125 and 1.53587537971815 are below their saved dual thresholds. Responsibility between reference, tolerance and solution remains unresolved. |
| Unsupported readers | `ann_compressor_tanh`, `ann_cumene_tanh`, `ann_fermentation_tanh`, `ann_peaks_tanh`: unsupported `tanh`; `fuzzy`: unsupported vararg expression. |
| Numerical LP errors | `batchs201210m`: unresolved LP 2021 at node 688, parsed primal/dual 2295891/2287345; `wastewater12m2`: unresolved LP 8016 at node 1616, parsed primal/dual 2354.342/693.0847. Both return 255. |
| Startup rejections | Seven literal initial-candidate rejection/violation frames: `saa_2`, `arki0018`, `acopf_case13659pegase_qcqp` in both arms, plus `acopf_caseactivsg70k_qcqp` in CAND. These are not final feasible-point checks or infeasibility certificates. |

All 3,218 recorded classifications/scalars and all 25 retained native output tails replay consistently with the recorded checker/parser. Missing ordinary full logs and final point vectors prevent universal output/feasibility replay or a global absence-of-bugs claim. Unresolved numerical, reference and API limits remain attached to this bounded correctness assessment.

The sole actual wall increase above five seconds is a real process deterioration on `acopf_caseactivsg70k_qcqp`: normal limited BASE return at 68.298676395 seconds becomes a watchdog-killed CAND at 120.249840430 seconds, an increase of **51.951164035 seconds**. BASE has parsed time-limit status and zero nodes; killed CAND has no parsed final status, point values or nodes. The last retained output reaches symmetry processing. Accepted same-source self407792 CAND already has this kill at 120.247884479 seconds. That context does not erase the paired cost, identify its cause or prove the feature's marginal cost. No pair meets both strict severe thresholds, because this ratio is about 1.76065, below 2×.

The other five killed names are `acopf_case13659pegase_qcqp`, `arki0018`, `parabol_p`, `radar-3000-10-a-8_lat_7` and `saa_2`. Actual BASE has five kills; CAND has six, matching the accepted self CAND set. This is therefore a new kill against this comparison's normally returning BASE, while not a new kill name against accepted self. Both distinctions remain explicit.

All 785 paired limits are retained, including 742 with known feasible references:

| Quantity | BASE | CAND |
| --- | ---: | ---: |
| With a parsed incumbent | 618 | 618 |
| Mean final gap | 0.646862005848 | 0.647002491227 |
| Mean primal gap | 0.329789437777 | 0.329811782575 |
| Mean dual gap | 0.508457416649 | 0.508632494024 |

All three aggregate means worsen slightly. Incumbents improve on two cases and worsen on one; bounds strengthen on 50 and weaken on 63. The worse incumbent and weaker bounds do not overlap, giving 64 adverse cases: two inside the cohort and 62 outside. No incumbent or bound availability changes occur. The full audit preserves every paired row, original sense, reference, gap, finite/missing flag, node and process field.

`slay10h` is the sole worse incumbent, 150522.08409196 → 153806.653949535 for a minimization model with saved reference 129579.8838; its bound remains 119090.305790266 and nodes remain 566. The two weaker cohort bounds are `autocorr_bern25-25`, −52156 → −53934.5000000005, and maximization model `hadamard_6`, upper bound 95.8839211330186 → 99.4166666666667. These deficits are retained despite the 15 gains. Neither outside-cohort membership nor the main-instance policy excuses any cost or quality change. Causes remain unknown from scalar artifacts.

Historical a767 measurements and recommendations remain separate: [40526279754](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40526279754), [40540761157](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40540761157), the old-source diagnostic [40555497107](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40555497107) and noise self40077599340 retain their original data and judgment history. They are **HISTORICAL**, not the current BASE, noise, a bridge comparison or rescored evidence. The intervening 820 feature package was never benchmarked; rejected 820 core-comparison run40742083242 is separate source history. Old-to-AB5 comparison40771432260 supplies source-transition provenance only. The current recommendation uses only exact b43/AB5 data and current self407792 calibration.

The reviewed implementation and theorem stay unchanged. Available evidence supports ON while accepting the recorded process and quality tradeoffs; it establishes no unique timing cause, runtime inactivity, zero overhead, statistical independence, variability distribution, combined-feature speed or global solver correctness. No source variant or additional experiment is requested. The [campaign report PR](https://github.com/sergey-gusev94/minlp-bench/pull/1) retains the current corrected-source result and all historical epochs. Keep the branch default `FALSE` and this PR open and unmerged.
