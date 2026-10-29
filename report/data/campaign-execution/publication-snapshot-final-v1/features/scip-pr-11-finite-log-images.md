This adds a default-off native presolver for logarithms whose affine integer arguments have small finite images. It exposes each image through binary selectors and outward log tables while preserving the original constraints and objective. The added graph formulation is redundant, and SCIP retains incumbent and bound authority.

The current native SCIP recommendation is **OFF**, agreeing with the fixed protocol default; no override is applied. There is no new finish or node benefit on the unchanged five-case native declaration. Full finishes fall **798→796**, and full shifted time rises by a ratio of **1.014088435811**, above the 1.01 guard. Both actual proof losses, two elapsed costs, 298 adverse quality cases and a new watchdog risk remain. The graph formulation and mathematical proof stay qualified; the switch remains `FALSE`, and PR #11 stays open and unmerged.

Current native candidate: `18376ef338b945ed5240dfa8a4185d43ae37322c`, published branch `feat/finite-log-images`, local qualification branch `epoch/ab5/finite-log-images`. Current baseline: `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf`. The PR targets `baseline/corrected-20261028` at that exact commit, keeping core fixes outside the feature diff. The sole candidate option is `presolving/finitelog/enabled=TRUE`; BASE options are empty.

For `a(x)=c+sum a_i*x_i`, interpret binary64 coefficients exactly. With common dyadic denominator `D`, scaled coefficients `A_i=D*a_i` and `g=gcd |A_i|`, write `t=sum (A_i/g)*x_i` and `a=c+(g/D)*t`. Complete finite convolution computes its image `T`. For `m=min T`, binary selectors satisfy `sum y_t=1` and `sum (A_i/g)*x_i-sum (t-m)*y_t=m`.

A new variable retains the equality `l=log(a(x))`; certified intervals add `sum L_t*y_t <= l <= sum U_t*y_t`. Every feasible original point extends using its actual selector and log value, and all original constraints/objective remain. The intervals use exact rational atanh series with 24 terms and tail `2*z^49/(49*(1-z^2))` after `a=2^k*r`, `1<=r<2`, `z=(r-1)/(r+1)`. The same construction encloses `log(2)`. Binary64 endpoints are compared with exact dyadics and moved outward as needed, without a libm-error assumption.

Every nonlinear-handler row must have affine-plus-constant-weighted-log syntax; other handlers remain untouched. Arguments use explicit integer/binary variables and their entire independent box has minimum at least 1. This total-box condition supports redundant graph extension even for an unused owner row. Caps include 128 current variables/constraints, 8 log expressions, 16 variables per argument, integer widths at most 16 and magnitudes at most `2^20`, normalized coefficient numerators at most `2^20`, dyadic exponent 128, 2–32 image values, 2,048 source operations, depth 64 and 8,192-bit rational arithmetic. Unsupported children are checked under zero multipliers. Pricing, Benders, reoptimization, modifiable rows, unsupported syntax and failed positivity/image/resource checks refuse.

Planning finishes before additions. Stop polling bounds source traversal, image/series work and publication; a started group adds at most 33 variables and five constraints. The original rows remain authoritative if corrected-core partial-domain carriers are present: qualification checks preserved domains and constants, not a blanket refusal requirement. No-Boost builds keep the default-off parameter and reject explicit enable requests; the current requalification counts below cover the supported build.

This is a redundant finite-image graph formulation: it constructs no optimizing attainer, fixes no original coordinate and publishes no independent incumbent or attaining objective bound. Original constraints and objective remain authoritative, including corrected-core partial-domain carriers. The entire independent argument box having minimum at least 1 makes every admitted graph extension well-defined even for an unused owner row. No main-only, strong-dual, exact-mode or solution-check-callback policy from another method is imported. Expected benefit comes from a tighter finite-disjunction relaxation and integer propagation; extra selectors/rows can also cost time. Exact image/log-table arithmetic does not turn native floating-point feasibility and bounds into exact-real certificates.

## Current AB5 native qualification

At exact AB5 head `18376ef338b945ed5240dfa8a4185d43ae37322c`, all 18 unit groups pass in Debug and Release. Focused cases preserve original partial-domain cancellation and zero-power carriers and their constants. Two constructed Release activations return `3-3*log(10)` and `0`, plus a nonactivating `nvs09` control. Four repeated OFF groups (`nvs09`, `nvs18`, `nvs24`, `alan`) match.

All source proofs assume a static mathematical problem during publication. Supported earlier presolve transformations are re-read; arbitrary callbacks that change the objective or feasible set during publication are outside this contract.

