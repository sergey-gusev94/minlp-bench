# R12: budget-specific pattern skipping with oracle-work dominance

22 October 2026. PROOF / DESIGN ONLY; implementation and tests pending. This concerns the exact decision interface 'is there a point of objective at most C?' within the already justified candidate family. It is not a universal solver wall-time theorem.

## Safe irrelevance test

Each structural candidate has a certified lower objective bound L_j. If L_j>C, that candidate cannot produce a feasible point for the full class containing the extra objective-budget row. It need not be refined further for that decision. Keep its lower bound in the global bound structure; do not pretend the original resource/concave-budget candidate itself is infeasible.

The same rule applies during a monotone root/count search: once its lower bound rises above C, stop refining that candidate and move to the next one. If the minimum lower bound over ALL candidates exceeds C, the budgeted class is infeasible. If any verified witness has objective<=C, the class is feasible. Otherwise the result remains unresolved.

## A narrowly scoped work-dominance statement

Compare two deterministic certificate-targeted algorithms with identical candidate order, arithmetic, precision-refinement rules and per-candidate stopping tolerances. The original algorithm does not use incumbent values above C to change other candidate searches. The revised algorithm adds only the lower-bound>C skips above.

For every skipped portion, the original algorithm could not have produced a witness with objective<=C there, since a valid lower bound already excludes it. Raising that lower bound further cannot change the Boolean global test 'are all lower bounds>C?' because its own contribution was already above C. Searches of the remaining candidates therefore follow the same sequence until one of the two required decisions is reached.

With no external work/time interruption, any feasible/infeasible budget decision reached by the original is also reached by the revised algorithm, using no more budget-function comparisons and no more distinct interval evaluations. The latter follows because the revised requests are a subset of the original deterministic requests; cache omissions cannot create a new argument/precision request that was absent from the original run. With a fixed comparison-count allowance, saved work can be spent on relevant candidates. Real elapsed-time nonregression still does not follow automatically: the added scalar checks and machine effects must be measured.

## What this does NOT preserve

A skipped candidate might have improved an unconstrained objective upper bound while still exceeding C. That value is useless as a feasible point for the budgeted class, but it may be useful to a caller optimizing the original problem without that row. Therefore do not advertise this decision-specific skip as dominance of the complete global-minimum interval returned for an unrelated optimization task.

Similarly, excluding all budget-relevant candidates is not proof that the original resource/concave-budget problem is infeasible. It proves that its minimum exceeds C. The API must keep these conclusions distinct; existing tests already require that distinction for certificate-targeted stopping.

Implementation should retain the candidate's certified lower bound in the heap, skip only optional refinement, and keep unresolved numerical comparisons conservative. No tolerance may be used to change the strict test L_j>C into an unproved exclusion.
