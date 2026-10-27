# Fifteen current measured recommendations

These are recommendations under the user's no-merge instruction: fourteen ON and one OFF (Discopt integer energy). All PRs remain unmerged and runtime defaults are unchanged. The chronological ledger has sixteen feature-decision events because it retains the earlier native Boolean OFF judgment and appends its later ON reassessment. This current view selects the latest event per feature and counts each of fifteen features once.

Each primary feature run uses its solver's frozen baseline, full 1609, 60 seconds, 48 workers and the exact declared option. Discopt baseline is 8740242d1688072bd9b444cc106a5b2370ccad86 with self-comparison 40441271447; SCIP baseline is a767087e2e1cc3908eb4fbb9581b2336a9a4529b with self-comparison 40077599340. A separate baseline-only diagnostic 40555497107 is control evidence in six native decisions, not a feature measurement, new baseline event, adjusted effect or replacement noise reference. The original stored comparisons and every raw gain/loss remain unchanged.

The nine Discopt decisions have no wrong/error class, no loss of a finished class and no borderline completion flip. The native decisions retain five inherited wrong/seven inherited errors, with no new correctness failure. Boolean, grid, reflection, Potts and native fibers retain two borderline crude-oil losses each; final native Q03 retains one. The diagnostic reproduces those losses without a feature; two independent methodology assessments support accepting residual unquantified contribution in exchange for clear target gains. Neither a unique cause nor random noise or zero overhead is established. HiGHS retains one explained slowdown exceeding 2× and 5 seconds in its accepted tradeoff.

| Feature / solver | Primary feature run | Full finished base/candidate | Full SGM base/candidate(s) | Full ratio | Common-finished ratio | Affected result | Current advice |
|---|---|---:|---:|---:|---:|---|---|
| Integer energy / discopt | 40456908790 | 605/605 | 23.281523/23.295199 | 1.000587 | 1.001850 | 6 cases; 6 → 6 finished; ratio 0.975961 | off |
| Ordered-grid counts / discopt | 40457246063 | 605/610 | 23.281523/23.035832 | 0.989447 | 0.998658 | 6 cases; 1 → 6 finished; ratio 0.035397 | on |
| Diagonal attainment / discopt | 40457775266 | 605/605 | 23.281523/23.294704 | 1.000566 | 1.001783 | Individual-case evidence; see chapter | on |
| Integer quadratic / discopt | 40463321645 | 605/605 | 23.281523/23.172714 | 0.995326 | 0.985343 | 15 cases; 15 → 15 finished; ratio 0.379884 | on |
| HiGHS node LP / discopt | 40526250898 | 605/607 | 23.281523/23.277282 | 0.999818 | 1.003688 | Individual-case evidence; see chapter | on |
| Boolean elimination / discopt | 40533898819 | 605/616 | 23.281523/22.707080 | 0.975326 | 0.990086 | 114 cases; 38 → 49 finished; ratio 0.687324 | on |
| Potts elimination / discopt | 40537297722 | 605/605 | 23.281523/23.276981 | 0.999805 | 0.999386 | 24 cases; 21 → 21 finished; ratio 0.942211 | on |
| Boolean quotient DP / scip | 40540761157 | 796/810 | 13.403075/12.764432 | 0.952351 | 0.977365 | 55 cases; 14 → 29 finished; ratio 0.239997 | on |
| Reflection-section rescue / discopt | 40544625075 | 605/610 | 23.281523/23.064243 | 0.990667 | 1.000993 | 6 cases; 1 → 6 finished; ratio 0.052897 | on |
| Ordered-grid counts / scip | 40551787665 | 796/799 | 13.403075/13.228540 | 0.986978 | 0.993740 | 6 cases; 2 → 6 finished; ratio 0.002375 | on |
| Reflection-section rescue / scip | 40548556025 | 796/799 | 13.403075/13.226663 | 0.986838 | 0.998044 | 6 cases; 1 → 6 finished; ratio 0.011901 | on |
| Integer quadratic / scip | 40558754978 | 796/795 | 13.403075/13.352238 | 0.996207 | 0.989746 | 15 cases; 15 → 15 finished; ratio 0.053276 | on; explicit override |
| Potts elimination / scip | 40562017755 | 796/795 | 13.403075/13.401355 | 0.999872 | 0.999652 | 31 cases; 26 → 26 finished; ratio 0.940886 | on; modest override |
| Finite fibers / discopt | 40564946748 | 605/605 | 23.281523/23.216964 | 0.997227 | 0.991290 | 177 cases; 154 → 154 finished; ratio 0.966276 | on; quality tradeoff retained |
| Finite fibers / scip | 40568108998 | 796/795 | 13.403075/13.360561 | 0.996828 | 0.991385 | 192 cases; 149 → 149 finished; ratio 0.966068 | on; explicit quality tradeoff |

