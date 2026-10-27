# Independent decision investigation: verified unique primal repairs

Run `40571357218` measures Discopt `6bdece656942eb755e4657dfc6ae60424de5ac58` against frozen baseline `8740242d1688072bd9b444cc106a5b2370ccad86`, with `DISCOPT_FUNCTIONAL_REPAIR=1`, full 1609-instance set, 60 seconds and 48 workers. **Recommendation: OFF behind the existing switch.** The audit finds no wrong result, error or changed completion class. The useful `nvs09` speedup remains explicit, but neither the full set nor either prospective cohort reaches the protocol's aggregate improvement threshold, and a substantial `waterno2_02` slowdown remains causally unresolved. Root retains the final decision and PR/report disposition; no merge is authorized.

This is a saved-data and existing-source investigation. The reviewer did not execute a solver, repeat tests, change feature or harness code, request another run or mutate remote state. The already completed two independent whole-feature reviews and local qualification remain separate evidence. Audit scripts and receipts live outside solver source.

## Exact evidence and prospective cohorts

The four copied report artifacts are under `report/data/discopt-functional-repair/40571357218/` in the report worktree; each is byte-identical to the downloaded artifact. Raw records are retained at `campaign/downloads/40571357218/bench-40571357218/results.jsonl`. Actual metadata gives the exact candidate above, frozen baseline with empty base options, standard host/recipe and reused baseline run `40441271447`, measured 2026-10-27T00:07:36.205065. These are stored baseline results, not concurrent paired arms. The root separately verified CSV/meta/aggregate statistics; this audit binds its immutable `decision-root-metrics-prejudgment.json` snapshot, SHA256 `d08cda7fffd276222aaf0596ba6b75b01d42a6222862cd0663c8bd3ffe20fa60`, rather than a later mutable judgment file. The prespecified focus metrics are preserved in `decision-focus-metrics-prejudgment.json`.

I independently rederived both declarations from the frozen MINLPLib metadata intersected with `sets/full.txt`. Exactly 647 models have at most 512 declared variables, at most 1024 declared constraints and at least one binary/integer variable. The prescribed focus has no declared continuous variables and contains exactly 112 names. Both lists exactly match their predeclared files and manifest hashes. Neither list was pruned after outcomes or used as a server activation census. Later owning transformations can alter domains, layouts and repair eligibility, so full-set effects remain relevant even outside these broad cohorts.

The independent raw-classification script imports no solver, harness or report calculator. It verifies the actual run harness's checker/solve AST by read-only source inspection, reproduces every classification and checks exported scalar values, rounded times and gaps. The separate `decision-quality.py` rederives loss/strict slowdown and incumbent/bound comparisons without importing those tools. Its paired-limit totals and means match every retained `summary.json` value. The actual final raw audit command exited zero (other inputs use the script's pinned defaults):

```sh
python3 /home/sgusev/work/minlp-campaign/functional-repair/decision-classification.py --run-dir /home/sgusev/work/minlp-campaign/downloads/40571357218/bench-40571357218 --baseline-raw /home/sgusev/work/minlp-campaign/downloads/40456908790/bench-40456908790/results.jsonl
```

The executed quality command also exited zero:

```sh
python3 /home/sgusev/work/minlp-campaign/functional-repair/decision-quality.py
```

Final hashes of these scripts, their inputs/results, source investigation and immutable metric snapshots are in `decision-investigation-receipt.json`. The scripts are reusable saved-data audit artifacts, not tests of the solver implementation.

## Complete classification and process audit

All 3218 unique raw records cover exactly 1609 instances and both arms. Every class, status, objective, bound, node count, rounded wall time, numerical reference and exported gap agrees with the CSV. All frozen baseline CSV fields match `40441271447`; all raw baseline record objects also match an earlier artifact explicitly reusing that same frozen source and recipe. There is no class gain, class loss or borderline completion flip.

| Class | Baseline | Candidate |
| --- | ---: | ---: |
| solved | 604 | 604 |
| unverified | 1 | 1 |
| limit | 1004 | 1004 |
| wrong | 0 | 0 |
| error | 0 | 0 |

The sole unverified case is `ball_mk4_15`: both arms report infeasible at zero nodes and 0.67 CSV seconds, without a feasible reference or a reference proof of infeasibility. Its unchanged classification is not an independently confirmed infeasibility theorem. Three pinned zero constant-objective feasibility models, `camcns`, `gancns` and `korcns`, have blank objective senses; the harness treats non-MAX senses as MIN. An initial extra audit assertion flagged those blanks, then was narrowed to these exact constant-zero-reference cases. The classification rules were unchanged, the initial receipt was archived and the final mechanical/process audit passes. This was an audit assertion issue, not a solver or harness failure.

