This optional presolver adds exact affine intervals for integer aggregates and skips recognition when no parser-eligible integer variable exists in either problem space. The method and new eight-counter refusal are described below as one implementation.

Current candidate: `a61bd3940ec17e2e020ccb494c2ffb4a0b8056f7`, prepared on isolated local branch `revision/ab5/integer-aggregate-fast-refusal` for publication to this PR's existing `feat/integer-aggregate-row` branch. Baseline: `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf`; target holding branch `baseline/corrected-20261028` remains at that exact base. The sole enabled option is `presolving/integeraggrow/enabled=TRUE`; default remains `FALSE` and BASE options are empty. This head has local source qualification but no measured performance result. The completed e304 OFF judgment below remains evidence for that exact earlier source. Keep this PR open and unmerged.

The integer-aggregate-row presolver strengthens the relaxation of a supported nonlinear constraint by adding an affine interval for an integer aggregate. The nonlinear source remains in the model. The method neither constructs an attaining point nor certifies the global result of native numerical solving. A tighter aggregate relaxation can reduce branch-and-bound work; recognition itself can also cost time. The implementation therefore refuses immediately when its input cannot contain a parser-eligible integer variable.

Orient one finite constraint side as a polynomial inequality \(q(x)\leq0\). Interpret each binary64 coefficient as its exact rational value. Recognition requires a positive rank-one quadratic matrix and a linear part proportional to the same rational direction. Clearing denominators and dividing by a positive greatest common divisor gives primitive integer weights \(w\), an aggregate \(t=w^Tx\), and a positive integer scaling under which the side is exactly
\[
a t^2+b t+c\leq0,\qquad a,b,c\in\mathbb Z,\quad a>0.
\]
Every participating variable must have BINARY or INTEGER vartype. Thus \(t\) is integral on the declared integer model, even when not every integer aggregate value is attainable. With \(D=b^2-4ac\), completing the square gives \((2at+b)^2\leq D\). If \(D<0\), the side is infeasible. Otherwise let \(r=\lfloor\sqrt D\rfloor\), computed by integer square root. Since \(2at+b\) is integral, its admissible values are exactly those with absolute value at most \(r\). The valid aggregate interval is
\[
\left\lceil\frac{-b-r}{2a}\right\rceil\leq t\leq
\left\lfloor\frac{-b+r}{2a}\right\rfloor.
\]
An empty interval supplies a contradictory affine row. The interval does not replace an equality or the other side of a ranged row; those nonlinear restrictions remain enforced. SCIP stores implied-integrality metadata separately from vartype: `SCIPchgVarImplType` changes that metadata and its count partition, while BINARY or INTEGER type remains. The owning integrality constraint handler checks both regular and implied BINARY/INTEGER partitions, excluding only CONTINUOUS partitions. Thus the cut remains valid for typed feasible solutions even with WEAK implied metadata. Fractional search relaxations can violate it, which is the intended strengthening; they are not the typed model's feasible set. The feature neither marks new implied variables nor drops an integrality restriction. Native detection of WEAK metadata has its own strong-dual gate; this row consequence requires no additional strong-dual permission.

Authority comes from an active, enabled, enforced, checked, nondeleted, global and nonmodifiable current nonlinear row. Current coefficients and sides supply the mathematics. An associated original expression receives an additional eager syntax/domain check. Recursive parsing visits children even below zero coefficients or powers; unsupported domains and continuous variable leaves refuse. Primitive weights and finite endpoints must be integers in \([-2^{53},2^{53}]\) before exact binary64 export. Native feasibility tolerances, reported bounds and termination statuses remain SCIP's numerical contract. No independent rational global certificate, universal copied-instance exclusion or strong-dual guard is claimed.

The safe preliminary refusal tests all eight counts: `SCIPgetNBinVars`, `SCIPgetNIntVars`, `SCIPgetNBinImplVars`, `SCIPgetNIntImplVars`, `SCIPgetNOrigBinVars`, `SCIPgetNOrigIntVars`, `SCIPgetNOrigBinImplVars` and `SCIPgetNOrigIntImplVars`. All are legal at PRESOLVING. The ordinary BINARY/INTEGER counts exclude the implied categories, although those vartypes remain parser eligible. Both original and current problem spaces are checked, so the proof does not need an unproved universal assertion that every current expression stores only transformed-variable pointers. Under the existing legal same-SCIP active-variable ownership contract, all eight zero counts exclude every active BINARY/INTEGER leaf in either problem space. Any continuous leaf refuses, and a variable-free polynomial refuses at `derive(n==0)`. The presolver therefore cannot add a row on this class.

