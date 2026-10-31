Complete small bounded positive-definite integer quadratic optimization with exact rational LDL sphere search. A finished search excludes every strict improvement of an exactly feasible seed. Retained current-source inequalities, contained boxes/types, a proportional objective and the complete rational witness authorize fixing only integer coordinates. Unsupported or incomplete work returns to ordinary SCIP.

The current corrected-source recommendation is **ON as an explicit Protocol §4 judgment override**. The strict numerical default remains **OFF**: the unrounded full-set ratio **1.0101338957715873 is strictly greater than 1.01**. It is not rounded down and the threshold is not changed. The override favors material gains on the unchanged 15-case family—**23.10→0.62 recorded seconds, saving 22.48 seconds**, with nine positive searches reduced to zero—while retaining both actual proof losses, five elapsed costs, 304 adverse quality cases and a new watchdog risk. A full-library net time win is **not established**. This recommendation changes neither source nor switch default: `FALSE` remains the default and PR #3 stays open and unmerged.

The producer requires strong-dual permission and a static model with the admitted stock-handler semantics. Its exact kernel is unchanged. Callback-free raw original/current AST and linear-row witness replay precedes fixing, visiting every operand including canceled zero-factor children. Literals, converted coordinates and intermediate values must be finite and below `SCIP_INVALID`; original/global/local boxes and raw row sides must pass ordinary scalar feasibility checks. Replay shares the depth-64 and 200,000-operation proof budget, with a final stop check. It is a conservative numerical witness check, separate from exact rational optimality, and does not claim bit-identical native evaluation.

A copied-plugin marker and public sub-SCIP depth guard refuse ordinary copied proof work before capture/search. A fresh depth-zero auxiliary factory is not universally identified; the known affine LP-row factory fails the positive-definite contract before enumeration. Registration, capture/refusal and marginal copied work are not claimed absent. Arbitrary mutation of the proof source during publication is outside the static-problem contract.

Current candidate: `848168cec8078789386ca6741e0134217fcef0d0`, published branch `feat/integer-quadratic`, local qualification branch `epoch/ab5/integer-quadratic`. Current baseline: `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf`. The PR targets `baseline/corrected-20261028` at that exact commit, keeping core fixes outside the feature diff. The sole candidate option is `presolving/integerquadratic/enabled=TRUE`; BASE options are empty.

## Current AB5 local qualification

Both fresh exact-head Debug and Release suites pass **30 groups per mode**. The actual candidate tests and native runs execute `848168cec8078789386ca6741e0134217fcef0d0`; the baseline runs execute AB5. Each mode has three enabled targets (`nvs18`, `nvs23`, `nvs24`) reaching objective/bound −778.4, −1125.2 and −1033.2 with zero search nodes, plus five four-observation OFF groups. Each group has two AB5-baseline and two disabled-candidate runs, giving **20 OFF observations per mode** and **46 main native records overall**. The groups match status, objective, bound, nodes, every printed integer column of all nine native LP rows, first/final root LP summaries and conditional Safe Bounding counters. The retained main native logs contain no matching original-best/original-problem feasibility warning. These selected correctness and counter checks are not timing evidence.

The focused domain fixture retains actual `LOG−LOG` cancellation as a zero product carrying `LOG`: invalid and valid post-simplification points are checked, and a supported native call makes no optional fixing after the marker is attached. This is an integration outcome, not a traced parser branch or a pre-simplification runtime oracle. The raw overflow fixtures use finite stored operands and preserve the finite `2^300` activation control.

The earlier 820 qualification preserved a baseline Debug `nvs24` negative-elapsed-clock assertion, its failed log and partial receipt, followed by a fresh complete four-observation control group. Those records remain historical and are not relabeled as fresh AB5 execution or as timing evidence.