Discopt energy’s six affected candidate times and ratio 0.9759607107 exactly match the unchanged-baseline affected observations. Its numerical on default is overridden to off. Discopt grid’s six-case ratio is 0.0353974444 versus self-noise 1.0011703416; five unfinished cases become solved, with no losses. `graphpart_clique-30` ended feasible at 39.73 s in the base, so it must not be described as a 60-second timeout.

Discopt diagonal’s numerical default is off because one case does not justify an aggregate subset threshold. The accepted on judgment is limited to nvs09: 9.26 s saved, zero search nodes, unchanged 9.93 s self-comparison observations, full ratio 1.000566, no new wrong/loss/qualifying slowdown. It does not establish a broad speedup. Discopt Q03’s 15-case ratio is 0.3798836571 versus self-noise 0.9972097894; all 15 remain solved, nine move from positive nodes to zero. Its three inherited sub-tolerance primal/dual inversions are unchanged.

HiGHS adds clear completions on `ex1244` (18.79 s) and `tln6` (22.36 s), with no losses. The accepted on judgment retains `nous1` rising from 20.30 to 47.75 s (2.3522×) and a worse permitted incumbent. Repeated fixed-work local traces establish altered LP outputs/search and extra actual LP/fallback work; they do not apportion server seconds or prove server activation. The full ratio is nearly neutral and common-finished time is 0.37% worse. Its affected cohort is the full set, with every row in Appendix C.

Discopt Boolean elimination adds eleven clear zero-node completions within the predeclared 114 cases, with no loss, wrong/error, borderline flip or qualifying all-class wall-time slowdown. Its affected ratio is 0.687324 versus noise 1.000838. Separate raw classification review matches all 3,218 records; limited progress is mixed, not uniformly better.

A later public-model test of Discopt integer-quadratic returned the correct mathematical optimum zero at x=2, while the float64 convenience evaluator returned NaN on a zero-scaled long chain. Two independent contract readings confirmed that 2^1200 is finite within the exact 4096-bit dyadic-real scope and the helper is not certificate authority. No feature defect, code change or repeat follows; the original qualified ON remains current. The concern and resolution are preserved separately.

Discopt Potts elimination has no extra finished instances. Its 24-case ratio is 0.942211 versus noise 1.000708, with four named graphpart cases moving to zero nodes. Full time is effectively neutral (0.999805), and moderate increases on two larger cases remain visible. The recommendation concerns a narrow time benefit, not universal improvement.

Native Boolean's earlier OFF decision was real and remains in the ledger, with its original root receipt and matrix record preserved under history/. At that stage the recurrent proof losses had no unchanged-code control. The later baseline-only execution reproduces both losses and the packing gain; every non-cohort final class in Boolean and grid matches that control. Root therefore revised Boolean to ON and accepted grid ON after two independent methodology reviews. Their original full/subset ratios and all raw losses remain unchanged. Packing is not a clear structural benefit and wastepaper recovery receives no causal policy credit.

