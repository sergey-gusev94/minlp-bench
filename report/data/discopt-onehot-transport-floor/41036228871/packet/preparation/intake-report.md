Discopt IM02 run 41036228871 is preserved and prepared for later official DATA review. **This packet is intake and preliminary analysis only: no measurement admission, DATA vote, ROOT decision, advice, matrix, ledger, merge, runtime default or tag change is made.** The initial observations show no new finish, two borderline finish losses, slower aggregate times and mixed bound changes. They do not establish a completed-solve benefit.

The actual run binds candidate `90d0dd45e64262ca1977cc7a8eaf3004b34b5200` against frozen baseline `8740242d1688072bd9b444cc106a5b2370ccad86` using only `DISCOPT_ONEHOT_TRANSPORT_FLOOR=1`; BASE options are empty. It is `full`, exactly 1609 unique pinned names, 60 s, 24 workers, automatic placement (`cpus:null` and every raw CPU null), shift 1 s, host `dantzig.ecn.purdue.edu`, recorded memory setting 16000 MB, recipe `ef1da1dff85c`, measured harness `255831890a6a446257916e8f9e2df039976a9456`. The candidate build path ends in `90d0dd45e64262ca1977cc7a8eaf3004b34b5200-179b1dd7ed97`. BASE was reused, not freshly solved: its build is null and its source descriptor names 40616068911. The measured Discopt launcher records memory in its cache key but applies no process memory cap; no RSS or memory-use conclusion follows.

The existing workflow observation records successful completion at **2026-10-30T10:36:47Z**. The run metadata says `started=2026-10-30T05:49:50.812828`, `finished=2026-10-30T06:36:43.600264`. The reused-BASE descriptor says `measured=2026-10-28T00:26:20.770985`. These three `datetime.now()` values are naive host-local timestamps; none is relabeled UTC or an individual arm boundary. Only CAND is a new solver arm in this workflow.

All five original files remain unchanged in `download/bench-41036228871`. [The initial intake](../intake/artifact-intake.json) binds their exact lengths and SHA256 values:

| Original | Bytes | SHA256 |
| --- | --- | --- |
| run.json | 1164 | `4a5619bfe4e348cbccd913e4dbbf6bd3a280ae2dd21209405f651b8a7686667f` |
| summary.json | 849 | `a0472c847c0840ae6de392f7533c0e4406ce25e5e7b5d6b1a4881a9cb7520a5d` |
| instances.csv | 239103 | `6e723b8be3fb2050d90546d59ede934fbe393e193b69ea3c9338799df6af1f3b` |
| report.md | 132622 | `044577a400d1753bc75d66246a87bdcff33799c625293c92d78cdf8f05278700` |
| results.jsonl | 1059109 | `7c916487a2793ec45d03cebc990a48024413c0c45972dd41c988953853caf47c` |


Raw census is 3218 unique name/arm records, 1609 per arm, with no duplicate or absent pair. The CSV has exactly the 1609 unique names in the immutable harness full set. Classification uses the measured harness Git object and the authenticated reference CSV SHA256 `0ec2cb1e766f6ee04b5d7e1aa8deee91c5eaab5b2eeb9c7fbaa45bc28dcc8283`. All 25,744 CSV reference/class/status/time/objective/bound/gap/node fields reconcile to raw records. Running only that immutable harness `report()` on copies reproduces the original `summary.json`, `instances.csv` and `report.md` byte-for-byte. This executes no solve or build. See [raw/CSV reconciliation](../analysis/raw-csv-reconciliation.json) and [the regenerated report](../analysis/measured-harness-report/report.md).

