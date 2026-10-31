This adds a default-off native presolver for exchangeable objectives on independent common positive integer domains. It certifies a unique minimizing diagonal vector and fixes only those integer coordinates. SCIP retains objective evaluation, epigraph processing and result publication.

The current corrected-source recommendation is **OFF**, agreeing with the fixed protocol default; no override is applied. The small `nvs09` improvement remains real positive evidence. An **unexplained CLEAR proof loss on `crudeoil_lee3_05` blocks ON**, and full shifted time also exceeds the fixed guard. Current self and control runs both solve that crude-oil case; they do **not** reproduce or explain this clear loss. Older 48-worker borderline losses and control history cannot explain, reclassify or waive it. The method and local qualification stay valid; default remains `FALSE`, and PR #7 stays open and unmerged.

Current candidate: `5a43b4777b3904e3c018e5396284cd91b0420c0b`, published branch `feat/diagonal-attainment`, local qualification branch `epoch/ab5/diagonal-attainment`. Current baseline: `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf`. The PR targets `baseline/corrected-20261028` at that exact commit, keeping core fixes outside the feature diff. The sole candidate option is `presolving/diagonal/enabled=TRUE`; BASE options are empty.

For the complete captured objective

    F(x) = C + sum_i f(x_i) + sum_j c_j (beta_j product_i x_i)^p_j,

all coordinates independently use the same finite positive integer domain, with `c_j < 0` and `beta_j > 0`. Each aggregate is a concave exponential of `sum_i log(x_i)`. Jensen gives `F(x) >= (1/n) sum_i F(x_i,...,x_i)`. The smallest diagonal value is therefore globally attainable. If one diagonal is strictly better than every other diagonal, any vector containing a different coordinate has a strictly larger average, proving a unique integer vector. No convexity of `f` or strict aggregate concavity is needed. Source binary64 exponents remain exact dyadics; `0.2` is not changed to `1/5`.

Recognition reads the complete current expression, objective, constraint set and retained removed-variable metadata afresh. It requires explicitly declared integer/binary coordinates, a sole free continuous objective carrier of implied-integrality type NONE, and no other constraints. Nonconstant aggregated owners refuse; genuine constant FIXED extras require checked original/global/local domains and no residual bound relations. Current rows must own feasibility. Pricing, Benders, unknown row-free feasibility owners, active solution counting, cliques, implications, variable bounds, holes, unsupported syntax and disallowed strong dual reductions refuse. Directed intervals use dependency-free logarithm/exponential series with explicit geometric tails. Domain uncertainty, saturation or overlapping comparison intervals cause no fixing. Caps include 64 coordinates, 64 domain values, 16 aggregate terms, depth 128, 256 univariate terms and 200,000 traversal/evaluation visits, with solver-stop polling. The problem is static during publication; arbitrary callbacks that rewrite its objective or feasible set during fixings are outside this contract.

Only the certified unique integer coordinates are fixed. SCIP retains continuous carrier, objective/epigraph evaluation and result publication. No native callback point guard, another feature's numerical-witness policy or exact later objective-representation claim is imported. The interval proof uses the stored binary64 exponents as exact dyadics and requires strict separation; uncertainty gives no fixing, not a partial optimum.

## Current AB5 local qualification

At exact AB5 head `5a43b4777b3904e3c018e5396284cd91b0420c0b`, all 25 unit groups pass in Debug and Release, including corrected-core cancellation and zero-power carrier cases. Release native qualification records one `nvs09` activation with objective `-43.1343369180353`. Four repeated OFF groups (`nvs03`, `nvs04`, `nvs06`, `nvs09`) match.

The native checks are Release-only; both build modes are covered by the unit suites. Each OFF input ran twice on AB5 core and twice on the candidate with the enable parameter omitted, exercising its verified default `FALSE`; these are not explicit-FALSE runs. Status, objective, bound, nodes, all nine printed LP rows and integer columns, and first/final root-LP iteration summaries matched; local time limits were nonbinding. Local qualification supports no timing claim. Both fresh final composition/runtime reviews approve the exact AB5 head, including GPT `gpt-6.1-sol`. They carry the original mathematical proof through exact full feature-patch identity; they do not claim a newly repeated proof or a full solver test matrix.

These selected local gates do not establish corpus-wide correctness or global bug freedom. The core’s documented inherited LP numerical diagnostics remain unresolved, and the separate checked-flag/lifecycle API defects remain unfixed with no current campaign trigger established. Recorded per-invocation input, settings and executable pins and their current matches were checked; no distinct historical before/after input maps are inferred.

