# Independent reassessment after the unchanged-baseline diagnostic

**Revised recommendation: ON for native Boolean main-only `96437b4f9dcb5e05418536c51bac909112791655`.** The new diagnostic supplies a concrete explanation at the level needed for loss attribution: unchanged frozen baseline code, with empty options, produces the same two crude-oil proof-completion losses and packing gain against the same stored baseline. These changes demonstrably do not require the feature. Together with Boolean's source/copy exclusions and fifteen clear replicated target gains, this is sufficient to reassess the earlier strict OFF judgment. It does not identify a unique hardware, timing or solver-internal cause, establish random noise, or prove zero feature overhead.

The prior OFF recommendation and its evidence remain valid history. They reflected the information then available: recurrent losses had no unchanged-code control. This note supplements rather than edits the old decision or its receipt. Root decides whether to revise the recommendation and records that decision; this reviewer changes no default, ledger, PR, ready record or benchmark state.

## Methodology and identity

Diagnostic `40555497107` measures frozen SCIP `a767087e2e1cc3908eb4fbb9581b2336a9a4529b` in both metadata arms, with empty base and candidate options, full 1609-instance set, 60 seconds, 48 workers, 16000 MB and CPUs 0–47. The newly executed candidate uses the exact baseline build path/SCIP recipe `ec76801e5129` recorded by the original self-comparison. The host and platform match. The base is explicitly reused from `40077599340`, measured on October 24; every instance, reference and base CSV field exactly matches that retained self-comparison. I also verified that all 1609 raw baseline record objects exactly equal the earlier Boolean run’s reused baseline objects. The diagnostic does not replace that noise reference, update its cache, move the baseline tag or establish a new freeze event.

The inspection plan names crudeoil2, crudeoil3, packing and wastepaper before execution and assumes no outcome. Its UTC timestamp is 2026-10-27T18:24:01.597978+00:00. I independently read GitHub's read-only job metadata: the benchmark step began at 18:38:44Z. The workflow's earlier creation/queued time 17:57:56Z is distinct from actual job/benchmark execution. The run's 14:38 naive local timestamp is consistent with that job timestamp. Thus the plan predates observed execution; it was not selected from its results. The target list is an inspection plan, not an outcome-selected feature cohort.

One metadata distinction is retained explicitly: the old self-comparison used harness commit `733777a497aa5ce2d68d17d13406b855ee4abec1`; the feature and diagnostic runs used `e8843128c3c362e74ff9658ec190a2cfb4e2a9da`. I inspected that pinned diff. In `bench.py`, the changed operational branch concerns discopt dependency locking; the SCIP recipe remains the same. SCIP build scripts, workflow invocation, solve/parser/classification behavior are unchanged by that diff. The matching stored recipe and build path therefore have a source check behind them. I do not claim the complete harness commits are identical. The relevant diff is retained at `baseline-audit/diagnostic-scip-harness-diff.txt`.

My saved-data-only standard-library reproduction is `baseline-audit/diagnostic_decision_independent.py`; its output is `baseline-diagnostic-decision-independent.json`. It imports no solver, report calculator or harness, and verifies the metadata, pre-execution job timing, all reused base/reference fields, metrics, flips and strict all-class actual-wall slowdown tests. A second read-only agent independently obtained the same diagnostic numbers. The separate report-editor raw/classification audit checks all 3218 rows; I inspected its receipt rather than duplicating that full assignment. It finds the same inherited five wrong/seven errors, no new correctness/process issue and no class mismatch.

## What the diagnostic observes

Shifted means use the fixed one-second shift, CSV-rounded finished times and 60-second penalties for every other class. Slowdown thresholds separately use exact rational comparisons of the actual serialized CSV wall times across every class, never penalty times.

| Diagnostic measure | Result |
| --- | ---: |
| Solved, stored baseline to freshly executed baseline | 796 to 795 |
| Clear gains / clear losses | 0 / 0 |
| Borderline gains / borderline losses | 1 / 2 |
| Full shifted mean | 13.403075313482 to 13.409885276587 |
| Full ratio | 1.000508089595 |
| Common finished ratio, 794 cases | 1.001376338475 |
| Greater than 2× and greater than 5 s slowdown, all classes | none |
| Wrong / error classes | unchanged 5 / 7 |

Exact raw diagnostic records preserve the following outcomes. All four candidate records have return code zero and `killed=false`.

| Case | Stored baseline | Fresh identical baseline | Nodes, stored to fresh | Fresh bound |
| --- | --- | --- | ---: | ---: |
| crudeoil_lee2_09 | optimal 59.874130244 s | limit 60.061633109 s | 204 to 145 | 102.647607564523 |
| crudeoil_lee3_05 | optimal 59.774874570 s | limit 60.081375126 s | 413 to 225 | 85.9201176841668 |
| p_ball_30b_5p_3d_m | limit 60.043149296 s | optimal 59.760875018 s | 11124 to 11498 | 8.218287544216 |
| wastepaper4 | optimal 57.965415062 s | optimal 58.049852295 s | 18671 to 18671 | 0.00347914838997159 |

The JSON audit retains the full raw precision for all cases; table walls are rounded to nine decimals for display. All incumbents are exactly unchanged from the stored baseline. Crude-oil maximization incumbents remain 101.174566259022 and 85.4489133394566, with valid unfinished upper bounds. Packing retains the same incumbent and closes its proof. The crude-oil node reductions are material: unchanged code itself exhibits proof-work variation, rather than merely a tiny uniform delay applied to identical search progress. Every flip is borderline because the finished arm exceeds 55 seconds. The observations remain real losses/gain against the stored baseline; they are not deleted from feature totals.

