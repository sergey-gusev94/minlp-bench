# Corrected SCIP reflection 40801619924: complete recorded-data audit

Assigned raw, reference, native-parser, classification, scalar, process and provenance checks PASS within the recorded-data contract. Solves increase from 798 to 803. All five clear gains lie in the fixed six-instance cohort and report zero candidate nodes. There are no lost completions or new wrong/error cases. Four inherited reference/tolerance flags and seven inherited errors remain individually explicit.

All 1609 uncapped wall pairs were checked. No case meets both CAND > 2 × BASE and CAND − BASE > 5 seconds. Acopf70k is the sole increase above five seconds: normal BASE return at about 68.3 seconds becomes a killed CAND at about 120.24 seconds. Frozen self407792 CAND also has that kill. This historical context neither explains nor erases the current paired cost. All 76 adverse quality cases remain. This audit gives no performance/default recommendation.

## Exact source, files and current reference

Candidate `fc8cc5ddb83f7badba4db4919b558c117daddb2a` uses sole option `presolving/reflectionrescue/enabled=TRUE`. BASE is accepted AB5 `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf` with empty options. The source epoch is `scip-corrected-ab5d7f0d`. Actual metadata records harness `255831890a6a446257916e8f9e2df039976a9456`, full 1609, 60 seconds, 24 workers, automatic placement (`cpus:null`), memory 16000 MB and no fresh BASE. Every raw record explicitly contains `cpu:null`. Physical placement, occupancy and isolation are not inferred.

Four protocol files are under `/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-corrected-ab5d7f0d/scip-reflection-rescue/40801619924/`. Raw is `/home/sgusev/work/minlp-campaign/downloads/40801619924/bench-40801619924/results.jsonl`, SHA-256 `19b1781cc56f10733903fcc89a7fe1551cd9a36ccafb6c064aecdb0439935484`. Metadata SHA-256 is `ca5d9c8c14bc97e9c4caf8e83826f471df1a0445dd96c3d32f250127ba93e6a1`. All four report files match external originals byte for byte. actual-input-hashes-v1.json binds the actual bytes before the complete audit.

Every BASE raw object, raw line and BASE/reference CSV field exactly equals frozen own-self407792 BASE. Its canonical raw, line and CSV identities are f51ef606, 4a03d611 and 573bc864. Directory, whole-self measured finish, source/profile, host/platform and recipe ec76801e5129 agree. This is one reused BASE observation. The current server window is `2026-10-28T23:04:50.118190` to `2026-10-28T23:42:41.096496`, retained verbatim without a time-zone conversion or identical-execution assumption.

Actual freeze aefbdd9f and ledger acknowledgment cf7d establish the current reference. Old a767 BASE 40616061160, old 400775 noise, rejected 820 data and prior comparison CAND are not substituted. Old reflection head 88146787, measurements 40548556025/40555497107, control context and prior judgments remain immutable historical roles. This is new corrected-source evidence, not a rescore of those records.

## Original cohort and reused qualification

The six-instance original affected file and declaration copy remain SHA-256 `2dcea07cf86f1a6f8a811fe33454f20062501b8056f0a2c611b33114e1ed3016`. Every name, refusal, cost and adverse outcome remains charged; all 1609 full cases stay primary. Membership was not selected after results.

Preparation 5ded4a50 and additive submission binding bc2bf4d2 retain the submitted ready, declaration, source body, current whole reviews fe1e7d1e and bd589bdc, author qualification a1e3ba76, factual reader ca183f25 and actual submission 59f68682 as distinct roles. Earlier draft/pending/pre-freeze fields stay historical. Existing exact-source mathematical, native activation and default-OFF qualification is reused without source review, proof, census, tests, probe or solver run. No unrelated main-only scope or attainer policy is imported from another feature.

The saved raw schema has no complete feature activation, copied-model or whole-call trace. It cannot establish every optional call, global nonactivation, identical execution or zero overhead. No concrete new implementation defect or justified variant is exposed by these scalar observations. No additional experiment is introduced.

## Full classifications, scalars and native processes

Native parser 2 and all checker/tolerance/gap/score functions are extracted from recorded Git object `255831890a6a446257916e8f9e2df039976a9456:bench.py`, with full-set and reference pins from that revision. The mutable working checker is not substituted. All 3218 classifications, CSV scalar/reference fields and summary entries reconcile. No nonfinite scalar, negative time, invalid node count, own-incumbent/bound inconsistency or process/class mismatch was found. Valid negative values remain intact.

| Class | BASE | CAND |
| --- | ---: | ---: |
| solved | 798 | 803 |
| unverified | 0 | 0 |
| limit | 800 | 795 |
| wrong | 4 | 4 |
| error | 7 | 7 |

