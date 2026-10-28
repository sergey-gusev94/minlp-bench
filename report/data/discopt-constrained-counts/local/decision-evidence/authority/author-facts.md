# Discopt constrained-counts 40757300992: complete data audit

The assigned raw-data checks PASS. All 3218 classifications match the recorded checker. There are no wrong-result flags, errors or lost finishes. Verified solves increase 608→609 and total finishes increase 609→610, including one unchanged unverified case. The sole clear gained finish is MAXCSP, outside the deliberately empty prospective cohort. An earlier unchanged-source baseline control also finished MAXCSP with the same reported status, objective, bound and node count. This audit does not make a default recommendation or assign a feature effect.

All 1609 precise wall pairs were checked without capping limited or killed records. None meets both CAND>2×BASE and CAND−BASE>5 seconds. Three increases above five seconds and all 47 distinct adverse paired-limit cases remain explicit.

## Actual files, source and comparison BASE

The candidate is `62ac2b239f6f87a777f9c692ee2725b371fd8377`, with the sole option `DISCOPT_CONSTRAINED_COUNTS=1`. BASE is Discopt `8740242d1688072bd9b444cc106a5b2370ccad86` with empty options. Recorded harness `255831890a6a446257916e8f9e2df039976a9456` measures the full set with 60 seconds, 24 workers, automatic placement (`cpus:null`) and 16000 MB. Every raw record explicitly contains `cpu:null`. That field does not identify physical placement, machine occupancy or isolation.

The four report files are `/home/sgusev/worktrees/minlp-campaign-report/report/data/discopt-constrained-counts/40757300992/{summary.json,instances.csv,report.md,run.json}`. Raw records are `/home/sgusev/work/minlp-campaign/downloads/40757300992/bench-40757300992/results.jsonl`, SHA-256 `265f3bba47507e69b9f9d506b714b862d06419cca06f15144ce88d50c1e84f21`. Metadata SHA-256 is `1d54528fbd2ac563ca82dda18e7a194991dd6a940211de28233440b595dc3c58`. The four report files match their external originals byte for byte. actual-input-hashes-v1.json freezes all five hashes before the complete audit. The separate operational preservation receipt is bound additively.

The actual comparison BASE is the BASE arm of frontier run 40616068911, originally measured fresh with source 874, harness 255, 24 workers, automatic placement, full60, 16000 MB and empty options. All 1609 BASE raw objects and every BASE CSV/reference field match that origin exactly. Host `dantzig.ecn.purdue.edu`, platform, recipe `ef1da1dff85c` and original measured-finish timestamp `2026-10-28T00:26:20.770985` agree. This is one cached BASE measurement; repeated copies and the frontier feature CAND do not create baseline samples. The current recorded measurement window is `2026-10-28T16:27:13.889982`→`2026-10-28T17:13:49.012729`, retained as written without assuming simultaneous runs or identical machine activity.

The old 48-worker self-comparison 40441271447 remains historical. The measured 24-worker unchanged-source control 40644002760 supplies descriptive context once; its administrative recovery 40655812264 added no measurement. No independence, confidence interval, distribution, matching noise estimate or unique scheduling cause is inferred.

## Empty prospective cohort and existing source qualification

The exact original affected.txt and its versioned declaration copy are empty, SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. Affected SGM, common-finished and noise ratios are N/A/null, rather than one or zero. No post-outcome names or full-set coverage superset replace this declaration. All 1609 measured names and all 3218 arm records remain mandatory primary audit data.

Preparation e79fee0f binds the final 62ac implementation c12c5f0f, frozen declaration PR body a7d05f00, exact-head R204 whole-code/proof approvals f9f0d999 and 2d47a019, and the existing R204 census c861b6e9. These source approvals are reused without reproof or tests. The older c43 source was held unmeasured for extension; it is not called incorrect or substituted for the final source. Qualification-stage author fields such as ready:false, pushed:false and decision_run:null remain historical roles, distinct from root-authorized operational ready/status/profile. Mutable ready bytes and historical declaration bytes are not claimed equal.

