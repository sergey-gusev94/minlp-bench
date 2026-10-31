# Discopt integer-aggregate-row run 40623523333: result facts

All 3218 raw classifications match the recorded harness checker. Reference-verified solves increase 608→611; the same one unverified case gives 609→612 finishes. There are three gains, one clear and two borderline, with no losses, wrong results or errors. No pair of precise raw wall times exceeds both twice baseline and a five-second increase.

The original 848-member set is an exposure screen. It is not a set of accepted rows or runtime activations: its existing source-only census found zero original admissions. The clear MAXCSP gain is outside the screen; the other two gains are inside it. The observed finishes remain in the totals without being presented as traced aggregate-row activations. Common-finished time rises about 3%, and all adverse quality and actual elapsed-time costs remain visible. This packet does not choose an outcome.

## Actual source, profile and comparison base

Candidate: `32625d85c40617f7976871ee53bfb7a08f90db8b`, sole option `DISCOPT_INTEGER_AGGREGATE_ROW=1`. Frozen Discopt baseline: `8740242d1688072bd9b444cc106a5b2370ccad86`. The completed run uses harness `255831890a6a446257916e8f9e2df039976a9456`, `full`, 60 seconds, 24 workers, automatic CPU placement (`cpus:null`) and 16000 MB. Every one of the 3218 raw records explicitly contains `cpu:null`; this is the expected automatic-placement record, not missing affinity data or evidence of a particular physical-core assignment.

The four files are `/home/sgusev/worktrees/minlp-campaign-report/report/data/discopt-integer-aggregate-row/40623523333/{summary.json,instances.csv,report.md,run.json}`. Raw records are `/home/sgusev/work/minlp-campaign/downloads/40623523333/bench-40623523333/results.jsonl`, SHA-256 `ceeb511553ff07065eaadfea5f1fa82181dac3880e196ee381ce8ab830b43bb7`. Run metadata SHA-256 is `4fd4196768e887a42daffe0d82af0c19b94b7319deb553d3b3bc6c7dd90ddbc4`.

The actual cached BASE is the BASE arm of frontier run `40616068911`. Its metadata records a newly measured baseline arm, no reuse, the same 255/24/automatic/full60/16000 profile, empty base options and results recipe `ef1da1dff85c`. This audit independently compares all 1609 BASE raw objects and every BASE CSV field against that origin: equality is exact. Its finished-time metadata `2026-10-28T00:26:20.770985` matches this run's `base_reused_from.measured`. Candidate start/finish are recorded as `2026-10-28T01:05:57.507750` and `2026-10-28T01:52:38.202900`; these timestamps are retained as written. The arms were not measured simultaneously.

The prior 48-worker, explicitly placed self-comparison `40441271447` remains historical. Its profile and recipe differ, so it is not a matching-profile noise estimate or this run's cached BASE. No old result is rescored or silently pooled. Planned supplementary controls are not treated as already measured evidence.

The source checker is loaded exclusively from the recorded Git object `255831890a6a446257916e8f9e2df039976a9456:bench.py`, archived as `checker-bench-25583189.py`, SHA-256 `b6f62d6c34399f3d92117fa45e3d64e4a7fd6a53092d4b01c9b1812429a39169`. The mutable working `bench.py` is not used to infer the historical checker. Reference data, checker constants and the full-set identity are bound by the independent receipt.

Root's immutable CSV/metadata input is `../decision-root-metrics-prejudgment.json`, SHA-256 `df75cfda2310226bd406fefe83c3ebed610d84681507a531653e30a02df8b4c6`. It remains unchanged. Its ratios use the one-second shift and rounded CSV times, with limited cases charged at 60 seconds:

| Scope | Finished, base → candidate | Full-set ratio | Common-finished ratio |
| --- | ---: | ---: | ---: |
| Full, 1609 instances | 609 → 612 | 1.008878708216 | 1.029516687921 over 609 |
| Exposure screen, 848 instances | 268 → 270 | 1.002401283412 | 1.009084195779 over 268 |

