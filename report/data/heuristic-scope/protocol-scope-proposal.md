# Proposed protocol scope and archival changes

This is an external proposal for the report editor. It does not edit the protocol, report, ledger or pull requests.

## Protocol insertion

Insert after the opening description of the development protocol, before “Where things live”:

> The main report covers mathematical developments intended to make the solvers faster: proved optima or bounds, valid inequalities, optimum-preserving reductions, exact reformulations, and solver algorithm improvements with a justified correctness argument. State each method's assumptions and solver-specific numerical contract. Do not present uncertain theory as an established result.
>
> Incumbent-only heuristic search and repair are outside this scope. Preserve any existing work and measurements in a separate archival document; they do not count as active developments in the main report.
>
> Classify a method by the authority for its published conclusion, rather than its callback or function name. An untrusted proposal is acceptable only when a complete independent check establishes the claimed mathematical consequence under the stated numerical contract. Failure or interrupted work must leave the ordinary solver valid and must not publish an unsupported consequence. Such a proposal does not itself supply proof authority.

Add at the end of the report section, before “Run data”:

> When work is removed from scope, preserve its source, measurements and decision history in the separate archival document, with links from the scope record and ledger. Keep earlier ledger events unchanged and append the scope decision. A pull request closed as not planned because its method is outside scope is recorded as `not-merged`, with the scope reason stated explicitly. This does not withdraw a sound derivation or reinterpret an earlier performance decision.

The existing review, measurement, numerical reporting and decision rules remain unchanged. These additions introduce no approval step.

## Archival plan

1. Create a separate source entry point and compiled PDF for archived heuristic work, for example `report/heuristics/main.tex` and `report/heuristics/main.pdf`. Use a short standalone introduction explaining that this preserves completed work outside the current campaign scope. Reuse the existing LaTeX packages and build process.
2. Preserve the functional-repair theory, implementation description, local qualification, measured results, adverse outcomes, source and PR identities, and full provenance in that document. Keep the existing run data and immutable evidence at their current paths. Moving the exposition must not change the recorded observations or imply that the valid uniqueness argument failed.
3. Remove functional repair from the main report's topic includes, active topic map, source-coverage tables and recommendation counts. Retain a concise scope entry linking to the archival document. The main report should contain neither its method chapter nor its detailed heuristic results.
4. Retain the canonical ledger's historical functional-repair `off` event. Append a `not-merged` event for the same measured source and runs, with a note such as “Outside the revised mathematical-development scope: incumbent-only primal repair; PR closed as not planned. Earlier OFF performance decision retained in the heuristic archive.” Point the new chapter reference to the archival source. Keep historical order and non-path fields unchanged; document any chapter-path migration.
5. Link the archive from the report README and scope record. State the distinction between the active main-report counts and archival history. The archive is a record, not an active feature queue or a recommendation to enable the method.
6. Close Discopt PR9 as not planned under the user's revised scope. The closure text should identify incumbent-only primal repair as the reason and link to the retained archival record. Do not label the mathematics invalid, mark the feature withdrawn, erase its OFF decision, or merge the PR.
7. Rebuild both PDFs. Check that the main report has 42 active implementations across 23 mathematical topics, that no functional-repair exposition or result table remains in its include graph, and that every archived theory/result/provenance/data link resolves. Verify the historical ledger prefix and the single appended scope event. Refresh affected source maps and evidence hashes with the exact presentation and scope changes recorded.

## Classification caveats to retain

- Functional repair's conditional uniqueness lemma is sound. Its new published behavior supplies only numerically checked primal proposals, so exclusion follows the no-heuristics scope rather than a mathematical defect.
- The matching-certificate method contains an incomplete attainer search. Its accepted result still has a proved universal bound and an independently checked original feasible point attaining that bound. Keep this limit explicit; failure supplies no infeasibility or absence-of-witness claim.
- Exact methods hosted in a SCIP heuristic callback remain mathematical certificate methods when their published consequences satisfy the stated contract. Native floating-point acceptance must not be described as a stronger exact-real or bitwise-replay guarantee.
- HiGHS reuse, unused LP prework removal and separable refusal have justified solver algorithm or work-preservation arguments. Retaining them does not claim novelty against all prior literature.
