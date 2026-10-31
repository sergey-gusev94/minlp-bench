This default-off exact presolver derives a lower bound from a signed literal-count row and a complete determinant or weighted permutation polynomial, then uses resource/parity matching to propose a point attaining that bound. It installs only a redundant objective-carrier bound and a checked solution. It makes no binary fixings and removes no source row.

The current corrected-AB5 recommendation is **OFF**, agreeing with the strict numerical default; **no override** is proposed. The nine declared cases show no completion gain, solved-case node reduction or aggregate timing improvement. Full finishes fall **798→796**, with timing ratio **1.014838987645328**; all four cohort limits have weaker proof bounds. Both actual outside borderline proof losses, two elapsed costs, 298 adverse quality cases and the current new watchdog risk remain visible. The exact method and local activations remain valid within their reviewed scope; the default stays `FALSE`, and PR #19 remains open and unmerged.

Uniform signed resource coefficients convert to literal coordinates y=x or 1-x and an integral count interval. The source has one unit-cost continuous carrier; its imposed affine occurrence supplies the normalized polynomial lower-bound inequality. Complete r! support and the coefficient pattern are verified after recovering the r-by-r grid. Orders are 4–6 and the authoritative upper count must satisfy K<=r+5.

With one supported matching moved to the diagonal, at most e=K-r off-diagonal edges remain. Deleting edges outside directed cycles preserves contributing permutations. The cyclic kernel has at most e<=5 vertices. Exhaustive finite kernel verification gives determinant bounds D=(1,1,1,2,2,3) and permanent bounds P=(1,1,2,2,4,4). Thus c+s*det(Y) is bounded below by c-|s|*D; for general supported coefficients, the constant plus the first min(P,number_negative) sorted negative coefficients is a valid lower bound. This relaxation need not be attainable.

Bounded seed construction, row/column permutations and subset DP track used columns, inversion parity and up to two cardinality resources. The full exact objective, every original/current row and every point domain are checked independently before publication. A failed attainer supplies no partial bound, fixing or infeasibility result. Native hidden-state inventories and fresh original/live ownership checks remain mandatory because SCIPcheckSol alone does not cover every native restriction. Publication uses the static native-model lifecycle; arbitrary semantic mutation from publication callbacks is outside that contract.

Scope is at most 16 source rows, exact binary domains plus the carrier, 4096 terms, depth 64, bounded 1024-bit rational arithmetic, integral objective coefficient absolute sum below 2^50 and metered matching work. Unsupported descendants are visited before zero simplification. Boost headers are optional: without support the registered switch remains off and explicit enabling is refused.

The current publication contract retains both **`SCIPcheckSol` and `SCIPcheckSolOrig` before publication**, followed by fresh original recapture and live rebind after those external calls. The carrier must round-trip exactly through binary64. Only after the full polynomial and complete original/current attainer checks pass does the producer install the **redundant carrier bound, then the checked solution**. It makes no binary fixings and removes no source row. A failed attainer or interrupted search grants no partial bound or infeasibility claim. Pinned stock handler semantics and the static native-model lifecycle remain required; arbitrary semantic mutation during completed publication APIs is outside that contract.

Qualified source baseline: `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf` (AB5). Qualified feature head: `8a6f171d5d9fd3671f4cf4ee4d5290156c98b32c` on local branch `epoch/ab5/matching-certificate`. The intended published feature ref is `feat/matching-certificate`; it is distinct from the local epoch branch. This PR targets `baseline/corrected-20261028` at exact AB5. The switch remains disabled by default; the unchanged candidate option is:

```text
presolving/matchingcert/enabled=TRUE
```

The prior 820 feature package at `4c87d32a3b04d4fb2bd99b06b576b7d7537022b3` was published and locally qualified but **never server-measured as a feature**. AB5 reuses the entire byte-identical feature patch, including its tests/build/registration changes, on the repaired core. No feature source or test change is part of this rebase. Fresh exact-head author qualification and two final independent whole-feature composition/runtime reviews now pass; the original mathematical proof is retained by complete patch identity, rather than counted as a new proof or rerun broad oracle.