The affected cohort remains the predeclared singleton `nvs09` in `diagonal/scip/affected.txt`. Its structural definition is the complete common positive integer box and exchangeable objective above, including cases whose directed intervals later refuse comparison. Instance names and reference solutions are not used by the implementation.

## Current corrected-source measurement

The completed [corrected-source run 40822555330](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40822555330) used harness `255831890a6a446257916e8f9e2df039976a9456`, full 1,609, 60 seconds, 24 workers, automatic placement (`cpus:null`), 16,000 MB, recipe `ec76801e5129` and no fresh BASE. All 1,609 BASE raw objects/lines and 16,090 CSV/reference fields match accepted [AB5 self-comparison 40779254550](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40779254550) own BASE exactly. Freeze receipt `aefbdd9f…`, ledger row 44, acknowledgement `cf7d1adb…` and annotated baseline tag object `b0175d15e49f19ee8fde6ecb7bcd66b28cd6edfb` bind AB5. Old a767/820 or 48-worker evidence is not substituted for current BASE/noise. Automatic placement establishes no observed affinity, occupancy or isolation.

Official scores use rounded CSV wall times, a one-second shift and 60-second charges for unfinished cases. Candidate/base ratios subtract the shift from each arm's geometric mean before division; raw elapsed costs and precise-wall summaries remain separate.

| Scope | Finishes, BASE → CAND | Shifted geometric means, seconds | Ratio | Common-finished ratio |
| --- | ---: | ---: | ---: | ---: |
| Full 1,609 | 798 → 795 | 13.039947504235 → 13.224273962802 | 1.014135521520 | 1.039024898187 over 795 |
| Original singleton | 1 → 1 | 0.110000000000 → 0.060000000000 | 0.545454545455 | 0.545454545455 over 1 |

The original singleton selector remains **`nvs09`**, SHA256 `cd935cb4a9fe19713c72f753d1a0aa5c57b528e198fc9b6d936f314f9e50cf57`, including interval refusals. It is a structural declaration, not name-based logic or runtime/copy telemetry. `nvs09` stays solved/optimal, with **37→0 nodes** and rounded **0.11→0.06 seconds**. Matching singleton self and control ratios are both **1.0**, distinct from full-self/common-798 ratios **1.000224477363 / 1.000615502819**.

The reported objective/bound changes **−43.134337711686→−43.1343369180353**. Both finite outputs are accepted against saved primal/dual **−43.13433692**, but they are **not identical scalar tuples or evidence of an identical point**. Precise raw walls are 0.114038520958/0.064193353057 seconds, separate from rounded scores. The current local `nvs09` activation supplies separate mechanism evidence, not a full-corpus activation trace.

Full classes are 798→795 solved, 800→803 limited, zero unverified in both arms, four reference-classified wrong results in both arms and seven errors in both arms. No new completion occurs. The actual net finish change is −3; excluding only the two borderline losses still leaves a clear net loss of −1.

## Unexplained current CLEAR proof loss

For maximization `crudeoil_lee3_05`, BASE finishes optimal at **52.234129946 seconds**, before the 55-second borderline threshold, with **413 nodes** and solver time 52.17. CAND returns normally at its time limit after **60.100890825 seconds**, **43 nodes** and solver time 60.02. The incumbent stays **85.4489133394566**, while the upper bound opens to **86.8475927425116**, against saved primal/dual **85.44891308 / 85.44891312**. This is a **CLEAR outside-cohort proof loss**, not a watchdog termination or a borderline flip.

The other fresh accepted self arm solves it at **51.977157568 seconds / 413 nodes**. **Current** control1 CAND solves it at **54.448570567 seconds / 413 nodes**, with the same closed tuple. Current self/control therefore **do not reproduce this loss**. Old 48-worker crude-oil losses were borderline on a different source/profile/BASE. Their old control reproduction cannot explain, reclassify or waive this current clear loss.

The particular saved-record/source investigation leaves the loss **UNEXPLAINED**. The producer first rejects nonminimization before ownership or expression evaluation, and the owning `SCIPgetObjsense` reports original problem sense during presolve. Thus the ordinary unchanged MAX main source has a cheap refusal. The plugin is included in copies, whose sources/senses can differ. Cheap main refusal is not a main-only policy, proof of every-copy inactivity, zero marginal overhead or an explanation of the node deficit. Normal saved objects lack the full progress/admission/refusal/callback/copy trace needed to locate divergence. No concrete implementation defect or supported substantial revision is established; the clear loss remains fully charged and blocks ON.

