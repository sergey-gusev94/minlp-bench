Independent data review: exact integer quadratic optimization, run 40463321645.

I recomputed the decision metrics directly from the copied CSV, independently of `report/tools/analyze_run.py`. The calculation is `/home/sgusev/work/minlp-campaign/baseline-audit/quadratic_review.py`; the full result, including every affected row and all differing finished objective/bound records, is `/home/sgusev/work/minlp-campaign/report-data-review-quadratic.json`. No shared report file was changed, no solver ran, and no timing claim uses local runs or archived development data.

The candidate is `be321d7d363e479be17501eb2e7cc208d78f958b`, `feat/integer-quadratic`, with `DISCOPT_INTEGER_QUADRATIC=1`. The base is frozen commit `8740242d1688072bd9b444cc106a5b2370ccad86`, no options. The recorded run is `full`, 1609 instances, 60 seconds, 48 workers and 16000 MB, results recipe `c83b22f43a69`, harness `e8843128c3c362e74ff9658ec190a2cfb4e2a9da`, on `dantzig.ecn.purdue.edu`. It ran from `2026-10-27T02:56:54.719328` to `2026-10-27T03:20:50.676127`. Stored base results come from self-comparison 40441271447, measured at `2026-10-27T00:07:36.205065`. Every base CSV field exactly matches its corresponding self-comparison base field. The 15 names used below are the complete pre-run declaration, without selection by measured gain.

All SGMs below use the rounded CSV times, a one-second shift and 60 seconds for every class other than solved or unverified. The unrounded artifact summary therefore has slightly different absolute SGM values.

| View | Finished base/candidate | Gained/lost | SGM base/candidate (s) | Ratio |
|---|---:|---:|---:|---:|
| Full, 1609 instances | 605/605 | 0/0 | 23.2815226582 / 23.1727136347 | 0.9953263786 |
| Full common finished, 605 | 605/605 | — | 4.2648352738 / 4.2023240172 | 0.9853426328 |
| Declared affected, 15 | 15/15 | 0/0 | 2.4348700118 / 0.9249673247 | 0.3798836571 |
| Self-comparison full | 605/605 | 0/0 | 23.2815226582 / 23.2875403559 | 1.0002584753 |
| Self-comparison common finished, 605 | 605/605 | — | 4.2648352738 / 4.2683060708 | 1.0008138174 |
| Self-comparison same 15 affected | 15/15 | 0/0 | 2.4348700118 / 2.4280762118 | 0.9972097894 |

Both decision arms contain 604 solved, one unverified and 1004 limit results. There are zero wrong and zero error rows. No instance is newly completed or lost, and there are no borderline completion flips. No raw CSV pair, including limit-stopped pairs, slows by more than twice the baseline time while costing over five seconds. There are no losses or qualifying large slowdowns that require an explanation.

All 15 affected instances are optimal in both arms. Their individual times and node counts are:

| Instance | Base time (s) | Candidate time (s) | Self-comparison candidate time (s) | Base nodes | Candidate nodes |
|---|---:|---:|---:|---:|---:|
| `nvs03` | 1.17 | 1.17 | 1.17 | 3 | 3 |
| `nvs10` | 1.22 | 0.62 | 1.22 | 6 | 0 |
| `nvs11` | 1.37 | 0.62 | 1.37 | 7 | 0 |
| `nvs12` | 1.42 | 0.72 | 1.37 | 11 | 0 |
| `nvs13` | 1.62 | 0.67 | 1.62 | 23 | 0 |
| `nvs15` | 1.17 | 1.22 | 1.17 | 6 | 6 |
| `nvs17` | 3.07 | 0.67 | 3.07 | 73 | 0 |
| `nvs18` | 2.32 | 0.67 | 2.32 | 49 | 0 |
| `nvs19` | 5.47 | 0.72 | 5.52 | 145 | 0 |
| `nvs23` | 11.63 | 0.72 | 11.43 | 214 | 0 |
| `nvs24` | 17.79 | 0.77 | 17.79 | 468 | 0 |
| `st_miqp1` | 1.12 | 1.17 | 1.17 | 3 | 3 |
| `st_test6` | 1.12 | 1.12 | 1.12 | 1 | 1 |
| `st_testgr1` | 2.52 | 2.57 | 2.52 | 640 | 640 |
| `st_testph4` | 1.12 | 1.12 | 1.07 | 0 | 0 |