The fresh exact-head author qualification and two final independent composition/runtime reviews, including GPT `gpt-6.1-sol`, pass. The original feature mathematics and legal fixtures carry by exact full feature-patch identity. The AB5 rebase changes no feature production or test source; all 36 corrected-core input blobs are checked. Build, source, object, binary and actual native invocation identities remain bound in the release records. Local qualification supplies no server speed or default recommendation.

The corrected core retains three documented inherited numerical LP ERROR outcomes and one normal time limit. Their numerical/backend causes remain unresolved; the overall 62-case diagnostic is not a PASS, and printed agreement does not prove identical internal LP data. The documented historical clock-assertion cause remains unclassified. The reviews also retain their limits for custom plugin handlers and fixed-variable graph bookkeeping. The public checked-status/lock-lifecycle API defects remain unfixed: the bounded investigation found no current campaign trigger or Release wrong answer, but did not prove those paths unreachable in every solve. These bounded approvals do not establish corpus-wide correctness, comprehensive callback coverage or global bug freedom.

The exact author receipt is `feature-requalification-ab5/B/ready/integer-quadratic-848168ce.json`. The fresh final reviews are `feature-review-sol-ab5/integer-quadratic/receipt.json` and `review-independent/feature-rebase-ab5/integer-quadratic/receipt.json`. Their hashes and the exact executed-head bindings are recorded in the publication manifest.

The unchanged 15-name structural declaration includes `nvs03`, `nvs10`, `nvs11`, `nvs12`, `nvs13`, `nvs15`, `nvs17`, `nvs18`, `nvs19`, `nvs23`, `nvs24`, `st_miqp1`, `st_test6`, `st_testgr1` and `st_testph4`. It screens 1–10 declared integer/binary coordinates in finite boxes within [−1e6,1e6], supported scalar quadratic rows, at most 24 source constraints including a free objective carrier, and a strictly positive-definite signed objective. It retains seed/resource and stricter publication refusals. The declaration is prospective coverage, not a claim that all members activate.

## Current corrected-source measurement

The completed [corrected-source run 40823027721](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40823027721) used harness `255831890a6a446257916e8f9e2df039976a9456`, full 1,609, 60 seconds, 24 workers, automatic placement (`cpus:null`), 16,000 MB, recipe `ec76801e5129` and no fresh BASE. All 1,609 BASE raw objects/lines and 16,090 CSV/reference fields match accepted [AB5 self-comparison 40779254550](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40779254550) own BASE exactly. Freeze receipt `aefbdd9f…`, ledger row 44, acknowledgement `cf7d1adb…` and annotated baseline tag object `b0175d15e49f19ee8fde6ecb7bcd66b28cd6edfb` bind AB5. That self supplies the sole current comparison BASE and matching original-15 noise. Old a767/820 scores, noise and ON advice are not promoted into this epoch. Automatic placement establishes no observed affinity, occupancy or isolation.

Official shifted means use rounded CSV wall times, a one-second shift and 60-second charges for unfinished cases. Ratios subtract the shift from each geometric mean before division. Precise raw walls and summary scores remain separate.

| Scope | Finishes, BASE → CAND | Shifted geometric means, seconds | Ratio | Common-finished ratio |
| --- | ---: | ---: | ---: | ---: |
| Full 1,609 | 798 → 796 | 13.039947504235 → 13.172092973110 | 1.010133895772 | 1.028005045310 over 796 |
| Original 15 | 15 → 15 | 0.706097247164 → 0.041110124183 | 0.058221617982 | 0.058221617982 over 15 |

## Strict numerical default OFF; explicit ON override

The exact full ratio **1.0101338957715873** exceeds **1.01** by **0.0001338957715873**, or **0.01338957715873 percentage points**. Actual finish net is −2; excluding only the two borderline flips gives clear net zero. The strong cohort ratio does not by itself pass the full guard. The numerical default stays **OFF**, with the immutable metrics and fixed threshold unchanged.

