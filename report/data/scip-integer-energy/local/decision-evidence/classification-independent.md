# SCIP integer energy: independent classification and process audit

All 3218 raw classifications match the preserved CSV and summary. The candidate retains the same five inherited wrong cases, seven errors and six killed instances. No new wrong, error, killed-instance or process-consistency case was found. This receipt makes no recommendation.

Run `40581615311` binds candidate `9c08daddb3882bd4403ae370ff2480171a8a1e6b` against `a767087e2e1cc3908eb4fbb9581b2336a9a4529b` with `presolving/integerenergy/enabled=TRUE`, the full 1609-instance set, 60 seconds and 48 workers. The fixed manifest SHA-256 remains `021a931a235a22bf0e4fb5e554a8a5254bd5d8212b16fd96dc33ca38208d4467`. Base raw records exactly equal all 1609 previously preserved reused-base objects from run 40077599340, measured on 2026-10-24. The candidate was measured on 2026-10-27. The arms were not measured side by side.

The raw artifact is [results.jsonl](/home/sgusev/work/minlp-campaign/downloads/40581615311/bench-40581615311/results.jsonl), SHA-256 `ab236f7bfc7a1486cd07e7826ba047f26793ed75fe7c33bb7fe8f1be2ce548fe`. All four preserved report files match the download byte for byte. [The JSON receipt](/home/sgusev/work/minlp-campaign/integer-energy/scip/decision-investigation/classification-independent.json) contains all input hashes, raw anchors, arithmetic checks and the frozen packet binding.

| Class | Base | Candidate |
| --- | ---: | ---: |
| solved | 796 | 796 |
| unverified | 0 | 1 |
| limit | 801 | 800 |
| wrong | 5 | 5 |
| error | 7 | 7 |

The harness counts both solved and unverified as finished: finished 796→797. There are three finished gains and two losses. The two ball gains are clear completions before 55 seconds; p_ball and both crude-oil losses are borderline. Among the two ball gains, only `ball_mk4_10` is reference-verified; `ball_mk4_15` remains unverified under the pinned reference. P_ball is also classified solved and is a borderline completion.

| Flip | Classes, base → candidate | Wall seconds, base → candidate | Nodes, base → candidate | Raw lines |
| --- | --- | ---: | ---: | --- |
| `ball_mk4_10` | limit → solved | 60.312516794 → 0.032375154 | 45908 → 0 | [line 797](/home/sgusev/work/minlp-campaign/downloads/40581615311/bench-40581615311/results.jsonl:797) / [line 2337](/home/sgusev/work/minlp-campaign/downloads/40581615311/bench-40581615311/results.jsonl:2337) |
| `ball_mk4_15` | limit → unverified | 60.165987282 → 0.032184610 | 4336 → 0 | [line 855](/home/sgusev/work/minlp-campaign/downloads/40581615311/bench-40581615311/results.jsonl:855) / [line 2393](/home/sgusev/work/minlp-campaign/downloads/40581615311/bench-40581615311/results.jsonl:2393) |
| `p_ball_30b_5p_3d_m` | limit → solved; borderline | 60.043149296 → 59.813251934 | 11124 → 11498 | [line 200](/home/sgusev/work/minlp-campaign/downloads/40581615311/bench-40581615311/results.jsonl:200) / [line 1812](/home/sgusev/work/minlp-campaign/downloads/40581615311/bench-40581615311/results.jsonl:1812) |
| `crudeoil_lee2_09` | solved → limit; borderline | 59.874130244 → 60.072197862 | 204 → 119 | [line 228](/home/sgusev/work/minlp-campaign/downloads/40581615311/bench-40581615311/results.jsonl:228) / [line 1854](/home/sgusev/work/minlp-campaign/downloads/40581615311/bench-40581615311/results.jsonl:1854) |
| `crudeoil_lee3_05` | solved → limit; borderline | 59.774874570 → 60.082853171 | 413 → 253 | [line 711](/home/sgusev/work/minlp-campaign/downloads/40581615311/bench-40581615311/results.jsonl:711) / [line 2335](/home/sgusev/work/minlp-campaign/downloads/40581615311/bench-40581615311/results.jsonl:2335) |

`ball_mk4_15` reports infeasible with rc=0, zero nodes and no objective/bound. Its pinned reference has no primal value and a finite dual bound 58.828859, so the checker correctly returns unverified. `ball_mk4_10` has reference dual +infinity and no primal, so its infeasible status is solved. All six declared ball models report infeasible at zero nodes in this run; scalar benchmark records do not establish feature activation. Existing exact-option local qualification separately documents all six activations and is reused here without rerunning it.

Both crude-oil incumbents remain identical to baseline: 101.174566259022 and 85.4489133394566. Their candidate bounds 102.800238963156 and 85.903516335253 are upper bounds for maximization; final relative gaps are 0.0158139000505 and 0.00529201847829. Node counts fall 204→119 (−41.67%) and 413→253 (−38.74%). These substantial search-work differences remain observations without a causal explanation in this audit. P_ball keeps incumbent 8.218287544216 and closes its bound at the same value; baseline bound 0 remains open.