Full verified solves are 608→611; exposure-screen verified solves are 267→269. The same unverified case is included once in each relevant finished count. The exposure ratios do not describe the performance of an admitted-positive subset.

## Frozen metadata roles and audit limits

The preparation binding `predecision-binding.json`, SHA-256 `aebc2f88a3141d1e6a07b88a63cfd56fdd5f0793eed4fdee5a7a1707c4d3a86a`, is unchanged. It archives pre-publication declaration-ready and approved-live-ready bytes as separate roles, and separately preserves both manifest metadata versions and the 848-name exposure declaration. Exact source, baseline, option, review paths and original screen are fixed.

The later user-authorized execution profile is 255/24/automatic. `execution-role-binding.json` preserves the current declaration and completed-live operational snapshots separately from preparation. Publication, dispatch and execution-profile additions are not represented as unchanged bytes. The measured run and actual comparison BASE, rather than earlier prospective worker/noise prose, govern this audit.

This is the real completed Discopt run. The separate native SCIP aggregate job canceled before execution is not substituted for it. The subsequent SCIP baseline-fix hold does not alter this completed Discopt874 comparison. No control, solver, probe, test, variant, rerun, source edit, remote/server action, default/PR change or shared-report rewrite is performed here. The bounded source-path review reads existing source and qualification evidence only; it is not a reopened proof or a new experiment.

## Every classification and process outcome

The independent `classification-independent.md` receipt checks one raw record per name and arm, all 3218 classes, every CSV class, summary counts and exact BASE identity. There are no wrong or error classes. Each arm has 1605 normal return-code-zero records and four return-code-minus-nine hard kills; the same four names are killed: `autocorr_bern30-30`, `watercontamination0303`, `acopf_caseactivsg70k_qcqp` and `watercontamination0202`.

A killed record need not have every parsed field absent. In particular, acopf_caseactivsg70k retains a parsed `time_limit`, zero nodes and load/solver times despite return code -9. The recorded checker correctly keeps it limited. It is not promoted into a finish or mislabeled a process inconsistency. No new kill or process anomaly appears.

The unchanged unverified instance is `ball_mk4_15`, infeasible in both arms. Its reference has no primal and finite dual `58.828859`, so the reference does not confirm infeasibility. The class is retained, not upgraded to a verified solve.

Ordinary raw records contain version and timing/result fields, not aggregate-cut counts, exact helper routes, original point vectors, whole-call graphs or complete phase profiles. All non-killed records carry the expected Discopt version and disabled MILP concurrent-cross marker. Source identity comes from validated metadata and archived source bindings, rather than that shared version string. Reference-value agreement is not a fresh point-feasibility proof for all 1609 outputs.

## Every gained instance

All six records below have return code zero, are not killed and pass the recorded reference checker.

| Instance | Exposure-screen member | Base → candidate | Wall seconds | Nodes | Candidate objective / bound |
| --- | --- | --- | ---: | ---: | ---: |
| maxcsp-geo50-20-d4-75-36 | no | limit → solved | 61.248663177 → 44.873690388 | 0 → 1 | 0 / -1.007105427357608e-12 |
| ortez | yes | limit → solved | 60.494436949 → 56.937088632 | 117 → 113 | -9532.039052964714 / -9532.039149088097 |
| util | yes | limit → solved | 61.657767460 → 60.392366880 | 239 → 505 | 999.5787503299025 / 999.5538990471599 |

MAXCSP is the sole clear gain, because the finished arm is below 55 seconds. Its reference primal and dual are zero; the baseline reports neither incumbent nor bound. The candidate reports the reference optimum and a lower bound about `1e-12` below zero. It has 1000 binary coordinates and 50 original linear constraints with a nonlinear objective, so it is outside the original nonlinear-row exposure screen. The observed gain remains in full totals without being described as a logged row-interval activation.