The native checks are Release-only; both build modes are covered by the unit suites. Each OFF input ran twice on AB5 core and twice on the candidate with the enable parameter omitted, exercising its verified default `FALSE`; these are not explicit-FALSE runs. Status, objective, bound, nodes, all nine printed LP rows and integer columns, and first/final root-LP iteration summaries matched; local time limits were nonbinding. Local qualification supports no timing claim. Both fresh final composition/runtime reviews approve the exact AB5 head, including GPT `gpt-6.1-sol`. They carry the original mathematical proof through exact full feature-patch identity; they do not claim a newly repeated proof or a full solver test matrix.

These selected local gates do not establish corpus-wide correctness or global bug freedom. The core’s documented inherited LP numerical diagnostics remain unresolved, and the separate checked-flag/lifecycle API defects remain unfixed with no current campaign trigger established. Recorded per-invocation input, settings and executable pins and their current matches were checked; no distinct historical before/after input maps are inferred.

The five-instance prospective screen in `finite-log/scip/affected.txt` is unchanged: `cvxnonsep_nsig20r`, `cvxnonsep_nsig30r`, `cvxnonsep_psig20r`, `cvxnonsep_psig30r`, `cvxnonsep_psig40r`. It selects compact models with log as their only nonlinear operator and a nonlinear declared integer/binary variable. Grammar, type, positive-box and image checks can still refuse them. The list is not observed activation or selected performance. The current enabled `nvs09` control has no activation before its node limit; it supplies no optimality certificate or exact parser-stage diagnosis.

## Current native measurement

The completed [native corrected-source run 40822547169](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40822547169) used harness `255831890a6a446257916e8f9e2df039976a9456`, full 1,609, 60 seconds, 24 workers, automatic placement (`cpus:null`), 16,000 MB, recipe `ec76801e5129` and no fresh BASE. All 1,609 BASE raw objects, original lines and 16,090 CSV/reference fields exactly match accepted [AB5 self-comparison 40779254550](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40779254550) own BASE. Freeze receipt `aefbdd9f…`, ledger row 44 and annotated baseline tag object `b0175d15e49f19ee8fde6ecb7bcd66b28cd6edfb` bind AB5. That self is the sole native comparison BASE and matching current-source noise. Automatic placement establishes no observed affinity, occupancy or isolation; cached copies count once.

Official shifted means use rounded CSV walls, a one-second shift and 60-second charges for unfinished cases. Ratios subtract the shift from each geometric mean before division; uncapped precise walls and summary scores remain separate. No old a767/820 source, old noise or 48-worker result is substituted.

| Scope | Finishes, BASE → CAND | Shifted geometric means, seconds | Ratio | Common-finished ratio |
| --- | ---: | ---: | ---: | ---: |
| Full 1,609 | 798 → 796 | 13.039947504235 → 13.223659967631 | 1.014088435811 | 1.039036512013 over 796 |
| Original native five | 5 → 5 | 0.236917644383 → 0.245881753811 | 1.037836394381 | 1.037836394381 over 5 |
| Outside native five | 793 → 791 | 13.146669722328 → 13.332036828919 | 1.014099928766 | 1.039110272921 over 791 |

The matching **five-case** self ratio is **1.046499888482**, including its common-five ratio. Separate full-self/common-798 ratios are **1.000224477363 / 1.000615502819**. The five-case calibration uses its own corresponding native self rows, without full-self substitution or transfer from Discopt's empty declaration. The native selector SHA256 is `b418a6919fff51e3522527ae2a3317a775becca1324e983434fe2c9862f8855f`.

All five cases finish in both arms with unchanged status, objective, bound and node count. Only `cvxnonsep_nsig30r` changes rounded wall time, from 0.36 to 0.41 seconds. Their complete saved reference/scalar context is retained:

| Native cohort | Saved primal / dual reference | CSV seconds, BASE → CAND | Objective = bound in both arms | Nodes in both arms |
| --- | --- | ---: | ---: | ---: |
| `cvxnonsep_nsig20r` | 80.94929546 / 80.94929529 | 0.21 → 0.21 | 80.9490224899571 | 1 |
| `cvxnonsep_nsig30r` | 156.4266874 / 156.4266723 | 0.36 → 0.41 | 156.425949918504 | 7 |
| `cvxnonsep_psig20r` | 95.89738736 / 95.89738726 | 0.11 → 0.11 | 95.8973105840202 | 15 |
| `cvxnonsep_psig30r` | 78.99885434 / 78.99885426 | 0.21 → 0.21 | 78.9988187312758 | 5 |
| `cvxnonsep_psig40r` | 86.5451047 / 86.54509269 | 0.31 → 0.31 | 86.5450729234366 | 5 |

