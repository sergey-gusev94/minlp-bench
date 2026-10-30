**PRELIMINARY / UNACCEPTED — SCIP JC04 completed run 41048856763 intake.** This packet preserves the completed experiment and fresh saved-record calculations. It grants no official DATA vote, measurement acceptance, performance judgment, causal claim, merge, publication or new experiment authority. Preparation author: `/root/jc04_completed_intake`, working alone with no children. All new files are confined to this benchmark directory; the shared report, solver repositories, PRs, branches, defaults, tags and baselines were not changed.

The actual candidate is `8cb2898625bb82136e9276f7037ace461912f7fb` from PR32, against corrected AB5 `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf`. The candidate option is exactly `separating/sharedscalar/enabled=TRUE`; BASE options are empty. `run.json` binds harness `255831890a6a446257916e8f9e2df039976a9456`, full 1609, 60 seconds, 24 workers, automatic CPU placement (`cpus:null`), 16000 MB, one-second SGM shift and recipe `ec76801e5129`. BASE is cached from the earlier fresh corrected AB5 self-comparison **40779254550**. There was no fresh BASE in JC04.

The preserved completion checkpoint reports `completed/success`, workflow created `2026-10-30T11:32:56Z`, updated `2026-10-30T12:12:14Z`, and exact harness head. Its `Z` timestamps are UTC. Run `started=2026-10-30T07:33:54.341702`, `finished=2026-10-30T08:12:10.346187` and reused BASE `measured=2026-10-28T20:51:00.895387` are naive host-local `datetime.now()` strings and are not relabeled UTC. They do not provide per-arm timing boundaries.

All five originals were hashed before their contents were analyzed, at `2026-10-30T12:33:41.317929+00:00`. They were never edited. The original files and this first freeze are retained under `download/bench-41048856763/` and `intake/original-five-freeze.json`.

| Original | Bytes | SHA256 |
|---|---|---|
| run.json | 1169 | `e514ba819011ae399358858955743787c05594ef7f7c4ddca7be305b6ab6f790` |
| summary.json | 944 | `3ae9cb43ada3a74859dd461da7776ddd54baca6b3f68d0b18b9eb7a71743c3b9` |
| instances.csv | 245666 | `3a94c1bdba1e7dede6d53a786767d36bd23b489422797a989f3c3118cc184077` |
| report.md | 133608 | `8030de05f4d0d6d9735106914875da48aaef1818906fceb336d45941c611c49b` |
| results.jsonl | 758210 | `bf3358435957c17f7dae7128a5a516717483d0c5e500e98d9ff50ab97acb842d` |


The complete 212-file qualified native pilot packet is snapshotted under `intake/source-packet/`, including the earlier rejected attempt, both final entire-source review receipts and their model/identity limits, qualified binary/test objects, saved logs and counters, predeclared source policy, all 1609 identity inventory, cost policy and final readiness. Both full solver source trees are preserved as archives with commit objects and recursive Git tree inventories. All 2928 BASE and 2931 candidate blob identities were checked against archive contents; all 2928 BASE SHA256 values match the qualified baseline-source manifest. The six changed files are `src/CMakeLists.txt`, `src/scip/scipdefplugins.c`, `src/scip/scipdefplugins.h`, `src/scip/sepa_sharedscalar.c`, `src/scip/sepa_sharedscalar.h`, and `tests/src/sepa/sharedscalar.c`.

The original JC04 theory/diagnostic ROOT gate `1085ff7db9f84b88c24449777c0d24df77575f6e83d0bf4d97178ab1c7d2d66e`, later gate/custody files, and the original bounded release are retained under `intake/authority/`. Their published component bytes are pinned to immutable report `9b332a9fed93a04c11213296581c923cbefb78e5`; the original bounded release accurately retains its earlier publication reference. The independent ROOT preflight receipt is exactly `d5a151a679dcc42b2dccbfe2a8ab89763825f42638a547633afb9b225464eccf`, preceding dispatch. Prior whole-source review and preflight outcomes authorize that source/profile comparison; they are not result DATA votes. See `analysis/source-qualification-binding.json` for all receipts, source/build/fixture bindings and scope limits.