Ortez keeps exactly the same incumbent, `-9532.039052964714`, while closing the reported gap. References are `-9532.039053/-9532.039057`; its candidate relative objective/bound gap is about `1.01e-8`. Its 56.937-second finish is borderline. The changed node count is retained; no identical-search claim is made.

Util improves the reported incumbent from `1000.7242316556276` to `999.5787503299025`. Its lower bound is essentially unchanged, `999.553899046543→999.5538990471599`, and its reference primal/dual is `999.5787502`. The candidate reports optimality with a relative objective/bound gap about `2.49e-5`, not exact bound equality. Its normal finish at 60.392 wall seconds is beyond the nominal soft limit but is not hard-killed; the recorded checker counts it solved. It is borderline under the 55-second rule. The 239→505 node increase is a material work difference, not evidence of the same execution shifted in time.

There are no lost finishes. All three gains remain visible, with the two borderline cases separated from the clear one.

## Original admission versus runtime source paths

The frozen 848-name header screen contains sources with a nonlinear constraint and a declared integer coordinate. The existing full source census records 848 scans, zero recognized original sources and zero parser errors. Ortez has 74 original rows refused with 650 counted work; util has 167 refused with 1332 work. Their presence in the screen does not make them accepted source examples.

The accepted mathematical pass adds affine integer-aggregate interval consequences while retaining source rows. It does not publish an incumbent or standalone objective bound. The complete server records do not retain its cut/scan statistics, so this data audit cannot establish an added-row event behind any gain.

The bounded companion `bounded-source-path-gains.md` examines objective/auxiliary-row lifecycle and hook order at the measured source. Recognition occurs in decorators on public Model.solve and solve_model before their bodies. The pass reads the current constraint list, not the objective. The active-model identity guard prevents a repeated pass for the same model during nested calls. Later lowering or auxiliary-row creation on that active object is not automatically a new scan. A genuinely different model passed through a decorated solve may be scanned; the guard is not a global ban on copied or rebuilt models.

The original MAXCSP constraints are linear and supply no quadratic rank-one source row. The objective is not lifted into an aggregate source row by this pass. Ortez/util original nonlinear constraints contain continuous coordinates or unsupported structure and are refused by the integer-only capture. Their source census and this hook order explain why zero original admissions cannot be presented as positive original-source strengthening. They do not prove no recognition or added row occurred in every later distinct internal model.

Even with no added rows, an enabled attempt is not a zero-cost no-op. It performs lookup/import, capture and bookkeeping, subtracts elapsed recognition from the time budget passed onward, and attaches statistics. This is a concrete non-cut execution path, not a measured estimate of its cost or proof that it caused any observed timing/quality change. Later ordinary solver decisions can depend on time budgets. Without the missing call/phase/cut telemetry, the source and data do not separate such effects or establish a unique scheduling, placement or hardware cause.

No admitted original positive case or concrete material implementation defect is exposed by the current evidence. The source-path assessment does not justify relaxing integer-only or rank-one conditions, changing policies or launching another experiment. The three constructed mixed NL activations remain separate local correctness/class evidence, not official server speed evidence. Planned baseline controls may later provide additional unchanged-source descriptive context; no control result or statistical conclusion is assumed here.

## Actual elapsed-time costs

The severe-slowdown scan uses every precise raw wall pair, including limited and killed records, without capping at 60 seconds. None satisfies both `candidate_wall>2*base_wall` and `candidate_wall-base_wall>5`. That does not erase the largest elapsed increases:

| Instance | Actual wall seconds, base → candidate | Increase | Recorded class |
| --- | ---: | ---: | --- |
| gastrans582_cold17_95 | 60.643671 → 90.592149 | 29.948478 | limit in both |
| ghg_3veh | 63.798731 → 80.976322 | 17.177591 | limit in both |
| elec200 | 61.400754 → 77.467873 | 16.067119 | limit in both |
| acopf_case13659pegase_qcqp | 74.465246 → 84.228276 | 9.763030 | limit in both |
| watertreatnd_flow | 61.841850 → 68.612139 | 6.770289 | limit in both |
| portfol_robust100_09 | 66.656656 → 72.869111 | 6.212455 | limit in both |

