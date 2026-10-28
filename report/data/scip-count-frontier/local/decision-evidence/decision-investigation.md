# Native count-frontier run 40616153821: measurement investigation

This bounded read-only audit concerns exact candidate `cf98703939f5b3e284e123ffaeb7102f8f743319` against source baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. Run `40616153821` used `full`, 60 seconds, 16,000 MiB, **24 workers and automatic CPU placement (`cpus:null`)**, empty base options and only `presolving/countfrontier/enabled=TRUE` in the candidate. Measured harness: `255831890a6a446257916e8f9e2df039976a9456`. All 3,218 raw records have explicit `cpu:null`.

The actual comparison BASE comes from the **24-worker normal resource-band job `40616061160`**. Historical self-comparison `40077599340` used 48 workers with explicit CPUs and remains **historical noise context only**, not this run's comparison BASE or a matching-profile noise estimate. No new self-comparison, baseline freeze, source policy or repeat is inferred. Root owns independent metrics and the final judgment; this audit supplies no recommendation.

The original ten-case prospective cohort retains all its declared refusals. Metadata membership does not establish source admission, DP execution, witness publication or speed benefit. Existing whole-feature mathematics, source/numerical policy and qualification remain accepted; they are not reopened here. No solver, test, probe, build, source/shared-report edit, dispatch or remote action was performed. Only audit evidence files are written.

## Actual comparison-base identity and execution profile

The audit independently checks the current `run.json` against the preserved origin `40616061160` metadata. Solver, full set, source baseline SHA, empty base options, 60-second limit, 16,000 MiB, 24 workers, `cpus:null`, host, recipe `ec76801e5129`, one-second shift and measured harness all agree. The current cache timestamp `2026-10-27T22:52:58.493943` equals the origin job's finish. The origin has `base_reused_from:null`: its BASE was measured in that ordinary job, not in a new self-comparison.

Every one of the current **1,609 BASE JSON records** exactly equals the origin BASE record, including explicit null CPU, wall/process/scalar fields and any retained output. Every current base/reference CSV field also equals the origin CSV field for all names. Cached `base.build:null` records reuse, whereas the origin records its actual baseline build path; this expected metadata difference is not a different source/recipe. `decision-audit/crosschecks.json` binds the independent identity checks and origin artifacts. Root's separate `decision-comparison-base-identity.json` records the same conclusion.

Original preparation and additive scheduling snapshots are preserved unchanged under `future-p33-preparation/`. Historical 48-worker base differences are not treated as cache corruption or used as this run's armwise differences. No source tag or historical evidence is changed.

## All raw records and process outcomes

`decision-audit/audit.py 40616153821` reads all **3,218** JSONL records and requires exactly one BASE/candidate pair for each of **1,609** names. It imports an immutable copy of the **measured** harness after checking its bytes against commit `255831890a6a446257916e8f9e2df039976a9456`. Every classification, status, objective, bound, node count and rounded wall time agrees with `instances.csv`. Recomputed class totals, gain/loss names, hard-kill totals and all paired-limit quality fields agree with `summary.json`.

| Class | Actual 24-worker BASE | Candidate |
| --- | ---: | ---: |
| Solved | 806 | 806 |
| Unverified | 1 | 1 |
| Limited | 790 | 790 |
| Wrong | 5 | 5 |
| Error | 7 | 7 |

Both arms finish **807** cases when the unverified completion is included. There are **no completion gains or losses**, no new wrong/error classification and no strict primal/dual inversion in any raw result. `mpbp_06` is the one unverified case: both report optimality at objective/bound 337.15505313628 and 1,581 nodes, but no usable reference primal supports a verified-solved classification. Its raw wall times are 52.991733764997 and 52.779978508828 seconds. The unverified status is retained rather than silently promoted to solved.

The **26 process events** are exactly seven errors in each arm and six hard kills in each arm. Five reader failures per arm return code zero with no solver status and correctly classify error; the two numerical LP failures return code 255. Six hard kills per arm return code -9 and remain limits. There is no extra nonzero-return/no-status process outcome. Return code zero alone is not treated as successful solving.

The actual 24-worker hard-killed names are `acopf_case13659pegase_qcqp`, `acopf_caseactivsg70k_qcqp`, `arki0018`, `parabol_p`, `radar-3000-10-a-8_lat_7`, and `saa_2`. Their raw `(rc,killed,status,objective,bound,nodes)` tuples agree armwise. The same tuple agrees for all 12 wrong/error names below; all seven extracted reader/LP error diagnostic lists agree. These are actual current-arm checks, not copied historical 48-worker classifications. Timing-bearing progress tails need not be identical.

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

## Every uncapped wall-time increase above five seconds

No raw result in any class meets the protocol's **strict greater-than-two-times AND greater-than-five-seconds** slowdown rule. That does not erase smaller-ratio delays. Scanning every uncapped actual wall-time pair finds exactly **one** increase above five seconds:

