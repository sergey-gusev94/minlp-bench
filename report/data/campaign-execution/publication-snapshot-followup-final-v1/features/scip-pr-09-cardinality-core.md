This solves a complete binary quadratic objective on one fixed-cardinality slice by an exact weak-sum decomposition and a bounded residual vertex cover. Each core assignment leaves an exact sorting problem. The feature publishes a checked incumbent and its justified objective-carrier bound; it never fixes individual binary variables.

The current corrected-source recommendation is **OFF**, agreeing with the fixed protocol default; no override is applied. The original one-case target has no measured completion or speed gain, and the full shifted-time ratio **1.014434891736** exceeds the 1.01 guard. There are no new finishes and two actual outside-cohort proof losses. OFF remains appropriate under either actual-count or borderline-clear-credit treatment, and even with bounded same-source control context for the recurring losses. The exact method and local qualification remain valid. The switch stays `FALSE`, and PR #9 stays open and unmerged.

Current candidate: `ea20c7a84bc3b41899db7b0f42d5a5b1f1e9f9e8`, published branch `feat/cardinality-core`, local qualification branch `epoch/ab5/cardinality-core`. Current baseline: `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf`. The PR targets `baseline/corrected-20261028` at that exact commit, keeping core fixes outside the feature diff. The sole candidate option is `presolving/cardinalitycore/enabled=TRUE`; BASE options are empty.

Write the binary objective as `C + sum d_i*x_i + sum_{i<j} b_ij*x_i*x_j` on `sum x_i=k`. An exact decomposition `b_ij=a_i+a_j+r_ij` turns its weak-sum part into `(k-1)*sum a_i*x_i`. If a vertex cover meets every nonzero residual edge, fixing that cover leaves no quadratic interactions among the remaining variables. For each complete cover assignment, select the required number of cheapest remaining adjusted linear coefficients. Exhausting the core assignments and reconstructing the best point therefore solves the whole admitted slice exactly.

Admission requires 2–120 explicit binary domains, one full equal-coefficient cardinality equality and one quadratic epigraph/hypograph with a sole unit continuous objective carrier. Complete original/current ownership, row sides, objective, domains and canonical coefficients must agree. Checked/enforced source rows and active/enabled current rows are mandatory. Pricing, Benders, reoptimization, mutable/advisory/disabled rows, native clique/implication/variable-bound/hole stores and any retained fixed or aggregated owner refuse. In particular, `SCIPgetNFixedVars(scip)==0` excludes transformed-only bounded auxiliaries that can retain restrictions after multiaggregation.

Coefficients use exact bounded dyadics: odd numerator magnitude below `2^50`, exponent in `[-40,40]`, common denominator at most `2^30` and scaled source coefficient absolute sum below `2^40`. Kernel arithmetic is checked inside `(-2^58,2^58)`. Caps are 10 cover vertices, 1,024 complete core assignments and 20 million shared operations. Source extraction has bounded depth, expansion and cache storage. Unsupported precision, incomplete search and native stop requests decline. A complete native-checked point is required before publication.

## Current AB5 local qualification

At exact AB5 head `ea20c7a84bc3b41899db7b0f42d5a5b1f1e9f9e8`, all 10 unit groups per Debug/Release mode pass across core, integration and domain-wrapper targets. Release native qualification has three constructed activations: `weak20=2`, `weak30-max-dyadic=4.5`, and `weak50-nontrivial-core=-2`, plus the nonactivating `cardqp_iqp` control. Four repeated OFF groups (`nvs03`, `nvs06`, `autocorr_bern20-03`, `cardqp_iqp`) match.

All source proofs assume a static mathematical problem during publication. Supported earlier presolve transformations are re-read; arbitrary callbacks that change the objective or feasible set during publication are outside this contract.