BASE has 1602 zero-return records, two return-code 255 LP errors and five kills. CAND has 1601 zero-return records, the same two LP errors and six kills. The five unsupported-reader cases return zero and classify as errors. All are retained in the score and actual wall scan.

All 25 retained tails replay the native parser with every returned field matching. Seventeen saved banners identify SCIP 10.1.0 and SoPlex 8.1.0; NoGitInfo is not a unique source identity. Run/build metadata binds source. Ordinary full logs and final original point vectors are absent for many normal solves, so universal original-point replay or global solver correctness is not claimed.

## Individual inherited flags and errors

For all 11 wrong/error cases, both current arms match accepted self BASE classification, status, objective, bound, nodes, return code and killed state. Each error signature is checked separately. All four reference/tolerance flags remain below:

| Case | Reported objective = bound | Saved primal / dual | Nodes |
| --- | ---: | --- | ---: |
| emfl050_5_5 | 18.9135980590373 | 18.91165289 / 18.91340776 | 1.0 |
| ex7_3_5 | 1.20596419925727 | 1.20687143 / 1.206653048 | 6695.0 |
| hybriddynamic_fixedcc | 1.47352686807125 | 1.473777778 / 1.473777778 | 1.0 |
| hybriddynamic_varcc | 1.53587537971815 | 1.536415161 / 1.536415161 | 1273.0 |

Recorded tolerance is 1e−6 plus 1e−4×max(1, |reference|). Emfl050_5_5 reports a value above its saved primal threshold; ex7_3_5 and both hybriddynamic cases fall below their saved dual thresholds. The audit preserves those labels without deciding whether solver tolerances, reference data or the solution explains them.

Ann_compressor_tanh, ann_cumene_tanh, ann_fermentation_tanh and ann_peaks_tanh retain unsupported:tanh diagnostics. Fuzzy retains unsupported:vararg-expression diagnostics. Batchs201210m retains unresolved LP 2021 at node 688 with parsed primal 2295891/dual 2287345; wastewater12m2 retains LP 8016 at node 1616 with primal 2354.342/dual 693.0847. Both LP cases return 255. All signatures and tuples match accepted self; there is no blanket numerical-policy waiver. Bounded numerical and checked-API source limitations are not relabeled fixed or globally bug-free.

Seven saved initial-candidate rejection frames occur on saa_2, arki0018 and acopf_case13659pegase_qcqp in both arms, plus acopf70k in CAND. Literal lines match accepted self in retained-warning-reconciliation-v1.json. These are startup rejection messages in limited/killed models, not original final-point checks or final infeasibility certificates. Missing normal logs prevent a global warning-absence claim.

## Every cohort result and timing metrics

Official performance scores use rounded CSV times, charge 60 seconds to unfinished cases and subtract the one-second shift before a ratio. Precise raw-wall summaries are separate checks. ROOT metrics remain immutable and are bound additively.

| Scope | Finishes | Ratio | Common-finished ratio |
| --- | ---: | ---: | ---: |
| Full 1609 | 798 → 803 | 0.987753980136 | 1.001023105131 over 798 |
| Original 6 | 1 → 6 | 0.010157183715 | 0.193548387097 over 1 |

Matching self407792 calibration on these same six names is 1→1 finishes, full-cohort and common-finished noise both 1. Sporttournament08 is the sole common self finish at .31/.31 CSV seconds. Full-self calibration is distinct; old-source noise or a historical bypass is not used.

| Case | Actual seconds BASE → CAND | Objective BASE → CAND | Bound BASE → CAND | Nodes BASE → CAND | Raw lines |
| --- | ---: | ---: | ---: | ---: | --- |
| autocorr_bern25-19 | 60.09090582211502 → 0.16415607510134578 | -14304.0 → -14644.0 | -46234.0 → -14644.0 | 78.0 → 0.0 | [B1443/C3018](/home/sgusev/work/minlp-campaign/downloads/40801619924/bench-40801619924/results.jsonl:3018) |
| autocorr_bern25-25 | 60.10561779001728 → 0.21411930909380317 | -8836.0 → -10664.0 | -52156.0 → -10664.0 | 21.0 → 0.0 | [B610/C2182](/home/sgusev/work/minlp-campaign/downloads/40801619924/bench-40801619924/results.jsonl:2182) |
| autocorr_bern30-23 | 60.140087958890945 → 0.3144603190012276 | 0.0 → -30460.0 | -178525.750566896 → -30460.0 | 5.0 → 0.0 | [B177/C1761](/home/sgusev/work/minlp-campaign/downloads/40801619924/bench-40801619924/results.jsonl:1761) |
| autocorr_bern35-18 | 60.089857259066775 → 0.26422882708720863 | -5768.0 → -31168.0 | -180516.888888889 → -31168.0 | 6.0 → 0.0 | [B718/C2298](/home/sgusev/work/minlp-campaign/downloads/40801619924/bench-40801619924/results.jsonl:2298) |
| autocorr_bern35-26 | 60.147345087025315 → 1.1152843809686601 | -37728.0 → -55288.0 | -392084.329411767 → -55288.0 | 1.0 → 0.0 | [B1457/C3031](/home/sgusev/work/minlp-campaign/downloads/40801619924/bench-40801619924/results.jsonl:3031) |
| sporttournament08 | 0.3143887408077717 → 0.06393548706546426 | 24.0 → 24.0 | 24.0 → 24.0 | 1.0 → 0.0 | [B204/C1801](/home/sgusev/work/minlp-campaign/downloads/40801619924/bench-40801619924/results.jsonl:1801) |

