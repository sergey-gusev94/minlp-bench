This adds a default-off presolver for complete binary cardinality models whose minimized objective is a concave rank-one quadratic. An exact chord certificate or complete kinetic prefix sweep identifies an optimizing Boolean vector. Only those Boolean coordinates are fixed; SCIP retains carrier, bound and incumbent publication.

The current corrected-source recommendation is **OFF**, agreeing with the fixed protocol default; no override is applied. No new instance finishes, full-set time is worse, and the original full-coverage declaration supplies the same measured view. The full/coverage shifted-time ratio **1.013428477540** exceeds the 1.01 guard. Two actual borderline proof losses, six elapsed costs, broad limited-solve deterioration and a new watchdog risk remain. The exact mathematical method and local qualification stay valid; the switch remains `FALSE`, and PR #22 stays open and unmerged.

Current candidate: `7b1a3bc2fc14372cd54f6e56e0709d9967d29a6a`, published branch `feat/concave-cardinality`, local qualification branch `epoch/ab5/concave-cardinality`. Current baseline: `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf`. The PR targets `baseline/corrected-20261028` at that exact commit, keeping core fixes outside the feature diff. The sole candidate option is `presolving/concavecardinality/enabled=TRUE`; BASE options are empty.

The admitted complete model has 1–70 explicit integer/binary coordinates with domain `{0,1}`, one free continuous objective carrier, 1–32 full uniformly signed-unit cardinality rows and one nonlinear epigraph/hypograph. Uniform negative rows are normalized by reversing their bounds. Original linear costs and the carrier row form the full objective, with maximization normalized to minimization. Parsed coefficients are integers of magnitude at most `2^40`.

Exact factorization writes `F(x)=c+a'x-(u'x)^2/D`, with `D>0`, retaining square coefficients. A chord lower bound first tries to certify an endpoint witness in `O(n log n)`. Otherwise the complete sweep visits the exact rational crossings of affine scores `a_i-lambda*u_i`; simultaneous equal-height blocks, identical lines, signed slopes, breakpoint ties and zero/full counts are handled explicitly. Only affected prefix sums and allowed cardinalities are updated, giving `O(n^2 log n)` work and one witness reconstruction. Proof arithmetic uses bounded signed 128-bit integers rather than floating-point event comparisons.

The complete original and live models must agree in variables, domains, row sides/orientation, nonlinear coefficients and objective. The pass refuses pricing, Benders, reoptimization, inactive owners, cliques, variable bounds, implications, holes, foreign row-free handlers and active solution counting. The witness passes original and live SCIP checks. Strong dual reduction permission is required; no carrier fixing, bound or incumbent is installed by this feature. Unsupported structures and resource limits return to ordinary SCIP. The disabled callback returns before source work.

For `D>0`, the identity `−r²/D = min_lambda(D*lambda²/4 − lambda*r)` permits joint minimization over the parameter and finite allowed Boolean set. At a fixed parameter and count, the cheapest affine scores form a prefix. At a jointly optimal parameter, every tied affine minimizer has original objective at most the global optimum and therefore also attains it. Thus consistent adjacent orders cover tie optima without enumerating every tied subset. The optimizing-vector reduction can remove other optima while retaining one; it is neither a uniqueness claim nor an incumbent-only heuristic.

## Current AB5 local qualification

At exact AB5 head `7b1a3bc2fc14372cd54f6e56e0709d9967d29a6a`, all 27 unit groups pass in Debug and Release, including corrected-core cancellation and zero-power carriers. Six constructed Release activations return the expected objectives: `rank4-min=-1`, `rank4-max=1`, `rank4-range=-1`, `rank70=-41427`, `rank3-fallback=-3`, and `rank70-sweep=-35000483`. Four repeated OFF groups (`rank4-min`, `nvs01`, `nvs02`, `ex4_1_1`) match.

All source proofs assume a static mathematical problem during publication. Supported earlier presolve transformations are re-read; arbitrary callbacks that change the objective or feasible set during publication are outside this contract.