The 1609 current BASE original raw lines match the origin 40616068911 BASE line sequence byte-for-byte; all 1609 full BASE objects also match. Their joined stream SHA256 is `e7573d9c05b4234063be427533faaf571373a110834f2e935c956a7979ac3f31`. All 11,263 BASE CSV fields, 3218 reference fields and 1609 names match the origin; its four canonical report files equal the downloaded origin artifacts. Origin source, empty options, harness, host, time, memory, workers, placement, recipe and shift match. Its actual metadata has no reused BASE and a nonnull BASE build. Its naive finished value exactly matches the reuse descriptor. The unrelated origin count-frontier CAND (`10e73b336cc44b802d879c5f1f8251b974dcb3fc`, `DISCOPT_COUNT_FRONTIER=1`) remains origin history; it supplies no IM02 comparison arm or noise estimate. [BASE identity](../analysis/base-identity.json) records the checks. Remote cache files were not read.

The report calculator is the existing supported `analyze_run.py`, frozen separately as Git blob `0cfc89fb02c43cf3e1cce9de8c8267222bd5ab43`, SHA256 `cf8266b584391db61dbbc8fa6b8d56a3f175ea3cf5da69c2418ffda23089028c`. It is not claimed to be part of measured harness255. [Commands](../analysis/commands.json) bind its exact three invocations. All use explicit `--historical-noise-reference`. Historical self 40441271447 uses the same solver baseline, 48 workers, pinned CPUs 0–47, recipe `c83b22f43a69`, harness `172fd5139b7ad508a3a459cbb5027ff51644623a`; current profile is 24/automatic/`ef1da1dff85c`/harness255. The recipe-defining source diff is one worker comment; build, toolchain and constraints blobs are unchanged. The remote conda package-lock lines are absent from the artifacts, so a complete server recipe reconstruction or wheel reproduction is not claimed. Historical full CSV SGM ratio is 1.000258475, common-finished 1.000813817; historical prospective103 ratios are 1.000080755 and 1.000219632. These are approved historical context, not a current-profile or between-run variability estimate, and not the identity proof for actual BASE.

The primary report time values below come from CSV rounded to 0.01 s. Unfinished classes receive the fixed 60 s SGM penalty; finished results use their actual reported time, including finishes after 60 s. Finished means solved or unverified. The single `ball_mk4_15` infeasible result is unverified in each arm because no reference primal is available. Zero wrong/error classes is a classification observation, not a proof of global solver correctness.

| View | Solved B/C | Unverified B/C | Limit B/C | Wrong B/C | Error B/C | Finish B/C | Gain/loss | CSV SGM B/C | CSV ratio | Common finished | Common ratio |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Full1609 | 608 / 606 | 1 / 1 | 1000 / 1002 | 0 / 0 | 0 / 0 | 609 / 607 | 0 / 2 | 21.998782874 / 22.443671309 | 1.020223320 | 607 | 1.066827321 |
| Prospective103 | 45 / 45 | 0 / 0 | 58 / 58 | 0 / 0 | 0 / 0 | 45 / 45 | 0 / 0 | 17.742327239 / 18.166028522 | 1.023880818 | 45 | 1.069462004 |


Raw, unrounded SGM ratios are full **1.019951218** and common-finished **1.065918042**; prospective103 **1.023547307** and common-finished **1.068476255**. The raw summary full SGM is 21.998417416→22.437312629 s; CSV gives 21.998782874→22.443671309 s. These are separate precision views, not conflicting classifications. [Independent metrics](../analysis/independent-metrics.json) and [supported full/prospective calculator output](../analysis/calculator/prospective103/analysis.json) retain both.

The 103-name declaration is the complete prospective prior-census all-discrete affine-header set, SHA256 `653dce6edc86c4910d53e2aa105224f426bf9e96d5edbf0ae3722645101bff91`. Native admission is narrower and sees transformed models. This is neither a 103-instance activation claim nor a proved complete activation census. The original declaration and every row, favorable or adverse, remain in [the 103-row CSV](../analysis/prospective103-rows.csv) and [the complete calculator table](../analysis/calculator/prospective103/affected.tex). The full1609 view retains unexpected activations and all side effects. A [single predeclared target table](../analysis/calculator/target-crossdock-15x7/affected.tex) is supplied without a one-case aggregate speed claim.