The structural family and complete list of nine come from the retained pre-outcome policy/binding, not from measured improvements. Declared `.nl` fixture filenames are mapped to logical instance names only by removing that exact declared filename suffix. Raw/CSV instance names remain untouched and exactly match the pinned full set. The nine fixtures themselves are copied and checked against the qualified all 1609 inventory. The saved preflight chronology records the policy before the first local outcome, with its explicit limitation that filesystem mtime is not independent cryptographic timestamp authority. Native acceptance or exclusive reach is not asserted for any of the nine.

The five actual run artifacts contain exactly 1609 CSV rows and 3218 unique `(name,arm)` records, one complete pair for every pinned full-set member, with no duplicate, missing or extra key. All 25,744 raw/reference-to-CSV fields reconcile, including statuses, classifications, rounded wall times, full objective/bound/node values, reference bounds and conditional six-decimal gaps. The copied reference `instancedata.csv` matches the exact harness `data/minlplib.sha256` pin. Invoking only the immutable measured harness `report()` on copied inputs reproduces original `summary.json`, `instances.csv` and `report.md` byte-for-byte. No solve, source fetch or build is invoked. Mismatches are refused; no record normalization was introduced. See `analysis/raw-csv-reconciliation.json` and `analysis/measured-harness-report/`.

Reused BASE origin is authenticated against `intake/origin40779254550/` (all original five) and `intake/canonical40779254550/` (the four published canonical files). Every one of the 1609 BASE raw lines matches the origin BASE line sequence byte-for-byte; all keyed full objects also match. Every BASE/reference CSV field matches (16,090 checks); all canonical four bytes equal the origin download. Origin and JC04 solver, source, empty options, full set, limit, host, workers, CPU placement, memory, shift, harness and recipe match. The descriptor measured string equals the origin naive finished string. Origin metadata proves a fresh AB5-vs-AB5 comparison; the retained origin workflow metadata has the same measured harness. The current cached BASE is that same observation, not a new noise sample. See `analysis/base-identity.json`.

The supported calculator is frozen from immutable report 9b `report/tools/analyze_run.py`, checked equal to the current working copy, alongside its immutable README. It is independent of the measured harness replay. It ran successfully for full 1609, prospective 9 and fixed local target waterno2_06, each using corrected AB5 self 40779254550. No historical-profile override was needed or used; old a767 self data were not used. Exact CLI arguments and captured output are in `analysis/commands.json`. From this benchmark directory the prospective recipe is:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 intake/calculator/analyze_run.py \
  download/bench-41048856763 --affected intake/prospective9.txt \
  --self-comparison intake/origin40779254550 --summarize-affected \
  --label scip-jc04-prospective9 --out NEW_EMPTY_OUTPUT_DIRECTORY