## Why this changes the Boolean gate

Earlier data showed the same adverse class pattern under several feature heads but could not establish a baseline counterpart. Several changed programs sharing one old reference were not independent noise estimates or causal isolation. This new control is qualitatively different: it executes the original frozen solver without the optional feature and observes both losses. It establishes that adding Boolean code or enabling its mathematical method is not necessary for the recurrent class pattern. The loss investigation now has an empirical baseline-level between-execution explanation, rather than only a speculation about time budgets or host effects.

This is a sufficiency statement for an engineering decision, not complete causal identification. The diagnostic was later, not a concurrent randomized paired control; it contains one fresh execution, not a distribution of execution conditions. Its partial bounds and node counts are not identical to the feature records, and they should not be forced to agree. It does not measure Boolean's incremental integration cost or prove that none of its dispatch, allocation, layout or clock effects contributes to a particular feature run. It identifies neither a particular hardware cause nor random noise as the mechanism. The old within-run self-comparison remains the formal noise reference.

Boolean's independently reviewed source argument remains relevant. Both lost main models have original variable counts above 121; the exact current/original-count equality and current cap exclude source extraction throughout the unchanged original solve. Supported plugin/problem copies return at private copy ownership or positive public depth. Thus neither a hidden large Boolean DP nor a Boolean bound/fixing path is needed to explain these final losses. The new baseline control also produces them with no Boolean plugin present. The remaining unquantified integration effects no longer justify treating the shared two-class pattern as an unexplained feature regression that defeats the much larger direct benefit.

The fifteen clear target gains are unchanged between initial b056 and final main-only measurements: each previously limited autocorrelation case is proved in 0.03–0.21 seconds at zero nodes. The diagnostic baseline still leaves those fifteen limited. A descriptive comparison of final candidate classes to the fresh diagnostic classes contains exactly those fifteen differences and no lost class. This is supporting context, not a replacement baseline, new official decision run, subtraction of diagnostic losses from feature counts, or an adjusted threshold.

I therefore recommend clearing the previous attribution blocker for a revised ON judgment. The official measured result remains 796 to 810 solved, raw net +14, full ratio 0.952351000548 and cohort ratio 0.239997275821. The two recorded borderline losses stay in that result and report. The numerical default thresholds were already met; the added negative control now gives a defensible explanation for why these recurring off-target cutoffs should not be charged as demonstrated feature-specific harm. The recommendation need not claim perfect performance isolation or unique timing cause to be justified.

The fresh diagnostic preserves every original classification in all 55 Boolean, six grid and six reflection cohort members. Outside their respective cohorts, final Boolean and grid candidate classes exactly match the current diagnostic candidate classes for every instance. These are class-level comparisons, not claims about identical times, nodes or execution.

## Other native contexts

The diagnostic explains the recurring class pattern at a shared baseline level; it is not a universal certificate for unrelated losses or every future feature. I checked the retained final grid and reflection decision data and their existing source-scope investigations without rerunning kernels or tests.

| Final native candidate | Clear target gains | Full solved | Full ratio | Affected solved / ratio |
| --- | ---: | ---: | ---: | ---: |
| Boolean main-only 96437b4f, run 40540761157 | 15 | 796 to 810 | 0.952351000548 | 14 to 29 / 0.239997275821 |
| Grid counts main-only 39fdb21f, run 40551787665 | 4 | 796 to 799 | 0.986977935701 | 2 to 6 / 0.002374993098 |
| Reflection rescue 88146787, run 40548556025 | 5 | 796 to 799 | 0.986837885453 | 1 to 6 / 0.011900653218 |

**Grid counts:** The final main-only source and copy guards were independently reviewed. Original MAX/size gates exclude both crude-oil parents, the original-row cap excludes packing, and copied instances skip the optimizer. Its same two borderline losses now have the demonstrated unchanged-baseline counterpart; four clear target gains persist in the final narrower scope. I likewise support ON, with the retained losses and residual integration uncertainty documented. The official grid decision is not replaced by the diagnostic, and the initial grid measurement remains historical evidence.

**Reflection rescue:** The main original-size guard excludes crude-oil extraction, but reflection does not have Boolean/grid's main-only copy gate. Parameter copying may enable a copied producer, subject to all its own source/resource checks. I do not transfer the Boolean global-copy-exclusion claim to reflection or assert absence of copied work. The diagnostic still proves the observed two-class loss pattern can occur with no reflection code. Its five clear original target gains, no affected loss, full ratio below 1.01 and positive net solved gain support ON after the existing correctness/resource reviews. This recommendation has a weaker integration-isolation premise than main-only Boolean/grid; copied work remains an explicit unobserved limitation, not something repaired or proved absent here. Packing is limited in both arms of the reflection decision; it is the only outside-cohort class difference between the reflection candidate and the fresh diagnostic candidate. Its approximately 60-second diagnostic completion versus reflection limit remains visible uncertainty. The diagnostic packing gain is not imported into reflection's gain count, nor scored as a new official reflection loss.

For all three, ON is a revised recommendation based on new evidence and the actual unchanged decision thresholds, not a demand to reinterpret all unexplained losses as noise. No other code/correctness issue is established by this assessment. No additional solve, benchmark repeat, source/harness/cache/tag change, default flip, PR action or merge is requested or performed. Root retains each final decision and its historical ledger/report treatment.