There are zero candidate-only finishes and two BASE-only finishes. Both are borderline because the BASE finish exceeds 55 s, and both are outside the prospective103. The table retains them as losses; neither is called a clear loss or explained away as noise. Their causes remain unresolved.

| Instance | BASE class/status | CAND class/status | Wall B/C (CSV s) | Objective B/C | Bound B/C | Nodes B/C |
| --- | --- | --- | --- | --- | --- | --- |
| cvxnonsep_psig20 | solved/optimal | limit/feasible | 59.69 / 60.51 | 93.81138766483132 / 93.81138766483132 | 93.80286726923613 / missing | 4795.0 / 3840.0 |
| squfl020-150 | solved/optimal | limit/feasible | 67.31 / 70.41 | 557.848649973387 / 557.848649973387 | 557.8486499791696 / 556.6237360411287 | 13.0 / 13.0 |


`cvxnonsep_psig20` keeps the same incumbent but no CAND bound; nodes fall 4795→3840. `squfl020-150` keeps the same incumbent, changes the numerical bound from 557.8486499791696 to 556.6237360411287, and remains at 13 nodes. Both ordinary process return codes are 0. Time-limited nondeterministic search, older BASE timing and absent activation/work logs prevent a causal explanation. No source bug, nonactivation or harmless-noise conclusion is inferred.

No instance in any result class exceeds both strict protocol slowdown thresholds (>2× BASE wall and >5 added seconds), in either exact-decimal CSV or unrounded raw time. Nevertheless, 20 instances have raw uncapped wall increases above 5 s. Their complete table is [retained here](../analysis/uncapped-wall-increases-over5s.csv). Largest increases include `ghg_3veh` 63.798731→83.487703 s (+19.688972), `powerflow0118r` 98.649617→108.717311 (+10.067694), `emfl050_3_3` 71.710644→80.630043 (+8.919398), and `autocorr_bern55-14` 83.476039→91.952122 (+8.476084). [Every uncapped wall/load/solver-time pair](../analysis/all-uncapped-wall-costs.csv) remains available; raw process cost is not hidden by SGM caps.

Paired-limit quality is compared with the original objective sense and measured harness tolerance `1e-6+1e-4*max(1,abs(BASE))`. Missing is worse than a finite value; both missing stays a separate category. No additional materiality threshold is invented. All 1000 paired-limit rows and all 239 rows with a tolerance-directional incumbent or bound change remain in [the full quality inventory](../analysis/paired-limit-quality-all.csv) and [the directional inventory](../analysis/paired-limit-quality-directional.csv). Counts are:

| View | Paired limits | Incumbent better/worse/same/missing | Bound better/worse/same/missing |
| --- | --- | --- | --- |
| Full1609 | 1000 | 6 / 37 / 523 / 434 | 23 / 182 / 536 / 259 |
| Prospective103 | 58 | 0 / 2 / 36 / 20 | 2 / 14 / 9 / 33 |


Across the full paired limits, incumbents exist on 564→560 cases; mean final gap is 0.818636319→0.819947084, mean primal gap to reference 0.463626682→0.467710315 and mean dual gap 0.701075651→0.702420403. The full summary uses unrounded original numbers. Prospective103 has no better incumbent, two worse, and only two better bounds (the two crossdocks) against fourteen worse. Its 17 directional rows are completely retained:

| Instance | Incumbent change | Bound change | Objective B/C | Bound B/C |
| --- | --- | --- | --- | --- |
| cardqp_iqp | same | worse | 3905.35567039 / 3905.35567039 | 458.54113001250016 / 420.03216748874996 |
| chimera_k64maxcut-02 | same | worse | 23.399999999999352 / 23.399999999999352 | 29.7 / 29.999999999999975 |
| chimera_lga-01 | same | worse | 118.39999999999768 / 118.39999999999768 | 459.9000000000013 / 460.0000000000013 |
| chimera_lga-02 | same | worse | 116.29999999999771 / 116.29999999999771 | 429.70000000000124 / 429.80000000000126 |
| chimera_mgw-c8-439-onc8-001 | same | worse | 402.0 / 402.0 | 625.0 / 629.0 |
| color_lab3_3x0 | same | worse | 79.944 / 79.944 | 7.965499999990846 / 7.844499998409941 |
| color_lab3_4x0 | same | worse | 64.575 / 64.575 | 3.3999999999925836 / 3.393749999995465 |
| crossdock_15x7 | same | better | 14861.0 / 14861.0 | 13019.91907183856 / 13091.999999986907 |
| crossdock_15x8 | missing | better | missing / missing | 13503.999999986114 / 13643.999999986356 |
| graphpart_3g-0444-0444 | same | worse | -7603756.000000017 / -7603756.000000017 | -8242195.0 / -8319479.0 |
| graphpart_clique-30 | same | worse | 495.0 / 495.0 | 282.0 / 230.0 |
| graphpart_clique-40 | same | worse | 1183.0 / 1183.0 | 300.49999999965416 / 278.4999999841847 |
| graphpart_clique-50 | same | worse | 2312.0 / 2312.0 | 241.49999999970484 / 79.99999999966867 |
| graphpart_clique-60 | worse | worse | 3990.0 / 12350.0 | 49.499999999847965 / 24.999999999906517 |
| graphpart_clique-70 | same | worse | 12271.0 / 12271.0 | 2.4999999998821814 / 0.9999999999979965 |
| qap | worse | missing | 399796.0 / missing | missing / missing |
| toroidal3g7_6666 | same | worse | 31688641.0 / 31688641.0 | 41258660.0 / 41644358.0 |


The adverse `graphpart_clique-60` incumbent changes 3990→12350, its bound 49.499999999848→24.999999999907 and nodes57→44. `qap` loses its finite incumbent399796 and has no bound in either arm; nodes3→0. `cardqp_iqp`, color, several graph partitions, Chimera and a toroidal source retain weaker directional bounds. Positive full results, including six incumbent improvements and all23 better bounds, remain in the same complete inventory; they are not selected out or attributed to IM02. Statistical or activation causality is unresolved for favorable and adverse changes alike.

`crossdock_15x7` is the one authenticated local activation target, not a server activation census. Both measured arms remain time-limited at incumbent14861. BASE numerical bound13019.91907183856 becomes13091.999999986907; final CSV gap0.123887→0.119036, nodes13→9, raw wall60.640678766→60.701383452 s. The measured bound gain is about72.080928, not the100-unit fractional-to-integer difference from the earlier local probe. The exact integer floor13092 is lower-only, has no attainment certificate and is not the original optimum; the artifact reference primal/dual are14409. This run supplies no completed-solve speedup on the target. The final bound is numerically consistent with the locally delivered floor, but standard artifacts contain no persistent row/activation marker, so consistency alone does not authenticate the server row or its causal contribution.

`crossdock_15x8` remains limited without an incumbent: numerical bound13503.999999986114→13643.999999986356, nodes4→7, raw wall90.386231126→93.497736078 s. The earlier raw-checker cap refusal remains a refusal; this better server bound does not prove native source admission or IM02 activation. `color_lab3_3x0` retains incumbent79.944, weaker bound7.965499999991→7.844499998410, nodes377→344 and gap0.900362→0.901875. Its prior line-metric nonmatch and expensive alternative formulation remain adverse history. [All 35 static original-source leads plus the refused second crossdock](all-source-leadcases.md) retain their classes, times, objectives, bounds, gaps and nodes. This36-row inventory is not a new declaration.