```

The full recipe substitutes `intake/harness/255831890a6a446257916e8f9e2df039976a9456/sets/full.txt` and label `scip-jc04-full1609`. The target recipe substitutes `intake/target-waterno2_06.txt`, omits `--summarize-affected`, and uses label `scip-jc04-target-waterno2-06`. Existing generated calculator outputs are retained; replay into a new destination. The supported calculator uses rounded CSV wall times; the following table also shows independent raw-wall calculations. SGM uses shift 1 and charges every nonfinished class at 60 seconds, so it conceals uncapped overruns and wrong/error wall costs. Finished means solved or unverified.

| Fixed scope | n | Finished B→C | SGM CSV B→C | CSV C/B | Raw C/B | Both finished | Both-finished CSV C/B | Gain/loss |
|---|---|---|---|---|---|---|---|---|
| full 1609 | 1609 | 798→794 | 13.039948→13.237627 | 1.015159507 | 1.015099740 | 794 | 1.041270615 | 0/4 |
| prospective 9 | 9 | 3→2 | 31.274217→33.622665 | 1.075092124 | 1.075059583 | 2 | 1.334793795 | 0/1 |
| target_waterno2_06 | 1 | 0→0 | 60.000000→60.000000 | 1.000000000 | 1.000000000 | 0 | missing | 0/0 |


Corrected AB5 self 40779254550 has finished 798→798, no gains/losses or strict large slowdowns; full CSV SGM 13.039947504→13.042874677, ratio 1.000224477. Prospective9 self has finished 3→3, no flips; CSV SGM ratio 0.998835155. These are prior source/profile-matching self observations, not a confidence interval or fresh current-run noise measurement. No performance recommendation follows from these arithmetic comparisons.

| Class | Full BASE | Full CAND |
|---|---|---|
| solved | 798 | 794 |
| unverified | 0 | 0 |
| limit | 800 | 804 |
| wrong | 4 | 4 |
| error | 7 | 7 |


The following includes every declared family member and the fixed activation target waterno2_06. Time is the original rounded CSV wall time; native LP counters and feature activation are absent in every server pair. All original precision is in `analysis/prospective9-original-records.json`; raw and CSV gaps are separately retained in `analysis/limit-gap-raw-csv-precision.csv`.

| Declared instance | Class B→C | Status B→C | Time B→C (s) | Nodes B→C |
|---|---|---|---|---|
| waterno2_01 | solved→solved | optimal→optimal | 1.37→1.12 | 11.0→1.0 |
| waterno2_02 | solved→solved | optimal→optimal | 5.17→9.73 | 113.0→67.0 |
| waterno2_03 | solved→limit | optimal→time_limit | 49.43→60.11 | 9249.0→9302.0 |
| waterno2_04 | limit→limit | time_limit→time_limit | 60.09→60.1 | 4699.0→4629.0 |
| waterno2_06 | limit→limit | time_limit→time_limit | 60.1→60.09 | 1941.0→1909.0 |
| waterno2_09 | limit→limit | time_limit→time_limit | 60.09→60.09 | 614.0→584.0 |
| waterno2_12 | limit→limit | time_limit→time_limit | 60.09→60.1 | 251.0→268.0 |
| waterno2_18 | limit→limit | time_limit→time_limit | 60.1→60.1 | 108.0→92.0 |
| waterno2_24 | limit→limit | time_limit→time_limit | 60.09→60.15 | 1.0→1.0 |


| Declared instance | Incumbent B→C | Bound B→C | Gap B→C | Paired-limit incumbent/bound |
|---|---|---|---|---|
| waterno2_01 | 19.456677→19.456680 | 19.456677→19.456680 | not limit→not limit | not paired limits |
| waterno2_02 | 39.570989→39.571004 | 39.570989→39.571004 | not limit→not limit | not paired limits |
| waterno2_03 | 115.003820→115.004513 | 115.003820→98.012380 | not limit→0.147752 | not paired limits |
| waterno2_04 | 147.021467→147.021487 | 67.515942→65.424597 | 0.540775→0.555 | same/worse |
| waterno2_06 | 292.723593→315.152247 | 61.998990→61.465430 | 0.7882→0.804966 | worse/worse |
| waterno2_09 | 1009.877651→1017.247467 | 143.751540→146.882329 | 0.857654→0.855608 | worse/better |
| waterno2_12 | 2675.424100→2662.242536 | 289.350617→304.383208 | 0.891849→0.885667 | better/better |
| waterno2_18 | 5642.163803→5762.486071 | 565.117840→580.992941 | 0.89984→0.899177 | worse/better |
| waterno2_24 | 9490.775498→9490.775498 | 511.887624→511.887624 | 0.946065→0.946065 | same/same |


Waterno2_03 loses its finished classification at raw wall 49.425361609→60.105014497 seconds, with nodes 9249→9302 and final candidate gap 0.147752. It is below the >55-second borderline rule. Waterno2_06 is limited in both arms: incumbent 292.723592554314→315.152247464024, bound 61.998990232563→61.4654304697095 and raw final gap 0.788199544521→0.804965914207. Its SGM entry is 60→60 because both are limited; that equality does not describe final-quality equality or native feature activation.

Full1609 gains are empty. All four losses, including full-set side effects outside the prospective nine, are listed below. Only blend480 and fo8 have a finished-arm time strictly >55 seconds and are labeled borderline. Ex8_4_5 remains class limit despite printed gap 0.0; the harness gap tolerance can return zero without changing status or finish classification. Wrong/error results remain their authentic classes.

| Lost instance | Raw wall B→C (s) | CSV wall B→C (s) | Borderline >55 | Final candidate gap |
|---|---|---|---|---|
| blend480 | 58.991453620→60.060253932 | 58.99→60.06 | True | 0.046188 |
| ex8_4_5 | 42.614816170→60.040049873 | 42.61→60.04 | False | 0.0 |
| fo8 | 58.482892645→60.094457244 | 58.48→60.09 | True | 0.103139 |
| waterno2_03 | 49.425361609→60.105014497 | 49.43→60.11 | False | 0.147752 |


The protocol strict slowdown conjunction is **CAND >2×BASE and CAND−BASE >5 seconds**. It finds zero in both raw and rounded CSV arithmetic, with no rounding-only discrepancy. That conjunction does not replace the full cost inventory. Six raw uncapped increases exceed five seconds:

| Instance | Raw wall B→C (s) | Increase (s) | Class B→C |
|---|---|---|---|
| emfl050_5_5 | 22.591708897→33.260466141 | 10.668757244 | wrong→wrong |
| ex8_4_5 | 42.614816170→60.040049873 | 17.425233703 | solved→limit |
| junkturn | 104.341963317→109.726126833 | 5.384163516 | limit→limit |
| telecomsp_nor_sun | 100.301211973→106.713197440 | 6.411985467 | limit→limit |
| truck | 99.254649077→105.616547718 | 6.361898641 | limit→limit |
| waterno2_03 | 49.425361609→60.105014497 | 10.679652888 | solved→limit |


All 1609 uncapped wall costs, solver times, node values and explicit absent load/LP markers are in `analysis/all-uncapped-wall-costs.csv`. Costs above 60 seconds are retained, including limits that return after the nominal solver time budget. The harness hard kill is 1.5×60+30=120 seconds; scheduling can make observed wall slightly exceed 120. `limits/memory=16000` is a SCIP setting, not a measured RSS or OS memory-cap attestation.

The exact measured-harness paired-limit quality arithmetic is below. Counts use only instances classed limit in both arms. All gaps compare values in the original objective sense; primal and dual reference gaps both use the reference feasible (primal) value, exactly as the harness does. Missing is worse than finite; two missing values are a separate category. Direction uses `1e-6 + 1e-4*max(1,abs(BASE value))`, with no added materiality threshold. Gap is zero within that tolerance, otherwise one if missing or opposite sign, otherwise relative distance. CSV gaps round this raw calculation to six decimals; objective/bound/node CSV fields preserve raw values.

| Fixed scope | Paired limits / finite reference primal | Incumbent better/worse/same/missing | Bound better/worse/same/missing | Mean final gap B→C | Mean primal ref gap B→C | Mean dual ref gap B→C |
|---|---|---|---|---|---|---|
| full 1609 | 800/757 | 1/35/597/167 | 4/287/449/60 | 0.646783187→0.650326647 | 0.326066380→0.328124031 | 0.510594467→0.513274116 |
| prospective 9 | 6/6 | 1/3/2/0 | 3/2/1/0 | 0.820730438→0.824413627 | 0.096369218→0.111487253 | 0.809318997→0.809855302 |
| target_waterno2_06 | 1/1 | 0/1/0/0 | 0/1/0/0 | 0.788199545→0.804965914 | 0.033600145→0.102376583 | 0.780835589→0.782721705 |


`analysis/paired-limit-metrics-exact-harness.json` reproduces the full original limit-summary object exactly and derives prospective 9/target metrics from the same rules. `paired-limit-quality-all.csv` retains all 800 paired limits; `paired-limit-quality-directional.csv` retains every directional difference. `final-quality-any-limit.csv` also retains the four lost finishes, for 804 rows. Its adverse union includes 35 incumbent and 290 bound deteriorations when at least one arm is limited (the latter includes three lost-finish bounds). Supplemental own-arm quality fields in `quality-counts.json` have different per-arm populations; the explicitly labeled finite-reference-dual gap there is distinct from the harness reference-feasible-value gap and is not substituted into the table above.

All adverse/status/process/cost/quality/node observations are joined in `analysis/all-adverse-union.json`, `.csv` and the complete readable `preparation/all-adverse-register.md`. The union contains **331** instances; its 1600-instance fixed outside-prospective complement contains 325 of those. It is not restricted to timing exceptions or outcome-selected affected instances. Reasons overlap:

| Reason | Full1609 count |
|---|---|
| candidate_error | 7 |
| candidate_wrong | 4 |
| final_limit_bound_worse | 290 |
| final_limit_incumbent_worse | 35 |
| lost_finish | 4 |
| new_hard_kill | 1 |
| nodes_increase | 3 |
| process_risk_in_either_arm | 13 |
| status_change_requires_review | 5 |
| uncapped_raw_wall_increase_over5s | 6 |


The three node increases are polygon100 1→2, waterno2_03 9249→9302, and waterno2_12 251→268. Complete status/node/LP records for all 1609 are in `all-status-node-LP-markers.csv`; all 3218 raw missing-field markers are in `all-raw-missing-markers.csv`. The server raw schema records status, wall, return code, killed, objective, bound, nodes and solver_time, plus output_tail for 25 records. It contains no load_time, native LP call/iteration or feature-row counter. Those absent counters are never filled with zero or inferred from nodes/time.

| Raw status transition | Instances |
|---|---|
| None -> None | 12 |
| infeasible -> infeasible | 6 |
| optimal -> optimal | 792 |
| optimal -> time_limit | 4 |
| time_limit -> None | 1 |
| time_limit -> time_limit | 794 |


Hard kills are BASE 5 / CAND 6. Both arms are killed on acopf_case13659pegase_qcqp, arki0018, parabol_p, radar-3000-10-a-8_lat_7 and saa_2. Acopf_caseactivsg25k_qcqp changes from BASE time_limit, rc 0, not killed, wall 118.159456667, nodes 0, solver_time 115.31 to CAND null status, rc −9, killed, wall 120.145491443, missing nodes and solver_time. Its objective and bound remain missing in both. This is the sole new missing numeric-field transition. All 13 process-risk instances and authentic output tails are retained in `analysis/process-risks.json`; no missing marker is treated as successful completion.

| Raw missing/field marker | BASE | CAND |
|---|---|---|
| bound_missing_or_nonfinite | 71 | 71 |
| nodes_missing_or_nonfinite | 12 | 13 |
| objective_missing_or_nonfinite | 178 | 178 |
| output_tail_present | 12 | 13 |
| solver_time_missing_or_nonfinite | 12 | 13 |
| status_missing | 12 | 13 |


All four authentic wrong labels occur in both arms with the same reported objective/bound values. The pinned classifier and exact references remain in force: emfl050_5_5 bound 18.9135980590373 exceeds reference primal 18.91165289 by 0.0019451690373, beyond tolerance 0.001892165289 (and its optimal objective fails the same primal check). The reference dual 18.91340776 also exceeds its reference primal; that reference inconsistency is retained without normalization. Ex7_3_5 objective 1.20596419925727 is below reference dual 1.206653048 by 0.00068884874273, beyond tolerance 0.0001216653048. Hybriddynamic_fixedcc objective 1.47352686807125 is below dual 1.473777778 by 0.00025090992875, beyond tolerance 0.0001483777778. Hybriddynamic_varcc objective 1.53587537971815 is below dual 1.536415161 by 0.00053978128185, beyond tolerance 0.0001546415161. These are authentic historical/current labels, not established JC04-caused errors or resolved correctness findings.

The seven error labels also occur in both arms. Ann_compressor_tanh, ann_cumene_tanh, ann_fermentation_tanh and ann_peaks_tanh have authentic unsupported `tanh` reader tails; fuzzy has unsupported `vararg expression`. These five exit rc 0 without final status and remain error. Batchs201210m and wastewater12m2 have authentic LP solver error −6 tails and rc 255, without final status. `analysis/wrong-error-investigations.json` retains all eleven wrong/error instances, exact original raw objects, reference rows and tolerance-trigger explanations. No label was repaired, dismissed or reclassified to make a comparison pass.

Actual SCIP execution/parsing is in pinned `bench.py`, not a separate SCIP worker: `solve()` writes limits/time60, limits/memory16000, lp/threads1, parallel/maxnthreads1 plus the exact candidate setting, runs `scip -s ... -c read ... -c optimize -c quit`, and applies a 120-second process wall kill. `clean_env` constrains the external thread variables. `parse_scip`, version2, reads final SCIP status/objective/bound/nodes/solver_time, or the last complete progress row for objective/bound if status is absent. It maps nonfinite and absolute values≥1e20 to missing. No native LP statistics are requested or parsed. The cache key includes source, recipe, exact options, sorted set, time, workers, memory, CPU placement, host and `parse:2`; reconstructed stored key prefix is `65f85fdfa75de5ed`.

The preserved build recipe scripts pin SoPlex v8.1.0 and PaPILO v3.0.2, use the conda SCIP dependency lock, Release SCIP with Ipopt/PaPILO, SoPlex as LP solver, and ZIMPL/GMP/MPFR/readline disabled, TPI none. Original measured metadata uses recipe ec76801e5129 for both origin and current candidate build. The small local conda-lock context reconstructs recipe 3f62bdc1da4b, which **does not match** the recorded server recipe. Its bytes and this mismatch are retained. The actual server lock/build.log/executable/dependency closure are missing from the five artifacts and job log; the local lock is not substituted for them. Source and record/profile identity checks still reconcile; remote full build/runtime attestation remains unavailable.

Only two read-only GitHub queries were made: one completed-current-workflow job log and one origin workflow metadata read, with argv, exit codes, stdout/stderr and hashes retained in `intake/commands.json`. Both succeeded. The current job log contains the exact sharedscalar option and recipe string, but zero native LP statistics, SCIP Status, or work/out.txt content. Those option mentions are not activation evidence. Server work/*/out.txt, complete per-instance native logs, feature-row counters and native LP call/iteration counters were not artifacted. No remote solve, build, dispatch, watch, retry, mutation or polling experiment was performed.

Local source qualification stays separate. The complete saved 12 baseline/OFF observations on waterno2_06 and nuclearva match status, nodes, primal, dual and seven native LP call/iteration categories across three repeats per arm/model. They were node-limited with nonbinding time limits, use the qualified local binaries/configuration, and were not rerun. The preserved local ON target readbacks authenticate one global two-column stored row at separator and LP acceptance; activation counters are accepted 1, applied 1, source_triples 78, renamed 54, points 1, nonviolated 49, weak 5, rows 1, workleft 961878 (38122 bounded work credits consumed, not time or instructions). Source caps and full cost policy are retained in `analysis/local-qualification-counters.json`: MAXCONSS/MAXVARS 20000, MAXEDGES/MAXUNITROWS 1024, MAXTRIPLES 256, MAXPOINTS/MAXROWS 64, MAXALIASES 32, MAXWORK 1000000, at most one accepted row, inherited nonrenewed solve deadline. Source traversal, aliases, row checking, insertion/reoptimization and later search must all be charged to ordinary full solve costs; there is no server-specific attribution from these local observations.

The retained adverse local ON target has the same incumbent 432.587959509805 but dual 23.8305262499699 versus baseline/OFF 23.9707035075580. Native LP categories show ON dual LP 56 calls / 17973 iterations versus 54/17962, diving/probing 517/46618 versus 517/46619, strong branching 31/3276 versus 30/3039, and primal LP 8/0 versus 7/0. The local build is a changed-unit build reusing 434 AB5 objects, not a fresh full rebuild or transitive runtime attestation. These local numerical/cost fields do not establish full 1609 feature activation, final-root persistence, causality for JC04 timing/quality differences, or a speed result.

Required missing inputs and unresolved limits are explicit: actual server conda lock/build log/binary/runtime closure; full server per-instance native logs and LP/feature counters; per-instance reach/refusal/root-persistence evidence; fresh concurrent BASE measurements (not requested or authorized for this intake); and official result DATA reviews/report publication bindings, which do not yet exist. Original raw tails are only up to 3000 characters for missing/error statuses and are not complete logs. The existing saved source/preflight reviews do not cover these completed results. No additional experiment is requested or run.

The preparation is complete for ROOT handoff. ROOT still owns integration into a complete new unaccepted report, exact transitive source/build/PDF-readback bindings for that report, and two fresh independent official DATA reviews before any accepted measurement or performance judgment. This brief is neither such a review nor a vote. No recommendation about default, baseline, merge, admission or follow-up experiment is made. `preparation/preparation-manifest.json` and `preparation/receipt.json` bind this packet; `PYTHONDONTWRITEBYTECODE=1 python3 preparation/verify.py` performs the final read-only verification.