The native checks are Release-only; both build modes are covered by the unit suites. Each OFF input ran twice on AB5 core and twice on the candidate with the enable parameter omitted, exercising its verified default `FALSE`; these are not explicit-FALSE runs. Status, objective, bound, nodes, all nine printed LP rows and integer columns, and first/final root-LP iteration summaries matched; local time limits were nonbinding. Local qualification supports no timing claim. Both fresh final composition/runtime reviews approve the exact AB5 head, including GPT `gpt-6.1-sol`. They carry the original mathematical proof through exact full feature-patch identity; they do not claim a newly repeated proof or a full solver test matrix.

These selected local gates do not establish corpus-wide correctness or global bug freedom. The core’s documented inherited LP numerical diagnostics remain unresolved, and the separate checked-flag/lifecycle API defects remain unfixed with no current campaign trigger established. Recorded per-invocation input, settings and executable pins and their current matches were checked; no distinct historical before/after input maps are inferred.

The pre-run `concave-cardinality/scip/affected.txt` remains all 1,609 full-set instances as a conservative, outcome-independent coverage superset. It covers recognition cost and potentially reachable normalized structure; it is not an activation list. Historical a767 source screening selected 492 headers, parsed 491 and found no exact original-source match, with one unsupported-tanh reader case. That historical screen is not a new AB5 admission census or proof of no runtime/copy activity. Current six-target activations are constructed qualification cases.

## Current corrected-source measurement

The completed [corrected-source run 40822530083](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40822530083) used harness `255831890a6a446257916e8f9e2df039976a9456`, full 1,609, 60 seconds, 24 workers, automatic placement (`cpus:null`), 16,000 MB, recipe `ec76801e5129` and no fresh BASE. Actual cached BASE and matching source-bound noise come from accepted [AB5 self-comparison 40779254550](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40779254550). All 1,609 BASE raw objects/lines and 16,090 CSV/reference fields match that self's own BASE exactly. Freeze receipt `aefbdd9f…`, ledger row 44, acknowledgement `cf7d1adb…` and annotated baseline tag object `b0175d15e49f19ee8fde6ecb7bcd66b28cd6edfb` bind AB5. Old a767/820 data or noise are not substituted. Automatic placement establishes no observed affinity, occupancy or isolation.

Official scores use rounded CSV wall times, a one-second shift and 60-second charges for unfinished cases. Candidate/base ratios subtract the shift from each arm's geometric mean first; precise-wall summaries remain separate.

| Scope | Finishes, BASE → CAND | Shifted geometric means, seconds | Ratio | Common-finished ratio |
| --- | ---: | ---: | ---: | ---: |
| Full set = original 1,609 coverage | 798 → 796 | 13.039947504235 → 13.215054146419 | 1.013428477540 | 1.037192667305 over 796 |

Full and cohort results are **the same observations**, not independent corroboration. Matching current full/coverage self ratios are **1.000224477363 / 1.000615502819**, with 798 common finishes. The full-coverage selector SHA256 remains `db359b6ee0538402923ce951dd3120eeb6590a5eeac95e9e148472b47bfb2c0a`. Both actual losses and every elapsed/quality adverse case lie inside it; the outside view is empty with **N/A/null** means, not a favorable second cohort. No new activation census or favorable subset is selected.

Classes are 798→796 solved, 800→802 limited, zero unverified in both arms, four reference-classified wrong results in both arms and seven errors in both arms. No new completion is credited. Every original coverage row, refusal and unchanged case remains in the complete coverage/control table.

Both proof losses are borderline because BASE finishes after 55 seconds. They remain actual full/coverage losses, with the same incumbents, open candidate bounds and lower node progress:

| Borderline proof loss | CSV seconds, BASE → CAND | Nodes, BASE → CAND | Unchanged incumbent | Candidate open bound |
| --- | ---: | ---: | ---: | ---: |
| `blend480`, maximization | 58.99 → 60.06 | 7,357 → 6,770 | 9.2266004024255 | upper 9.64136620021135 |
| `fo8`, minimization | 58.48 → 60.10 | 65,082 → 60,279 | 22.3818959431557 | lower 19.8508869678215 |