The native checks are Release-only; both build modes are covered by the unit suites. Each OFF input ran twice on AB5 core and twice on the candidate with the enable parameter omitted, exercising its verified default `FALSE`; these are not explicit-FALSE runs. Status, objective, bound, nodes, all nine printed LP rows and integer columns, and first/final root-LP iteration summaries matched; local time limits were nonbinding. Local qualification supports no timing claim. Both fresh final composition/runtime reviews approve the exact AB5 head, including GPT `gpt-6.1-sol`. They carry the original mathematical proof through exact full feature-patch identity; they do not claim a newly repeated proof or a full solver test matrix.

These selected local gates do not establish corpus-wide correctness or global bug freedom. The core’s documented inherited LP numerical diagnostics remain unresolved, and the separate checked-flag/lifecycle API defects remain unfixed with no current campaign trigger established. Recorded per-invocation input, settings and executable pins and their current matches were checked; no distinct historical before/after input maps are inferred.

The unchanged prospective cohort is **only `cardqp_iqp`**, selector SHA256 `84ed6cd592d88f5c15a14c71a0b7c524b0d03d358c84e49879ee10b5c9f6182f`. It retains bounded admission refusals and is not runtime activation telemetry, a first-refusal diagnosis or an outcome-selected favorable subset. Three constructed native activations establish a local mechanism, not official-library speed. All 1,609 instances remain primary, including every outside-cohort effect.

## Current corrected-source measurement

The completed [corrected-source run 40822522397](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40822522397) used harness `255831890a6a446257916e8f9e2df039976a9456`, full 1,609, 60 seconds, 24 workers, automatic placement (`cpus:null`), 16,000 MB, recipe `ec76801e5129` and no fresh BASE. Actual cached BASE and matching source-bound noise come from accepted [AB5 self-comparison 40779254550](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40779254550). All 1,609 BASE raw objects/lines and 16,090 CSV/reference fields match the self's own BASE exactly. Freeze receipt `aefbdd9f…`, ledger row 44, acknowledgement `cf7d1adb…` and annotated baseline tag object `b0175d15e49f19ee8fde6ecb7bcd66b28cd6edfb` bind AB5. No old a767/820 source or noise is substituted. Automatic placement does not establish observed affinity, occupancy or isolation.

Official metrics use rounded CSV wall times, a one-second shift and a 60-second charge for unfinished cases. Candidate/base shifted-mean ratios subtract the shift from each arm first. Precise-wall summary scores remain separate.

| Scope | Finishes, BASE → CAND | Shifted geometric means, seconds | Ratio | Common-finished ratio |
| --- | ---: | ---: | ---: | ---: |
| Full 1,609 | 798 → 796 | 13.039947504235 → 13.228177734709 | 1.014434891737 | 1.040004924776 over 796 |
| Original one-case cohort | 0 → 0 | 60.000000000000 → 60.000000000000 | 1.000000000000 | N/A (0 common finishes) |
| Outside the cohort | 798 → 796 | 13.027127351989 → 13.215303438428 | 1.014444941034 | 1.040004924776 over 796 |

`cardqp_iqp` remains limited at rounded **60.09 seconds in both arms**, with the same incumbent **3779.1041301** against saved primal/dual reference **3760.715066**. Its lower bound weakens **2102.912679203→2076.92740397906**, nodes decrease **21,234→18,191**, and final gap worsens **0.443542012390→0.450418053465**. The charged score is 60→60, ratio 1; common-finished statistics are **N/A/null**, since neither arm finishes. Matching one-case self and control scores also have ratio 1 with common N/A. These charged scores do not imply identical work. The local nonactivation control does not identify the official run's first refusal.

Separate full-self/common-798 ratios are **1.000224477363 / 1.000615502819**; these full-set scores do not replace one-case calibration. Full classes are 798→796 solved, 800→802 limited, zero unverified in both arms, four reference-classified wrong results in both arms and seven errors in both arms. No completion gain is credited.

Both actual proof losses are outside the original singleton. BASE finishes after 55 seconds make them borderline observations, while both remain losses in the full counts and review. Incumbents remain unchanged, candidate bounds remain open, and node progress is lower:

| Borderline proof loss | CSV seconds, BASE → CAND | Nodes, BASE → CAND | Unchanged incumbent | Candidate open bound |
| --- | ---: | ---: | ---: | ---: |
| `blend480`, maximization | 58.99 → 60.06 | 7,357 → 6,661 | 9.2266004024255 | upper 9.685333411986 |
| `fo8`, minimization | 58.48 → 60.10 | 65,082 → 60,184 | 22.3818959431557 | lower 19.8068771119941 |

Precise BASE/CAND times are 58.991453619907/60.059000815963 and 58.482892645057/60.098789592972 seconds. Their individual causes and marginal feature cost remain unknown; being borderline or outside the cohort does not waive them.

The completed [first supplementary unchanged-AB5 control 40817702688](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40817702688) also finishes 798→796 and loses both proofs, with full/common ratios **1.013707254781 / 1.037971398631**. Its `cardqp_iqp` retains the same incumbent, lower bound **2089.84964501833** and **19,859 nodes**. This is descriptive temporal context, not a unique source/hardware cause, a marginal feature-cost estimate, replacement noise, loss waiver or automatic historical rescore. Count the cached BASE once: self has two actual fresh arms and control1 adds one fresh baseline CAND; the feature CAND is not a baseline replicate. No second-control result is used or assumed.

All 1,609 uncapped raw wall pairs retain these three elapsed costs above five seconds. No pair meets both strict severe conditions, more than 2× BASE and more than five added seconds. Every cost remains material context even though that conjunction is false.

| Instance | Actual wall seconds, BASE → CAND | Added seconds | Unchanged nodes |
| --- | ---: | ---: | ---: |
| `pedigree_sp_top4_350tr` | 25.746923993 → 36.995188030 | 11.248264037 | 960 |
| `pedigree_ex485` | 53.433378971 → 59.294830785 | 5.861451814 | 1,205 |
| `torsion100` | 100.589699878 → 105.643825669 | 5.054125791 | 1 |

The first two remain solved with unchanged objectives/bounds −23003.31 and −21931.57. `torsion100` remains limited with incumbent 0 and lower bound −0.794242385662808 in both arms. Exact causes remain unknown; charged scores do not erase actual elapsed work.

All **800 paired limits**, including 757 with saved references, remain in the audit. There are **301 distinct adverse cases: 30 worse incumbents plus 287 weaker bounds minus 16 overlaps**, with **one inside the original cohort and 300 outside**. Parsed incumbents fall **633→632**. No incumbent appears and no finite bound disappears.

The lost incumbent is `radar-2000-10-a-6_lat_7`, minimization reference primal/dual 2639/2638.999998: BASE incumbent **17885.8804402674** disappears in CAND, while its lower bound weakens **1334.79232539396→0**; both runs have one node and remain limited. That missing incumbent is retained as an adverse availability change, not replaced by a finite value.

| Full paired-limit mean | BASE | CAND |
| --- | ---: | ---: |
| Final gap | 0.646783187144 | 0.650577292087 |
| Primal-reference distance | 0.326066380144 | 0.328128003105 |
| Dual-reference distance | 0.510594467222 | 0.514165203648 |

All three full-set means worsen. The one cohort paired row has the same incumbent/primal-reference gap, a weaker lower bound, and worse final/dual gaps; it is the single inside adverse case. Every adverse name, sense, reference, finite/missing distinction, scalar, raw line, wall, node and process remains in the complete quality tables.

Two positive outside-cohort rows are also preserved: `optmass` improves its minimization incumbent **−0.0000810263769054036→−0.000570291858223217**, at unchanged lower bound **−0.127940926784736**; `polygon100` improves its minimization lower bound **−42.8970465295387→−42.8705848271764**, at unchanged incumbent **−0.751840293552297**. Both remain limited with one node. These saved scalars supply no feature-cause or newly checked point-certificate claim and do not erase the adverse rows.

`acopf_caseactivsg25k_qcqp` has a genuinely **new watchdog kill**, absent from both accepted self kill sets. BASE returns normally limited at **118.159456667 seconds**, solver time 115.31, with zero nodes and no incumbent/bound. CAND is killed at **120.132073129 seconds** (return code −9), with no final parsed status, objective, bound or nodes. The +1.972616462-second increase is below five seconds but the process/final-field loss remains adverse, with unknown cause. This is not an inherited-kill waiver; recovery on another watchdog case does not offset it.

