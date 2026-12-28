# Numerical confirmation after solver repairs

## Question and scope

Does enabling the revised feature set increase the number of finishes on a new numerical version of each of the same 1,609 MINLPLib models? Estimate this separately for SCIP and Discopt. Shared applications, formulations and draws make these observations dependent. Results do not estimate performance on unseen applications.

The original library served for feature development. The first numerical draw evaluated the original combined solvers and subsequently guided repairs. Reruns on those variants measure regressions. Only the second draw serves as confirmation for the revised solvers. Generate inputs without consulting solver outcomes. Use the generation and input checks in [the generator documentation](README.md). Keep all sources, including cases with unsupported input, changed constraints and failed solves.

## Freeze before collecting confirmation outcomes

1. Complete correctness and regression checks, independent reviews and any feature decisions required by [the development protocol](../PROTOCOL.md) using the original library or the first draw. Do not select changes by inspecting second-draw outcomes. The three reviewers for this study are Astra, Opus and Neon, each at extra-high effort.
2. Record the two exact solver revisions per comparison, base and candidate options, dependency versions, benchmark revision, input digests, queue entries and run identifiers in the run index. Use the same base fixes and solver dependencies on both sides of a pair. Keep base changes that do not qualify for a baseline move in a separate matched sensitivity experiment. Do not combine those counts with the primary comparison.
3. Run each solver at 600 seconds per solve under the fixed server profile with both arms in the same job. Compare on the original library, on the first draw for regression, and on the new draw for confirmation. Retain archived results under their measured revisions. Freeze both solver comparisons before opening either confirmation result. A subsequent change to either arm starts a separate exploratory comparison. Rerun both arms together, preserve the original results and disclose the change.
4. Recover failed uploads without rerunning solves. If a completed job's records remain unavailable, report the gap and stop without confirmation. If the initial run itself lacks a solve for any model or arm, log the omission and retry the full two-arm run once with identical inputs, revisions, settings and seed. Errors and stops count as records. Queueing the retry supersedes the incomplete run for scoring even if missing records surface later. Never pool scores or retry based on solver outcomes.
5. Record and audit every attempt, including superseded ones, and give the reason for each repeat. If the retry or a fairness repeat remains incomplete after recovery, stop that comparison. Report available results and missing records separately, without confirmation.

## Timing fairness

