# Numerical confirmation after solver repairs

## Question and scope

Does enabling the revised feature set increase the number of finishes on a new numerical version of each of the same 1,609 MINLPLib models? Estimate this separately for SCIP and Discopt. Shared applications, formulations and draws make these observations dependent. Results do not estimate performance on unseen applications.

The original library served for feature development. The first numerical draw evaluated the original combined solvers and subsequently guided repairs. Reruns on those variants measure regressions. Only the second draw serves as confirmation for the revised solvers. Generate inputs without consulting solver outcomes. Use the generation and input checks in [the generator documentation](README.md). Keep all sources, including cases with unsupported input, changed constraints and failed solves.

## Freeze before collecting confirmation outcomes

1. Complete correctness and regression checks, independent reviews and any feature decisions required by [the development protocol](../PROTOCOL.md) using the original library or the first draw. Do not select changes by inspecting second-draw outcomes. The three reviewers for this study are Astra, Opus and Neon, each at extra-high effort.
2. Record the two exact solver revisions per comparison, base and candidate options, dependency versions, benchmark revision, input digests, queue entries and run identifiers in the run index. Use the same base fixes and solver dependencies on both sides of a pair. Keep base changes that do not qualify for a baseline move in a separate matched sensitivity experiment. Do not combine those counts with the primary comparison.
3. Run each solver at 600 seconds per solve under the fixed server profile with both arms in the same job. Compare on the original library, on the first draw for regression, and on the new draw for confirmation. Retain archived results under their measured revisions. If an arm changes, rerun its partner. Freeze both solver comparisons before opening either confirmation result.
4. Recover failed uploads first. A missing model or arm makes the run incomplete. Record every attempt and reason. A repair informed by confirmation outcomes starts a new exploratory analysis. Preserve the original results and disclose the issue.

## Timing fairness

Report the protocol check for every run. For a bundle with no declared affected set A, the harness treats all models as affected. With unknown activity this leaves zero controls and fairness unknown.

For each attempt also call [`tools.metrics.fairness(rows, 600, noise)`](../tools/metrics.py). Use `read_rows` on the full raw `instances.csv` text and `load_noise` on `report/noise/<solver>.json` at the frozen benchmark revision. Apply no other filters or gate time deductions. This gives weaker evidence of unequal load than controls outside A because the bundle can change costs even with matching search counts.

- `identical_search` requires two finishes, finite times, base time at least one second, equal known node counts and equal LP iterations when both are known. Report missing fields, eligible count and the median, p10 and p90 of candidate time divided by base time.
- Below 50 eligible pairs the result is unknown. Otherwise flag disturbance if the median falls outside [0.98, 1.02], p10 falls more than 0.03 below the lowest 600 s self-comparison p10, or p90 exceeds the highest p90 by more than 0.03. Use only self-comparisons with at least 50 eligible pairs. If none are available, test only the median.
- If either check flags disturbance, repeat the full two-arm run once with identical settings and seed. Unknown alone triggers no repeat. Report both attempts separately. Replace the original with the repeat if it is complete, every previously disturbed check passes and neither now flags disturbance. Otherwise retain the original as descriptive only. Never select by finish counts.

## Scoring and checks

For each solver report raw and audited counts of models finished by both arms, by the candidate alone, by the base alone and by neither. Keep all 1,609 models. Count harness-accepted optimality and infeasibility claims subject to the same audit in both arms. Label claims without an independent reference as unverified. This alone raises no correctness flag.

Compare all claims on the same input across both arms, both solvers and all attempts, including unfinished solves. Negate values for maximization. An incumbent claims an upper bound `U`, a dual bound a lower bound `L`, and an optimum both. Flag every pair with `L - U > 1e-6 + 1e-4 max(1, |L|, |U|)`. Infeasibility conflicts with any claimed feasible point or optimum. Missing endpoints are unknown. Flag an optimum without a finite value as unresolved.

Refute a claim only with independent proof for the exact input, such as a rigorous bound or a point proved feasible with a certified objective when relevant. A checker pass within tolerance proves neither exact feasibility nor optimality. Solver status and majority votes cannot settle a conflict. Remove all refuted claims, then reassess the rest together. Withhold audited finish credit from every solve with a refuted or unresolved claim. List disputed or refuted endpoints separately without credit for progress.

The primary statistic is audited candidate-only finishes minus audited base-only finishes. Report it descriptively for this draw without a significance claim. Even a positive difference cannot confirm a benefit if the comparison is incomplete or both timing checks are unknown. Any unresolved correctness flag in either arm or any candidate-specific wrong result or error blocks confirmation for that solver, including on unfinished solves and superseded attempts. Report a refuted claim as shared only when both paired arms made that claim. Neither gets credit. A different base error cannot excuse a candidate failure.

- Review disagreements on status and objective, failed point checks, divergent bounds, missing solutions, hard stops, reader errors and numerical warnings. Derive fresh bounds from each draw for all nine audited source models. Check the equations for `ex7_3_5`, the state and penalty costs for `hybriddynamic_fixedcc` and `hybriddynamic_varcc`, the distance costs for `emfl050_3_3`, `emfl050_5_5`, `emfl100_3_3` and `emfl100_5_5`, and the coverage costs for `radar-2000-10-a-6_lat_7` and `radar-3000-10-a-8_lat_7`. Record unsupported checks as unknown. The variable-step model changes only its penalty. Its certified optimum is unchanged across the two draws.
- Report sensitivity to requiring a return within 600 wall seconds. Report shifted geometric means with the protocol's ten-second shift and the same censoring rules. For pairs unfinished on both sides, show movements of feasible objectives and proof bounds separately, respecting optimization sense. Keep mixed tradeoffs and missing endpoints explicit.
- Report results by source family, the numeric-only subset, changed operators, objective-only changes and flagged sensitivity cases. Use source identifiers to follow original candidate-only finishes across both draws. Report results outside the paper's three preselected families (squfl, autocorr and sssd) as well. These overlapping views are descriptive.
- Diagnose changes using fixed-work controls. A comparison of a baseline with a feature bundle measures their combined effect. To estimate how a particular repair affects it, compare matched feature-off and feature-on pairs with and without that repair on the same inputs. Different draws alone cannot identify a repair effect.