| Instance | Actual BASE wall | Candidate wall | Increase | Ratio | Both statuses / nodes |
| --- | ---: | ---: | ---: | ---: | --- |
| `supplychainr1_053050` | 60.297273874050 s | 73.110009650001 s | 12.812735775951 s | 1.2124927870 | time limit / 1 |

Both arms retain incumbent **5298361.58299343** and bound **2475093.65643124**, return code zero and `killed:false`. Solver-reported time is **60.19 → 72.99 seconds**. The candidate exceeds the nominal 60-second solver budget by roughly 13 seconds; the actual wall increase is retained even though its ratio is below two and SGM charges unfinished runs the fixed 60 seconds. Identical final scalar/node tuples do not prove identical internal work or a cause for the overrun.

The preserved resource-band **candidate** in origin run `40616061160` also took **73.103970452900 seconds** on this name against the same 60.297273874050-second actual BASE, with the same one-node/incumbent/bound tuple. That is a different feature binary on the same execution profile. It is context for a recurring observation, not a controlled unchanged-baseline sample, a unique common-cause finding, random-noise proof or zero optional-cost argument. User-requested future baseline controls are outside this completed run and are not substituted for its records.

`decision-audit/adverse-wall-increases.json` retains every actual increase above five seconds and the precise cross-feature context. No uncapped time is replaced with its 60-second SGM charge in this investigation.

### Feature-specific source applicability to this adverse case

The companion `decision-audit/source-adverse.md` binds exact source and lifecycle anchors for this concrete observation. The callback requires **current variable count at most 65 AND current count equal to original count**. The pinned supply-chain NL declares **5,150 source variables**, and the reader adds every declared variable, so successful native reading has **at least 5,150 original variables**. Ordinary transformed presolve and restarts retain original inventory. Therefore the two count conditions cannot both hold in this main problem even if its current model shrinks. This is a conjunction in this feature's own source, not an original-cap rule borrowed from another feature. No original-row cap or exact native original count beyond the lower bound is asserted.

The enabled callback changes its result to `SCIP_DIDNOTFIND` before stop/shape guards, so an enabled refusal consumes the registered one counted call under the pinned driver. No STL extraction state, polynomial parsing, separator DP, attainer checking or carrier-bound/solution publication is reached after this impossible main shape. Initial enabled/shape/stop queries, registration, dispatch/clock, automatic storage and compiler/layout effects remain unquantified. No zero-overhead or global one-entry claim is made.

The feature has no private copied marker, public depth gate or explicit round gate. Copied plugins can inherit enabled TRUE, and a child's own original inventory may differ from its parent's. The parent count conjunction cannot be transferred to every copied solver. No child inventory/callback trace proves whether copied optional work ran. The source excludes main count-frontier mathematics/publication on this input while leaving copied work and whole-solve attribution unresolved. It does not identify the roughly 13-second overrun as random noise, a DP effect, a particular heuristic or a time-budget mechanism. No source/proof/policy change, new probe or rerun is proposed.

## All ten original prospective cohort rows

The original declaration selects pinned full instances with `2 <= nbinvars+nintvars <= 64`, `nsemi=0`, `ncontvars<=1`, `1<=ncons<=3`, and `nlincons>=1`. `decision-audit/metadata-cohort-check.json` independently reproduces exactly the original ten names. The broad definition deliberately retains integer non-bit domains, source/carrier/grammar/row/resource/separator refusals and reader-generated carrier variants. It is not narrowed after outcomes.

All ten have identical charged CSV times for the protocol comparison. Nine remain solved and `cardqp_iqp` remains limited:

| Instance | Both classes | Both CSV time (s) | BASE → candidate nodes | Both objectives | BASE → candidate bounds |
| --- | --- | ---: | --- | ---: | --- |
| `cardqp_iqp` | limit | 60.10 / 60.09* | 21156 → 21468 | 3779.1041301 | 2102.8242962475 → 2105.58597461062 |
| `nvs01` | solved | 0.11 | 15 → 15 | 12.4696688215682 | same |
| `nvs03` | solved | 0.03 | 1 → 1 | 16 | same |
| `nvs07` | solved | 0.03 | 1 → 1 | 3.999999999 | same |
| `nvs15` | solved | 0.06 | 1 → 1 | 1 | same |
| `st_miqp1` | solved | 0.03 | 0 → 0 | 281 | same |
| `st_miqp2` | solved | 0.03 | 1 → 1 | 2 | same |
| `st_miqp3` | solved | 0.03 | 1 → 1 | -6 | same |
| `st_test1` | solved | 0.03 | 0 → 0 | 0 | same |
| `st_test2` | solved | 0.03 | 0 → 0 | -9.25 | same |