Native grid's six cases move from 2 to 6 finished with four clear gains; the affected ratio 0.002375 is identical in the initial and main-only rounded target rows, versus noise 1.000595. Full ratio 0.986978 retains two borderline crude-oil losses and one borderline packing gain. Both feature runs remain USED alongside the shared diagnostic in the ledger, with distinct roles.

Native reflection adds five clear completions in its six-case cohort; affected ratio 0.011901 versus noise 1.0 and full 0.986838. It retains both crude-oil losses. Its sole outside-cohort class difference against the control is packing: reflection remains limited while the control finishes near the cutoff. Copied-instance optional activity remains unmeasured because reflection is not main-only. Root explicitly accepts these remaining uncertainties, without a zero-overhead or unique-cause claim. No feature ratios or counts are adjusted by the control.

Discopt reflection-section rescue adds five clear official completions inside its six-name cohort. Candidate times are 1.32–4.37 seconds at zero nodes, including autocorr_bern35-26 objective/bound −55288. Affected ratio 0.052897 is compared with identical subset noise 1.0. Full ratio 0.990667 improves while common-finished ratio 1.000993 remains effectively neutral. Actual baseline overruns 67.18/104.79/84.96 seconds remain visible; unfinished SGM charges 60 seconds by protocol. No loss, wrong/error, borderline flip or qualifying all-class slowdown occurs.

Native Q03 is an explicit ON override of its raw numerical OFF default: full solved count falls by one, with the sole crudeoil2 proof loss retained. Its fifteen-case ratio 0.053276 exactly repeats the initial rounded target timing pattern, versus noise 1.001267; nine cases change from positive to zero nodes. Nvs24 takes 13.34 to 0.06 seconds. The baseline-only control reproduces the remaining loss, supporting the bounded risk judgment without estimating a unique cause or marginal cost. Crudeoil3 recovery and missing packing completion receive no policy credit. Initial b670, diagnostic control and final e765 runs remain listed chronologically, with no source change or extra repeat.

Native Potts is another explicit raw numerical OFF override, with full net minus one and all class flips matching the separate control. Its benefit is modest: six small cases remove positive search nodes and finish in 0.03 seconds, saving 1.84 rounded seconds in total and at most 0.59 each. The 31-case ratio is 0.940886 versus noise 1.001129; full time is neutral. Eleven adverse cohort times and the uncredited clique-30 timing remain. No new completion, broad gain, global absence of copied work or exact marginal-cost estimate is claimed. The control and feature run retain distinct chronological roles.

Discopt finite fibers has concrete time gains on nvs16 (13.59 to 0.67 seconds, 237 to zero nodes) and gear2 (5.37 to 0.72 seconds, 159 to zero). All 177 declared cases remain in the aggregate, including refusals: ratio 0.966276 versus noise 1.000584, with no completion-class change. This is not a no-quality-loss claim. Limited-run incumbents disappear on autocorr_bern30-30 and watertreatnd_flow; finite incumbents worsen on MAX chimera_k64maxcut-01 and MIN portfol_shortfall050_68. Forty-five finite bounds weaken, all outside the cohort. Root explicitly accepts these measured quality outcomes against the named speed gains without assigning a cause or claiming general quality improvement. The exact quality supplement includes reference context for every regression. No shared SCIP control is applied to this Discopt decision.

Native finite fibers explicitly overrides its raw numerical OFF default. Gear, gear2 and gear3 save 17.42 rounded seconds in total (5.58 to 0.06, 6.52 to 0.06 and 5.47 to 0.03); gear2 retains one node while gear and gear3 reach zero. The 192-case cohort remains 149 solved and 43 limited, ratio 0.966068 versus noise 0.998376. Both recurring crude-oil proof losses remain; the new squfl030-150persp completion at 60.18 seconds is borderline, outside the cohort and not a clear feature gain. Finished SGM retains that actual 60.18 seconds. Four worse limited incumbents lie outside the cohort, and 80 bounds weaken, including seven within it. All values and reference context remain; slightly better mean gaps do not erase these quality costs. Root accepts this tradeoff for the concrete gear-family gains without assigning causes, claiming universal activation or estimating zero overhead. The control and feature measurement have separate chronological roles.