The accepted **ON** advice is a source-specific §4 override for concentrated family gains. It favors multiple predeclared multi-second targets and nine search eliminations, supported by the exact method and current control target behavior, despite the strict guard miss. It also accepts the current cutoff-loss context as a **bounded baseline-execution explanation** for the loss condition. That is not equality of outside scalars/processes/times, a unique cause, zero marginal cost, automatic waiver or deletion of actual losses. Full-library net speed improvement is not demonstrated; every counterexample below remains part of the judgment.

The original selector stays **15 names**, SHA256 `8c9301f43640f4600f2ab89b3e291196f73d53cfd274728bfd3bdd1bcf96cc13`. All 15 stay solved, including seed/resource/publication refusals. Cohort/common-15 ratio is **0.058221617982342544**, versus matching 15-case self **1.0004405673695942** and current control **1.0369789789297308**. Separate full-self/common-798 ratios **1.000224477363 / 1.000615502819** do not replace this cohort calibration.

Rounded recorded target totals fall **23.10→0.62 seconds**, saving **22.48 seconds**; current control totals **24.61 seconds**. These are descriptive sums, not parallel-run duration, marginal feature cost or full-set net savings. Every original row remains:

| Original target | CSV seconds, BASE → CAND | Nodes, BASE → CAND |
| --- | ---: | ---: |
| `nvs03` | 0.03 → 0.03 | 1 → 1 |
| `nvs10` | 0.03 → 0.03 | 1 → 0 |
| `nvs11` | 0.06 → 0.03 | 1 → 0 |
| `nvs12` | 0.11 → 0.03 | 5 → 0 |
| `nvs13` | 0.31 → 0.03 | 21 → 0 |
| `nvs15` | 0.06 → 0.06 | 1 → 1 |
| `nvs17` | 1.97 → 0.03 | 90 → 0 |
| `nvs18` | 0.56 → 0.03 | 62 → 0 |
| `nvs19` | 2.87 → 0.03 | 167 → 0 |
| `nvs23` | 5.42 → 0.06 | 343 → 0 |
| `nvs24` | 11.48 → 0.06 | 986 → 0 |
| `st_miqp1` | 0.03 → 0.03 | 0 → 0 |
| `st_test6` | 0.03 → 0.03 | 0 → 0 |
| `st_testgr1` | 0.11 → 0.11 | 12 → 12 |
| `st_testph4` | 0.03 → 0.03 | 1 → 1 |

Nine positive node counts become zero: `nvs10`, `nvs11`, `nvs12`, `nvs13`, `nvs17`, `nvs18`, `nvs19`, `nvs23`, `nvs24`. Two cases were already zero (`st_miqp1`, `st_test6`), and four retain positive counts (`nvs03`, `nvs15`, `st_testgr1`, `st_testph4`). This is **not 15 activations**. Current control retains 986/343 nodes on `nvs24`/`nvs23` at 12.38/5.72 seconds, against candidate 0/0 nodes at 0.06/0.06. Local exact-option activations corroborate the mechanism separately from official runtime telemetry.

`nvs11` reports slightly different accepted objective/bound values **−431.000000000003→−431.0**, against reference −431.0. No universal identical-point or identical-scalar claim is made. Full classes are 798→796 solved, 800→802 limited, zero unverified in both arms, four reference-classified wrong results and seven errors in both arms. There is no new completion.

Both actual proof losses are outside the 15 and borderline because BASE proves after 55 seconds. They retain their BASE incumbents but stop with open bounds:

| Borderline proof loss | CSV seconds, BASE → CAND | Nodes, BASE → CAND | Unchanged incumbent | Candidate open bound |
| --- | ---: | ---: | ---: | ---: |
| `blend480`, maximization | 58.99 → 60.06 | 7,357 → 6,609 | 9.2266004024255 | upper 9.69524830608887 |
| `fo8`, minimization | 58.48 → 60.10 | 65,082 → 60,352 | 22.3818959431557 | lower 19.8549499776868 |