The fixed checker tolerance is `1e-6+1e-4*max(1,abs(reference))`, after converting maximization to minimization orientation. Crudeoil3's incumbent exceeds its maximization reference dual 85.44891312 by 2.19456595119e-7, below tolerance 0.008545891312. P_ball's incumbent is below its minimization reference dual 8.218290367 by 2.82278399943e-6, below tolerance 0.0008228290367. None of these three flips is a new wrong result.

The severe-slowdown scan used precise actual wall values on every one of 1609 pairs: `cand.wall>2*base.wall` and `cand.wall-base.wall>5`. It found no case. Unfinished solves were not replaced with 60 seconds for this scan.

Process counts are identical in both arms: 1601 rc=0/nonkilled records, two rc=255/nonkilled LP errors, and six rc=−9/killed records. Numeric fields are finite when present; times and node counts have valid signs; no nonzero-return-code record has a terminal status; no killed solve is counted finished. Reference violations remain a separate check.

| Inherited wrong case | Same objective = bound | Trigger excess / tolerance | Raw lines, base / candidate |
| --- | ---: | ---: | --- |
| `emfl050_5_5` | 18.9135980590373 | 0.0019451690373 / 0.001892165289 | [line 755](/home/sgusev/work/minlp-campaign/downloads/40581615311/bench-40581615311/results.jsonl:755) / [line 2355](/home/sgusev/work/minlp-campaign/downloads/40581615311/bench-40581615311/results.jsonl:2355) |
| `ex7_3_5` | 1.20593672543405 | 0.00071632256595 / 0.0001216653048 | [line 687](/home/sgusev/work/minlp-campaign/downloads/40581615311/bench-40581615311/results.jsonl:687) / [line 2273](/home/sgusev/work/minlp-campaign/downloads/40581615311/bench-40581615311/results.jsonl:2273) |
| `hybriddynamic_fixedcc` | 1.47352686807125 | 0.00025090992875 / 0.0001483777778 | [line 1510](/home/sgusev/work/minlp-campaign/downloads/40581615311/bench-40581615311/results.jsonl:1510) / [line 3095](/home/sgusev/work/minlp-campaign/downloads/40581615311/bench-40581615311/results.jsonl:3095) |
| `hybriddynamic_varcc` | 1.53587537971815 | 0.00053978128185 / 0.0001546415161 | [line 1270](/home/sgusev/work/minlp-campaign/downloads/40581615311/bench-40581615311/results.jsonl:1270) / [line 2857](/home/sgusev/work/minlp-campaign/downloads/40581615311/bench-40581615311/results.jsonl:2857) |
| `sepasequ_convent` | 481.120332550933 | 1.37946264907 / 0.04825097952 | [line 1273](/home/sgusev/work/minlp-campaign/downloads/40581615311/bench-40581615311/results.jsonl:1273) / [line 2883](/home/sgusev/work/minlp-campaign/downloads/40581615311/bench-40581615311/results.jsonl:2883) |

All five remain minimization/optimal/rc=0/nonkilled with identical objective, bound and nodes in both current arms and both prior 40540761157 arms. Emfl violates the known-primal bound/optimality gate; the other four violate the reference-dual incumbent gate. These reproduce the inherited flags; existing baseline reference/tolerance adjudication is retained without re-proving it.

| Inherited error | Same failure | rc | Raw lines, base / candidate |
| --- | --- | ---: | --- |
| `ann_compressor_tanh` | unsupported: tanh | 0 | [line 470](/home/sgusev/work/minlp-campaign/downloads/40581615311/bench-40581615311/results.jsonl:470) / [line 2055](/home/sgusev/work/minlp-campaign/downloads/40581615311/bench-40581615311/results.jsonl:2055) |
| `ann_cumene_tanh` | unsupported: tanh | 0 | [line 87](/home/sgusev/work/minlp-campaign/downloads/40581615311/bench-40581615311/results.jsonl:87) / [line 1675](/home/sgusev/work/minlp-campaign/downloads/40581615311/bench-40581615311/results.jsonl:1675) |
| `ann_fermentation_tanh` | unsupported: tanh | 0 | [line 1170](/home/sgusev/work/minlp-campaign/downloads/40581615311/bench-40581615311/results.jsonl:1170) / [line 2754](/home/sgusev/work/minlp-campaign/downloads/40581615311/bench-40581615311/results.jsonl:2754) |
| `ann_peaks_tanh` | unsupported: tanh | 0 | [line 1229](/home/sgusev/work/minlp-campaign/downloads/40581615311/bench-40581615311/results.jsonl:1229) / [line 2814](/home/sgusev/work/minlp-campaign/downloads/40581615311/bench-40581615311/results.jsonl:2814) |
| `batchs201210m` | SCIP Error (-6): error in LP solver; node688, LP2021 | 255 | [line 425](/home/sgusev/work/minlp-campaign/downloads/40581615311/bench-40581615311/results.jsonl:425) / [line 2040](/home/sgusev/work/minlp-campaign/downloads/40581615311/bench-40581615311/results.jsonl:2040) |
| `fuzzy` | unsupported: vararg expression | 0 | [line 1491](/home/sgusev/work/minlp-campaign/downloads/40581615311/bench-40581615311/results.jsonl:1491) / [line 3076](/home/sgusev/work/minlp-campaign/downloads/40581615311/bench-40581615311/results.jsonl:3076) |
| `wastewater12m2` | SCIP Error (-6): error in LP solver; node1616, LP8016 | 255 | [line 1295](/home/sgusev/work/minlp-campaign/downloads/40581615311/bench-40581615311/results.jsonl:1295) / [line 2886](/home/sgusev/work/minlp-campaign/downloads/40581615311/bench-40581615311/results.jsonl:2886) |