These ratios are below two. The protocol time score charges limited records at 60 seconds, while this table preserves actual elapsed cost.

Among common finishes, ex5_3_2 slows `7.223090120→12.931589492`, an increase of 5.708499 seconds, with the same objective, bound and 117 nodes. Its ratio remains below two, so it does not meet the conjunction. Gastrans040 instead speeds `57.789703037→31.505647974` with the same zero objective/bound and one node. Both material changes remain visible without a feature-specific or unique-cause attribution. Matching result tuples do not establish identical execution; automatic `cpu:null` does not identify physical placement.

## Paired-limit quality and every adverse row

There are 997 paired limits, 955 with a known reference feasible value. The pinned-harness raw recomputation exactly matches all retained quality entries:

| Quantity | Base | Candidate |
| --- | ---: | ---: |
| With an incumbent | 562 | 561 |
| Mean final gap | 0.820092079652 | 0.819543933183 |
| Mean primal gap to reference | 0.464034781388 | 0.464335794267 |
| Mean dual gap to reference | 0.702227358297 | 0.700889331534 |

Incumbents improve on 7, worsen on 5, match on 550 and are absent in both on 435. Bounds improve on 88, worsen on 46, match on 608 and are absent in both on 255. Final and dual mean gaps improve slightly; the primal mean gap worsens and one fewer model has an incumbent. Quality is mixed, not monotonic.

Every one of the 50 distinct rows with a worse incumbent or bound is retained in `raw-quality-audit.json`, along with all 997 paired records, raw line anchors, objective senses, references, nodes and gap calculations. Reference checks show no newly wrong class, and direct bound/incumbent comparison has no inconsistency beyond the check tolerance. These are summary-value checks, not original-point certificates.

| Worse incumbent | Sense | Base → candidate incumbent | Nodes, base → candidate |
| --- | --- | ---: | ---: |
| kan_r3_h1_n4 | min | 26.75165269993721 → 27.546245324101633 | 3 → 3 |
| kissing2 | min | 106.7206492407382 → 109.31502303303435 | 0 → 0 |
| sfacloc1_2_80 | min | 12.752063087923302 → 13.088425403349941 | 63 → 63 |
| sfacloc1_3_80 | min | 8.532742949476514 → 8.77202191785124 | 31 → 15 |
| st_e35 | min | 107419.80448175197 → absent | 51 → 29 |

St_e35 loses its reported incumbent while its lower bound weakens `13784.183372279944→13756.629739279706`; its reference primal/dual is `64868.07684`. The primal gap changes about 0.39613→1. The sfacloc incumbents worsen with unchanged zero lower bounds; sfacloc1_2_80's baseline value is within tolerance of reference `12.75206232`, so its primal gap changes 0→about 0.02570. Kan's values remain far above its reference feasible value `0.002781237224`; kissing2's reference is 100. These adverse outcomes remain explicit despite the finish-count gain.

All 46 worse-bound rows have a known reference feasible value. Netmod_dol2 actually loses its finite lower bound `-0.6437334645568985→missing`, with dual gap about 0.13006→1. Fo8_ar3_1 instead weakens a finite lower bound `12.733903971061133→10.569947921907989`, with gap 0.46742→0.55793. Ex1252 weakens `6620.975089380358→finite 0.0`, with gap 0.94863→1. Autocorr_bern35-26 and autocorr_bern35-35fix actually lose their bounds. `context.json` records each distinction directly; a gap of one is never used as proof of absence.

Root separately weighs these gains, exposure-screen limits, elapsed costs, quality tradeoffs and existing proof/maintenance evidence. The audit preserves all data and frozen source policies, without recommending the outcome or authorizing a source, default, PR, control or server action.