Watchdog kills are four in each arm over five distinct instances. Equal counts conceal a swap: prior BASE-only `autocorr_bern30-30` now returns a feasible limited CAND, while `parabol_p` is newly killed in CAND. No result is reclassified wrong or error by the measured contract, and a killed record can never count as finished. All raw tuples and available warning tails are in [process risks](../analysis/process-risks.json):

| Instance | Status B/C | Wall B/C (raw s) | Return B/C | Killed B/C |
| --- | --- | --- | --- | --- |
| acopf_caseactivsg70k_qcqp | time_limit / time_limit | 120.264910818 / 120.288205460 | -9 / -9 | True / True |
| autocorr_bern30-30 | null / feasible | 120.028160894 / 61.454430497 | -9 / 0 | True / False |
| parabol_p | time_limit / null | 116.573220821 / 120.057394626 | 0 / -9 | False / True |
| watercontamination0202 | null / null | 126.032740978 / 124.512701638 | -9 / -9 | True / True |
| watercontamination0303 | null / null | 124.708884349 / 123.723334174 | -9 / -9 | True / True |


The measured hard watchdog is `1.5*60+30=120` s; process cleanup/scheduling can extend reported wall beyond it. Both water-contamination cases and `acopf_caseactivsg70k_qcqp` are killed in both arms. The acopf records retain `time_limit`, no objective/bound and zero nodes despite process return-9. Six fallback records lack worker-emitted version/load/solver/crossover fields; the measured launcher initializes a sparse fallback record when no `result.json` exists. All3212 observed crossover fields equal0. Available tails warn about large/infinite bounds; the BASE autocorrelation tail also reports dense-LP refusal and ordinary fallback. Those warnings do not establish the cause of a kill. There is no per-instance server output or persistent IM02 marker in these standard files.

The ready packet has207 hash-verified payloads, both whole-final-source PASS reviews, 36 recorded passing tests, exact target source/native-row evidence, and eight final nonbinding native OFF observations. This preparation additionally verifies93 ready descriptors and140 unchanged Rust/build Git blobs against both immutable solver commits; it binds all five changed source files. Qualification uses exact Python source with the unchanged frozen-baseline Rust facility SHA256 `8c9aad637ac0822321f21d049c2e28d9f04c0e5907e0297dec24ce2d81589224`, not an independently rebuilt wheel. Local source capture0.014549 s, post-capture floor0.015363 s, ordinary producer0.934945 s and full recognition/publication0.083467 s are single descriptive observations. One extra2793-nonzero row and no new columns are real costs. The long local target adds LP pivots10896 versus10067 and LP time8.870 versus8.117 s; both120-second probes overrun and remain excluded from OFF authority. No local cost is used as a server speed estimate.

The inherited deterministic duration/absolute-deadline defect and retracted600-second nonbinding claim remain separate in the ready/preflight packet. Its qualified final1e9-budget native OFF controls have their own actual-clock proof. The measured harness calls `Model.solve(time_limit=...,threads=1)` without deterministic mode and clears ambient solver options. This preparation neither repairs the baseline nor extends that local erratum to a causal explanation of normal-mode server outcomes. No experiment, tuning variant, extra control, server extraction, native solve, test or build was performed.

Before assigning fresh official DATA reviews, ROOT needs a complete new unaccepted results report bound to these five originals and exact source/options/profile, containing the full/prospective/single-target views, both unresolved losses, all strict slowdown/cost/process inventories, full directional quality and favorable/adverse source leads. Publish its exact transitive report inputs and build/readback receipt in a new packet after the currently frozen report batch; do not rewrite that batch or admit this measurement through its existing receipts. Two new independent official DATA reviews, including gpt-6.1-sol, must assess the actual new report and data. This preparation receipt is not one of those votes. If causal activation attribution is needed, separately qualified server-output evidence is still missing; no marker absence is interpreted as nonactivation. Remote conda-lock/build/runtime closure, between-run variability and the causes of losses/quality/cost/kills remain limits, not claims to have been resolved. ROOT retains the later decision and publication/admission steps.