The unchanged nine-row cohort is the pinned metadata superset with binary/integer count in {16,25,36}, at most one additional variable and at most 16 constraints. It contains five autocorr_bern25 models, `hadamard_4/5/6` and `hmittelman`. Count/carrier/reader/resource refusals remain included; the nine rows are not an activation list. The preserved declaration is `/home/sgusev/work/minlp-campaign/matching-certificate/scip/affected.txt` (SHA256 `6a715131383ce0311cfabf6287e1835250f13b9aece99969c5af4539fa45f0d8`).

**Fresh local AB5 qualification.** At the exact AB5 head, 28 committed groups pass in each of Release and Debug, including the existing kernel table and source/domain/ownership coverage. The fresh required native gate is **Release only**: ten local NL targets activate and attain the expected objective/bound values at zero nodes. Four OFF groups (`nvs03`, `nvs10`, `gear`, `hadamard_4`) each contain two AB5 baseline and two candidate observations with the feature disabled by default; status, objective, bound, nodes, all nine LP rows/every printed integer column and root LP summaries agree. The OFF commands omit the enable parameter; they do not explicitly set it to FALSE.

All four fresh `hadamard_4` OFF arms retain matching orbital-fixing symmetry warnings. These are distinct from original-best/original-problem feasibility warnings, which are absent from the reviewed native logs. Read-stage rejected stored candidates are retained separately. The optional Debug native clock.c assertion belongs to the earlier 820 qualification; it was not rerun or relabeled as current evidence. Fresh native logs do not by themselves trace retained-domain refusal; the separately bound owning recognizer tests establish that behavior.

The native settings and sidecars declare one LP/search/BLAS thread and nonbinding time caps; this is not an independent operating-system environment capture. No final original-best/original-problem feasibility warning appears in the reviewed native logs. Current qualification does not claim UBSan or complete native Debug parity beyond the modes stated above.

The author receipt is `/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-ab5/C/final-ab5/matching-certificate/qualification/qualification-receipt.json` (SHA256 `ac81cd2489ba80bf3a733e07057f40c092941146dcbbbdb50e222246d81c5067`). Both final reviews approve exact `8a6f171d5d9fd3671f4cf4ee4d5290156c98b32c` against AB5: GPT `gpt-6.1-sol` at `/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-review-sol-ab5/matching-certificate/receipt.json` (SHA256 `fd26b877f2691812ce46d7eedf957dcd5b5d8515ad3d530ffa016e2e454a9193`), and the independent receipt at `/home/sgusev/work/minlp-campaign/baseline-transition-20261028/review-independent/feature-rebase-ab5/matching-certificate/receipt.json` (SHA256 `010829b134cfbfcc039df725c8378d61266ba9675f3def340d42c0fbe1ce1268`). The final release index is `/home/sgusev/work/minlp-campaign/baseline-transition-20261028/rebase-plan-ab5/final-reviewed-local-release-index-ab5d7f0d.json` (SHA256 `2a5fde3c5380df6c8ae75ef84c7cf0a5c9d51936659ff0d4d37a1891e0bd885c`). These receipts bind actual source/object/dependency/binary identities, commands, input/settings/log hashes, mode limits and the original proof chain. Earlier 820 local outputs remain historical qualification evidence, not freshly executed AB5 observations.

The AB5 core retains three documented inherited numerical LP-error outcomes and one normal time limit in its separate diagnostic scope. Their numerical producer remains unresolved; these feature receipts do not claim an overall 62-case PASS, identical internal LP data, a repaired backend, global bug freedom or complete-corpus correctness. Public checked-flag and lock-lifecycle API defects remain documented and unfixed, with no current campaign trigger established. Existing legal fixture qualifications and limits for custom plugins remain part of the review scope. The core handoff is `/home/sgusev/work/minlp-campaign/baseline-transition-20261028/regression-407420/final-ab5d7f0d-core-handoff.json` (SHA256 `ed36728d219a79b21c00170c7ebe59df2b4a09208357707976a2c0e495a47971`).

## Current corrected-source measurement

The completed [current feature run 40823044067](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40823044067) compared exact `8a6f171d5d9fd3671f4cf4ee4d5290156c98b32c` with AB5 using only `presolving/matchingcert/enabled=TRUE`, empty BASE options, harness `255831890a6a446257916e8f9e2df039976a9456`, full 1,609, 60 seconds, 24 workers, automatic placement (`cpus:null`), 16,000 MB, recipe `ec76801e5129` and no fresh BASE. Automatic placement is a request, not observed affinity, occupancy or isolation.