The two other actual losses are separately **borderline**, since BASE proves after 55 seconds. They are outside the original singleton and remain counted:

| Borderline proof loss | CSV seconds, BASE → CAND | Nodes, BASE → CAND | Unchanged incumbent | Candidate open bound |
| --- | ---: | ---: | ---: | ---: |
| `blend480`, maximization | 58.99 → 60.05 | 7,357 → 6,657 | 9.2266004024255 | upper 9.68659521915597 |
| `fo8`, minimization | 58.48 → 60.06 | 65,082 → 61,271 | 22.3818959431557 | lower 20.1245026895952 |

Precise BASE/CAND times are 58.991453619907/60.050353201805 and 58.482892645057/60.056091947015 seconds. Their causes also remain unknown; borderline status does not erase them.

Completed [unchanged-AB5 control1 40817702688](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40817702688) reproduces **only the `blend480` and `fo8` losses**, with full finishes 798→796, full ratio **1.013707254781** and common-796 ratio **1.037971398631**. It solves the clear crude-oil case as described above. This is descriptive temporal context, not replacement noise, causal attribution, a marginal feature-cost measurement, loss waiver or automatic rescore. Cached BASE counts once: self has two actual fresh arms and control1 adds one fresh baseline CAND; feature CAND is not a baseline replicate. No second-control result is used or assumed.

All 1,609 uncapped raw pairs retain three elapsed increases above five seconds:

| Instance | Actual wall seconds, BASE → CAND | Added seconds | Nodes, BASE → CAND |
| --- | ---: | ---: | ---: |
| `crudeoil_lee3_05` | 52.234129946 → 60.100890825 | 7.866760879 | 413 → 43 |
| `pedigree_ex485` | 53.433378971 → 58.953521571 | 5.520142600 | 1,205 → 1,205 |
| `kriging_peaks-full050` | 44.829637683 → 49.942356102 | 5.112718419 | 3,661 → 3,661 |

The latter two remain solved. None meets both strict severe conditions, more than 2× BASE and more than five added seconds. Their elapsed cost is not erased by capped metrics, unchanged nodes or the small target improvement. Exact causes remain unknown.

All **800 paired limits**, including 757 with finite saved references, remain in the audit. **29 incumbents worsen and 283 bounds weaken: 298 distinct adverse cases after 14 overlaps, all outside the original singleton and none inside.** Parsed incumbents stay **633→633**; no incumbent appears/disappears and no finite bound disappears. There is **no directional paired-limit improvement**.

| Full/outside paired-limit mean | BASE | CAND |
| --- | ---: | ---: |
| Final gap | 0.646783187144 | 0.650570085707 |
| Primal-reference distance | 0.326066380144 | 0.327989906627 |
| Dual-reference distance | 0.510594467222 | 0.513601694387 |

All three means worsen. Every adverse scalar, sense, reference, availability flag, raw line, process, wall, node and gap remains in the complete tables. `nvs09` is solved in both arms and supplies no paired-limit row; its paired-limit means are N/A. The three solved→limit proof deficits are separate from these paired-limit means, not hidden inside them. Unchanged scalar availability does not erase quality deterioration or the distinct new process/final-field risk.

`acopf_caseactivsg25k_qcqp` has a genuinely **new watchdog kill**, absent from both accepted self kill sets. Normal limited BASE returns at **118.159456667 seconds**, solver time 115.31, with zero nodes and no objective/bound. CAND is killed at **120.138956474 seconds** (return code −9), with no final parsed tuple. The +1.979499807-second increase is below five seconds, but the new process/final-field loss remains adverse and its cause/marginal feature cost unknown. Prior feature/control kills or another case's recovery do not waive it.

The retained linear violation **0.0361582299280353** belongs to an initial candidate rejected **before** presolving, followed by four fast rounds and symmetry start at 21.7 seconds. It is not an accepted diagonal-attainment incumbent or certificate. Six known startup frames match saved self lines individually. Missing normal full stdout prevents saying the warning never occurred earlier.

Initial mechanical screen **`add64874…` remains UNRESOLVED**, unchanged. Separate current author disposition **`d3c44c72…`** and independent disposition **`ced5f0a3…`** resolve saved parser/class/process/provenance consistency only. Final author raw DATA **`3d56f8e1…`**, independent raw DATA **`008ce575…`** and numerical DATA **`277b6a70…`** bind the completed finite review. They do not overwrite the initial screen, waive the new risk, identify its cause, verify final original points or establish global source correctness.