The return follows the existing `ran=true` and `result=SCIP_DIDNOTFIND` assignments. It preserves the first-call result, subsequent `SCIP_DIDNOTRUN`, and reset on a new transformation. It precedes the complete original-constraint map, current-array snapshot and recursive row analysis. `SCIPgetTransformedCons` only retrieves an existing pointer, so skipping that map loses no model transformation. At most eight constant-time queries replace unproductive constraint-dependent work: up to \(O(M\log M)\) for the original map, \(O(N)\) for the current snapshot, and subsequent parsing within the existing resource budget. This is a proved work-elimination opportunity; actual elapsed improvement and the causes of previous timing, proof-progress, quality or watchdog changes remain unknown.

Recognition still has at most 128 variables per row, 10,000 polynomial terms, depth 64, 2,048 accepted arithmetic bits and one million charged operations per transformed problem. Stop polling every 256 charged steps and before publication is not a wall-time guarantee. The guard changes no admitted row, cap, tolerance, source-retention rule, ordering or copy policy. The switch remains `presolving/integeraggrow/enabled=TRUE`, with default `FALSE`; the disabled callback returns before model inspection. Ordinary copied instances retain the method's existing eligibility. Optional Boost and PaPILO independence remain unchanged.

Release and Debug qualification for exact a61bd394 each passes **23/23** native groups: 19 inherited committed groups, three new committed regressions and one inherited external cancellation-marker group. The new native callback probe verifies first `SCIP_DIDNOTFIND`, then `SCIP_DIDNOTRUN`, no added row, source retention and reset after `SCIPfreeTransform`. Two positive regressions retain actual affine bounds for legal jointly WEAK implied BINARY and INTEGER pairs despite zero regular original/current counts. Explicit binary/integer, current mutation, original/current ownership and refusal controls remain unchanged. The 120-row committed exact-grid test is rerun; no fresh historical 9,826,000-point oracle or sanitizer campaign is claimed.

Three constructed NL targets per mode use exact `presolving/integeraggrow/enabled=TRUE`, record positive `AddCons` and optimal primal/dual objectives **8, 17 and −18**. Four OFF quartets per mode on `nvs04`, `gear`, `autocorr_bern20-03` and `nvs09` compare two AB5 baseline and two explicitly disabled-candidate observations. Every quartet matches status, objective, bound, nodes, all parsed native LP statistics, root first/final LP iterations and conditional Safe Bounding rows. This gives six ON and 32 OFF observations across both modes. Commands use one LP/search/BLAS thread, node limits and nonbinding time limits; these functional checks support no timing claim. Settings and invocation sidecars are not independent captures of operating-system affinity or occupancy.

Feature, default-plugin registration and truthful candidate GitHash objects are rebuilt against unchanged approved AB5 same-mode core objects. Release candidate/baseline binary hashes begin `9332e3ba… / b5cef607…`; Debug hashes begin `ef3dbd30… / c9b7fe63…`. Release qualification `4cddf9ea…`, Debug qualification `1670c6bc…` and author qualification `5d29bd6a…` bind commands, raw outputs, objects, inputs and settings. Two independent whole-feature source/math/composition reviews include GPT gpt-6.1-sol; their final receipts and explicit implied-integrality supplements are bound in the revision handoff. The source and body need no claim of a new full CMake configuration.

Boost headers remain optional and independent of PaPILO. The prior no-Boost/no-PaPILO/stub configurations remain bounded qualification history; this delta is inside the unchanged availability guard. Separate AB5 core qualification retains its three numerical LP errors and one normal limit in that scope. Saved benchmark records retain the inherited four reference-classified wrong results and seven errors detailed below. No global bug freedom, repaired numerical producer or exemption for an inherited diagnostic is claimed. Public checked-flag/lock-lifecycle limitations remain documented without an established current campaign trigger.

The eight-counter work elimination is proved, while its elapsed benefit remains unmeasured. It changes no core baseline, existing independent feature or source declaration. It requires **one new full decision comparison** for exact a61bd394, with harness `255831890a6a446257916e8f9e2df039976a9456`, full 1,609, 60 seconds, 24 workers, automatic placement, 16,000 MB, empty BASE options and no fresh BASE. Use accepted AB5 self `40779254550` for actual BASE/cache/noise; freeze `aefbdd9f…`, ledger44 and annotated tag object `b0175d15e49f19ee8fde6ecb7bcd66b28cd6edfb` remain unchanged. Actual new-run metadata and DATA reviews must establish the recorded comparison before its performance judgment.

The following completed measurements and OFF recommendation apply only to **previous exact e304** `e304924ba00c79c40b74de83fdfbbc26e5b176de`, before the eight-counter guard. That source and run `40822514230` remain immutable. No gained finish, loss, wall cost, quality change or watchdog event below measures a61bd394. The old full protocol default is OFF: no gains, two lost finishes, full and cohort timing branches fail, and broad limited-solve quality deteriorates. The supported revision does not erase those observations or explain their cause.