Each arm has four hard kills on the same names: `watercontamination0303`, `watercontamination0202`, `acopf_caseactivsg70k_qcqp` and `parabol_p`. All have return code -9, `killed=true` and no final status, point value, bound or node count, and remain limits. Their raw walls range from 120.0469 to 124.4076 seconds, consistent with the harness's 120-second hard timeout plus process handling. The independent audit separately flags unusually early or late kills; none occurs under its stated thresholds. Every other process returns zero. No unusual process, nonfinite exported scalar or schema issue remains.

These checks reproduce the protocol's numerical reference classifications. They do not independently certify all returned solution vectors, which the artifact does not retain. Existing solver verification, whole-feature proof/code reviews and reference tolerance remain the correctness authority. No new correctness blocker is established.

## Measured benefit and the sole severe slowdown

The root's frozen CSV metrics give:

| View | Finished baseline/candidate | All-instance shifted-time ratio | Finished-by-both ratio |
| --- | ---: | ---: | ---: |
| Full 1609 | 605 / 605 | 1.000160225312 | 1.000504434920 (605) |
| Affected 647 | 320 / 320 | 1.000239125731 | 1.000548601121 (320) |
| Pure-integer focus 112 | 74 / 74 | 0.992164873293 | 0.985727168824 (74) |

“Finished” includes the unchanged unverified case. The respective all-instance baseline self-comparison ratios are 1.000258475264, 1.000531036897 and 0.999692362231. Those are within-run reference measurements, not estimates of variation between the stored baseline and this candidate execution. The full and broad-cohort ratios are near neutral; the approximately 0.8% focus improvement is below the 0.98 threshold. The common-finished focus ratio must not be substituted for the prescribed all-instance cohort ratio.

**`nvs09` is a concrete useful speed case.** It improves from 9.930188602 to 3.619927446 raw wall seconds and from 31 to 5 nodes; solver time changes from 9.543031183 to 3.254822777 seconds. Both report the reference-consistent optimum near -43.134336918. This is a 6.3103-second wall saving. The locally retained harness-equivalent qualification independently recorded 128 verified completions on this model; that supplies local activation evidence. The server artifact lacks DEBUG completion records, so its precise repair count and event sequence are not inferred. `nvs06` locally recorded 46 completions, but its server result is effectively unchanged at 1.12 CSV seconds and five nodes. Local activation does not itself establish a corpus speedup.

**`waterno2_02` is the sole strict severe slowdown.** Exact rational comparisons of actual serialized CSV wall times across every class identify 25.96 to 53.25 seconds, both more than twofold and more than five seconds. The unrounded raw-wall scan identifies the same sole row. Raw records are baseline line 1434 and candidate line 3069:

| Field | Baseline | Candidate |
| --- | ---: | ---: |
| Raw wall seconds | 25.956439199857414 | 53.2495084120892 |
| Solver seconds | 25.571397738996893 | 52.83235725807026 |
| Model-load seconds | 0.014381186105310917 | 0.014106533955782652 |
| Nodes | 193 | 353 |
| Objective | 39.571422006066115 | 39.571422006041665 |
| Bound | 39.56806841234837 | 39.569661750179705 |
| Status / class | optimal / solved | optimal / solved |
| Return code / killed | 0 / false | 0 / false |

The wall ratio is 2.05149512235 and extra wall cost is 27.2930692122 seconds. Nodes increase by approximately 82.90%. The objectives differ by about 2.45e-11 and both agree with the pinned feasible reference 39.57142193 within the fixed tolerance. The candidate reports a tighter final bound; neither result adds a wrong classification. The larger tree rules out calling this merely the same search with added per-node overhead. It does not identify which heuristic or timing event changed progress.

The source-only investigation `waterno2_02-source-audit.md` was supplied by the feature author and independently checked against the exact qualified source. The declared model has 332 variables, 410 constraints, 18 binary and 314 continuous variables, including non-singleton continuous bounds. It lies in the broad affected declaration but outside the pure-integer focus. At `factorable_reform.py`'s lifter admission, `can_record` refuses metadata if any current independent continuous coordinate is free. With no plan, `try_repair` can bypass an NLP only when every current coordinate is a finite exact singleton. These are conditional guards: presolve/propagation/elimination and reformulations can change the working model. There is no retained waterno activation/refusal trace proving what the server's transformed repair actually did. Neither successful completion nor proven nonactivation is claimed.

Two concrete existing source mechanisms can affect search, without either being established as this row's cause. A successful direct completion returns a verified primal proposal from `subnlp`; its numerical point and arrival order can differ from the ordinary local NLP proposal. The caller feeds it through `_inject_incumbent` to the tree, where incumbent-dependent pruning and subsequent work can change. Even unsuccessful completion attempts add enabled admission/singleton scans. The caller measures heuristic wall costs with `_observe_heur_nlp`, and `_root_heur_nlp_entry_ok` compares the observed worst cost and remaining wall time before later heuristic attempts. Thus guard overhead or ordinary execution variation can indirectly alter which primal work runs. The protocol solve is not deterministic mode. These are source-supported possibilities, not a measured causal decomposition or a noise claim. No concrete implementation bug or simple justified repair was found by this bounded investigation.

