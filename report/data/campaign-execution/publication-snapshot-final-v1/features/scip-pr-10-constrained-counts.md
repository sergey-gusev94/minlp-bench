This adds exact constrained-count optimization for complete ordered binary assignment models. A consecutive-block theorem combines nondecreasing Toeplitz pair profiles, signed pair costs, Monge unary costs and affine count restrictions. An interval-quota frontier remembers at most two unfinished start prefixes and merges states with identical feasible continuations. Other admitted rows retain bounded DP or complete enumeration routes.

The current corrected-source recommendation is **OFF**, agreeing with the fixed protocol default; no override is applied. There is no new finish, the full shifted-time ratio **1.015029710888** exceeds 1.01, and no measured benefit supports an override. The original declaration is deliberately empty, so its feature, self and control affected/common statistics remain **N/A**, not zero or one. Two actual proof losses, two elapsed costs, 301 adverse quality cases and a new watchdog risk remain primary full-set observations. The exact method and local qualification stay valid; the switch remains `FALSE`, and PR #10 stays open and unmerged.

Current candidate: `79281b5eeb511ea980046f4acd3418c8103dec24`, published branch `feat/constrained-counts`, local qualification branch `epoch/ab5/constrained-counts`. Current baseline: `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf`. The PR targets `baseline/corrected-20261028` at that exact commit, keeping core fixes outside the feature diff. The sole candidate option is `presolving/constrainedcounts/enabled=TRUE`; BASE options are empty.

For items `i` and groups `g`, every binary choice `x_ig` is present and each item chooses one group. The objective has unary costs `c_ig` and within-group pair costs `p_g(j-i)`, where every profile `p_g` is nondecreasing, including signed values. The selected item/group orders satisfy `c_ig+c_jh <= c_ih+c_jg` for `i<j,g<h`. Every extra row has coefficients `alpha_i+beta_g`, so its value depends only on counts `k_g=sum_i x_ig`.

For fixed counts, integer spacing bounds each group's pair cost below by `B_g(k)=sum_{d=1}^{k-1}(k-d)*p_g(d)`. Consecutive positions attain that bound. Monge exchanges sort the group labels without increasing unary cost and preserve all counts. Thus consecutive blocks attain the fixed-count minimum, and minimizing exact block costs over feasible counts solves the original model.

Per-group count intervals use DP over groups and used totals. The R204 route normalizes each coupled quota to an interval or complemented interval in the verified group order. A frontier key stores the used total and at most two still-needed nonzero start prefixes. Equal keys have identical future block costs and quota tests, so retaining their cheapest prefix loses no optimum. Noninterval rows or excessive overlap select the older complete enumeration before optimization; a partial or interrupted DP grants no result. Empty count domains decline rather than declaring infeasibility.

Caps are 64 items, 8 groups, 513 columns, 96 rows, 32 retained quota rows, 100,000 frontier states and 5,000,000 transition/hash-probe checkpoints. Original/live row ownership, exact coefficients, local/global domains, native metadata and inactive owners are checked. A pure bounded-integer original/live AST witness evaluator inspects all children, including zero-scaled children; publication invokes no solution-check callbacks. A complete exact original attainer is required before fixing. Unknown feasibility owners, active countsols, mutable sources, unsupported numeric scope and stop requests refuse.

The complete exact winner is reconstructed and replayed against all quotas and the **original** quadratic. A pure bounded-integer evaluator then visits **every child**, including zero-scaled children, in the original and mapped-live epigraph ASTs; both roots must be exactly zero at the complete original attainer. With strong-dual permission and the source/owner/stop checks still valid, all mapped coordinates are fixed, **including the epigraph attainer**. Publication invokes no native solution-check or expression-evaluation callbacks and submits no independent incumbent or objective bound. This is the feature's own exact-witness reduction; no Boolean-only or callback-checked publication rule from another method is imported.

## Current AB5 local qualification