These five outcomes supply no completion or node benefit. Small reference/tolerance distinctions remain under the existing checker contract; unchanged native tuples do not prove graph activation or refusal. Matching self/control timing cautions against attributing a few hundredths of a second to source cost; it does not establish inactivity, zero overhead or an improvement after noise adjustment. The precise reason the method does not help these inputs remains unknown.

Full classes are 798→796 solved, 800→802 limited, zero unverified in both arms, four reference-classified wrong results in both arms and seven errors in both arms. No new completion is credited. All original five rows and all outside-cohort effects remain primary.

Both actual proof losses are outside the five-case native declaration. BASE proofs after 55 seconds make them borderline observations, without erasing either loss. Both retain their BASE incumbents but stop with open candidate bounds and lower node progress:

| Borderline proof loss | CSV seconds, BASE → CAND | Nodes, BASE → CAND | Unchanged incumbent | Candidate open bound |
| --- | ---: | ---: | ---: | ---: |
| `blend480`, maximization | 58.99 → 60.06 | 7,357 → 6,607 | 9.2266004024255 | upper 9.69524830608887 |
| `fo8`, minimization | 58.48 → 60.05 | 65,082 → 61,376 | 22.3818959431557 | lower 20.1689661061305 |

Precise BASE/CAND times are 58.991453619907/60.063726709923 and 58.482892645057/60.051197391003 seconds. Saved primal references are 9.2266 and 22.38189652. Changed proof progress and marginal feature cost have no established source cause.

The completed [first supplementary unchanged-AB5 control 40817702688](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40817702688) also loses both proofs, with full/common-796 ratios **1.013707254781 / 1.037971398631** and matching five-case ratio **1.046499888482**. That five-case ratio equals self numerically but remains a separate observation. Control `blend480` reaches 6,766 nodes with upper bound 9.64136620021135; `fo8` reaches 60,352 nodes with lower bound 19.8549499776868. These are descriptive temporal/cutoff observations, not a unique source/hardware/load cause, replacement noise, marginal source-cost measurement or risk waiver. Count cached BASE once: two fresh self arms plus control CAND are three actual fresh baseline observations; the feature CAND is not another baseline replicate. No second-control result, independence, confidence interval, variation distribution or historical rescore is assumed.

All 1,609 uncapped wall pairs retain two costs above five seconds, without class or cohort exemptions:

| Instance | Actual wall seconds, BASE → CAND | Added seconds |
| --- | ---: | ---: |
| `telecomsp_nor_sun` | 100.301211973 → 106.512856070 | 6.211644097 |
| `truck` | 99.254649077 → 104.267423878 | 5.012774801 |

Both remain limited with no finite objective/bound and zero nodes. No raw pair meets both strict severe conditions, more than 2× BASE and more than five added seconds. This does not erase either elapsed cost, and their exact causes and marginal feature costs remain unknown.

All **800 paired limits**, including 757 finite saved primal-reference rows, remain in the audit. **31 incumbents worsen and 282 bounds weaken: 298 distinct adverse cases after 15 overlaps, all outside the native five and none inside.** Parsed incumbents stay **633→633**, with no paired incumbent or finite-bound availability change. The five solved cohort cases supply no paired-limit rows, so their gap means are **N/A/null**, not worsening statistics.

| Full/outside paired-limit mean | BASE | CAND |
| --- | ---: | ---: |
| Final gap | 0.646783187144 | 0.650087026544 |
| Primal-reference distance | 0.326066380144 | 0.328103136549 |
| Dual-reference distance | 0.510594467222 | 0.513334753012 |

All three full means worsen. Complete tables retain every adverse name, scalar, reference, objective sense, finite/missing distinction, line, wall, node and process. Unchanged availability does not erase the scalar deficits or the separate new process/final-field risk.

Two positive outside-cohort rows remain: `optmass` improves its minimization incumbent **−0.0000810263769054036→−0.000486170972984758** at unchanged lower bound **−0.127940926784736**; `polygon100` improves its minimization lower bound **−42.8970465295387→−42.8705848271764**, at unchanged incumbent **−0.751840293552297**. Both remain limited with one node. No feature cause, new selected subset or independent point/proof certification is assigned.

`acopf_caseactivsg25k_qcqp` has a genuinely **new watchdog kill**, absent from both accepted self kill sets. BASE returns normally limited at **118.159456667 seconds**, solver time 115.31, with zero nodes and no finite objective/bound. CAND is killed at **120.128772746 seconds** (return code −9), with no final parsed tuple. Its small elapsed increase does not remove the new process/final-field risk or identify its cause. Prior feature/control occurrences, equal class totals and recovery on 70k cannot waive this occurrence.