The unchanged original **848-instance affected exposure** is the historical NL-header family with both a nonlinear constraint and a declared integer variable, SHA256 `b469677cbc2fb94bfdafe07bc4c052a734964aac16861ae249683a6a3f7a1d83`. It is an outcome-independent exposure/overhead screen including refusals, not an admission or runtime-activation list. The earlier source-only census found zero admissions, 842 no-match inspections, five budget refusals and one reader failure (`fuzzy`, return −2). This is not a corrected-core runtime census, a new favorable subset or proof of universal later transformed/copied inactivity. All 848 rows and all 1,609 primary cases remain included.

The completed [e304 decision run 40822514230](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40822514230) used harness `255831890a6a446257916e8f9e2df039976a9456`, full 1,609, 60 seconds, 24 workers, automatic placement (`cpus:null`), 16,000 MB and no fresh BASE. Actual BASE and current-source calibration come from accepted [AB5 self40779254550](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40779254550), frozen at ledger row 44. All 1,609 BASE raw objects, original lines and 16,090 CSV/reference fields match that origin exactly. Freeze `aefbdd9f…` and annotated tag object `b0175d15e49f19ee8fde6ecb7bcd66b28cd6edfb` bind AB5. Cached BASE copies count once. Automatic placement does not establish observed affinity, occupancy or isolation.

Official scores use rounded CSV walls, a one-second shift and a 60-second charge for unfinished cases; candidate/base ratios subtract the shift from each geometric mean. Precise uncapped walls remain separate.

| Scope | Finishes, BASE → CAND | Shifted geometric means, seconds | Ratio | Common-finished ratio |
| --- | ---: | ---: | ---: | ---: |
| Full 1,609 | 798 → 796 | 13.039947504235 → 13.230901935448 | 1.014643803677 | 1.040589026737 over 796 |
| Original 848 exposure | 404 → 402 | 17.615778407343 → 17.933221065168 | 1.018020359389 | 1.045278108581 over 402 |
| Outside exposure, 761 | 394 → 394 | 9.252820904659 → 9.352975052852 | 1.010824174511 | 1.038961203776 over 394 |

Matching original-848 self ratios are `1.000281791595 / 1.000697970091` for exposure/common-404 timing. Separate full-self/common-798 ratios are `1.000224477363 / 1.000615502819`. Full-self ratios and old-source noise do not replace the matching exposure calibration.

| Full-set class | BASE | CAND |
| --- | ---: | ---: |
| Solved | 798 | 796 |
| Unverified | 0 | 0 |
| Limited | 800 | 802 |
| Wrong by recorded reference checker | 4 | 4 |
| Error | 7 | 7 |

There are no new finishes and no clear completion flips. Both actual losses are borderline because BASE proofs exceed 55 seconds; they stay in the full and exposure counts:

| Proof loss, both inside 848 | CSV seconds, BASE → CAND | Nodes, BASE → CAND | Unchanged incumbent | Candidate open bound |
| --- | ---: | ---: | ---: | ---: |
| `blend480`, maximization | 58.99 → 60.05 | 7,357 → 6,833 | 9.2266004024255 | upper 9.63755132729954 |
| `fo8`, minimization | 58.48 → 60.09 | 65,082 → 60,692 | 22.3818959431557 | lower 19.9261620043259 |

Precise BASE/CAND walls are 58.991453620/60.047892243 and 58.482892645/60.090875771 seconds. Their changed proof progress has no established source cause. Neither finish/timing branch passes even when borderline flips are separated from clear gains: the full ratio exceeds 1.01, and exposure timing does not approach 0.98.

Completed unchanged-source [AB5 control1 40817702688](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40817702688) also loses both proofs. Its full/common ratios are `1.013707254781 / 1.037971398631`; original-848 ratios are `1.016982102700 / 1.042638729270`. This is descriptive temporal context, not a unique cause, marginal feature-cost estimate, loss/process waiver, noise refresh or automatic rescore. Cached BASE counts once; two fresh self arms plus control1 CAND provide three fresh baseline observations, while feature CAND is not a baseline replicate. No control2 result is used or assumed.

All 1,609 uncapped raw wall pairs were checked without class or exposure exemptions. No pair meets both strict severe conditions of more than 2× BASE and more than five added seconds. All three increases above five seconds remain:

| Elapsed cost | Exposure member | Actual wall seconds, BASE → CAND | Increase |
| --- | --- | ---: | ---: |
| `telecomsp_nor_sun` | Yes | 100.301211973 → 106.729692195 | +6.428480222 |
| `truck` | No | 99.254649077 → 104.870506867 | +5.615857790 |
| `pedigree_ex485` | Yes | 53.433378971 → 58.459161854 | +5.025782883 |