At exact AB5 head `79281b5eeb511ea980046f4acd3418c8103dec24`, all 40 unit groups pass in Debug and Release. The legal-stage correction already present in the 820 package changes only `tests/src/presol/constrainedcounts.c`: finite fixture bounds, legal API stages and correct explicit-lock lifecycle. AB5 preserves that complete feature-and-test patch unchanged. The four constructed Release interval targets activate with objectives `-829`, `-5031`, `-12144`, and `-7456` for 12×4, 24×4, 40×8 and 30×6 inputs. Four repeated OFF groups (`interval-12x4`, `nvs01`, `nvs02`, `ex4_1_1`) match.

All source proofs assume a static mathematical problem during publication. Supported earlier presolve transformations are re-read; arbitrary callbacks that change the objective or feasible set during publication are outside this contract.

The native checks are Release-only; both build modes are covered by the unit suites. Each OFF input ran twice on AB5 core and twice on the candidate with the enable parameter omitted, exercising its verified default `FALSE`; these are not explicit-FALSE runs. Status, objective, bound, nodes, all nine printed LP rows and integer columns, and first/final root-LP iteration summaries matched; local time limits were nonbinding. Local qualification supports no timing claim. Both fresh final composition/runtime reviews approve the exact AB5 head, including GPT `gpt-6.1-sol`. They carry the original mathematical proof through exact full feature-patch identity; they do not claim a newly repeated proof or a full solver test matrix.

These selected local gates do not establish corpus-wide correctness or global bug freedom. The core’s documented inherited LP numerical diagnostics remain unresolved, and the separate checked-flag/lifecycle API defects remain unfixed with no current campaign trigger established. Recorded per-invocation input, settings and executable pins and their current matches were checked; no distinct historical before/after input maps are inferred.

The original prospective cohort is **EMPTY**, selector SHA256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. It has no rows. Feature, matching-self and control affected/common means and ratios remain **N/A/null**, not zero or one. All 1,609 full-set effects are primary; every proof loss, elapsed cost and adverse quality case is outside this empty declaration.

The historical R204 source-only screen selected 735 of 1,609 headers, parsed 733 and admitted no complete proof, with two unsupported-tanh reader errors. That earlier screen is not a new AB5 admission census, proof of runtime/copied-instance inactivity or evidence of zero overhead. Four constructed activations validate a selected local mechanism, not official-library benefit.

## Current corrected-source measurement

The completed [corrected-source run 40822539609](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40822539609) used harness `255831890a6a446257916e8f9e2df039976a9456`, full 1,609, 60 seconds, 24 workers, automatic placement (`cpus:null`), 16,000 MB, recipe `ec76801e5129` and no fresh BASE. Actual cached BASE and current source-bound noise come from accepted [AB5 self-comparison 40779254550](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40779254550). All 1,609 BASE objects/lines and 16,090 CSV/reference fields match that self's own BASE exactly. Freeze receipt `aefbdd9f…`, ledger row 44, acknowledgement `cf7d1adb…` and annotated baseline tag object `b0175d15e49f19ee8fde6ecb7bcd66b28cd6edfb` bind AB5. No a767/820 result or old noise is substituted. Automatic placement establishes no observed affinity, occupancy or isolation.

Official scores use rounded CSV wall times, a one-second shift and a 60-second charge for unfinished cases. Ratios subtract the shift from each arm's geometric mean before division. Precise-wall summaries remain separate.

| Scope | Finishes, BASE → CAND | Shifted geometric means, seconds | Ratio | Common-finished ratio |
| --- | ---: | ---: | ---: | ---: |
| Full 1,609 | 798 → 796 | 13.039947504235 → 13.235934145222 | 1.015029710888 | 1.041668294415 over 796 |
| Original empty cohort | 0 → 0 | N/A | N/A | N/A |

Full classes are 798→796 solved, 800→802 limited, zero unverified in both arms, four reference-classified wrong results in both arms and seven errors in both arms. No gain is credited. Current full-self/common-798 ratios are **1.000224477363 / 1.000615502819**; these full-set values do not make the empty affected calibration numeric.

Both actual full-set proof losses are outside the empty declaration. BASE finishes after 55 seconds make them borderline observations, without erasing either loss. They retain their BASE incumbents but end with open bounds and lower node progress:

| Borderline proof loss | CSV seconds, BASE → CAND | Nodes, BASE → CAND | Unchanged incumbent | Candidate open bound |
| --- | ---: | ---: | ---: | ---: |
| `blend480`, maximization | 58.99 → 60.06 | 7,357 → 6,796 | 9.2266004024255 | upper 9.64136620021135 |
| `fo8`, minimization | 58.48 → 60.07 | 65,082 → 60,038 | 22.3818959431557 | lower 19.7660702526495 |

Precise BASE/CAND times are 58.991453619907/60.061702016974 and 58.482892645057/60.065990327159 seconds. Their exact causes and marginal feature costs remain unknown.

The completed [first supplementary unchanged-AB5 control 40817702688](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40817702688) also finishes 798→796 and loses both proofs, with full/common ratios **1.013707254781 / 1.037971398631**. This is descriptive temporal context, not replacement noise, a unique source/hardware/load cause, zero marginal feature cost, automatic old-decision rescore or risk waiver. Cached BASE counts once: self has two actual fresh arms and control1 adds one fresh baseline CAND; feature CAND is not a baseline replicate. The empty affected/common control statistics remain N/A, and no second-control result is used or assumed. Different nodes/open bounds prevent isolating an exact cause of the current losses.

All 1,609 uncapped raw pairs retain two elapsed increases above five seconds:

| Instance | Actual wall seconds, BASE → CAND | Added seconds | Unchanged nodes |
| --- | ---: | ---: | ---: |
| `truck` | 99.254649077 → 104.679714927 | 5.425065850 | 0 |
| `kriging_peaks-full050` | 44.829637683 → 50.132652159 | 5.303014476 | 3,661 |

`truck` remains limited; `kriging_peaks-full050` remains solved. Neither exceeds both strict severe conditions, more than 2× BASE and more than five added seconds. Their exact causes remain unknown; charged scores and unchanged nodes do not erase actual elapsed costs.

All **800 paired limits**, including 757 with finite saved references, remain in the audit. **32 incumbents worsen and 284 bounds weaken: 301 distinct adverse cases after 15 overlaps, all outside the empty cohort and none inside.** Parsed incumbents stay **633→633**; no incumbent appears or disappears and no finite bound disappears. Every adverse value, sense, reference, availability flag, raw line, wall, node, process and gap remains in the complete quality tables.

| Full/outside paired-limit mean | BASE | CAND |
| --- | ---: | ---: |
| Final gap | 0.646783187144 | 0.650292559297 |
| Primal-reference distance | 0.326066380144 | 0.328090171886 |
| Dual-reference distance | 0.510594467222 | 0.513292449886 |

All three means worsen. Full and outside quality are the same rows; the empty affected quality view has null means. Unchanged scalar availability does not erase quality deficits or the separate new process/final-field risk.

The positive `polygon100` bound observation is also retained: its minimization lower bound improves **−42.8970465295387→−42.8705848271764** at unchanged incumbent **−0.751840293552297**. Both arms remain limited with one node. This saved comparison supplies no feature-cause or new point/proof-certificate claim.

`acopf_caseactivsg25k_qcqp` has a genuinely **new watchdog kill**, absent from both accepted self kill sets. BASE returns normally limited at **118.159456667 seconds**, solver time 115.31, with zero nodes and no incumbent/bound. CAND is killed at **120.127471300 seconds** (return code −9), with no final parsed status, objective, bound or nodes. The +1.968014633-second increase is below five seconds, but the new process/final-field loss remains adverse with unknown cause. Prior feature/control kills do not waive this occurrence, establish harmlessness or explain it; recovery on another case does not cancel the risk.

The saved linear violation **0.0361582299280353** belongs to a startup candidate rejected **before** presolving, followed by four fast rounds and symmetry start at 21.7 seconds. It is not an accepted constrained-counts incumbent or certificate. Six other retained startup frames match saved self lines individually. Normal self stdout is incomplete, so absence from saved tails does not prove that this warning never occurred earlier.

Initial mechanical screen **`b1223f17…` remains UNRESOLVED**, unchanged. Separate author disposition **`80c67491…`** and independent disposition **`1247f172…`** resolve recorded class/parser/process/provenance consistency only. Final author raw DATA receipt **`8cd55c4b…`**, independent raw DATA receipt **`591ffb1d…`** and numerical DATA receipt **`5ce79128…`** bind the completed finite review. They do not overwrite the initial screen, waive the new kill, identify its cause, replay final original points or establish global source correctness.