*The limited row's actual rounded wall times differ by 0.01 seconds; its fixed 60-second SGM charge is identical. The nine finished rows' times and every finished objective/bound/node tuple are identical after CSV rounding. The table preserves this distinction rather than claiming all ten raw or rounded wall times match.*

`cardqp_iqp` has the same incumbent, a modestly stronger MIN lower bound and **312 more nodes**. Its raw times are **60.104945715051 → 60.088165394962 seconds**. Its best known feasible/dual reference is 3760.715066. The bound change does not establish native feature activation. Raw final records contain no feature admission/refusal/counter trace, and metadata membership is not activation evidence. Existing local constructed activations and a separate retained official census have their own scopes; neither is rerun or replaced by these outcomes.

The nine solved cases have raw times between about 0.0317 and 0.1143 seconds, with no completed-case node reduction. There is no new completion in this broad cohort and no measured cohort timing improvement in the charged CSV comparison. All ten and all refusals remain in the report.

## Paired-limit quality, including every adverse row

There are **790** cases limited in both arms; **749** have a finite reference feasible value. Each case's original sense/primal/dual, raw incumbent/bound and nodes, and minimization comparison signs are retained in `decision-audit/paired-limit-quality.csv` and `raw-audit.json`. **All 67 unique cases with a worse incumbent or bound** are additionally retained in `paired-limit-adverse.csv`; no adverse observation is dropped because the overall completion count is unchanged.

| Measure | Actual BASE | Candidate |
| --- | ---: | ---: |
| Cases with an incumbent | 626 | 626 |
| Mean final gap | 0.643761356185 | 0.643852840959 |
| Mean primal gap to reference | 0.330115360702 | 0.330002259697 |
| Mean dual gap to reference | 0.508337721685 | 0.508422553636 |

Incumbents improve on **4**, worsen on **3**, agree on **619**, and are absent in both on **164**. Bounds improve on **53**, worsen on **66**, agree on **612**, and are absent in both on **59**. There is no incumbent or bound present/missing transition in either direction. Mean final and dual-reference gaps worsen slightly; mean primal-reference gap improves slightly. The counts and every individual adverse row remain visible alongside the means.

All three worse incumbents are:

| Instance | Sense | BASE → candidate incumbent | Reference feasible value | BASE → candidate bound |
| --- | --- | --- | ---: | --- |
| `autocorr_bern35-09` | min | -4856 → -4828 | -5108 | -15004 → -15288 |
| `maxmin` | min | -0.366037405826547 → -0.358109080666833 | -0.3660960077 | -0.591274540086929 → -0.591783710488867 |
| `toroidal3g7_6666` | max | 32757994 → 32744732 | 33611981 | 35900439.7333333 → same |

The first two also have weaker bounds; the third has unchanged bound. The remaining weaker-bound names, exact values and references are all in the adverse CSV. No new direction/tolerance anomaly is introduced by these quality changes. The gap function is `abs(a-b)/max(abs(a),abs(b))`, zero within the harness tolerance and one for missing values or opposite signs. Primal/dual gaps compare with the best known feasible reference, not a proved optimum in every case. Comparisons normalize to minimization before judging direction. These are outcome observations, not a causal allocation to the optional DP.

## Provenance, historical reference and decision boundary

The actual BASE was measured in normal origin job `40616061160` under the same 24-worker automatic-placement profile and later reused exactly. The frontier candidate ran from `2026-10-28T00:27:45.524508` to `2026-10-28T01:05:31.634418` according to `run.json`. Same profile/source/host/recipe does not make them simultaneous measurements or identify the overrun's cause. The later first-control scheduling hold does not alter this already completed run's inputs or actual cache provenance.

Root's immutable pre-judgment metrics snapshot is `decision-root-metrics-prejudgment.json`, SHA-256 `66134197af6632cf11d79f45271bb32ec787be59371bac6d07f07bf483505ace`. Its full/common-finished charged-CSV ratios are **1.0001300136227238** and **1.0003497823762098**. The prospective ten-case charged ratio is **1.0**. All individual outcomes and the uncapped wall increase remain above, regardless of the fixed 60-second charge used for limited cases.

The old 48-worker, explicitly pinned self-comparison `40077599340` is retained **only as historical noise reference**, with a different worker/CPU profile. It is not a contemporaneous or matching-profile noise estimate for this automatic-24 run. Differences between this run's BASE CSV and that historical data do not signal cache corruption; exact actual-cache identity is independently established against `40616061160`. No new self-comparison or freeze is requested or performed, and no historical evidence is overwritten.

No recommendation is made here. Root owns the final judgment after considering no completion benefit, the refusal-inclusive ten-case outcome, every paired-limit adverse value, the retained uncapped supply-chain delay, source/copy limits and the fixed control policy. The feature remains off by default and the PR unmerged. `decision-investigation-receipt.json` binds the final note, immutable measured harness and root metrics, exact actual-base origin, all audit outputs and source-context receipt. The shared report editor owns incorporation.
