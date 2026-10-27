# Native finite-fibers decision investigation

Run `40568108998`, exact measured candidate `304aa95078c74478b04279c2d29e9e536c7f2ee8`, frozen baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. Reviewer `/root/numerical_summary`, 2026-10-27. This bounded audit checks raw classifications, every loss and actual-wall severe slowdown, source eligibility for the observed boundary cases, and paired-limit solution/bound quality. It reuses the completed qualification and does not reopen the optimizer, numerical contract or whole-source review. No source, test, run, remote, PR, default, ready record or shared report was changed.

**Recommendation to root: ON as an explicit override of the numerical OFF default.** Raw solved count is 796→795, so net -1 remains visible. The two losses have the unchanged-baseline counterpart, and concrete target benefit is substantial enough to weigh separately: `gear`, `gear2`, and `gear3` save 17.42 CSV seconds together, with search removed or nearly removed, while the unchanged-baseline control retains the old search. Cohort speed improves with no affected class loss, no new wrong/error result and no severe slowdown. Unfinished quality is mixed rather than uniformly improved, and all adverse values below remain part of the judgment. The new `squfl030-150persp` completion is borderline and earns no clear feature-gain credit. Root owns the final decision; this note changes no default or merge state.

The coordinator preserved the four report files and external raw JSONL, validating the exact candidate, enabled option, reused frozen baseline, full 1,609-instance set, 60 seconds and 48 workers. The independent stdlib raw script verifies every one of 3,218 records without importing harness/report code. Raw class/status/objective/bound/nodes, rounded CSV wall times and local reference fields match the CSV with zero differences. All reused baseline CSV fields match self-comparison `40077599340` exactly. The script also verifies the baseline-control raw records/CSV and all-class strict actual serialized wall comparisons (>2× and >5 seconds), separately from 60-second penalty scores.

| Result | Reused base → finite-fibers |
| --- | --- |
| Solved / limit | 796→795 / 801→802 |
| Wrong / error | unchanged 5 / 7 |
| Clear gain / clear loss | 0 / 0 |
| Borderline gain / loss | 1 / 2 |
| Actual-wall >2× and >5-second slowdown, every class | none |
| Candidate new wrong/error/kill | none |

The same five inherited wrong names have identical raw status/objective/bound/nodes: `emfl050_5_5`, `ex7_3_5`, `hybriddynamic_fixedcc`, `hybriddynamic_varcc`, `sepasequ_convent`. README.md records their reference/tolerance qualifications. The seven inherited errors retain their signatures: four unsupported `tanh` reader cases, `fuzzy`’s unsupported vararg expression, and unresolved LP numerical errors on `batchs201210m` and `wastewater12m2`. Reader errors have return code 0 with no parsed status; the two LP errors return 255 with unchanged last values and node/LP positions. Exactly those 12 wrong/error semantic CSV tuples `(class,status,objective,bound,nodes)` are unchanged across arms. The same six hard-killed names remain limits. This establishes no new correctness/process anomaly; it does not assert identical execution elsewhere.

Root’s independent CSV/cohort receipt records full ratio 0.9968280477578391 and common-finished ratio 0.9913845167662078. The prospective 192-name cohort remains 149 solved/43 limited, with ratio 0.9660680486682713 and common-finished ratio 0.9328251952200796; the same cohort’s original self-comparison ratio is about 0.998375807973. These use CSV-rounded finished times, shift one and 60-second unfinished penalties. The raw artifact SGMs differ slightly because they use unrounded wall times. No new freeze/noise reference or adjusted comparison is introduced.

The concrete gear rows are stronger positive evidence than time-only changes at unchanged node counts:

| Target | Stored CSV seconds / nodes | Unchanged baseline control seconds / nodes | Finite-fibers seconds / nodes |
| --- | --- | --- | --- |
| `gear` | 5.58 / 14765 | 5.52 / 14765 | 0.06 / 0 |
| `gear2` | 6.52 / 14806 | 6.43 / 14806 | 0.06 / 1 |
| `gear3` | 5.47 / 14866 | 5.58 / 14866 | 0.03 / 0 |

All remain solved; near-zero objective differences lie inside the check tolerance. No new optimal class is claimed for these rows. Smaller positive-to-zero node transitions also occur in several `nvs`/small targets. The cohort is a prospective structural superset, not a list of confirmed feature activations. The artifact has no per-instance producer telemetry, so node changes are not called direct activation messages. Preserve other cohort outcomes and adverse timings: for example `autocorr_bern35-04` goes 12.49→13.64 seconds at the same 2,563 nodes; `nvs06` goes 0.06→0.26 seconds and `nvs12` 0.12→0.27 seconds at unchanged nodes. None meets both severe thresholds. All 192 rows are retained in the companion receipt and report input.