The unexplained mechanism is retained explicitly. Because the aggregate improvement rule already fails, no further solve or speculative feature change is needed to justify OFF. The slowdown is not discarded using cohort membership, local refusal plausibility or a zero-overhead assertion.

## Neither arm finishes: incumbent and bound quality

All comparisons apply the pinned objective sense and the fixed tolerance. In minimization a lower incumbent and a higher bound are better; maximization is normalized first. A missing value is worse than a finite one. The table's missing count means missing in both arms, and counts cover every paired-limit member.

| View | Paired limits / known reference | Incumbent better / worse / same / missing | Bound better / worse / same / missing |
| --- | ---: | ---: | ---: |
| Full | 1004 / 962 | 7 / 8 / 543 / 446 | 47 / 39 / 649 / 269 |
| Affected | 327 / 326 | 4 / 4 / 206 / 113 | 21 / 20 / 245 / 41 |
| Pure-integer focus | 38 / 38 | 0 / 2 / 27 / 9 | 0 / 4 / 24 / 10 |

| View | Incumbents available, base/candidate | Mean final gap, base/candidate | Mean primal reference gap | Mean dual reference gap |
| --- | ---: | ---: | ---: | ---: |
| Full | 554 / 555 | 0.8245214412 / 0.8236091022 | 0.4739761450 / 0.4744310179 | 0.7044729120 / 0.7039068067 |
| Affected | 212 / 212 | 0.7625175966 / 0.7649165132 | 0.4088863366 / 0.4129059375 | 0.6595081279 / 0.6597243020 |
| Pure-integer focus | 29 / 29 | 0.7253301467 / 0.7258718727 | 0.2910077040 / 0.3206130034 | 0.6336261398 / 0.6337289890 |

The gap definition is absolute relative distance with a unit missing/sign penalty and zero within the fixed tolerance; it is not a signed optimality shortfall. A better feasible point than a nonoptimal reference can still have a positive reference-distance gap. Full final/dual means improve slightly while the primal mean worsens. All three broad-cohort means and all three focus means worsen. This mixed result supplies no independent quality argument to override the speed default.

All 99 full paired-limit rows that change beyond tolerance are retained with raw anchors, direction and values in `decision-quality.json`, including 49 affected and six focus rows; the report need not guess which changes were material. The focus loses incumbent quality on `graphpart_clique-50` (2312 to 4189) and `graphpart_clique-60` (3990 to 12350). Their bounds are unchanged. The four focus bound losses are `chimera_mgw-c8-439-onc8-002`, `color_lab3_3x0`, `color_lab3_4x0` and `tln12`. Outside that focus, the eight full incumbent losses also include `arki0015`, `autocorr_bern30-30`, `cesam2cent`, `ringpack_20_3`, `rocket400` and `watertreatnd_flow`; the latter list includes loss of a previously available incumbent where recorded. The seven full incumbent improvements and every bound change remain in the JSON, not only selected adverse examples.

These limited-run quality changes are observations, not individually attributed feature effects. The artifact contains no repair activation, incumbent-arrival or branch trace sufficient to isolate each change. They stay in the report's quality view without being promoted to new completion losses or correctness failures.

## Recommendation and limits

OFF is the protocol's numerical default: no added completion, full and 647-member all-instance ratios are near one, and the prespecified 112-member focus does not reach a 2% improvement. The sole substantial slowdown has been investigated and remains causally unresolved. The useful `nvs09` result and verified local shortcut activations justify retaining the implementation and describing when it helps, rather than rejecting it as mathematically wrong or claiming it helps nothing. I see no evidence that warrants an ON override, new default policy, code variant or additional server run in this task.

The exact-real uniqueness argument motivates a numerically checked primal proposal only. It is not a new dual bound, global optimality certificate, infeasibility proof or pruning rule. Current lifted and immediate pre-factorable-lift source verifiers, builtin-backend identity guards, saved-bound restoration and outer solve verification remain the existing qualified contracts. The pre-lift source can already contain earlier owning reformulations; this feature does not independently re-prove raw NL semantics across them. Its caps bound source sizes, not a hard completion deadline.

The broad prospective cohorts include dormant routes. The measured library is exposed rather than held out. There is one candidate execution, stored rather than concurrent baseline data, no server activation telemetry and no output point vectors. Interactions with other optional features were not measured. Root decides the final documented recommendation and leaves the requested pull request unmerged. This receipt changes no defaults or remote state.
