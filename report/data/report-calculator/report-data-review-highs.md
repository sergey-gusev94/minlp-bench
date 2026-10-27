Independent data audit: Discopt native HiGHS node LPs, run 40526250898.

The audit recomputes directly from copied CSV data without importing the report calculator. Reproducible script: `/home/sgusev/work/minlp-campaign/baseline-audit/highs_review.py`. Complete output: `/home/sgusev/work/minlp-campaign/report-data-review-highs.json`. No shared report file changed and no solver ran. All calculations use this current decision run, frozen self-comparison 40441271447 and pinned MINLPLib objective senses; no local or archived timing is used.

The correctness checks pass at the harness tolerance, and there are two clear new completions. One material regression needs an explanation before an on decision: `nous1` takes 20.30 to 47.75 seconds, a 2.3522 ratio and 27.45-second increase, with 11,685 to 21,862 nodes. This is the only >2x and >5s slowdown across all raw pairs and across common finished pairs. It is not reproduced by the baseline self-comparison, which takes 20.30 to 20.40 seconds at the same 11,685 nodes. The CSV identifies the regression but does not explain its root cause. It cannot be dismissed as the observed baseline noise. The protocol blocks on while this qualifying slowdown remains unexplained.

Metadata and baseline reuse match the reviewed declaration. Candidate is `1e36857ba96807ac8d025385532cb2fb89ee3278` on `feat/highs-node-lp-v2`; its only option is `DISCOPT_NATIVE_LP=highs`. Base is `8740242d1688072bd9b444cc106a5b2370ccad86` with no options. The run is discopt, `full`, 1609 unique instances, 60 seconds, 48 workers, 16000 MB, CPUs 0 through 47, results recipe `c83b22f43a69`, harness commit `e8843128c3c362e74ff9658ec190a2cfb4e2a9da`, host `dantzig.ecn.purdue.edu`. It ran from `2026-10-27T10:58:45.791531` to `2026-10-27T11:22:42.048157`. The stored base was reused from run 40441271447, measured `2026-10-27T00:07:36.205065`; every base CSV field exactly matches that self-comparison. The affected declaration contains exactly the complete 1609-instance set without duplicates. Consequently affected and full metrics are identical; this is a conservative structural superset, not an activation census.

SGMs below use rounded CSV times, a one-second shift and 60 seconds for every class except solved/unverified. Absolute values differ slightly from unrounded summary SGMs for that reason.

| View | Finished base/candidate | Gained/lost | SGM base/candidate (s) | Ratio |
|---|---:|---:|---:|---:|
| Full = affected, 1609 | 605/607 | 2/0 | 23.2815226582 / 23.2772821970 | 0.9998178615 |
| Common finished, 605 | 605/605 | — | 4.2648352738 / 4.2805621078 | 1.0036875595 |
| Self-comparison full = same affected | 605/605 | 0/0 | 23.2815226582 / 23.2875403559 | 1.0002584753 |
| Self-comparison common finished, 605 | 605/605 | — | 4.2648352738 / 4.2683060708 | 1.0008138174 |

Classes are base 604 solved, one unverified, 1004 limit, zero wrong and zero error; candidate 606 solved, one unverified, 1002 limit, zero wrong and zero error. The sole unverified result remains the existing `ball_mk4_15`. There are no losses and no borderline completion flips. Both gains finish far below 55 seconds. The copied summary reports four hard-killed solves in each arm; CSV has no killed field, so that count is provenance from the summary rather than a direct CSV recomputation.

Every newly finished instance and material slowdown is listed below:

| Instance | Base result/time | Candidate result/time | Base/candidate nodes | Base objective/bound | Candidate objective/bound |
|---|---|---|---:|---|---|
| `ex1244` | limit/time_limit, 60.41 s | solved/optimal, 18.79 s | 3154 / 5093 | missing / 81531.32325269615 | 82042.90521959156 / 82034.91729034299 |
| `tln6` | limit/time_limit, 60.42 s | solved/optimal, 22.36 s | 24213 / 20676 | 17.7 / 15.222499999480041 | 15.299999999999827 / 15.299999999983527 |
| `nous1` | solved/optimal, 20.30 s | solved/optimal, 47.75 s | 11685 / 21862 | 1.567072000036497 / 1.5670717910507357 | 1.5671719070571384 / 1.5670719416543728 |