Precise BASE/CAND times are 58.991453619907/60.062828843016 and 58.482892645057/60.097400480881 seconds. The causes remain unknown; borderline status does not erase either loss.

The completed [first supplementary unchanged-AB5 control 40817702688](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40817702688) also finishes 798→796 and loses both proofs, with full/common ratios **1.013707254781 / 1.037971398631**. This is descriptive temporal context, not a unique source/hardware/load cause, a marginal feature-cost estimate, replacement noise, loss waiver or automatic historical rescore. Cached BASE counts once: self has two actual fresh arms and control1 adds one fresh baseline CAND; feature CAND is not a baseline replicate. No second-control result is used or assumed. Distinct nodes and open bounds prevent attributing the current losses to a unique cause.

All 1,609 uncapped raw wall pairs retain six elapsed costs above five seconds:

| Instance | Actual wall seconds, BASE → CAND | Added seconds | Unchanged nodes |
| --- | ---: | ---: | ---: |
| `rsyn0830m03m` | 21.942759638 → 29.608332207 | 7.665572569 | 1,051 |
| `kriging_peaks-full050` | 44.829637683 → 51.287198502 | 6.457560819 | 3,661 |
| `rsyn0815m04hfsg` | 53.629837392 → 59.647614385 | 6.017776993 | 7,502 |
| `telecomsp_nor_sun` | 100.301211973 → 106.313771204 | 6.012559231 | 0 |
| `supplychainr1_053050` | 72.853502793 → 78.375012116 | 5.521509323 | 1 |
| `pedigree_ex485` | 53.433378971 → 58.648818466 | 5.215439495 | 1,205 |

The four `rsyn0830m03m`, `kriging_peaks-full050`, `rsyn0815m04hfsg` and `pedigree_ex485` cases remain solved, and the other two remain limited. All six retain the same BASE/CAND node counts shown. None exceeds both strict severe conditions, more than 2× BASE and more than five added seconds. Their exact causes remain unknown; charged scores do not remove actual elapsed cost.

All **800 paired limits**, including 757 with finite saved feasible references, remain in the audit. **31 incumbents worsen and 283 bounds weaken: 299 distinct adverse cases after 15 overlaps, all inside coverage and zero outside.** Parsed incumbents stay **633→633**. No incumbent appears or disappears, and no finite bound disappears. Every adverse value, objective sense, reference, finite/missing flag, raw line, wall, node and process remains in the complete quality tables.

| Full/coverage paired-limit mean | BASE | CAND |
| --- | ---: | ---: |
| Final gap | 0.646783187144 | 0.650244532520 |
| Primal-reference distance | 0.326066380144 | 0.328140027658 |
| Dual-reference distance | 0.510594467222 | 0.513588320540 |

All three means worsen. Full and cohort quality summaries are identical; the empty outside summary has null means and supplies no independent positive evidence. Unchanged availability and a favorable individual row do not erase any deficit.

The sole better incumbent comparison, `optmass`, is retained: its minimization incumbent improves **−0.0000810263769054036→−0.000570291858223217** at unchanged lower bound **−0.127940926784736**. It remains limited with one node in each arm. This is a descriptive positive observation, not proof of feature cause or an independently checked point certificate.

`acopf_caseactivsg25k_qcqp` has a genuinely **new watchdog kill**, absent from both accepted self kill sets. BASE returns normally limited at **118.159456667 seconds**, solver time 115.31, with zero nodes and no incumbent/bound. CAND is killed at **120.134495339 seconds** (return code −9), with no final parsed status, objective, bound or nodes. Its +1.975038672-second increase is below five seconds, but the new process/final-field loss remains adverse with unknown cause. This occurrence is not an inherited-kill waiver; another case's recovery does not offset it.