Final author, independent raw and numerical DATA checks reconcile all 3,218 saved classifications, native-parser scalars, references, nonclock tuples/signatures and retained startup contexts against accepted AB5 self. Both arms retain four reference-classified wrong results and seven errors. The reference discrepancies remain `emfl050_5_5`, `ex7_3_5`, `hybriddynamic_fixedcc` and `hybriddynamic_varcc`, with reference/tolerance/solution responsibility unresolved. The errors remain four unsupported `tanh` readers (`ann_compressor_tanh`, `ann_cumene_tanh`, `ann_fermentation_tanh`, `ann_peaks_tanh`), unsupported vararg in `fuzzy`, and numerical LP errors in `batchs201210m` and `wastewater12m2`. No new recorded correctness/parser/provenance contradiction is established. Known reference, reader, numerical-LP and API qualifications remain; finite DATA acceptance is neither global bug freedom nor fresh final original-point replay or source release.

The complete 741-line source assessment (`b94802c8…`) and particular clear-loss investigation (`6cbee0df…`) found no demonstrated new bug or supported material speed revision. Current sense/row/dimension guards precede ownership. Genuine constant FIXED extras and original removed-owner metadata are explicitly checked; nonconstant aggregates and unsupported native stores refuse.

Recognition/ownership/template traversal has **one 200,000-visit account**. The evaluator has a **separate 200,000-visit account**, initialized once and shared across all diagonal candidates. Fixed-size log/exp inner loops are not individually charged. Stop checks are cooperative; these accounts are not a total CPU, hard-wall-time or marginal-cost bound. Conservative syntax or interval refusal does not establish a material missed official case. Cheap original MAX main refusal does not prove copy inactivity or zero overhead. The clear crude-oil loss and other timing, quality and process causes remain unknown. No source, cap, order, copy or tolerance variant, or extra experiment, is supported by this diagnosis.

## Historical a767 result: separate source and profile

Historical performance on old baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b` and old feature `8386e51a6c3f745a66ec283ad7ab838642eb0eb7` remains preserved. The old recommendation was OFF. Used runs are baseline-only control [40555497107](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40555497107) and feature [40578050914](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40578050914), with original stored base/noise 40077599340 and the actual old 48-worker pinned profile.

That old feature run retained a small real `nvs09` improvement: 37→0 nodes and 0.12→0.06 CSV seconds (raw `0.115465962→0.064346440`). Full/common-finished time SGM ratios were about `0.999727/0.999247`, with no clear new completion. The two borderline proof losses remain: `crudeoil_lee2_09` 59.87 s/204 nodes→LIMIT 60.08 s/119 nodes, and `crudeoil_lee3_05` 59.77 s/413 nodes→LIMIT 60.08 s/225 nodes. Incumbents were unchanged and proof bounds remained valid. The unchanged-baseline control reproduced both losses, providing bounded execution context without a unique causal explanation or a zero-cost claim. Copied activity and marginal feature cost remain unmeasured.

The historical audit found no new correctness/process anomaly or actual-wall slowdown exceeding both 2× and 5 seconds; five inherited wrong cases and seven errors retained their classifications. It also retained five worse incumbent outcomes, including lost reports on `mpbp_31`, `parabol5_2_4` and `telecomsp_njlata`, and 82 weaker bounds. Final/primal mean gaps worsened. The old OFF judgment preserved the valid method and small target benefit while rejecting a broad default-on claim. These old measurements are **HISTORICAL** evidence.

Those older 48-worker borderline/control observations are **not explanations or reclassifications of the current AB5 clear crude-oil loss**. Current self/control solve that case. The archived old body, root decision and raw data remain unchanged and unrescored.

The intermediate 820 feature package `5ee22a5b…` was never server-measured. Rejected 820 core comparison40742083242 remains separate history; old-to-AB5 comparison40771432260 is transition provenance only. No historical source, control or noise provides the current BASE or a bridge comparison.

Current OFF preserves the valid diagonal method and small singleton benefit while retaining the unexplained CLEAR crude loss, two separate borderline losses, all three costs, 298 adverse quality cases and the new watchdog risk. The actual net finish change is −3 and clear-only net is −1; full time exceeds 1.01 and the ON loss gate fails. No unique timing/hardware cause, statistical independence, variation distribution, global bug freedom, universal copy inactivity, zero overhead or combined-feature benefit is claimed. The [campaign report PR](https://github.com/sergey-gusev94/minlp-bench/pull/1) retains current data and historical epochs. Keep default `FALSE` and PR #7 open and unmerged; this performance judgment adds no gate for unrelated qualified jobs.