The five gained autocorrelation cases have candidate objective equal to candidate bound, pass the saved references and have zero candidate nodes. All finishes are below 55 seconds, so no gain is borderline. Sporttournament08 remains solved. No lost completion or out-of-cohort gained finish occurs. Raw records lack full activation traces and final original assignments, so these reported presolve outcomes are not independent per-instance mathematical reproofs.

## Every uncapped cost and kill

Every actual wall and class participates in the strict severe scan. None meets both thresholds. The only increase above five seconds remains:

| Instance | Actual seconds | Increase | Ratio | Process BASE → CAND |
| --- | ---: | ---: | ---: | --- |
| acopf_caseactivsg70k_qcqp | 68.2986763950903 → 120.23865706380457 | 51.939980669 | 1.760482976 | rc0, killed=False → rc-9, killed=True |

Acopf70k BASE has parsed time-limit status, solver time 60.11, zero nodes and no incumbent/bound at 68.2986763950903 actual seconds. CAND has no parsed final status, objective, bound, node or solver time and is killed at 120.23865706380457 seconds. Its retained text reaches symmetry processing. Accepted selfCAND also has that kill at 120.24788447911851 seconds. It is not a new kill name against self, but it is a normal-return-to-kill change in this measured pair. The 51.93998066871427-second elapsed cost remains explicit.

Both arms also kill acopf_case13659pegase_qcqp, arki0018, parabol_p, radar-3000-10-a-8_lat_7 and saa_2. Candidate has the accepted self six-name kill set; actual BASE has five, excluding acopf70k. Matching names or counters cannot establish identical execution or identify an optional-feature, dispatch/registration or scheduling cause. The cause remains unresolved; neither a blanket noise explanation nor zero-overhead claim is made.

## Every paired-limit quality row

There are 795 paired limits and 752 known-reference pairs. Every saved summary value recomputes exactly:

| Quantity | BASE | CAND |
| --- | ---: | ---: |
| Parsed incumbents | 628 | 629 |
| Mean final gap | 0.645325187597 | 0.644754071894 |
| Mean primal gap | 0.325139715702 | 0.324435600585 |
| Mean dual gap | 0.508677528843 | 0.508787391799 |

Incumbents improve, worsen, match or are absent in both on 5/2/622/166 cases. Bounds do so on 42/75/618/60 cases. Two worse incumbents and 75 weaker bounds overlap on kall_circles_c6b, giving 76 directional adverse cases. Every row appears in all-adverse.md with direct original-sense values, references and raw anchors. All 795 paired records retain finite/missing flags, nodes, gaps and processes.

Kall_circles_c6b has worse finite incumbent 1.97359951601616→2.15826014676347 and weaker lower bound 1.08724038277478→1.08169420769976, against saved primal/dual 1.973599702/1.973597167. Slay10h has worse incumbent 150522.08409196→153806.653949535 against primal/dual 129579.8838, with bound unchanged.

Topopt-zhou-rozvany_75 gains a parsed incumbent 222.33083955464 while keeping lower bound 119.709023026788; saved primal/dual are 124.1263641/121.6745373. This explains 628→629 incumbents. No incumbent or finite bound disappears, and no bound availability changes. Mean final and primal-reference gaps improve while mean dual-reference gap worsens. None of these aggregate changes removes individual adverse cases.

## DATA disposition

Full assigned recorded-data checks PASS, with no new wrong/error, changed inherited diagnostic signature, native-parser mismatch or provenance discrepancy. Four inherited flags, seven errors, all kills, the elapsed cost and every adverse quality row remain primary. Independent full-raw, ROOT numerical and actual profile/BASE identity reviews retain separate roles. Supporting prose/index packaging is additive, not another gate. Root and the adjudicator own performance/default judgments.

No source, mathematical proof, census, test, solver, variant, remote state, tag, cache, default, hold, freeze, PR or merge changes. DATA PASS is not global correctness, universal original-final-point verification, runtime nonactivation, zero overhead, identical execution, timing-cause or a default decision. All prior epochs remain unchanged.