Each chapter retains every affected row, full/common/subset/noise metrics, exact run metadata, local checks, source/math reviews, paired-limit diagnostics and written judgment. AppendixD contains the separate full diagnostic, four predeclared inspection targets and their exact eight-observation context matrix. The JSON beside this file retains current figures, run roles and decision history. No combined-feature or additive-gain claim follows.

| Feature / solver | Both limited | Incumbents base/candidate | Better/worse incumbents | Better/worse bounds | Mean final gap base/candidate | Mean primal gap base/candidate | Mean dual gap base/candidate |
|---|---:|---:|---:|---:|---:|---:|---:|
| Integer energy / discopt | 1004 | 554/552 | 5/6 | 66/49 | 0.824521/0.823905 | 0.473976/0.475995 | 0.704473/0.704398 |
| Ordered-grid counts / discopt | 999 | 549/549 | 4/6 | 59/40 | 0.824306/0.823679 | 0.475948/0.476371 | 0.703620/0.702393 |
| Diagonal attainment / discopt | 1004 | 554/553 | 4/3 | 51/45 | 0.824521/0.825238 | 0.473976/0.475145 | 0.704473/0.704348 |
| Integer quadratic / discopt | 1004 | 554/552 | 8/11 | 52/60 | 0.824521/0.824834 | 0.473976/0.476667 | 0.704473/0.704647 |
| HiGHS node LP / discopt | 1002 | 553/556 | 10/6 | 97/40 | 0.825029/0.818317 | 0.473781/0.470905 | 0.705929/0.694297 |
| Boolean elimination / discopt | 993 | 543/543 | 3/4 | 49/41 | 0.825321/0.826077 | 0.479440/0.479380 | 0.703921/0.703836 |
| Potts elimination / discopt | 1004 | 554/555 | 9/8 | 54/49 | 0.824521/0.824337 | 0.473976/0.474444 | 0.704473/0.704654 |
| Boolean quotient DP / scip | 785 | 619/618 | 5/2 | 68/71 | 0.644813/0.645535 | 0.336647/0.337609 | 0.506888/0.506705 |
| Reflection-section rescue / discopt | 999 | 550/551 | 7/5 | 61/48 | 0.823757/0.822933 | 0.475387/0.474684 | 0.703048/0.702698 |
| Ordered-grid counts / scip | 796 | 630/627 | 12/5 | 84/63 | 0.644557/0.646103 | 0.333429/0.335389 | 0.508382/0.508173 |
| Reflection-section rescue / scip | 796 | 630/628 | 9/4 | 80/68 | 0.644029/0.644426 | 0.330841/0.331779 | 0.508161/0.507865 |
| Integer quadratic / scip | 801 | 635/631 | 7/9 | 66/89 | 0.645738/0.648277 | 0.333033/0.336976 | 0.510129/0.510010 |
| Potts elimination / scip | 800 | 634/632 | 7/7 | 68/91 | 0.645295/0.645169 | 0.333472/0.337144 | 0.509483/0.509409 |
| Finite fibers / discopt | 1004 | 554/555 | 6/4 | 55/45 | 0.824521/0.823019 | 0.473976/0.473149 | 0.704473/0.702986 |
| Finite fibers / scip | 800 | 634/634 | 7/4 | 73/80 | 0.646543/0.646151 | 0.333472/0.333116 | 0.510800/0.510580 |

Limit-stopped changes are retained without per-row causal attribution. No baseline cache, freeze, tag, self-comparison or noise reference changes. All source defaults and PR merge states remain unchanged.
