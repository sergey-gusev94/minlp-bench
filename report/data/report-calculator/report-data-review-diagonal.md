Independent data review: discopt diagonal attainment, run 40457775266.

I recomputed the metrics directly from the copied `instances.csv`, without importing the report calculator. The calculation is `/home/sgusev/work/minlp-campaign/baseline-audit/diagonal_review.py`; its complete output is `/home/sgusev/work/minlp-campaign/report-data-review-diagonal.json`. No shared report file changed and no solver was run. The calculation uses only the current decision artifact, frozen-baseline self-comparison 40441271447, and the pinned MINLPLib objective senses for the limit diagnostics; it uses no archived development timing.

The recorded candidate is `546f119c5b118e8566d8afc99c71b0dbf7907106` on `feat/diagonal-attainment`, with `DISCOPT_DIAGONAL_ATTAINMENT=1`. The base is frozen commit `8740242d1688072bd9b444cc106a5b2370ccad86`, no base options. The run is `full`, 1609 instances, 60 seconds, 48 workers, 16000 MB, results recipe `c83b22f43a69`, harness commit `e8843128c3c362e74ff9658ec190a2cfb4e2a9da`, on `dantzig.ecn.purdue.edu`. It started at `2026-10-27T02:32:32.972008` and finished at `2026-10-27T02:56:29.358321`. Its stored base results were reused from self-comparison 40441271447, measured at `2026-10-27T00:07:36.205065`. Every base CSV field exactly matches the corresponding self-comparison base field.

All reported SGMs below use the rounded CSV times, a one-second shift and 60 seconds for every class other than solved or unverified. Differences from unrounded `summary.json` SGMs are expected.

| View | Instances | Finished base/candidate | Gained/lost | SGM base/candidate (s) | Ratio |
|---|---:|---:|---:|---:|---:|
| Full | 1609 | 605/605 | 0/0 | 23.2815226582 / 23.2947035117 | 1.0005661508 |
| Common finished | 605 | 605/605 | — | 4.2648352738 / 4.2724393887 | 1.0017829797 |
| Self-comparison full | 1609 | 605/605 | 0/0 | 23.2815226582 / 23.2875403559 | 1.0002584753 |
| Self-comparison common finished | 605 | 605/605 | — | 4.2648352738 / 4.2683060708 | 1.0008138174 |

Both decision arms contain 604 solved, one unverified and 1004 limit results. There are no wrong or error rows, no newly finished or lost instances, and no borderline flips. Checking every raw CSV wall time also finds no slowdown exceeding twice the base time and costing more than five seconds. Thus there are no losses or qualifying large slowdowns to explain. The individual target is solved in both arms and must not be described as a new certification.

The sole declared affected instance is `nvs09`:

| Measurement | Status | Time (s) | Nodes | Objective | Bound |
|---|---|---:|---:|---:|---:|
| Stored base | optimal | 9.93 | 31 | -43.134336918035466 | -43.13433691804337 |
| Feature candidate | optimal | 0.67 | 0 | -43.1343369180353 | -43.13433691803531 |
| Self-comparison candidate | optimal | 9.93 | 31 | -43.134336918035466 | -43.13433691804337 |

The reference primal and dual values are both `-43.13433692`; all three recorded solutions agree within the harness tolerance. The observed target saving is 9.26 seconds, and its raw time ratio is 0.0674723, about 14.82 times faster. That ratio is an individual comparison, not a meaningful subset aggregate. The same-build self-comparison has identical target time, status, objective, bound and node count at CSV precision. Therefore the decision run shows a target gain much larger than the observed same-build variation for that target. Local activation evidence and the zero-node candidate are consistent with the intended shortcut, but no server activation log is retained in this artifact.

For transparency, dropping the one target leaves 1608 instances with full SGM ratio 1.00178636, and 604 common-finished instances with ratio 1.00563880. These post hoc diagnostic views do not define a new affected cohort and do not establish causal recognition overhead: the baseline was measured earlier, each arm was solved once, and time-limited work can vary. They do reinforce that the full run does not demonstrate a broad solver speedup. The full ratio remains well below the protocol's 1.01 side-effect ceiling.

I independently recomputed all limit diagnostics from objective and bound columns, using the pinned objective senses and the harness tolerance `1e-6 + 1e-4*max(1,abs(reference))`. They agree with the copied summary:

| Limit diagnostic | Base | Candidate |
|---|---:|---:|
| Limited in both arms | 1004 | 1004 |
| With known reference feasible value | 962 | 962 |
| With incumbent | 554 | 553 |
| Mean final gap | 0.8245214412 | 0.8252376122 |
| Mean primal gap to reference | 0.4739761450 | 0.4751449166 |
| Mean dual gap to reference | 0.7044729120 | 0.7043475179 |

Incumbents are better on four, worse on three, the same on 548 and missing in both on 449. Bounds are better on 51, worse on 45, the same on 639 and missing in both on 269. These are not explained as diagonal-feature improvements: the admitted target finishes in both arms and is absent from this limit cohort. The same-build baseline comparison itself changes incumbents on nine better/four worse and bounds on 28 better/32 worse. The final/primal/dual gaps and paired changes measure different things; the slight dual-gap improvement does not cancel the worse final/primal means or prove a feature effect.

The protocol default is off when its subset-size qualification is respected. Net new completions are zero, the full time ratio is not at most 0.98, and a one-instance cohort does not supply a meaningful aggregate subset ratio. Treating 0.67/9.93 as a cohort SGM threshold would misapply that qualification. This differs from the grid feature, which gains five certifications.

An explicitly justified on recommendation is nevertheless defensible: the targeted speed reduction is large, target behavior is consistent with the proved shortcut, the noise run shows no comparable target movement, and this full run has no new wrong result, lost certification or qualifying slowdown. Such an on recommendation must be labeled a judgment overriding the numerical default and limited to the demonstrated individual benefit, with recognition/maintenance cost considered. Off is also a defensible conservative choice because no broad speedup or new completion is demonstrated. The data alone do not force on, and they do not support saying the full solver became faster. No additional server run is required by this review; any repeat would need a concrete unresolved question.

The chapter reviewed still described the run as queued and the artifact as pending. That prose needs updating to the completed-run metadata, the individual target table, full-set and common-finished metrics, limit diagnostics and an explicit default-versus-judgment decision. Preserve the user's no-merge instruction: whichever default is recommended, the PR remains unmerged. The usual limitations apply: no held-out set, one solve per arm, reused earlier baseline, no server activation log, objective/bound reference checks rather than complete returned-point verification, and no feature-interaction measurement.