All 1,609 BASE raw objects, original raw lines and 16,090 BASE/reference CSV fields match accepted [AB5 self-comparison 40779254550](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40779254550) own BASE exactly. Freeze `aefbdd9f…`, ledger row 44, acknowledgement `cf7d1adb…` and annotated baseline tag object `b0175d15e49f19ee8fde6ecb7bcd66b28cd6edfb` bind the current source, cache and noise. That self supplies the sole current comparison BASE and corresponding original-nine noise. The naive recorded BASE origin time `2026-10-28T20:51:00.895387` is not relabeled UTC. Old a767/820/48-worker scores, controls and OFF advice retain their historical roles.

Official shifted means use rounded CSV walls for solved/unverified cases and charge unfinished cases at 60 seconds. The one-second shift is subtracted from each geometric mean before ratios. Precise uncapped walls remain separate.

| Scope | Finishes, BASE → CAND | Shifted geometric means, seconds | Ratio | Common-finished ratio |
| --- | ---: | ---: | ---: | ---: |
| Full 1,609 | 798 → 796 | 13.039947504235 → 13.233447124146 | 1.014838987645 | 1.041134849528 over 796 |
| Original nine | 5 → 5 | 9.770543382894 → 9.852264202197 | 1.008363999432 | 1.021804280123 over 5 |

Full classes are **798→796 solved**, **800→802 limited**, zero unverified, four reference-classified wrong results and seven errors in both arms. There is no new completion. Actual finish net is −2; both flips are borderline, so clear net is zero. The unrounded full ratio **1.014838987645328 is strictly above 1.01**. Neither the full set nor the original nine supplies a 2% timing gain. Numerical default **OFF** is unchanged, with no rounding into a pass, threshold change or concentrated positive evidence supporting an override.

The original nine remain **five solved/four limited**. Cohort ratio **1.008363999431765** and common-five ratio **1.0218042801234295** compare with corresponding nine-case self **0.9963915686492768 / 0.9906338383993425**, and completed control1 **1.0060390840519462 / 1.015730181132265**. Separate full-self/common-798 ratios **1.0002244773630575 / 1.000615502819398** do not replace the nine-case calibration. The declaration is unchanged and retains refusals; it is not nine observed activations, a runtime count-cap proof or a new census. All 1,609 cases remain primary.

| Original target | Outcome in both arms | CSV seconds, BASE → CAND | Nodes, BASE → CAND | Incumbent, BASE → CAND | Bound, BASE → CAND |
| --- | --- | ---: | ---: | ---: | ---: |
| `autocorr_bern25-03` | solved | 0.03 → 0.03 | 1 → 1 | -92.0 → -92.0 | -92.0 → -92.0 |
| `autocorr_bern25-06` | solved | 35.11 → 36.47 | 16,929 → 16,929 | -960.0 → -960.0 | -960.0 → -960.0 |
| `autocorr_bern25-13` | limit | 60.09 → 60.1 | 1,087 → 828 | -8056.0 → -8056.0 | -14592.0 → -14893.3333333333 |
| `autocorr_bern25-19` | limit | 60.09 → 60.12 | 78 → 49 | -14304.0 → -14304.0 | -46234.0 → -47088.0 |
| `autocorr_bern25-25` | limit | 60.11 → 60.1 | 21 → 17 | -8836.0 → -8836.0 | -52156.0 → -53934.5000000005 |
| `hadamard_4` | solved | 0.16 → 0.16 | 15 → 15 | 3.0 → 3.0 | 3.0 → 3.0 |
| `hadamard_5` | solved | 2.17 → 2.27 | 875 → 875 | 5.0 → 5.0 | 5.0 → 5.0 |
| `hadamard_6` | limit | 60.05 → 60.06 | 221 → 200 | 4.0 → 4.0 | 95.8839211330186 → 105.824561403509 |
| `hmittelman` | solved | 0.03 → 0.03 | 1 → 1 | 13.0 → 13.0 | 13.0 → 13.0 |