The only official flips are the following. Every process returns zero, `killed=false`, and every finished arm exceeds 55 seconds, so all three flips are borderline.

| Case | Stored raw wall / solver seconds, nodes, status | Candidate raw wall / solver seconds, nodes, status |
| --- | --- | --- |
| `crudeoil_lee2_09` | 59.874130244 / 59.79, 204, optimal | 60.073157792 / 60.00, 116, time limit |
| `crudeoil_lee3_05` | 59.774874570 / 59.69, 413, optimal | 60.072491494 / 60.00, 247, time limit |
| `squfl030-150persp` | 60.233123882 / 60.03, 4, time limit | 60.178186185 / 59.98, 5, optimal |

Crude-oil incumbents are exactly unchanged at 101.174566259022 and 85.4489133394566. Their candidate maximization upper bounds are 102.800238963156 and 85.903516335253. Baseline-only control `40555497107` reproduces both proof losses without finite-fibers, at 145/225 nodes and upper bounds 102.647607564523/85.9201176841668. This demonstrates that the recurring losses do not require the feature. It does not identify a unique hardware/noise/solver cause or prove that this candidate contributes no dispatch/integration cost. Different partial bounds and node counts remain visible; no losses are subtracted from the measured total.

The new `squfl030-150persp` candidate closes the minimization bound from 429.819478701745 to the unchanged incumbent 430.557993505906. Its raw optimal status and solver time 59.98 are compatible with wall time 60.178 seconds including loading; no record was truncated or reclassified merely because wall exceeds 60. The identical-baseline control remains limited at wall 60.274207342/solver 60.04, three nodes and the old bound. Thus this particular gain is not reproduced by that control, but it is still a borderline completion at the deadline, outside the declared cohort, not clear feature credit. The raw candidate-vs-control class differences are exactly this case and packing: `p_ball_30b_5p_3d_m` is limited in the fibers run (as in the stored base), while the separate baseline control solves it. Do not import the control’s packing gain into this result or score that descriptive contrast as another official loss.

Exact measured source eligibility explains why none of these large boundary cases reaches the optional mathematical search. `capture` (`src/scip/presol_finitefibers.cpp:337–340`) requires at most 48 original variables and 32 original rows. Original NL counts are crude-oil2 2079/4827, crude-oil3 1280/2786, `squfl030-150persp` 9030/9150 and packing 195/249. These original-size exclusions survive ordinary transformed presolve. The callback additionally returns before capture for positive `SCIPgetSubscipDepth` (`961`), so standard API copies at positive depth skip despite the plugin’s copy callback reincluding it (`949–952`). This is checked in the exact304 source, not inherited from another feature’s policy. It excludes the producer’s search/publication on those paths, not every possible integration cost or arbitrary manually rebuilt depth-zero instance. No new activation experiment or source change was made.

The paired-limit review independently recomputes value comparisons, objective senses, missing-value treatment and all gap means from raw values, then reconciles the artifact summary and every paired-limit CSV gap. The check tolerance is preserved. There are 800 pairs, 758 with finite reference feasible values. Quality comparisons do not alter solved classes or timing scores, and a gap to the reference is a distance, not an optimality shortfall.

| Paired-limit measure | Base | Candidate |
| --- | ---: | ---: |
| Incumbents available | 634 | 634 |
| Mean final gap | 0.646542731009 | 0.646150971142 |
| Mean incumbent/reference gap | 0.333471863818 | 0.333116361972 |
| Mean bound/reference gap | 0.510799504668 | 0.510580081391 |

Across all 800 pairs, incumbents are better on 7, worse on 4, same on 623 and missing in both on 166. Bounds are stronger on 73, weaker on 80, same on 587 and missing in both on 60. No incumbent availability is lost or gained. No finite bound is lost; `rocket200` gains a very weak finite lower bound of -2320244727.70395, a presence improvement rather than a useful proof closure. Mean gaps improve slightly, but that does not erase the adverse pairs.

All four worse incumbents are outside the declared cohort and remain valid limit outcomes. Their reference context and final gaps are retained explicitly:

| Case / sense | Reference feasible / dual | Incumbent base → candidate | Bound base → candidate | Final gap base → candidate |
| --- | --- | --- | --- | --- |
| `chimera_mgw-c8-439-onc8-002` / max | 397.0 / 397.0 | 394.0 → 393.0 | 418.485203442275 → 419.148097625715 | 0.058509126 → 0.062383911 |
| `slay10h` / min | 129579.8838 / 129579.8838 | 153806.653949535 → 157894.833562768 | 119090.305790266 → 119090.305790266 | 0.225714215 → 0.245761859 |
| `tln12` / min | 90.5 / 87.03674308 | 98.5 → 101.5 | 63.8568806283025 → 63.8309677428545 | 0.351706796 → 0.371123471 |
| `toroidal3g7_6666` / max | 33611981.0 / 33611981.0 | 32495433.0 → 32445388.0 | 35903475.5861111 → 35903475.5861111 | 0.094922359 → 0.096316235 |

The largest final-gap deteriorations are `slay10h` (+0.02005) and `tln12` (+0.01942). These are real adverse incumbent/proof outcomes, not rounding artifacts or discarded as noise. Other pairs improve, including substantial incumbent gains on `sonet22v4` and `telecomsp_njlata`; the complete changed-value lists are retained. The present data identify neither a feature-specific cause for each off-target change nor a systematic quality harm.

Within the 43 affected limit pairs, incumbents are better on 1, worse on 0, same on 39 and missing on 3; bounds are stronger on 6, weaker on 7 and same on 30. Thus 7 of the full 80 weaker bounds are inside and 73 outside; 6 of the full 73 stronger bounds are inside and 67 outside. All seven weaker affected bounds are minimization lower bounds, with unchanged incumbents:

| Affected case | Reference feasible / dual | Lower bound base → candidate | Unchanged incumbent | Final gap base → candidate |
| --- | --- | --- | --- | --- |
| `autocorr_bern35-09` | -5108.0 / -5108.000001 | -15700.0 → -15813.5 | -4828.0 | 0.692484076 → 0.694691245 |
| `autocorr_bern40-05` | -936.0 / -936.0000019 | -1410.80649526588 → -1416.0 | -936.0 | 0.336549695 → 0.338983051 |
| `autocorr_bern40-40` | -68064.0 / -213475.0 | -753657.777777775 → -784159.111111108 | 0.0 | 1.000000000 → 1.000000000 |
| `autocorr_bern45-05` | -1068.0 / -1068.0 | -1742.59487179487 → -1748.90909090909 | -1064.0 | 0.389416314 → 0.391620751 |
| `ball_mk4_10` | no finite feasible value / inf | 23.5158251601343 → 23.4320165656664 | missing | 1.000000000 → 1.000000000 |
| `cvxnonsep_nsig30` | 130.6287126 / 130.6287125 | 109.207302584408 → 109.166401692873 | 133.718308658551 | 0.183303291 → 0.183609165 |
| `tspn05` | 191.2552078 / 191.2540844 | 149.678846187941 → 149.578929574498 | 191.255193422856 | 0.217386762 → 0.217909188 |

`autocorr_bern40-40` has the largest relative weakening among all 80 bounds, about 3.89% of the larger bound magnitude. Its unchanged zero incumbent makes final gap remain one, so the average final gap alone hides that weakening. `ball_mk4_10` has no finite reference feasible value and no incumbent in either arm; its lower-bound change is still retained. Affected mean final gap moves 0.642953156994→0.642715775134, with no weaker incumbent. The mixed bound counts and small overall mean changes do not show a correctness defect or a consistent quality regression that outweighs the concrete gear savings. They are limitations accepted by the recommendation, not proof that all differences are feature-independent or harmless.

No reported new bound/incumbent violates the classification contract; no actual-wall severe slowdown or new wrong/error/process signature was found. I therefore identify no correctness, loss-attribution or paired-quality blocker to root’s explicit ON judgment. The numerical default remains OFF in the recorded reasoning because raw net solved is -1, and all gains/losses and adverse quality changes remain visible. Do not replace the baseline, refresh noise, remove the boundary cases, attribute the new boundary completion to this producer, or claim zero overhead from source-scope exclusions.

`decision-investigation.json` binds the raw and paired-limit notes/scripts/receipts, root metrics, retained diagnostic evidence, exact304 producer bytes, four original NL inputs, existing handoff, protocol/README, all 192 cohort rows and all adverse rows highlighted above. `paired-limit-review.json` retains all 800 pairs with reference bounds, values, gaps, comparison labels and raw process scalars. Existing proofs/qualification remain the code authority. No more source audit, test suite, solver run or remote action follows. Stop this bounded measurement audit here.
