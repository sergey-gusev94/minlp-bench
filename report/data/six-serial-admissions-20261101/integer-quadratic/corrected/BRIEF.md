# Integer-quadratic b4 DATA intake

PRELIMINARY_UNACCEPTED. DATA review=false; DATA acceptance=false; ROOT judgment=false; actual integration=false.

Provisional numerical default: **OFF**. Provisional recommendation: **OFF**, pending two complete DATA reviews and ROOT judgment. The exact original fifteen cases benefit substantially, but the full result loses one already-solved case, whose cause remains unknown. Its BASE finish is borderline (>55 s); that annotation does not delete the recorded loss, change either class or supply an explanation. No source defect is demonstrated by this intake, and no source revision, extra run, merge, switch change or admission is proposed here.

Run [41253686205](https://github.com/sergey-gusev94/minlp-bench/actions/runs/41253686205) completed successfully on attempt 1. Candidate `79b8d7fcbcc1f12d4498482221ab5f7f6e4f694d` uses exactly `presolving/integerquadratic/enabled=TRUE`; BASE options are empty. It compares with b4 `b4a481d944097755c652877421d4d40ba043f3fa`, annotated tag object `94246651ae80fcfcb631fc4b68049caf3f1d30c7`. Measured harness is `255831890a6a446257916e8f9e2df039976a9456` on `bench/measurement-25583189`; full/60s/24 workers/automatic CPUs/16000MB/shift 1, recipe `ec76801e5129`, host `dantzig.ecn.purdue.edu`. Report/decision rules are pinned from immutable report commit `b93753a46fe0f4ea0bc9d5338bed83bf2f8c0418`.

## Complete measured views

| View | Precision | n | Finished B→C | SGM seconds B→C | Ratio C/B | Common n | Common ratio |
|---|---|---|---|---|---|---|---|
| full | raw | 1609 | 796 → 795 | 13.300173330936 → 13.279144189350 | 0.998418882141 | 795 | 0.995642835430 |
| full | csv | 1609 | 796 → 795 | 13.292282809978 → 13.271092148076 | 0.998405792127 | 795 | 0.995605329530 |
| cohort | raw | 15 | 15 → 15 | 0.741314286787 → 0.043689535593 | 0.058935240251 | 15 | 0.058935240251 |
| cohort | csv | 15 | 15 → 15 | 0.737580990826 → 0.041110124183 | 0.055736420399 | 15 | 0.055736420399 |
| complement | raw | 1594 | 781 → 780 | 13.586351434516 → 13.635025997472 | 1.003582607383 | 780 | 1.009775539217 |
| complement | csv | 1594 | 781 → 780 | 13.578521727448 → 13.627036232176 | 1.003572885598 | 780 | 1.009753234945 |

All fifteen remain solved; rounded time totals are 24.75→0.62 s, saving 24.13 s. Raw totals are 24.788344737375155→0.6589294564910233 s, saving 24.12941528088413 s. Nine positive node counts become zero, two were already zero, and four remain positive. nvs11 changes objective/bound from -431.000000000003 to -431.0; exact scalar equality for all targets is not claimed. The cohort includes refusals and was declared prospectively. Its paired-limit count is zero and all quality means are N/A.

| Instance | Class B/C | CSV seconds B/C | Nodes B/C | Gap B/C |
|---|---|---|---|---|
| nvs03 | solved / solved | 0.03 / 0.03 | 1 / 1 | N/A / N/A |
| nvs10 | solved / solved | 0.03 / 0.03 | 1 / 0 | N/A / N/A |
| nvs11 | solved / solved | 0.06 / 0.03 | 1 / 0 | N/A / N/A |
| nvs12 | solved / solved | 0.11 / 0.03 | 5 / 0 | N/A / N/A |
| nvs13 | solved / solved | 0.31 / 0.03 | 21 / 0 | N/A / N/A |
| nvs15 | solved / solved | 0.06 / 0.06 | 1 / 1 | N/A / N/A |
| nvs17 | solved / solved | 2.12 / 0.03 | 90 / 0 | N/A / N/A |
| nvs18 | solved / solved | 0.61 / 0.03 | 62 / 0 | N/A / N/A |
| nvs19 | solved / solved | 3.17 / 0.03 | 167 / 0 | N/A / N/A |
| nvs23 | solved / solved | 5.82 / 0.06 | 343 / 0 | N/A / N/A |
| nvs24 | solved / solved | 12.23 / 0.06 | 986 / 0 | N/A / N/A |
| st_miqp1 | solved / solved | 0.03 / 0.03 | 0 / 0 | N/A / N/A |
| st_test6 | solved / solved | 0.03 / 0.03 | 0 / 0 | N/A / N/A |
| st_testgr1 | solved / solved | 0.11 / 0.11 | 12 / 12 | N/A / N/A |
| st_testph4 | solved / solved | 0.03 / 0.03 | 1 / 1 | N/A / N/A |

## Acquisition, BASE and provenance

The single authorized run metadata read verifies completed/success, attempt 1, workflow_dispatch, source SHA and ref. Original artifact ZIP and metadata are in `remote/`; SHA256 is `be5a16ffc3e0dd323a94e5b994b1433e535dc4fb1e54d0596a0d82d5b3b5bc9d`, matching GitHub's digest. All five members are preserved byte-for-byte in `artifact/`. Original full workflow/job log ZIP and both members are retained in `remote/joblogs.zip` and `joblogs/`. The ZIP checks reject absolute/traversal/backslash paths, duplicate members and symlinks before extraction; independent member hashes were rechecked afterward. See `custody/*-members.json` and `custody/separate-reader.json`.

All 3218 raw records form exactly 1609 distinct BASE/CAND pairs from the pinned full set. No missing, duplicate or extra names occur. The pinned MINLPLib reference CSV has SHA256 `0ec2cb1e766f6ee04b5d7e1aa8deee91c5eaab5b2eeb9c7fbaa45bc28dcc8283`. New stdlib-only code reclassifies every record and regenerates `instances.csv` byte-for-byte, checks every summary field, every report table row and numerical aggregate, and matches the entire printed report plus all 1609 candidate progress records to the job log. A separate current reader independently checks all raw classes/scalars, exact decimal CSV totals, strict primal/dual inversions and artifact members. There are no strict inversions and no new wrong classes. These are author checks, not official DATA votes.

The own BASE gate passes all recorded identity/profile/origin/row checks. `base_reused_from` matches fresh self 41243606306's directory and its exact measured/finished string. Every complete raw BASE object and its original line order matches that self's BASE arm. Canonical BASE SHA256 is `836656d868ea40e56ae7ce7eca631372bb0a1f292aa6047b78f525537ef696dc`; BASE reference CSV is `855f2e22737ab8e486e6909c69ab3c770b09b4c66082ed93b796a9288bf4b4a7`. The derived recorded-profile/parser-v2 cache id is `e8e8b327e3606675`. Exact frozen/self/ROOT receipts and their evidence bindings are preserved; the self's preliminary own-base/noise fields retain their historical bytes, while later ROOT acceptance and the actual frozen receipt supply acceptance authority. Host timestamps are naive strings; they are not silently relabeled UTC.

This establishes reuse of accepted fresh-self measurements under the recorded cache-write contract. It does not physically inspect the remote cache, its source.json, build binaries, dependency lock or returned point vectors. The artifact does not export those files, complete per-instance stdout/stderr or scip.set files. The job log records the candidate build directory ending in `79b8d7f...-ec76801e5129` and its build.log location, but exports no build.log or physical binary hash. All available stdout/stderr is retained: complete job logs, raw error/kill tails and empty gh command stderr files. Missing evidence remains missing; no native/server probe was performed.

## Scoring and matching self context

Raw and rounded CSV views remain separate. FINISHED is solved or unverified; there are zero unverified records here. Wrong, error, killed and other limit results receive exactly 60 seconds in scored SGM, even when SCIP prints optimal. Finished walls remain uncapped. Raw SGM reproduces bench.py's `exp(sum(log(t+1))/n)-1`; the report CSV view uses the pinned report reader's `expm1(fsum(log1p(t))/n)`, with original 0.01-second times. The ratio is candidate SGM / BASE SGM after subtracting the shift. Common-finished uses the intersection of both FINISHED sets. No adjusted score, repeated BASE observation, tolerance waiver or cohort redefinition is used.

The unchanged reference tolerance is 1e-6 + 1e-4*max(1,abs(reference)); maximize values are sign-normalized. Explicit error or absent status without kill is error before reference checks. Wrong reference checks precede killed-to-limit conversion. Quality directions use the unchanged tolerance at BASE, lower incumbent/higher bound in minimization, reversed in maximization; missing is worse than finite. Gap is 0 within tolerance of its second operand, 1 for missing/opposite signs, otherwise abs(a-b)/max(abs(a),abs(b)). Primal/dual gaps compare to the reference feasible value, not to an asserted optimum. Empty selectors return null/N/A, never zero improvement.

Accepted self 41243606306 is the sole source/profile-matching descriptive noise reference. Fresh recalculation reproduces saved full/cohort raw and CSV results. Full self ratios: raw 0.9997896090193303, CSV 0.9997754884324650; full common ratios: raw 0.9994287359118303, CSV 0.9993901218222740. Fifteen-case self ratios: raw 1.0050010297499894 and CSV 1.0051411031806570. Complement CSV self ratio is 0.9997516902875447. Self finishes 796/796 with no within-self gains/losses. The same-run self is descriptive, not a distribution or estimate of between-run variation; it does not explain the new loss or quality deficits. Reused BASE counts once.

## All counterevidence and unknown causes

Full finishes fall 796→795, gains=0, losses=1, with four wrong flags, seven errors and six kills in each arm. The only loss, outside the declared cohort, is `rsyn0815m04hfsg`: BASE optimal in 58.1966589752119 s at 7502 nodes; candidate time_limit in 60.094697311054915 s at 6926 nodes. Both have incumbent 3410.85573169648 (maximization); candidate upper bound is 3482.23056744223, leaving an open proof gap. BASE completed after 55 s, so this is borderline rather than a clear nonborderline loss. Actual finished net remains -1. There is no current control establishing its explanation; prior blend480/fo8 controls do not transfer to this new name/source. Its 576-node deficit does not support an identical-search/constant-overhead claim.

The only uncapped cost above 5 s is `gastrans582_cold17_95`: 12.533772048074752→17.687757668085396 s (+5.153985620010644 s), both optimal at objective/bound 0 and 23 nodes. No raw or exact-decimal CSV pair meets both strict severe thresholds C>2B and C-B>5. Matching nodes/scalars does not explain the cost. Full uncapped wall total increases 61.2438344988 s (61.27 s in CSV); complement increases 85.3732497797 s (85.40 s in CSV). These sums include incomplete walls and are not scored SGM or a causal load measure. The CSV complement all/common ratios are 1.003572885598476 and 1.009753234944882; 507 complement cases change a retained nonclock field.

Among 802 paired limits, 759 have reference feasible values. Incumbents are present on 634→633, with 6 better, 13 worse, 615 same and 168 absent in both. Bounds are 38 better, 158 worse, 546 same and 60 absent in both. Adverse incumbent/bound directions cover 163 names (8 overlap); any worsening final/primal/dual gap covers 197 names. The union of either an adverse direction or an adverse gap contains 205 names. All cases are outside the original fifteen. `radar-2000-10-a-6_lat_7` loses both a finite incumbent (20645) and finite bound (1334.79232539396), going from time_limit/1 node to time_limit/0 nodes with both fields null; it is not a kill or parser-error class. This remains a real availability loss with unknown cause.

All three mean gaps worsen: final 0.6497647016265745→0.6502937716189291; primal 0.32907487068793617→0.33034989232920436; dual 0.5131596662683439→0.5145405982912581. Every paired-limit raw/reference/scalar/direction/gap row and every adverse name is retained in `tables/paired-limits.jsonl` and `tables/paired-limit-adverse.jsonl`; all-class changes remain in `tables/all-pairs.jsonl` and `tables/nonclock-changes.jsonl`. Means do not erase individual deficits or unknown cases.

The four wrong names are emfl050_5_5, ex7_3_5, hybriddynamic_fixedcc and hybriddynamic_varcc. All still print optimal, but each remains classified wrong and charged at 60 s. emfl050_5_5's bound 18.9135980590373 excludes reference primal 18.91165289 beyond the unchanged tolerance (the pinned reference primal/dual are themselves inconsistent); the other three objectives are below their reference duals beyond tolerance. Their BASE/CAND status/objective/bound/node tuples match, with no new wrong class. This scalar consistency neither validates the returned points nor authorizes a reference/tolerance waiver.

The same seven errors persist: ann_compressor_tanh, ann_cumene_tanh, ann_fermentation_tanh and ann_peaks_tanh quote unsupported tanh; fuzzy quotes unsupported vararg expression. These five return rc=0 but have no final status, hence error. batchs201210m and wastewater12m2 return rc=255 and quote `SCIP Error (-6): error in LP solver`. These messages establish the reported reader/LP errors, not their unique underlying causes. All are charged at 60 s.

Both arms kill saa_2, acopf_caseactivsg25k_qcqp, parabol_p, arki0018, radar-3000-10-a-8_lat_7 and acopf_case13659pegase_qcqp. Each has killed=true/rc=-9 and remains limited, with whatever parsed progress tuple survived. No new kill name occurs relative to accepted own BASE/self; shared kill names do not imply harmlessness or known cause. Complete raw tails are retained; complete original solve stdout and point vectors were not exported. See `tables/exception-catalog.jsonl` and `tables/exceptions.jsonl` for both arms, references, flags, times, scalar fields and direct messages.

## Theory, SOURCE coverage and activation limits

The exact SOURCE/theory coverage is reused, not audited anew. Two final scoped SOURCE PASS receipts bind this exact b4 composition; every plan-listed feature source SHA256 and correction-owner/test blob matches. The original AB5 production algorithm is unchanged, with three public-API tests added for live-objective refusal, failed feasible-seed refusal and interrupted-presolving teardown/reuse. Prior fixture failure, correction preimages and narrow qualification limits stay in their sealed source-preparation packet; no saved build/check/calculator/producer script was executed or imported.

The complete exact ellipsoid theorem is preserved at `inputs/report-b937/report/topics/theory/integer-quadratic.tex` and typeset in the new component preview. Binary64 coefficients denote exact dyadic rationals. Positive exact LDL pivots establish SPD, completing the square gives an exact lower bound from nonnegative square energy, an exactly feasible adjacent-cell seed bounds the improving ellipsoid, and complete exact suffix search plus all source-row checks gives an attaining optimum. Unsupported/incomplete/seed/resource refusal supplies no partial proof. SCIP additionally requires original/current model containment, compatible live objective, strong dual permission and separate callback-free every-operand raw numerical replay before fixing integer coordinates only. The ordinary solver owns the continuous carrier, feasibility and result/bound publication. Discopt's exact-real certificate and its outward reporting have different numerical publication conditions.

The grammar permits 1–10 integer coordinates and one free continuous carrier, with finite boxes in [-1e6,1e6], at most 24 original/current rows and supported degree≤2 expressions. Kernel/replay caps are 78 polynomial terms, recursion depth 64, 4096-bit stored rational components, 200000 shared charged operations and 16384 sphere nodes. Stop checks occur every 256 charges plus before fixing; these are cooperative per-attempt limits, not a total wall-time bound. Own copied-plugin provenance or positive public sub-SCIP depth refuses before source work; fresh independently registered depth-zero factories and registration/refusal overhead remain possible.

Pinned library metadata places rsyn0815m04hfsg at 1796 variables/3190 constraints, gastrans582_cold17_95 at 2186/3732, and radar-2000-10-a-6_lat_7 at 10000/8001. These sizes exceed source()'s 11-variable/24-row limits, consistent with main-model proof refusal. This static observation does not establish which callbacks/auxiliaries ran, eliminate registration/refusal cost or assign the observed timing/quality changes to the feature. The source's success message is `integerquadratic: exact optimum certified; fixed ...`; it is not present in the exported job log or raw tails. Complete per-instance stdout is absent. Thus official benchmark activation counts are UNKNOWN. Nine positive-to-zero node changes and two already-zero cases are outcome evidence, not fifteen activations. Local source qualification separately logged three activations and ordinary point checks; these are bounded historical local evidence, not fresh server telemetry.

## Historical both-solver context

All older measurements and judgments keep their exact source/profile roles. Initial a767 b670 run 40530506259 and qualified repeat 40558754978 remain used historical evidence, including crudeoil_lee2_09/crudeoil_lee3_05/p_ball_30b_5p_3d_m flips, five old wrong classes, seven errors and hard kills. AB5 run 40823027721 had accepted ON advice overriding numerical OFF: full ratio 1.0101338957715873, 798→796 finishes, blend480/fo8 proof losses, five >5 s costs, 304 adverse quality names and the then-new 25k ACOPF watchdog risk. Its control and noise do not approve this b4 result. The b4 accepted self retains blend480 and fo8 as historical borderline losses against earlier b4 diagnostics, plus four wrongs/seven errors/six kills and 77 adverse self-quality cases. Current blend480/fo8 remain paired limits with weaker bounds; all inherited kill names remain individually visible. None is waived by the freeze.

Discopt isolated run 40463321645, source be321d7d363e479be17501eb2e7cc208d78f958b, retains its accepted ON advice and separate runtime-OFF/unmerged state: 605→605 finished including one unverified; full/common ratios 0.995326/0.985343; fifteen-case ratio 0.379884 versus 0.997210 noise; paired-limit incumbents better/worse 8/11 and bounds 52/60. Its exact-real theorem remains separate from SCIP raw numerical witness replay. Discopt's broader practical-baseline/activation/DATA/performance hold remains unchanged; later bounded ordinary-route SOURCE acceptance supplies no broader performance admission. No pooled, interaction or combined-solver result is inferred. Historical report source snapshots, raw artifacts at their original paths and input hashes remain intact.

## Replay and private handoff

Replay uses only new current scripts (Python stdlib), from this output root:

```sh
python3 scripts/inputs.py
python3 scripts/calculate.py
python3 scripts/recheck.py
python3 scripts/report.py
```

`inputs.py` reads immutable git objects and retained files and refreshes only packet input snapshots; it never executes the captured production or historical code. `calculate.py` regenerates only derived tables, and `recheck.py` is separately implemented. No network access is needed to replay; retained ZIPs and metadata are authoritative acquisition inputs. `report.py` authors the private BRIEF and component. Their exact sources and all input/output hashes are in the sealed manifests. `custody/replay-check.json` records deterministic replay. Official DATA reviews remain unassigned here.

The full paired table is `tables/instances-recalculated.csv` (byte-equal to artifact); `tables/all-pairs.jsonl` holds all 1609 full raw/reference/process/quality pairs. Declared and complement views have CSV and JSONL tables. `ALL-PAIRS.md` is the readable full table. Empty `gains.jsonl` and `severe-slowdowns.jsonl` are meaningful empty selectors. `EXCEPTIONS.md`, `PAIRED-LIMITS.md`, the cost/loss tables and machine-readable adverse selectors retain every negative/unknown/excluded case.

The only proposed shared-report action is a guarded semantic append of a new PRELIMINARY_UNACCEPTED evidence component, with the same integer-quadratic identity and unchanged fifteen-name cohort. `proposal/semantic-append.json` records exact target preimage SHA256 and new-file digest; it is a private proposal, not an applied patch. The separate legacy metadata owner owns eventual b4 readmission. No old feature record, chapter, decision, registry, report or pin is rewritten. Only new component pages are built/read/viewed. No report-publisher reviewers or DATA reviewers were spawned. All 476 protected originals remain byte-exact and unstaged; the harness stays clean at 255. Final preservation and readiness are in `custody/final-preservation.json` and `READY.json`. No files were removed.