The five solved cases retain objective, bound and node counts. `autocorr_bern25-06` takes **35.11→36.47 seconds** at 16,929 nodes, and `hadamard_5` takes **2.17→2.27 seconds** at 875 nodes. These are adverse timings, not a measured benefit. Their control1 times are 35.77 and 2.27 seconds with the same nodes; that does not identify marginal feature cost.

All four limited cohort cases keep their incumbents but have weaker bounds. `hadamard_6` is **maximization**: incumbent **4**, upper bound **95.8839211330186→105.824561403509**, saved primal **9** and saved dual **25**. Those references leave a gap; they are **not a known exact optimum**. The three limited minimization autocorrelation cases also retain their weaker lower bounds exactly as shown. Their saved primal/dual references are −8148/−8148.000008, −14644/−14644 and −10664/−10664, respectively. Cohort mean final gap **0.7318505049401114→0.7384221055860484** and dual-reference distance **0.7066370533384019→0.714787416294728** worsen; primal-reference distance stays **0.19037055612125356**.

Both actual proof losses lie outside the nine, with BASE proof walls above 55 seconds:

| Borderline proof loss | Precise wall seconds, BASE → CAND | Nodes, BASE → CAND | Unchanged incumbent | Candidate open bound |
| --- | ---: | ---: | ---: | ---: |
| `blend480`, maximization | 58.991453619907 → 60.063485500170 | 7,357 → 6,630 | 9.2266004024255 | upper 9.6885124549262 |
| `fo8`, minimization | 58.482892645057 → 60.050463292981 | 65,082 → 61,293 | 22.3818959431557 | lower 20.1267483591468 |

Both CAND processes return normally limited. These actual losses remain in the full counts and explanations. Current unchanged-AB5 control1 also loses both proof classes, with `blend480` at 6,766 nodes/upper 9.64136620021135 and `fo8` at 60,352 nodes/lower 19.8549499776868. Repeated classes provide bounded baseline-execution context, not identical progress, a unique cause, zero overhead, marginal-cost proof or an automatic waiver. Exact feature contribution and individual runtime causes remain unknown.

Completed [unchanged-AB5 control1 40817702688](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40817702688) is descriptive current temporal, target and loss context: full finishes **798→796**, full ratio **1.0137072547810155** and common-796 ratio **1.0379713986314822**. It replaces neither current noise nor metrics and automatically rescores no earlier result.

Shared cached BASE counts once. The self has two fresh arms, and control1 adds one fresh baseline CAND; this feature CAND is not a baseline replicate. No second-control result, statistical independence, confidence interval, variation distribution or source/hardware/load cause is used or assumed.

All 1,609 uncapped raw wall pairs remain checked without class or cohort exemption. None exceeds both 2× BASE and five added seconds. Both elapsed costs above five seconds are outside the nine:

| Instance | Actual wall seconds, BASE → CAND | Added seconds | Unchanged nodes |
| --- | ---: | ---: | ---: |
| `kriging_peaks-full050` | 44.829637683 → 51.088306739 | 6.258669056 | 3,661 |
| `truck` | 99.254649077 → 104.424896268 | 5.170247191 | 0 |

Kriging remains solved; truck remains limited with no objective or bound. These measured comparison costs are retained; their causes and marginal feature contributions remain unknown. A 60-second score charge does not erase actual overruns.

All **800 paired limits** and **757 finite saved references** remain. Incumbents stay **633→633**: none better, **32 worse**, 601 same and 167 missing. Bounds are **one better, 282 weaker**, 457 same and 60 missing. The **298-case adverse union**, after **16 overlaps**, contains **four inside and 294 outside** the nine. No incumbent appears or disappears, and no finite bound disappears.

| Full paired-limit mean | BASE | CAND |
| --- | ---: | ---: |
| Final gap | 0.646783187144 | 0.650427732586 |
| Primal-reference distance | 0.326066380144 | 0.328036057484 |
| Dual-reference distance | 0.510594467222 | 0.513422601362 |

