# Native Potts chapter review

The independent sub-agent `remaining_must` reviewed `chapter-draft.tex` against the native implementation. It found no new mathematical blocker in carrier orientation, exact gauge equivalence (including the two-label case), min-sum induction, canonical orbit coverage, factor projection or reverse traceback. It found that arithmetic/resource claims and absence of timing claims match the implementation.

The requested prose fixes have been applied: vanishing products are restricted to feasible one-hot assignments; separator labels use y rather than Boolean-indicator b; canonical dispatch refers to each initial normalized unary row; native/original enforced authority is explicit; and the cooperative deadline starts after current-variable/metadata preflight, before original ownership and syntax checks. The subsequent row-authority and transformed-only inactive-owner corrections change admission only, with no mathematical kernel delta.

A separate wrapper outside the shared report includes the existing Discopt Potts chapter and this chapter under the shared report preamble. Two pdflatex passes succeed with no overfull, underfull, undefined-reference or other warnings. `chapter-check/check.pdf` has ten combined pages; rendered proof and table pages were inspected. This does not mutate the shared report and does not substitute for final code reviews.