The existing census records 1609 total cases, 1125 header skips, 484 parsed sources, zero accepted sources and no read errors. Its recorded refusals are 444 full-scalar-binary-domain failures, three source-node allowances, 33 missing complete nonzero group cliques, three ordinary unconstrained uniform cases assigned to another producer, and one nonquadratic source. This is reused source-recognition evidence, not a new census or proof of zero runtime attempts, no copied/internal admissions or zero work. Constructed activation and regression evidence remains separate from official-library speed evidence.

No complete feature scan, activation, publication or whole-call counter exists in these raw records. This measurement does not establish a concrete implementation bug or justified material source revision. No source policy is reopened, and no speculative guard, variant, probe or extra experiment is introduced to explain missing gains.

## All classes, scalars and processes

The checker, tolerance, comparison, gap and score definitions were extracted from actual recorded Git object `255831890a6a446257916e8f9e2df039976a9456:bench.py`. The worker, full-set list and reference checksum are also retained from that revision. The pinned reference CSV hash matches. All raw classes, raw/CSV scalar fields, reference pairs, summary counts and quality entries reconcile. No nonfinite scalar, negative time, invalid node, own-incumbent-bound inconsistency, process/class issue or unexpected version/concurrency marker was found. Valid negative objectives and bounds remain intact.

| Class | BASE | CAND |
| --- | ---: | ---: |
| solved | 608 | 609 |
| unverified | 1 | 1 |
| limit | 1000 | 999 |
| wrong | 0 | 0 |
| error | 0 | 0 |

Each arm has 1605 normal zero-return records and the same four return-code-minus-nine kills: acopf_caseactivsg70k_qcqp, autocorr_bern30-30, watercontamination0202 and watercontamination0303. The acopf record retains time_limit, zero nodes and load/solver times before the kill; the other three have no parsed status. All remain limits. The retained warning tails describe large declared bounds and, for autocorr, a dense-LP cap fallback; they are not new process errors. Killing a record after partial scalar output does not establish a finish.

The unchanged unverified case is ball_mk4_15, reported infeasible in both arms. Its reference primal is absent and its reference dual is finite 58.828859. External references therefore do not verify the infeasibility result. Shared version `0.9.1.dev0` and concurrency marker `0` are consistent, while exact source identity comes from metadata. Scalar consistency is not a new original-point feasibility proof. Full ordinary logs and original point vectors cannot be reconstructed from the retained JSON.

## Outcomes and control context

Rounded CSV times, a one-second shift with that shift subtracted, and 60 seconds for every unfinished case yield:

| Scope | Verified solves | Finishes | Full ratio | Common-finished ratio |
| --- | ---: | ---: | ---: | ---: |
| Full 1609 | 608 → 609 | 609 → 610 | 0.999413799947 | 0.998714905009 over 609 |
| Original affected cohort: zero cases | 0 → 0 | 0 → 0 | N/A | N/A |

MAXCSP maxcsp-geo50-20-d4-75-36 changes from a normal BASE time_limit return without incumbent or bound, 61.248663177 seconds and zero nodes, to normal optimal at 44.724266921 seconds and one node. CAND objective 0.0 and bound −1.007105427357608e−12 pass reference primal/dual zero. The finished arm is below 55 seconds, so this is a clear gain under the protocol. There are no lost or borderline completion flips. The gain is outside the empty declared cohort and remains charged in full-set totals.

The earlier unchanged-source control finishes MAXCSP at 44.670272084 seconds with the same reported optimal status, objective, bound and one node. The same finished outcome thus occurs without this feature in the matching nominal profile. This prevents treating the observed gained finish as a unique activation signal. It does not prove zero feature effect, identical execution or a timing cause. This outcome-selected context is not a prospective cohort or an additional cached BASE observation.

## Every actual wall cost

The severe scan covers all precise uncapped pairs, including kills and all result classes. None meets CAND>2×BASE and CAND−BASE>5 seconds. The following increases above five seconds remain visible:

| Instance | Actual seconds, BASE → CAND | Increase | Ratio | Nodes | Classes |
| --- | ---: | ---: | ---: | ---: | --- |
| faclay70 | 63.798411123 → 80.224089726 | 16.425678603 | 1.257462189 | 0.0 → 0.0 | limit → limit |
| crudeoil_li06 | 60.600055967 → 66.851601379 | 6.251545412 | 1.103160720 | 3.0 → 3.0 | limit → limit |
| mpbp_07 | 60.794509189 → 66.102002063 | 5.307492874 | 1.087302175 | 3.0 → 3.0 | limit → limit |

All three are normal limited returns and have ratios below two. Faclay70 retains zero nodes and no incumbent/bound; crudeoil_li06 and mpbp_07 retain three nodes and their respective finite bounds. Matching selected counters does not establish identical execution. These elapsed costs remain despite the score cap, without a causal attribution.

## Paired-limit quality and every adverse case

All 999 paired limits and 957 known-reference cases are retained. Every summary quantity recomputes exactly:

| Quantity | BASE | CAND |
| --- | ---: | ---: |
| Parsed incumbents | 564 | 563 |
| Mean final gap | 0.818454774004 | 0.818472219079 |
| Mean primal gap | 0.463066207814 | 0.462363177728 |
| Mean dual gap | 0.700763295198 | 0.701664542444 |

Incumbents improve/worsen/match/are absent in both on 7/4/555/433 cases. Bounds do so on 46/44/649/260. Four worse incumbents and 44 weaker bounds overlap on oil, giving 47 distinct directional adverse cases. All appear in all-adverse.md with direct original-sense values and references. audit-data.json preserves every paired row, gap, process, raw line, node and finite/missing flag. The mean primal gap improves, while mean final and dual gaps worsen and one fewer case has a parsed incumbent. This is not uniform quality improvement.

| Worse incumbent | BASE → CAND | Nodes | Reference primal |
| --- | ---: | ---: | ---: |
| kan_r3_h1_n4 | 26.75165269993721 → missing | 3.0 → 3.0 | 0.002781237224 |
| oil | -0.8513762064704307 → missing | 15.0 → 3.0 | -0.9325081663 |
| sfacloc1_3_80 | 8.532742949476514 → 8.77202191785124 | 31.0 → 15.0 | 8.523067051 |
| sfacloc1_4_80 | 11.249390697207176 → missing | 31.0 → 7.0 | 7.879100964 |

Kan_r3_h1_n4, oil and sfacloc1_4_80 actually lose parsed incumbents. Sfacloc1_3_80 retains a worse finite incumbent, with a finite zero lower bound in both arms. Oil also weakens its finite lower bound −2.5893423947313665→−3.087863889466069 against reference −0.9325081663. Kan_r3_h1_n4 retains its finite −638.7879923966082 bound; sfacloc1_4_80 retains a finite zero bound. Incumbents appear on autocorr_bern40-20 and watertreatnd_flow; these two appearances and three disappearances explain 564→563.

Of the 44 weaker-bound cases, 43 have a known reference primal. Mpbp_33 has no reference primal and is retained without a dual-reference-gap claim. Autocorr_bern35-35fix actually loses finite bound −1479592.0000000007; netmod_dol2 loses finite bound −0.6437334645568985 while improving its incumbent −0.3625069741631678→−0.5325888140587974. A finite zero bound, an absent bound and a gap equal to one are distinct throughout. Every other weaker finite bound is listed without being mislabeled absent.

## Audit result and limits

The assigned raw/reference/class/scalar/process/version, exact-BASE and retention checks PASS with no unresolved data correctness or provenance discrepancy. ROOT numerical metrics, the profile/BASE reader and the independent full raw reader have separate receipts. This PASS is not a feature ON/OFF judgment, source activation proof, default change, hold release, queue instruction or publication authorization. Root owns the final judgment.

The prior Dconc OFF d9bb, Dcard OFF a619 and blocked SCIP 407420 source-transition data remain frozen. This audit performs no source/proof rework, recensus, test, solve, probe, variant, remote/server action or extra experiment. Source, defaults, PRs, tags, holds and shared reports are unchanged.

