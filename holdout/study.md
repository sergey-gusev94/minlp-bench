# Numerical confirmation after solver repairs

## Question and scope

Does enabling the revised feature set increase the number of finishes on a new numerical version of each of the same 1,609 MINLPLib models? Estimate this separately for SCIP and Discopt. Shared applications, formulations and draws make these observations dependent. Results do not estimate performance on unseen applications.

The original library served for feature development. The first numerical draw evaluated the original combined solvers and subsequently guided repairs. Reruns on those variants measure regressions. Only the second draw serves as confirmation for the revised solvers. Generate inputs without consulting solver outcomes. Use the generation and input checks in [the generator documentation](README.md). Keep all sources, including cases with unsupported input, changed constraints and failed solves.

## Freeze before collecting confirmation outcomes

1. Complete correctness and regression checks, independent reviews and any feature decisions required by [the development protocol](../PROTOCOL.md) using the original library or the first draw. Do not select changes by inspecting second-draw outcomes. The three reviewers for this study are Astra, Opus and Neon, each at extra-high effort.
2. Record the two exact solver revisions per comparison, base and candidate options, dependency versions, benchmark revision, input digests, queue entries and run identifiers in the run index. Use the same base fixes and solver dependencies on both sides of a pair. Keep base changes that do not qualify for a baseline move in a separate matched sensitivity experiment. Do not combine those counts with the primary comparison.
3. Run each solver at 600 seconds per solve under the fixed server profile with both arms in the same job. Compare on the original library, on the first draw for regression, and on the new draw for confirmation. Retain archived results under their measured revisions. If an arm changes, rerun its partner. Freeze both solver comparisons before opening either confirmation result.
4. Apply the protocol's fairness rule. Repeat a disturbed run once with identical settings, retaining both results. Recover failed uploads before considering reruns. A missing pair makes a run incomplete. Record every attempt and reason. A repair informed by the confirmation outcomes starts a new exploratory analysis. Preserve the original results and disclose the issue.

## Scoring and checks

For each solver count the models finished by both arms, by the candidate alone, by the base alone and by neither. The primary statistic is the number finished only by the candidate minus the number finished only by the base. Count reported optimality or infeasibility accepted by the harness, subject to the same independent checks in both arms. A contradiction invalidates the affected claim and leaves the model in the denominator. Keep the raw and audited counts side by side. A point passing the primal check does not establish optimality. Label claims without an independent reference accordingly.

- Review disagreements on status and objective, failed point checks, divergent bounds, missing solutions, hard stops, reader errors and numerical warnings. Check the same five source models flagged in the first audit using bounds derived for the actual draw. Record unsupported checks as unknown.
- Report sensitivity to requiring a return within 600 wall seconds. Report shifted geometric means with the protocol's ten-second shift and the same censoring rules. For pairs unfinished on both sides, show movements of feasible objectives and proof bounds separately, respecting optimization sense. Keep mixed tradeoffs and missing endpoints explicit.
- Report results by source family, the numeric-only subset, changed operators, objective-only changes and flagged sensitivity cases. Use source identifiers to follow original candidate-only finishes across both draws. Report results outside the paper's three preselected families (squfl, autocorr and sssd) as well. These overlapping views are descriptive.
- Diagnose changes using fixed-work controls. A comparison of a baseline with a feature bundle measures their combined effect. To estimate how a particular repair affects it, compare matched feature-off and feature-on pairs with and without that repair on the same inputs. Different draws alone cannot identify a repair effect.