Precise BASE/CAND times are 58.991453619907/60.055505522992 and 58.482892645057/60.099121346837 seconds. Both actual losses remain in full counts and review, with unknown individual cause and feature contribution.

Completed [unchanged-AB5 control1 40817702688](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40817702688) loses exactly these two proof **classes**. Every one of the **1,594 outside-cohort candidate classes** matches the control's class. `fo8` also matches bound and nodes; `blend480` has different proof progress. This evidence is accepted only as a **bounded baseline-execution explanation for the loss condition**, not scalar, process, time or execution equality. Class agreement does not waive any quality/process deficit or identify a unique source/hardware/load cause or marginal feature cost.

Control1 has full finishes 798→796, full ratio **1.013707254781** and common-796 ratio **1.037971398631** without this feature. Its separate temporal context helps assess the small guard miss without replacing noise, adjusting scores or estimating a variation distribution. Cached BASE counts once: self has two actual fresh arms and control1 adds one fresh baseline CAND; feature CAND is not another baseline replicate. No second-control result, independence, confidence interval or historical rescore is assumed.

All 1,609 uncapped raw wall pairs retain five elapsed costs above five seconds, all outside the original 15:

| Instance | Actual wall seconds, BASE → CAND | Added seconds | Unchanged nodes |
| --- | ---: | ---: | ---: |
| `kriging_peaks-full050` | 44.829637683 → 52.245190876 | 7.415553193 | 3,661 |
| `truck` | 99.254649077 → 104.920704571 | 5.666055494 | 0 |
| `telecomsp_nor_sun` | 100.301211973 → 105.826815317 | 5.525603344 | 0 |
| `squfl025-030` | 42.215802455 → 47.480840669 | 5.265038214 | 10,250 |
| `pedigree_ex485` | 53.433378971 → 58.602962315 | 5.169583344 | 1,205 |

None meets both strict severe conditions, more than 2× BASE and more than five added seconds. Their exact causes remain unknown; none is erased, automatically attributed to baseline variation or offset by summing isolated target gains.

All **800 paired limits**, including 757 finite saved references, remain in the audit. **33 incumbents worsen and 289 bounds weaken: 304 distinct adverse cases after 18 overlaps, all outside the original 15 and none inside.** Parsed incumbents stay **633→633**; no incumbent appears/disappears and no finite bound disappears. There is **no directional paired-limit improvement**.

| Full/outside paired-limit mean | BASE | CAND |
| --- | ---: | ---: |
| Final gap | 0.646783187144 | 0.650582386005 |
| Primal-reference distance | 0.326066380144 | 0.327980420816 |
| Dual-reference distance | 0.510594467222 | 0.513575008794 |

All three means worsen. All 15 solved targets have no paired-limit row, so their gap means are N/A. Solved→limit loss deficits are separate from these means. Every adverse scalar, sense, reference, availability flag, process, raw line, wall, node and gap remains in the complete tables. Outside class agreement and the positive recommendation waive none of this measured deterioration.

`acopf_caseactivsg25k_qcqp` has a genuinely **new watchdog kill**, absent from both accepted self kill sets. BASE returns normally limited at **118.159456667 seconds**, solver time 115.31, with zero nodes and no objective/bound. CAND is killed at **120.140595589 seconds** (return code −9), with no final parsed tuple. Its +1.981138922-second increase is below five seconds, but the new process/final-field risk remains adverse despite ON. Its cause and marginal feature cost remain unknown.

The saved linear violation **0.0361582299280353** belongs to an initial candidate rejected **before** presolving, followed by four fast rounds and symmetry start at 21.8 seconds. It is not an accepted integer-quadratic incumbent or certificate. Six known startup frames are individually matched to saved self lines; missing normal full stdout prevents saying this warning never occurred earlier. Prior kills or equal limited classes are not waivers.