The four tanh cases and fuzzy retain absent status/objective/bound/nodes; the two LP errors retain the same partial objective and bound. All twelve inherited wrong/error tuples `(status,objective,bound,nodes,rc,killed)` match across both current arms and both prior arms; error signatures and LP failure locations also match. Both baseline self-comparison CSV arms agree on all retained class/status/value/node fields. Wall times, CPU assignments and some printed times vary and are not claimed identical.

| Killed case | Wall seconds, base → candidate | Raw lines, base / candidate |
| --- | ---: | --- |
| `acopf_case13659pegase_qcqp` | 120.102314564 → 120.082470482 | [line 1596](/home/sgusev/work/minlp-campaign/downloads/40581615311/bench-40581615311/results.jsonl:1596) / [line 3218](/home/sgusev/work/minlp-campaign/downloads/40581615311/bench-40581615311/results.jsonl:3218) |
| `acopf_caseactivsg25k_qcqp` | 120.231994090 → 120.154221351 | [line 1355](/home/sgusev/work/minlp-campaign/downloads/40581615311/bench-40581615311/results.jsonl:1355) / [line 3029](/home/sgusev/work/minlp-campaign/downloads/40581615311/bench-40581615311/results.jsonl:3029) |
| `arki0018` | 120.022460791 → 120.023116894 | [line 1524](/home/sgusev/work/minlp-campaign/downloads/40581615311/bench-40581615311/results.jsonl:1524) / [line 3180](/home/sgusev/work/minlp-campaign/downloads/40581615311/bench-40581615311/results.jsonl:3180) |
| `parabol_p` | 120.021871354 → 120.019414761 | [line 1444](/home/sgusev/work/minlp-campaign/downloads/40581615311/bench-40581615311/results.jsonl:1444) / [line 3118](/home/sgusev/work/minlp-campaign/downloads/40581615311/bench-40581615311/results.jsonl:3118) |
| `radar-3000-10-a-8_lat_7` | 120.016698007 → 120.016739721 | [line 1542](/home/sgusev/work/minlp-campaign/downloads/40581615311/bench-40581615311/results.jsonl:1542) / [line 3191](/home/sgusev/work/minlp-campaign/downloads/40581615311/bench-40581615311/results.jsonl:3191) |
| `saa_2` | 120.175240562 → 120.177293705 | [line 641](/home/sgusev/work/minlp-campaign/downloads/40581615311/bench-40581615311/results.jsonl:641) / [line 2318](/home/sgusev/work/minlp-campaign/downloads/40581615311/bench-40581615311/results.jsonl:2318) |

All six kill cases have rc=−9, killed=true, and absent status/objective/bound/nodes/solver_time in both arms and prior artifacts. They correctly remain limit despite their actual wall values near 120 seconds. No new kill is present.

Existing qualification is reused from `local-evidence.json` (SHA-256 `a887f109b350a1541d56bfd0d28fd11e14418a416802fb2ad28c3a287f91ee4d`): six exact-option target activations, plus five models with two base and two default-off candidate records identical in status/objective/bound/nodes and every recorded LP-iteration category. The two final whole-feature review receipts remain bound to 9c08. No tests or solves were repeated.

Reproduction command: `python3 /home/sgusev/work/minlp-campaign/integer-energy/scip/decision-investigation/classification-independent.py`. The script reads the pinned harness using local `git show e8843128c3c362e74ff9658ec190a2cfb4e2a9da:bench.py` and executes only pure fnum/tol/classify/gap helpers, whose ASTs match the current local helpers. The reference CSV SHA-256 matches the repository pin. The script creates new receipts and refuses to overwrite them; reproduce into a fresh evidence destination if needed.

Audit script SHA-256: `0369f68551c81e8284ab64a41230c2cbb27695d51757518313acd6341924ac1f`. Full command/input/copy hashes appear in the JSON receipt. Independent agent `reference_audit` separately checked all classifications, inherited gates, error signatures, kills and process-return/status consistency.

No solver, suite, feature-source, server or remote action was performed, and no existing file was changed. This audit does not independently certify primal feasibility without point vectors or infer activation, overhead, timing noise, or feature causality from scalar outputs. Source-eligibility and paired-limit quality reviews belong to the parent; metadata/CSV publication and final judgment belong to root.