The saved linear violation **0.0361582299280353** belongs to a startup candidate rejected **before** presolving, followed by four fast rounds and symmetry start. It is not an accepted cardinality-core incumbent or certificate. Six other retained startup frames are individually matched to saved self lines. Normal self stdout is incomplete, so absence from saved tails does not prove this warning never occurred earlier.

Initial mechanical screen **`7c26b867…` remains UNRESOLVED**, unchanged. Separate author disposition **`113bfe0a…`** and independent disposition **`d720ac7d…`** resolve saved class/parser/process/provenance consistency only. Final raw DATA receipts **`8d892753…` / `34b7cc06…`** and independent numerical DATA receipt **`6cbf45a3…`** bind the completed finite review. They do not overwrite the initial screen, waive the new process risk, identify its cause, prove final original-point feasibility or establish global source correctness.

Both arms retain the same four reference-classified wrong results and seven errors, individually matched to accepted AB5 self nonclock tuples/signatures. The four reference discrepancies remain `emfl050_5_5`, `ex7_3_5`, `hybriddynamic_fixedcc` and `hybriddynamic_varcc`; reference/tolerance/solution responsibility remains unresolved. The seven errors are the unsupported `tanh` readers `ann_compressor_tanh`, `ann_cumene_tanh`, `ann_fermentation_tanh` and `ann_peaks_tanh`, unsupported vararg in `fuzzy`, and numerical LP errors in `batchs201210m` and `wastewater12m2`. Final author, independent raw and numerical DATA reviews reconcile all 3,218 saved classifications, native-parser scalars, processes, references and retained startup contexts. No new recorded wrong/error or provenance contradiction is established. Those finite checks retain unsupported-reader, numerical-LP, public-API and reference limitations rather than proving global bug freedom or replaying final original points.

The complete bounded source assessment (`ecfd294a…`) and independent narrow review found no concrete new implementation/publication defect or evidence-supported substantial speed revision. Cardinality-core already checks inventory before allocating source maps: **at most 121 original variables and exactly two original/current rows** can reach its scans. Its own direct original BINARY/INTEGER-to-active-current-BINARY domain rules apply. No type-counter shortcut, implied-type predicate or copy policy is imported from integer-aggregate-row.

The complete 411-line native producer and 293-line exact kernel retain bounded extraction, shared enumeration work, original quadratic replay and native point checks before publishing a complete incumbent and justified carrier bound. Stop polling is cooperative, not a hard wall-time bound. Copies may include the plugin, and saved scalars contain no complete admission/refusal/callback/copy trace. The large saved new25k main inventory fails the first size guard; that neither proves every later copy refused nor explains the kill or establishes zero registration/refusal cost. The official target's first refusal and absence of speed gain, plus individual proof-loss, elapsed, process and quality causes, remain unknown. No cap, order, copy, tolerance or source variant, or additional experiment, is supported by this diagnosis.

Before this corrected-source decision, native cardinality-core had no completed server decision measurement. Earlier a767 local packages remain **HISTORICAL** provenance; their old source, qualification, unpublished runtime reservations and review bytes are preserved. The intermediate 820 feature package `f68f8527…` was never server-measured. Rejected 820 core comparison40742083242 is separate history; old-to-AB5 comparison40771432260 is transition provenance only. Old self40077599340 is historical, not current noise. No old local result is promoted into a current performance claim or silently rescored.

The accepted OFF recommendation retains the exact mathematical method and local mechanism, all original and outside-cohort observations, both proof losses, three elapsed costs, 301 adverse cases, missing incumbent and new process risk. It claims no unique timing/hardware cause, statistical independence, variation distribution, universal runtime inactivity, zero overhead or combined-feature improvement. The [campaign report PR](https://github.com/sergey-gusev94/minlp-bench/pull/1) retains current data and historical provenance. Keep default `FALSE` and this PR open and unmerged; this recommendation creates no new gate for unrelated qualified jobs.