The retained linear violation **0.0361582299280353** belongs to an initial candidate rejected **before** presolving, followed by four fast rounds and a symmetry-start marker at 21.4 seconds. It is not an accepted concave-cardinality incumbent or certificate. Six other retained startup frames match saved self lines individually. Normal self stdout is incomplete, so absence from saved tails does not prove the warning never occurred earlier.

Initial mechanical screen **`786160e2…` remains UNRESOLVED**, unchanged. Separate author disposition **`1123ce1e…`** and independent disposition **`f86346e1…`** resolve recorded class/parser/process/provenance consistency only. Final author raw DATA receipt **`c41ac7fe…`**, independent raw DATA receipt **`c8699c7d…`** and independent numerical DATA receipt **`b89688e3…`** bind the completed finite review. They do not overwrite the initial screen, waive the new kill, explain its cause, verify final original points or establish global source safety.

Final author, independent raw and numerical DATA reviews reconcile all 3,218 saved classifications, native-parser scalars, references, nonclock process tuples and retained startup contexts. Both arms retain four reference-classified wrong results and seven errors, individually matched to accepted AB5 self. The four reference discrepancies remain `emfl050_5_5`, `ex7_3_5`, `hybriddynamic_fixedcc` and `hybriddynamic_varcc`, with reference/tolerance/solution responsibility unresolved. The seven errors are the four unsupported `tanh` readers (`ann_compressor_tanh`, `ann_cumene_tanh`, `ann_fermentation_tanh`, `ann_peaks_tanh`), unsupported vararg in `fuzzy`, and numerical LP errors in `batchs201210m` and `wastewater12m2`. No new recorded correctness/parser/provenance contradiction is established. Known reference, unsupported-reader, numerical-LP and public-API limits remain; finite DATA acceptance is not global bug freedom or a fresh final original-point replay.

The bounded exact-source assessment (`0aa480c1…`) and independent narrow review found no concrete new implementation/publication defect or evidence-supported substantial speed revision. Before allocation and recognition, entry limits originals to **2–71 variables and 2–33 rows**, with matching current inventories. The registered row-free handler audit comes earlier; its bounded registry checks are not the aggregate method's original-row map. No substantial avoided workload is shown, so no counter or ordering shortcut is imported.

Source parsing visits operands before simplification; complete source/live authority and original/live witness checks remain essential. Only complete optimization, with strong-dual permission, authorizes the checked Boolean coordinate fixes. Ordinary SCIP retains the carrier, objective bounds and incumbent publication. Work, storage, depth and solving-clock limits are cooperative rather than hard wall-time guarantees. Copies can include the plugin: no main-only rule, universal activity exclusion or zero registration/refusal/copy cost is inferred. The saved new25k main inventory fails the size guard, but unrecorded callback/copy states and the watchdog cause remain unknown. There is no justified cap, order, copy, tolerance or source variant, or additional experiment.

Before this current corrected-source result, native concave-cardinality had no completed server decision measurement. Earlier a767 local packets, the historical header/source screen and original reviews remain **HISTORICAL**, unchanged. The intermediate 820 feature package `f6d2b2be…` was never server-measured. Rejected 820 core comparison40742083242 remains separate history; old-to-AB5 comparison40771432260 is transition provenance only. Old self40077599340 is historical, not current noise. No old local result is promoted into an AB5 performance claim or automatically rescored.

OFF remains appropriate even with bounded baseline-level context for the recurring borderline losses: full time exceeds the fixed guard, no new finish occurs and quality broadly worsens. Why the exact method supplies no official-library speed benefit remains unclear. The judgment retains every original coverage row, both losses, six costs, 299 adverse cases and the new process risk. It claims no unique timing/hardware cause, statistical independence, variation distribution, global bug freedom, universal inactivity, zero overhead or combined-feature speed. The [campaign report PR](https://github.com/sergey-gusev94/minlp-bench/pull/1) retains current data and historical epochs. Keep default `FALSE` and this PR open and unmerged; the accepted performance judgment adds no gate to unrelated qualified jobs.