Final author, independent raw and numerical DATA checks reconcile all 3,218 saved classifications, native-parser scalars, references, nonclock tuples/signatures and retained startup contexts against accepted AB5 self. Both arms retain four reference-classified wrong results and seven errors. The reference discrepancies remain `emfl050_5_5`, `ex7_3_5`, `hybriddynamic_fixedcc` and `hybriddynamic_varcc`, with reference/tolerance/solution responsibility unresolved. The errors remain four unsupported `tanh` readers (`ann_compressor_tanh`, `ann_cumene_tanh`, `ann_fermentation_tanh`, `ann_peaks_tanh`), unsupported vararg in `fuzzy`, and numerical LP errors in `batchs201210m` and `wastewater12m2`. No new recorded correctness/parser/provenance contradiction is established. Known reference, unsupported-reader, numerical-LP and public-API limits remain; finite DATA acceptance is neither global bug freedom nor a fresh final original-point replay or source-release waiver.

The bounded source assessment v2 (`89b09b89…`) and final independent judgment review found no concrete new implementation/publication defect or supported substantial speed revision. Entry already caps **7–513 columns and 4–96 original/current rows before allocation**. Source/ordinary work uses a **500,000 charged-checkpoint account**; interval work has **5,000,000 transition/hash-probe checkpoints and 100,000 states**. Original/live exact witness evaluation, complete ownership and cooperative stop checks remain essential. A type guard or earlier live refusal could avoid some work in principle, but no current costly trigger or material benefit is established. No aggregate predicate or speculative order/cap/copy shortcut is imported.

**The 500,000 charged account is not a bound on all linear-row entry/lookup work or total work.** `linearRow` iterates `SCIPgetNVarsLinear` entries without charging each entry and without an explicit entry-count cap; `column()` searches up to 513 captured owners per entry. Fixed unique-column and row caps do not alone bound repeated stored entries. The owning native linear handler preserves nonzero repeated original entries, and transformation copies those entries before later merging. This static resource limitation is explicit; it is not an established current-corpus trigger, demonstrated answer bug, timing/regression cause or evidence-supported substantial campaign gain. No new cap or extra run is justified by the recorded diagnosis.

Copies can include the plugin; registration and the round guard do not establish main-only execution or runtime inactivity. The saved large25k main inventory exceeds entry caps, which does not trace every callback/copy or diagnose its watchdog. Charged counters, work limits and cooperative stopping are not hard wall-time guarantees or zero-overhead proofs. The official first refusal/activity and the exact causes of losses, elapsed costs and quality changes remain unknown. No source, order, copy, tolerance or other variant, or additional experiment, is supported.

Before this corrected-source result, native constrained-counts had no completed server decision measurement. Earlier a767 local/source packets and their unmeasured qualification/publication history remain **HISTORICAL**, unchanged. The intermediate 820 feature package `e437fe4d…` was never server-measured. Rejected 820 core comparison40742083242 is separate history; old-to-AB5 comparison40771432260 is transition provenance only. Old self40077599340 is historical, not current noise. No old local result becomes a current performance claim or is silently rescored.

Unpublished v1 judgment/source/narrative/review predecessors remain preserved. Final v2 adds the explicit uncharged linear-row/duplicate-entry resource caveat; source, DATA, metrics and OFF advice are unchanged. These are versions of **one decision**, not extra events.

OFF remains appropriate even with bounded baseline-level context for the recurring borderline losses: full time fails the fixed guard and no measured benefit supports an override. The exact method, constructed positives, all 1,609 primary effects, both losses, two costs, 301 adverse cases and new process risk remain recorded. No unique timing/hardware cause, statistical independence, variation distribution, universal activity exclusion, zero overhead or combined-feature benefit is claimed. The [campaign report PR](https://github.com/sergey-gusev94/minlp-bench/pull/1) retains current data and historical epochs. Keep default `FALSE` and PR #10 open and unmerged; this performance judgment creates no gate for unrelated qualified jobs.
