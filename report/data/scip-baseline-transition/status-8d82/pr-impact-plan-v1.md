# SCIP feature PR impact and rerun plan

All 20 SCIP feature branches should move to the reviewed corrected baseline. All 15 measured feature comparisons should be rerun for claims about that baseline; the five unmeasured features need their first decision run there. This audit establishes no whole-experiment exemption.

The old results remain exact historical measurements of `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. This recommendation does not mean every model or old answer is wrong. It separates three questions: whether a model can reach a corrected semantic domain branch, whether a changed function can execute, and whether a full feature experiment can change under the new core. A negative answer to the first is not a proof of timing or whole-execution equivalence.

The matrix is a conservative scope decision, not permission to dispatch an unreviewed baseline. The original two-fix candidate `d04f564e6a6eaf4eaafdda3d0c281c73b13f08ef` is not the final approved source. Fresh review has found additional restricted-domain cases. Bind the final fix catalog and SHA after those reviews and corrections finish.

## Per-PR matrix

| PR | Feature | Historical decision | Source scope | Required measurement |
| --- | --- | --- | --- | --- |
| [1](https://github.com/sergey-gusev94/scip-dev/pull/1) | `grid-counts` | ON | whole original and current polynomial grammar | Corrected-baseline full rerun |
| [2](https://github.com/sergey-gusev94/scip-dev/pull/2) | `boolean-lowreach` | ON | current polynomial grammar only | Corrected-baseline full rerun |
| [3](https://github.com/sergey-gusev94/scip-dev/pull/3) | `integer-quadratic` | ON | whole original and current polynomial grammar | Corrected-baseline full rerun |
| [4](https://github.com/sergey-gusev94/scip-dev/pull/4) | `potts-elimination` | ON | whole original and current polynomial grammar | Corrected-baseline full rerun |
| [5](https://github.com/sergey-gusev94/scip-dev/pull/5) | `finite-fibers` | ON | whole original and current Laurent-polynomial grammar | Corrected-baseline full rerun |
| [6](https://github.com/sergey-gusev94/scip-dev/pull/6) | `binary-aliases` | ON | whole original and current polynomial grammar | Corrected-baseline full rerun |
| [7](https://github.com/sergey-gusev94/scip-dev/pull/7) | `diagonal-attainment` | OFF | direct logarithm-bearing current templates | Corrected-baseline full rerun |
| [8](https://github.com/sergey-gusev94/scip-dev/pull/8) | `integer-energy` | ON | single-row polynomial infeasibility certificate in a mixed model | Corrected-baseline full rerun |
| [9](https://github.com/sergey-gusev94/scip-dev/pull/9) | `cardinality-core` | Unmeasured | whole_model_polynomial_certificate | First corrected-baseline full run |
| [10](https://github.com/sergey-gusev94/scip-dev/pull/10) | `constrained-counts` | Unmeasured | whole_model_polynomial_certificate | First corrected-baseline full run |
| [11](https://github.com/sergey-gusev94/scip-dev/pull/11) | `finite-log-images` | Unmeasured | retained_log_formulation | First corrected-baseline full run |
| [12](https://github.com/sergey-gusev94/scip-dev/pull/12) | `finite-energy-cover` | OFF | whole_model_polynomial_certificate | Corrected-baseline full rerun |
| [13](https://github.com/sergey-gusev94/scip-dev/pull/13) | `assignment-flow` | OFF | whole_model_polynomial_certificate | Corrected-baseline full rerun |
| [16](https://github.com/sergey-gusev94/scip-dev/pull/16) | `resource-band` | OFF | whole_model_polynomial_certificate | Corrected-baseline full rerun |
| [17](https://github.com/sergey-gusev94/scip-dev/pull/17) | `binary-count-forest` | OFF | whole original and current polynomial grammar | Corrected-baseline full rerun |
| [18](https://github.com/sergey-gusev94/scip-dev/pull/18) | `count-frontier` | OFF | current polynomial grammar only | Corrected-baseline full rerun |
| [19](https://github.com/sergey-gusev94/scip-dev/pull/19) | `matching-certificate` | OFF | whole_model_polynomial_certificate | Corrected-baseline full rerun |
| [20](https://github.com/sergey-gusev94/scip-dev/pull/20) | `integer-aggregate-row` | Unmeasured | polynomial_row_cuts_in_mixed_model | First corrected-baseline full run |
| [21](https://github.com/sergey-gusev94/scip-dev/pull/21) | `reflection-rescue` | ON | whole_model_polynomial_certificate | Corrected-baseline full rerun |
| [22](https://github.com/sergey-gusev94/scip-dev/pull/22) | `concave-cardinality` | Unmeasured | whole_model_polynomial_certificate | First corrected-baseline full run |

## Why the old subset-avoidance argument is insufficient

Fourteen methods validate an original whole-model polynomial or Laurent-polynomial grammar. Boolean-lowreach and count-frontier instead inspect current polynomial trees. Diagonal attainment accepts logarithms directly. Finite-log retains a logarithm in its new nonlinear equality. Integer-energy and integer-aggregate-row inspect individual polynomial rows while other logarithmic rows may remain. These distinctions matter for certificate proofs, but every full comparison also includes ordinary SCIP behavior on inputs the feature declines.

All 20 exact old feature heads contain the old native expression handlers, NL reader, nonlinear handler and dual-fix propagator. The added feature code does not repair those common paths. The native reader also synthesizes logarithms for variable-base/variable-exponent powers. Literal absence of LOG in the source file is therefore too weak an exposure test.

The old finite-log discussion needs a narrower statement. A positive exact argument box supports its admitted mathematical construction. It does not prove every computed activity enclosure has a positive lower endpoint, nor that every estimator reference is at least one. The native log estimator can replace a nonpositive LP reference with 0.1 without clamping to the child lower bound. Its retained LOG is still processed by ordinary native callbacks.

A corrected upstream reduction can change bounds, transformed states or fallback work before a feature captures its model. Copy callbacks and current-only capture add further limits to simple original-source arguments. The old-versus-fixed baseline comparison will identify observed row changes, but unchanged terminal fields alone do not establish whole-execution immunity.

## Required source and experiment steps

1. Preserve old source refs, exact heads, reviews, declarations, run data and decisions before rebasing. An administrative zero-step canceled aggregate job is not a measurement.
2. Finish independent whole review of the complete known-bug fix source, including the newly found power/domain cases, with meaningful local regressions.
3. Perform the old-to-fixed full 60-second baseline comparison and the new baseline fresh self-comparison under 24 workers and automatic placement. Keep old and new cache/noise identities distinct.
4. Rebase all 20 source branches and compare each isolated feature delta against its new baseline. Recheck relevant local regressions, exact enabled-option activations, the full OFF contract and structural declarations/censuses. Obtain the required two exact-head reviews, including GPT gpt-6.1-sol.
5. Run the 15 historical features again and the five previously unmeasured features for the first time against the corrected baseline. Use full/60/24/automatic/16000 and no `fresh_base` for feature decisions. Preserve new results as new events; retain earlier results and adverse evidence.
6. Rebind supplementary SCIP control contracts to the corrected self-comparison source and cache origin. Do not count repeated cached BASE rows as fresh observations. Keep Discopt source-baseline identity separate.

## Integration and existing fix PRs

The user forbids merging PRs. The reviewed fixed source can be published on a standalone branch and named by the annotated baseline tag, with main integration deferred and documented. Existing fix PRs 14 and 15 stay unmerged and retain their original review/provenance. Additional confirmed fixes need their own reviewed source/test and upstream-reporting evidence.

All 20 feature branches should be rebased even if a later proof permits a historical decision to remain. This makes future benchmarks use the requested correct core. With main unchanged, the PR diff can also include baseline-fix commits; each PR should identify its exact new baseline and provide a new-baseline-to-feature comparison for the isolated development.

This audit adds 15 feature comparisons relative to the former unmeasured queue. The mandatory source-baseline comparison and fresh self-comparison are two further protocol runs. The previously requested supplementary controls are separate. The coordinator owns the live remaining-job count.

## Evidence boundary

This was a read-only Git/source/metadata audit. It ran no solver, test, new benchmark, source edit, rebase, tag update, merge or remote operation. Two independent source subaudits cover all 20 features; their exact anchors and snapshots are linked from the JSON matrix. The separate instance-impact audit owns the exhaustive input classification and its closure assumptions. The two whole combined-fix reviewers own approval of the final repair.