Only the [protocol check](../PROTOCOL.md#run-fairness) governs timing decisions. For each attempt report server load and [`fairness(fairness_controls(rows, A), 600, noise)`](../tools/metrics.py) using paired `instances.csv` rows and `report/noise/<solver>.json` at the frozen benchmark revision. Without a declared affected set A, all models are affected. Unknown bundle activity then leaves no controls. With fewer than 50 eligible controls, report fairness as unknown. This alone neither triggers a repeat nor blocks confirmation.

After investigating correctness, repeat a complete disturbed run once with both arms and all settings unchanged, including the seed. Report both runs separately. Only a passing repeat replaces the original. If the repeat is disturbed or its fairness is unknown, withhold confirmation. In those cases retain the original measurement for description, discuss both runs and record what an undisturbed run could change.

On the full raw CSV, report missing fields and use `fairness_numbers(rows)` for the eligible count and the median, p10 and p90 of candidate time divided by base time. The bundle can change costs even when `identical_search` finds matching counts. These ratios are descriptive only and never trigger a repeat, select an attempt or block confirmation.

## Scoring and checks

For each solver report raw and audited counts of models finished by both arms, by the candidate alone, by the base alone and by neither. Both tables are descriptive and cover all 1,609 models. Raw finishes are [harness](../bench.py) classes `solved` and `unverified`. Apply the same audit to both arms. Claims without an independent reference remain unverified. This alone raises no flag.

For each attempt take `status`, `objective` and `bound` from `results.jsonl` in the `bench-<run-id>` artifact. Match `primal_check.jsonl` by `(name, arm)` within that attempt. Negate values for maximization.

- A finite `bound` supplies a lower bound `L`. A finite `objective` claims feasibility and an upper bound `U`. With `optimal` that value also supplies `L`. If the reported `objective` or `bound` is missing or nonfinite, flag `optimal` as unresolved pending independent proof or refutation, even if the harness returns `unverified`.
- Only a passing `tier` (`zero_fp`, `minlplib` or `solver`) adds the point selected by `tier_vector` (`raw` or `polished`) and its finite `obj_eval` as a separate `U`, even on unfinished solves. Keep every available claim even if the other arm reports none.
- A final `fail` makes even an unfinished solve `wrong`. Review `marginal`, `missing`, `unsupported`, `check_error`, absent checks, raw failures rescued by admissible polishing and passes on the term scale alone. These review items alone neither cost a finish nor block confirmation. Missing checks and endpoints are unknown.

Compare all claims and independent evidence for the same `.nl` digest across arms, solvers and attempts, including unfinished solves. Apply every conflict rule within each solve too, including its own status, reported objective, bound and selected `obj_eval`.

- Flag every pair with `L - U > T(L,U)`, where `T(a,b) = 1e-6 + 1e-4 max(1, |a|, |b|)`. Against [certified bounds](audit.md) use the allowance at the certified endpoint, including for `obj_eval`. Include all paired finish disagreements flagged by [`correctness`](../tools/metrics.py).
- An open gap `p - d > T(p,d)` between a solve's finite objective `p` and reported bound `d` is normal on a stop. For `optimal` it leaves optimality at `p` unresolved pending independent proof or refutation. The bound may still be valid.
- `infeasible` conflicts with any feasibility claim (incumbent, passing point, `feasible` or `optimal`) or `unbounded`. `unbounded` conflicts with `optimal` or any finite `L` but allows feasible points.
- `inf_or_unbd` conflicts with `optimal` or with feasibility and a finite `L` together, even from different sources. A point alone leaves unboundedness possible. A finite `L` alone leaves infeasibility possible.

Investigate all flags, wrong results and errors. Refute only what independent proof for that input excludes. A witness requires proof of feasibility and, for value comparisons, a certified objective. A checker pass, even at `zero_fp`, proves neither exact feasibility nor optimality. Solver status and repetition cannot settle a conflict.

Proof that a vector is infeasible removes that point and its `obj_eval`. Neither that fact nor a failed check rules out another feasible point at the reported value. Keep testing the reported incumbent, status and dual bound separately even after a solve loses credit.

Remove all refuted claims together. Mark every unproved claim in a remaining conflict unresolved wherever it occurs. A refutation counts as a wrong result for the arm making the claim. A solve with a refuted or unresolved claim counts as neither a finish nor a `limit`. List disputed or refuted endpoints separately without credit for progress.

Compare each candidate failure only with its paired base in that attempt. Check each cause separately, even if [`classify`](../bench.py) returns early. Match finite objectives, bounds and violations before rounding by `|a-b| <= T(a,b)` and nulls only to nulls. Unmatched wrong results are candidate-specific. Insufficient evidence leaves a correctness flag unresolved.

- Match refuted statuses exactly and refuted values by kind (optimum, reported incumbent, evaluated point or dual bound).
- For harness `wrong`, require the same solver `status` and the same failing test in `classify`. Compare `objective` and `bound` in all cases and the selected `obj_eval` when tested. For `wrong_result` require the same feature and the same positive `below_bound_incumbents` count.
- For final `fail`, apply the harness `wrong` checks above and also require a base `fail` and equal `polish_admissible`. Compare `raw` and any admissible `polished` separately using the [checker tests](../tools/check_solutions.py). Ignore the formatted `reason`. Require identical `eval_errors`, `obj_error`, `first_error_con`, objective mismatch direction, nonfinite fields and set of maxima exceeding their loose limits. Compare `obj_eval`, `obj_diff` and each offending maximum. Match the corresponding `worst_*` indices exactly. For bounds compare `max_bound_abs` too, since it determines `worst_bound_var`.

A candidate `error` without a base `error` is candidate-specific (`new_errors`). For paired errors report both diagnoses. Require matching `rc`, `killed`, operation and reason to call them shared. Read `error`, `traceback` and `output_tail` together. Discopt stores `traceback` separately, and `output_tail` may also contain printed traces. Distinguish failures during model loading, solving and result processing. If the trace is truncated, check Discopt's `load_time`. Its presence proves loading finished. Its absence alone does not prove loading failed. Ignore paths, line numbers, progress messages and node or LP iteration counts only when incidental.

For unsupported input require the same rejected operator or construct. If the diagnostic is ambiguous, inspect the input and reader. For example, if the reader uses “vararg expression” only for `min` and `max`, that message identifies `min` in `fuzzy`, which has one `min` and no `max`.

For any paired errors, a difference in a required detail is candidate-specific. Otherwise leave the match unresolved if any required detail remains missing or ambiguous, as with a crash signal alone.

The primary score is **gains minus losses** in the selected complete attempt, counting each model once. Following [`gained`](../tools/metrics.py), count an audited candidate finish as a gain only if the base remains a `limit` after audit. List candidate-only finishes against base errors, wrong results or disputed claims separately. Every audited base-only finish is a loss, including when the candidate lost credit. All other pairs contribute zero.

Confirmation requires a positive score under the timing rule. An unresolved correctness flag in either arm, an unresolved error match or a candidate-specific wrong result or error blocks confirmation for that solver, even on unfinished solves and superseded attempts. Cross-solver conflicts block each solver with an unresolved claim. Report the score for this draw without a significance claim.

- Review disagreements on status and objective, failed point checks, divergent bounds, missing solutions, hard stops, reader errors and numerical warnings. Derive fresh bounds from each draw for all nine audited source models. Check the equations for `ex7_3_5`, the state and penalty costs for `hybriddynamic_fixedcc` and `hybriddynamic_varcc`, the distance costs for `emfl050_3_3`, `emfl050_5_5`, `emfl100_3_3` and `emfl100_5_5`, and the coverage costs for `radar-2000-10-a-6_lat_7` and `radar-3000-10-a-8_lat_7`. Record unsupported checks as unknown. The variable-step model changes only its penalty. Its certified optimum is unchanged across the two draws.
- Report sensitivity to requiring a return within 600 seconds using unrounded `wall` from `results.jsonl`. Report shifted geometric means with the protocol's ten-second shift and the same censoring rules. For pairs unfinished on both sides, show movements of feasible objectives and proof bounds separately, respecting optimization sense. Keep mixed tradeoffs and missing endpoints explicit.
- Report results by source family, the numeric-only subset, changed operators, objective-only changes and flagged sensitivity cases. Use source identifiers to follow original candidate-only finishes across both draws. Report results outside the paper's three preselected families (squfl, autocorr and sssd) as well. These overlapping views are descriptive.
- Diagnose changes using fixed-work controls. A comparison of a baseline with a feature bundle measures their combined effect. To estimate how a particular repair affects it, compare matched feature-off and feature-on pairs with and without that repair on the same inputs. Different draws alone cannot identify a repair effect.