Telecom and truck remain limited without finite objective/bound and at zero nodes. Pedigree retains objective/bound −21931.57 and 1,205 nodes. These costs' causes and marginal feature contribution are unknown; absence of strict severe slowdown does not erase them.

The candidate watchdog on `acopf_caseactivsg25k_qcqp`, outside the 848, is **new against both accepted self kill sets**. BASE returns normally at 118.159456667 seconds with solver time 115.31 and zero nodes; candidate is killed at 120.126214129 seconds, return code −9, with no parsed final tuple. Its +1.966757462 seconds is below five, but the lost final status/nodes remain a real process risk. A stored startup candidate with original linear violation 0.0361582299280353 is rejected before presolving/symmetry; it is not a final accepted incumbent or certificate. Missing normal full stdout prevents claiming that its warning never occurred before. Prior feature/control occurrences or recovery of self CAND's 70k kill do not waive the new risk or explain it.

Initial mechanical screen `7894501d…` remains **UNRESOLVED**, unchanged. Separate current author `a5745c93…` and independent `e4b17bee…` process dispositions, followed by author DATA `2ba6c89f…`, independent DATA `c7b9d1e3…` and numerical DATA `8b955c57…`, resolve recorded class/parser/process/provenance consistency. They do not explain the kill or establish global correctness/fresh final-point replay. All 3,218 recorded classes/scalars/processes reconcile within that contract.

Both arms retain four reference-classified wrong results and seven errors, individually matched to accepted self nonclock tuples/error signatures. `emfl050_5_5` reports objective/bound 18.9135980590373 above its saved primal threshold; `ex7_3_5` reports 1.20596419925727 below its saved dual threshold; `hybriddynamic_fixedcc` and `hybriddynamic_varcc` report 1.47352686807125 and 1.53587537971815 below saved dual thresholds. Reference/tolerance/solution responsibility remains unresolved. Errors remain unsupported `tanh` in the four `ann_*_tanh` models, unsupported vararg in `fuzzy`, and numerical LP errors in `batchs201210m` (2021, node 688, parsed primal/dual 2295891/2287345) and `wastewater12m2` (8016, node 1616, 2354.342/693.0847), both return 255. Known startup frames and the new 25k frame retain separate individual roles; matching inherited diagnostics are not exemptions.

All 800 paired limits and 757 finite primal-reference rows remain:

| Quantity | BASE | CAND |
| --- | ---: | ---: |
| With a parsed incumbent | 633 | 633 |
| Mean final gap | 0.646783187144 | 0.650469887187 |
| Mean primal gap | 0.326066380144 | 0.328121629780 |
| Mean dual gap | 0.510594467222 | 0.513542936609 |

All three full means worsen. There are 32 worse incumbents and 285 weaker bounds with 17 overlaps: **300 adverse cases, 188 inside exposure and 112 outside**. No paired scalar availability changes occur; this is distinct from 25k's final-field loss. All 442 exposure paired limits retain 335 incumbents: 18 worsen, 180 bounds weaken, and all three exposure means worsen (`0.642414624265 → 0.647169886375`, `0.359420876481 → 0.362259609383`, `0.487229354535 → 0.490783629257`). Complete tables retain every adverse value, objective sense, reference, finite/missing distinction, gap, node, wall and process.

The sole improved paired-limit bound is on minimization `polygon100`, **outside** the original 848: lower bound −42.8970465295387 → −42.8705848271764. No incumbent improves. This positive observation remains without causal attribution, a new subset or a finish claim; broad quality deterioration does not delete it.

The final eight-counter proof is supported by source assessment `3ad83ae9…` and independent ownership proof `13c535ca…`. The earlier universal four-current-counter assertion remains explicitly withdrawn by correction `d25f883c…`; no successful legal original-pointer counterexample or existing correctness bug was claimed. Two regular counters alone also omit parser-eligible implied categories. The implemented guard uses the final conservative eight-counter predicate. Existing saved headers are not callback-counter telemetry, and no causal attribution of old e304 timing, proof-progress, quality or 25k watchdog changes follows from this static proof.

Earlier reservation [40632366251](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40632366251) was canceled before execution with zero job steps. It is administrative history, not a native a767 measurement. The old 820 feature package was not server measured. Rejected core comparison40742083242, a767 source/noise and all earlier canonical decisions retain their historical roles; none supplies current AB5 BASE/noise or a bridge for this revision.

The [campaign report PR](https://github.com/sergey-gusev94/minlp-bench/pull/1) groups this development by mathematical topic and retains exact-source results separately. No measured speed gain, source-wide inactivity, zero overhead, unique cause, statistical independence, combined-feature benefit or default change is claimed. This PR remains open and unmerged.