Initial mechanical screen **`8d279566…` remains UNRESOLVED**, unchanged. Own current author disposition **`7da746ff…`** and independent disposition **`c0bf52f9…`**, followed by final author raw DATA **`c0c7a63c…`**, **ACTIVE independent raw v2 `05c03721…`** and numerical DATA **`ddab1edb…`**, resolve saved parser/class/process/provenance consistency only. They do not overwrite the screen, waive the new kill, identify its cause, verify final original points or establish global bug freedom.

Author role addendum **`aaecf622…`** binds the active v2 independent receipt and its preserved v1 predecessor. V2 corrects receipt-only cohort/label template prose, including the prior incorrect cohort counts and Discopt label. Underlying raw lists, classes, quality, process calculations and numerical metrics are unchanged. **V1 is historical metadata, not the active independent DATA receipt**; no extra execution or decision event is created.

Final author, ACTIVE independent raw v2 and numerical DATA checks reconcile all 3,218 saved classifications, native-parser scalars, references, individual nonclock tuples/signatures and retained startup contexts. Both arms retain four reference-classified wrong results and seven errors matched to accepted AB5 self. The reference discrepancies remain `emfl050_5_5`, `ex7_3_5`, `hybriddynamic_fixedcc` and `hybriddynamic_varcc`, with reference/tolerance/solution responsibility unresolved. Errors remain four unsupported `tanh` readers (`ann_compressor_tanh`, `ann_cumene_tanh`, `ann_fermentation_tanh`, `ann_peaks_tanh`), unsupported vararg in `fuzzy`, and numerical LP errors in `batchs201210m` and `wastewater12m2`. No new recorded correctness/parser/provenance contradiction is established. Known reference, reader, numerical-LP and public-API qualifications remain; finite DATA acceptance is not fresh final original-point replay or global solver correctness.

The full 736-line source/mathematical assessment and independent review found no demonstrated new bug or supported substantial further revision. Original limits of at most 11 variables and 24 rows, and the feature's own copied-plugin/public-depth guards, precede capture/search. Exact LDL optimality remains separate from **pure raw original AND current all-operand AST checks plus linear-row replay before integer fixings**. Zero-scaled and power-zero children are visited. Finite arithmetic strictly below `SCIP_INVALID`, scalar sides and original/global/local boxes qualify the numerical witness without claiming bit-identical native callback evaluation. Only exactly representable integer coordinates are fixed; SCIP retains continuous carrier, objective bounds and result publication.

The shared 200,000 proof/replay checkpoints, 4,096-bit checked stored rationals, depth 64, 78 terms and 16,384 sphere trials cause safe refusal. Linear replay entries and owner lookups **are charged**; another feature's uncharged-row caveat is not imported. Larger arithmetic temporaries can precede stored-result checks. These cooperative per-attempt limits are not total-parent wall-time or marginal-cost bounds. Own copy marker/public positive sub-SCIP depth refuse ordinary copied proof work, but a fresh depth-zero auxiliary factory is not universally identified. The known affine LP-row factory declines the positive-definite contract before enumeration while capture/registration/refusal cost remains possible.

No universal main-only, callback or zero-cost policy is inferred. Complete official activation/fresh-factory traces and exact outside timing, quality, watchdog and marginal integration costs remain uncertain. No seed, order, cap, copy, tolerance or other source variant, or additional trace experiment, has an established material trigger or is requested.

## Historical a767 measurements: unchanged and unrescored