The stored startup candidate has original linear violation **0.0361582299280353** and is rejected **before** presolving and symmetry. It is not an accepted final incumbent or certificate. Six known retained startup frames match saved self lines individually; missing normal full stdout prevents claiming the warning never occurred earlier.

Initial mechanical audit **`d39b7c7e…` remains UNRESOLVED**, unchanged. Separate own current author disposition **`15fa50d7…`** and independent disposition **`922edec2…`**, followed by raw DATA **`807687ef…`**, independent raw DATA **`4115fe05…`** and numerical DATA **`7c5381f3…`** passes, resolve saved consistency only. They do not rewrite the initial screen, waive the new kill, explain its cause, verify final original points or establish global bug freedom.

All 3,218 saved classifications, native-parser scalars, references and nonclock process records reconcile after the individual dispositions. Both arms retain four reference-classified wrong results and seven errors, with individual tuples/signatures matched to accepted AB5 self. The four reference discrepancies remain `emfl050_5_5`, `ex7_3_5`, `hybriddynamic_fixedcc` and `hybriddynamic_varcc`, with reference/tolerance/solution responsibility unresolved. The errors remain four unsupported `tanh` readers (`ann_compressor_tanh`, `ann_cumene_tanh`, `ann_fermentation_tanh`, `ann_peaks_tanh`), unsupported vararg in `fuzzy`, and numerical LP errors in `batchs201210m` and `wastewater12m2`. No new recorded wrong/error or provenance contradiction is established. Known reference, reader, numerical-LP and API qualifications remain; bounded DATA acceptance is not global bug freedom or fresh original final-point replay.

The investigation read all 439 producer lines and the header, its own original/current reviews, the five cohort rows and all adverse evidence. A separate whole-source mathematical/static peer reviewed that work. Source assessment `9c5552d4…` and peer `b8acb4db…` found no concrete correctness defect or evidence-supported substantial revision. Own inventory caps of 128 current variables/constraints precede planning. Source traversal has a 2,048-operation cap, up to eight log groups, 16 coordinates per argument, integer widths at most 16, 2–32 image values, depth 64 and accepted 8,192-bit rational arithmetic. Planning finishes before additions. A started group adds at most 33 variables and five constraints; no rollback transactionality is claimed. Stop polls, bounded inner loops and native calls are not preemptive wall-time guarantees.

This producer has no all-original constraint map to remove. Its argument type check admits BINARY/INTEGER types without requiring active status, so the aggregate method's active-category shortcut cannot be imported as an equivalent refusal. Copies may include the plugin; no main-only, sub-SCIP exclusion or universal runtime inactivity is inferred. No finite-attainer/fixing, strong-dual, exact-mode or solution-check policy is imported. Official admission/refusal/copy activity and the causes of absent target benefit, broad timing/quality deterioration, proof losses and new watchdog remain unknown. No alternative cap, ordering, copy policy, tolerance, census, source variant or extra solve is supported.

The static peer's historical operational-ready input is preserved byte for byte in immutable snapshot **`efb8bda9…`** and resolved through role sidecar **`a1fbaea6…`**. The source assessment and peer receipt remain unchanged. That historical metadata role does not require live operational readiness to stay frozen and does not give the snapshot execution authority.

Before this current native result, finite-log-images had no completed native server decision measurement. Earlier a767 local/source packets and original reviews remain **HISTORICAL**, unchanged. The intermediate 820 native package `1e90476e…` was never server-measured. Rejected 820 core comparison40742083242 remains separate history; old-to-AB5 comparison40771432260 is transition provenance only. Old self40077599340 is historical, not native current noise. No historical native performance decision is invented or rescored.

One mathematical finite-log-image topic can present the two implementations, with solver-specific results kept distinct. Separately accepted **Discopt run40777038152** remains OFF by its recorded override at baseline **`8740242d1688072bd9b444cc106a5b2370ccad86`**. Its original declaration is **EMPTY**, its own comparison BASE is run40616068911, and its unchanged-source controls40644002760/40771856920 reproduce its sole clear finish; its 39 adverse cases and three costs remain in that packet. This is qualitative joint context only. Those sources, cohorts, BASE/noise and controls do not supply native activation, explain a shared cause, pool scores, establish source equivalence or authorize an old-decision rescore.

Native OFF preserves the exact finite-image/log theory, unchanged original five, both actual losses, both elapsed costs, all adverse quality and the new unknown process risk. Neither solver result demonstrates the expected target speedup, and no supported source fix for that absence has been established. The [campaign report PR](https://github.com/sergey-gusev94/minlp-bench/pull/1) retains current data and historical epochs. Keep the native switch default `FALSE` and PR #11 open and unmerged; unrelated qualified jobs do not wait for this publication.