Nine instances move from positive baseline nodes to zero candidate nodes. The self-comparison leaves every affected node count unchanged. The largest individual improvements, `nvs23` and `nvs24`, save 10.91 and 17.02 seconds, respectively. Those changes greatly exceed the observed same-build movement on their cohort; the self-comparison affected ratio is approximately 0.99721, versus 0.37988 for the feature. The three 0.05-second affected slowdowns have no node-count change and are smaller than the protocol's qualifying-slowdown thresholds. They should remain visible in the full affected table rather than omitted. Zero nodes are consistent with the shortcut but are not a retained server activation log.

I checked every finite objective and bound in both arms for a dual bound excluding its incumbent or the reference feasible value, an incumbent beating the reference bound, a claimed optimal value worse than the reference feasible value, and an infeasibility claim despite a known feasible value. The checks use objective sense and the harness tolerance `1e-6 + 1e-4*max(1,abs(reference))`. No pair violates any check. All finished candidate/base objective and bound changes are also below that tolerance. No material objective or bound anomaly needs investigation before recommending on.

The small exact-field changes should not be confused with equality of floating-point records. Nine finished objectives differ exactly: `cvxnonsep_normcon30`, `nvs10`, `nvs12`, `nvs18`, `nvs19`, `nvs23`, `nvs24`, `tln4`, and `waterno2_02`. Fourteen finished bounds differ exactly: `cvxnonsep_normcon30`, `ex4_1_2`, `nvs10`, `nvs11`, `nvs12`, `nvs13`, `nvs17`, `nvs18`, `nvs19`, `nvs23`, `nvs24`, `tln4`, `waternd1`, and `waterno2_02`. The complete values are preserved in the review JSON. The exact route returns tighter numerical bounds near the reference on several affected cases: for example `nvs23` moves from approximately -1125.27825457 to -1125.2, while retaining the reference-consistent optimum. This is valid, not a wrong-answer signal. Ordinary timing-dependent behavior also changes records outside the declared cohort, so those changes are not attributed to this exact route.

Three instances have a strictly inverted primal/dual pair at floating-point precision, identically in both decision arms: `ex1265a` by approximately 1.78e-15, `st_miqp5` by 5.90e-7, and `st_testgr1` by 5.33e-15 in minimization sense. These are well below the stated tolerance and are inherited unchanged; they are not new candidate bound violations. No new strict inversion occurs.

The paired limit diagnostics, independently recomputed from CSV objective/bound columns and pinned objective senses, agree with `summary.json`:

| Diagnostic on solves limited in both arms | Base | Candidate |
|---|---:|---:|
| Instances | 1004 | 1004 |
| With reference feasible value | 962 | 962 |
| With incumbent | 554 | 552 |
| Mean final gap | 0.8245214412 | 0.8248344694 |
| Mean primal gap to reference | 0.4739761450 | 0.4766666216 |
| Mean dual gap to reference | 0.7044729120 | 0.7046468406 |

Incumbents are better on eight, worse on eleven, the same on 539 and missing in both on 446. Bounds are better on 52, worse on 60, the same on 623 and missing in both on 269. The means slightly worsen, and that fact should be recorded. The same-build baseline comparison itself changes incumbents on nine better/four worse and bounds on 28 better/32 worse. These time-limited comparisons do not isolate a causal feature effect. All declared affected cases finish in both arms and are absent from this limited cohort.

The protocol default is on: the correctness gate passes, there are no lost instances or qualifying large slowdowns, net finished count is zero, the declared 15-instance affected ratio is 0.379884 (below 0.98), and the full ratio is 0.995326 (below 1.01). I recommend on for the measured setting. The benefit is supported by several individual source-eligible instances, the nine reductions to zero nodes, the substantially larger cohort movement than in the same-build reference, and the slightly improved full and common-finished SGMs. This is a speed improvement for problems already completed by the baseline, not a gain in completed-instance count. The report should retain all 15 cases, including refusals or unchanged ordinary routes, and mention the slightly worse limited-cohort diagnostics without attributing them to the feature.

The mathematical/code reviews and original-source witness checks remain distinct evidence. This data review alone does not verify the returned full point, and the server artifact contains no activation trace. No held-out set, one solve per arm, earlier reused baseline and unmeasured feature interactions remain limitations. No additional server run is required by this review. At review time the chapter still said measurement was pending; it should be updated with the completed run and this decision rationale. The user's instruction still requires the PR to remain unmerged.