Every result and recommendation below belongs to baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b` and historical feature candidate `e7656bcdfcac49d6eeed20e714bc23d7b609976e` (with any earlier candidate explicitly named). Those source/profile-specific measurements remain USED provenance. They do not establish performance for AB5 source `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf` or candidate `848168cec8078789386ca6741e0134217fcef0d0`. The current AB5 comparison is separate; these older scores do not supply its recommendation.

## Historical a767 protocol decision: ON, overriding the raw completion-count default

The historical accepted recommendation was **ON** for historical candidate `e7656bcdfcac49d6eeed20e714bc23d7b609976e`. The decision retains these runs in chronological order:

1. [Initial feature run 40530506259](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40530506259), exact b670, remains USED evidence of the initial numerical/copy scope.
2. [Baseline-only control 40555497107](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40555497107), exact frozen baseline a767 with no feature, supplies diagnostic context. It does not replace the stored comparison baseline or original noise reference.
3. [Final feature repeat 40558754978](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40558754978), exact e765, measures the combined numerical-witness and main-instance scope qualification. The LDL kernel and 15-name structural cohort remain unchanged.

The final run used `solver=scip`, `candidate=feat/integer-quadratic`, `base=baseline`, `set=full`, `time_limit=60`, the exact candidate option above and all other defaults: 48 workers, no base options and no `fresh_base`. Stored baseline 40077599340 was reused with identical raw base CSV fields.

All 15 declared targets remain solved and reproduce the initial rounded times. Their one-second-shift time SGM ratio is 0.053275848422 versus the original self-cohort ratio 1.0012670768. Nine targets' positive search counts drop to zero. For `nvs24`, time drops 13.34→0.06 seconds and nodes 986→0, with objective and bound −1033.2. Full/common-finished SGM ratios are 0.996207040545/0.989745509754. No new wrong classifications, errors, or actual-wall slowdowns above both 2x and 5 seconds were found; the five wrong and seven error classifications remain inherited.

The raw full-set verified count decreases 796→795, so the numerical completion-count default is OFF. Root explicitly overrides that default based on the large target speed gain, reviewed source contracts and the baseline-only explanation of this actual remaining loss:

| Instance | Stored baseline seconds / nodes | Final feature class / seconds / nodes |
| --- | ---: | --- |
| `crudeoil_lee2_09` | 59.87 / 204 | limit / 60.06 / 131 |

The incumbent remains 101.174566259022, while the open maximization upper bound is 102.800238963156. The baseline-only control also lost this proof (60.06 seconds, 145 nodes), with no feature enabled. This demonstrates a baseline-level difference between executions; it does not identify a unique cause, establish random noise or quantify marginal feature cost.

`crudeoil_lee3_05` recovered relative to the initial/control losses (final 59.63 seconds, 413 nodes versus stored 59.77 seconds, 413 nodes). Packing remains limited in the final feature run (60.05 seconds), although it finished near the cutoff in the control. Neither difference is credited to the scope qualification. Ordinary copied sources are excluded, but a fresh depth-zero affine LP factory can still incur bounded capture/refusal work before failing the positive-definite contract. Registration/dispatch and residual integration cost remain unquantified.

The [campaign report](https://github.com/sergey-gusev94/minlp-bench/pull/1) retains all initial/final outcomes, both scope reasons, the 3218-row raw audit, the independent source assessment and these decision limits. No wrong-optimum, supersession, policy-caused recovery, new-completion, zero-overhead, adjusted-baseline or combined-feature claim is made. At that stage no further identical repeat was authorized. That historical decision left the default disabled and the PR unmerged.

The intermediate 820 feature package `8ce3824e…` was never server-measured. Rejected 820 core comparison40742083242 is separate history; old-to-AB5 comparison40771432260 is transition provenance only. Historical ON is retained as history, not automatic promotion of the old score, control or noise into this epoch.

Current ON is the stated **§4 override of strict numerical OFF for this exact source/run**, not an arithmetic pass or demonstrated full-library net win. It preserves the material prospective family benefit alongside both actual losses, all costs, quality deterioration and new process risk. Default stays `FALSE`; PR #3 stays open and unmerged. No unique timing/hardware cause, adjusted score, statistical independence, variation distribution, zero overhead or combined-feature benefit is claimed. The [campaign report PR](https://github.com/sergey-gusev94/minlp-bench/pull/1) retains current and historical evidence; unrelated qualified jobs do not wait for this publication.