All three full means worsen. The four inside adverse rows are the weaker limited cohort bounds above; their incumbents remain unchanged. The sole positive bound is outside `polygon100`, a minimization lower bound **−42.8970465295387→−42.8705848271764**, with unchanged incumbent **−0.751840293552297** and one node in both arms. Its final gap improves **0.982473378603476→0.9824625603643342** without source-cause or completion credit. Every adverse value, sense, saved reference, availability flag, process, raw line, wall, node and gap remains in the complete tables. Solved-to-limit deficits remain separate from paired-limit means.

`acopf_caseactivsg25k_qcqp` has a **genuinely NEW watchdog event**, absent from both accepted self kill sets. BASE returns normally limited after **118.159456667025 seconds**, solver time 115.31 and zero nodes, without objective/bound. CAND is killed after **120.129573873943 seconds** (return code −9), with no final tuple. The +1.970117207-second wall difference is below five seconds, but the new process/final-field risk remains real and unexplained. It is not inherited or waived by prior-feature/control kills or equal limited classes.

The saved violation **0.0361582299280353** belongs to an initial candidate rejected **before** presolving, followed by four fast rounds and symmetry start at **21.7 seconds**. It is not an accepted final incumbent or certificate. Initial mechanical screen **`dcabb36d…` stays UNRESOLVED**, unchanged. Separate own author disposition **`457244ac…`** and independent disposition **`c6720066…`**, followed by final raw DATA **`82f4589b…`**, independent raw DATA **`92c17079…`** and numerical DATA **`d0e7474d…`**, resolve saved consistency only. They do not overwrite the initial screen, identify the cause, waive risk or verify a final original point. Six other retained startup frames match literal self lines; missing normal full stdout prevents saying a newly retained warning never occurred earlier.

All 3,218 current saved checker/native-parser/reference/scalar/process records reconcile under the accepted recorded-DATA contract. The four reference-classified wrong results remain `emfl050_5_5`, `ex7_3_5`, `hybriddynamic_fixedcc` and `hybriddynamic_varcc`, with reference/tolerance/solution responsibility unresolved. The seven errors remain unsupported `tanh` readers in `ann_compressor_tanh`, `ann_cumene_tanh`, `ann_fermentation_tanh`, `ann_peaks_tanh`, unsupported vararg in `fuzzy`, and numerical LP errors in `batchs201210m` and `wastewater12m2`. Each keeps its accepted-self nonclock tuples and diagnostic signatures. No new recorded wrong/error/parser/provenance contradiction is established. Known reader, numerical-LP, reference/tolerance and public-API limits remain. DATA PASS is saved consistency, not global bug freedom, fresh final original-point replay or proof that the new watchdog is harmless.

The missing expected benefit has an essential source-domain obstacle. Original `hadamard_4/5/6` have a free carrier `z` and sole row `det(A)−z≥0`. Every Boolean matrix A extends feasibly with `z=det(A)`, so the projection is the **entire Boolean cube**. For any fixed literal orientation all r² literals can equal one, exceeding r+5; an all-ones matrix with z=0 is an explicit uncomplemented witness. An equivalent representation cannot manufacture the authoritative full-count premise. Adding the sparse cap would change the feasible domain. This is not a dense-determinant optimum proof, runtime census or official first-refusal trace. Constructed successful certificates include a genuine sparse count row and occupy a different domain. Lower-degree autocorrelation neighbors and unsupported high-degree `hmittelman` structure do not establish a safe missing-recognition fix.

The **767-line whole-source assessment and independent peer** found no demonstrated new bug or supported substantial revision. Original **17/26/37-variable** and **2..16-row** guards precede capture. Linear rows explicitly cap **4,096 entries** and charge arithmetic; another feature's unbounded-map shortcut is not imported. Shared **two-million charged operations**, checked **1,024-bit rationals**, degree 6, depth 64, polynomial/cache/expanded-node/state limits and cooperative stop polling every 1,024 steps, plus publication checks, cause safe refusal. They are not a hard total-wall bound for allocations, temporaries or external callbacks.

Own positive public subSCIP-depth and mode guards precede Work/Model construction. The copy callback registers a fresh plugin with **no private provenance marker**. Ordinary positive-depth copies are guarded; fresh enabled depth-zero factories are not universally identified. Registration, dispatch, setup, capture and refusal costs remain possible. No universal main-only, runtime inactivity or zero-overhead claim is made. Official first-refusal/activation, fresh-factory activity and exact broad timing, quality, process and marginal costs remain unestablished. No source/count-cap/seed/resource-order/copy/tolerance variant or extra experiment is supported or requested.