Both gains remain unfinished in both self-comparison arms. `ex1244` has a reference optimum 82042.90522 and closes at the solver's requested relative gap rather than equality of objective/bound; its approximately 7.9879 absolute remaining gap is about 9.736e-5 relative. `tln6` has reference 15.3 and reaches it within ordinary precision. The faster candidate need not use fewer nodes: `ex1244` performs more nodes while completing, showing why node totals alone do not measure solve speed.

For `nous1`, the new incumbent is approximately 9.9907e-5 above the old one, while the dual bound changes only about 1.506e-7. Its candidate incumbent remains within the harness check tolerance of the reference 1.567072, and its status is consistent with a relative-gap termination of about 6.38e-5. Thus it is not a new wrong result under this protocol. The observed runtime increase comprises 1.87095 times as many nodes and a 1.25723 ratio of total time per reported node. Those are descriptive decompositions, not a root-cause explanation: model loading and all other work are included. Investigation should determine whether different numerical LP trajectories/branch choices account for extra search, whether basis reuse/fallback or audit costs contribute, and whether the worse incumbent within tolerance is expected. This audit requests an explanation of that concrete regression, not an automatic repeat of the full benchmark or an assumption that the feature is defective.

I checked every finite objective/bound pair in both arms, converting maximization to minimization, against the pinned reference and tolerance `1e-6 + 1e-4*max(1,abs(reference))`. Checks include dual bounds excluding known feasible values, incumbents beating known bounds, claimed optima worse than known feasible values, infeasibility claims despite feasible references, and dual bounds above incumbents. No beyond-tolerance anomaly occurs. Every material finished objective/bound change is also within the comparison tolerance. Exact differences occur in 27 common-finished objectives, 137 bounds and 52 node counts, so exact-record identity must not be claimed.

The strict floating-point primal/dual inversions are all sub-tolerance and fully inventoried in the JSON. Base has `ex1265a` by 1.78e-15, `st_miqp5` by 5.90e-7 and `st_testgr1` by 5.33e-15. Candidate retains the same last two inversions, removes the `ex1265a` inversion and has a new `tloss` inversion of 7.11e-15. The `tloss` difference is ordinary machine precision, not a candidate wrong bound at the protocol tolerance. `nous1` is the largest relative common-finished incumbent change; `ex1243` changes from about 83404.570003 to 83402.506410 but remains reference-consistent within tolerance. Full differing records are retained for reviewer inspection.

Paired limit diagnostics were independently recomputed from CSV objective/bound columns and the pinned objective senses. They match the artifact summary:

| Diagnostic on instances limited in both decision arms | Base | Candidate |
|---|---:|---:|
| Instances | 1002 | 1002 |
| With reference feasible value | 960 | 960 |
| With incumbent | 553 | 556 |
| Mean final gap | 0.8250294963 | 0.8183165019 |
| Mean primal gap to reference | 0.4737806857 | 0.4709052402 |
| Mean dual gap to reference | 0.7059287921 | 0.6942968623 |

Incumbents improve on ten, worsen on six, agree on 542 and are missing in both on 444. Bounds improve on 97, worsen on 40, agree on 600 and are missing in both on 265. These support considering better unfinished-instance progress, while each solve remains a single timed run. Self-comparison also changes limited incumbents (nine better/four worse) and bounds (28 better/32 worse), on its larger 1004-instance cohort. The JSON additionally recomputes self-comparison diagnostics restricted to the exact 1002 decision-common-limit names, so cohort effects need not be confused with numerical changes. All three mean gaps improve in this decision comparison, but that does not explain the `nous1` slowdown or prove statistical significance.

Conditional on explaining `nous1` and retaining the separate source/code correctness approvals, the protocol numerical default is on: two clear additional completions, zero losses, no wrong results and full SGM ratio below 1.01. Time alone is approximately neutral over full and slightly worse over common finished solves; this run supports a completion-count benefit rather than a broad per-solve speedup. The default remains blocked by the unexplained qualifying slowdown. Root should record the investigation and judgment before deciding, and may reasonably retain off if the regression or maintenance tradeoff outweighs the gains. This audit does not authorize a default flip or merge.

The existing limitations remain: each arm was solved once, stored base results were measured earlier, no held-out set, no activation logs in the four protocol files, objective/bound reference checks instead of full solution-model verification, and unmeasured interactions with other feature branches. The copied artifacts establish the current measured setting and the concrete investigation list; they do not establish why every time-limited numerical value changed.