## Historical evidence only

**Historical a767 measurement and judgment.** The following evidence belongs to baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b` and old feature head `4e726d940cb81fa494a79b45b2be44faa890a079`. Its OFF recommendation remains historical. None of these old measurements supplies the current AB5 result or recommendation.

The historical recommendation was **OFF**, agreeing with the default. The [decision run 40601721396](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40601721396) measured exact `4e726d940cb81fa494a79b45b2be44faa890a079` on full/60-second/default 48-worker settings with `base=baseline`, `cand_opts=presolving/matchingcert/enabled=TRUE`, no base options and no `fresh_base`. Stored baseline 40077599340 was reused unchanged.

The nine metadata-declared cases show no speed or completion gain: five retain solved outcomes, objectives, bounds and nodes; four stay limited. Their SGM ratio 1.001072 versus frozen self-comparison 1.000083 does not improve. Full/common-finished ratios 1.000413/1.001116 are neutral/slightly slower. Full solved count falls 796→795 solely through this borderline proof loss:

| Instance | Baseline seconds / nodes | Candidate class / seconds / nodes |
| --- | ---: | --- |
| `crudeoil_lee2_09` | 59.87 / 204 | limit / 60.07 / 124 |

Lee2 keeps its incumbent 101.174566259022 but has 124 rather than 204 nodes and open maximization upper bound 102.800238963156. This is not an identical search shifted by only 0.198 seconds. The separate baseline control had 145 nodes and upper bound 102.647607564523; its different tuple is not substituted for this result. The cause remains unresolved, without blanket noise or unique feature-cause attribution.

Original main Lee2 has 2079 variables and is excluded before expression parsing; public positive-depth guards cover ordinary copies. Setup/refusal/compiler costs and fresh enabled depth-zero copies remain unmeasured, so no universal inactivity or zero-overhead claim follows.

All 3218 raw records reconcile, with unchanged inherited wrong/error/process/kill tuples and no strict actual-wall severe slowdown or inversion. Among 801 paired limits (759 with finite references), incumbent availability falls 635→632: six improve, four worsen, and reports on `nuclearvb`, `parabol5_2_4` and `telecomsp_njlata` disappear, with none newly appearing. Bounds are 67 stronger/90 weaker, covering 94 distinct adverse cases together with incumbent losses. Final/primal mean gaps worsen; all adverse outcomes remain visible.

Source inspection confirms a domain barrier: the sparse Hadamard proof needs an authoritative original linear full-count cap `K<=r+5`. Original dense Boolean determinant models project onto the full cube through a free carrier `z=det(A)` and do not entail such a complemented-literal cap. Equivalent representation cannot repair that mismatch. That a767 investigation established no simple significant safe fix, source variant or further experiment.

Root independently checked metadata, baseline identity and bound raw/source audits. The [campaign report](https://github.com/sergey-gusev94/minlp-bench/pull/1) retains the complete-proof method, all nine metadata rows, losses and quality/source limits. The method remains exact and in scope. Keep this PR open and **unmerged**, with its switch disabled by default; tags, caches and noise reference were unchanged by that historical decision. Combined-feature performance is unmeasured.

Current **OFF** applies to exact `8a6f171d5d9fd3671f4cf4ee4d5290156c98b32c` in run40823044067, with **no override**. The original complete proof and constructed activations remain valid within scope; this is a negative current performance result. Historical a767 advice, source, bodies, data and measurements remain immutable and unrescored. The intervening820 feature package was never server-measured. Rejected820 core comparison40742083242 and old-to-AB5 core comparison40771432260 retain separate transition roles; no old noise bridge or historical score supplies current advice.

The [campaign report PR](https://github.com/sergey-gusev94/minlp-bench/pull/1) retains all nine rows, both actual losses, both elapsed costs, all adverse quality, source limits and new process uncertainty. Default stays **`FALSE`** and PR #19 stays **OPEN and unmerged**. This body changes no source, tests, qualification, default, cohort, old history, baseline/noise, ready/registry or queue state. Unrelated qualified work does not wait for this publication.
