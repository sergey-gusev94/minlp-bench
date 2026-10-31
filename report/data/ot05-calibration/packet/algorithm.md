# Narrow lower-only verifier contract

This is pseudocode, not production code or an implemented solver API. All formulas, proofs and refusal branches are in report.tex.

1. Read and completely match the original source, all rows/terms/bounds/objective and sections. Bind source hash and stage index map. Select the actual native coefficient model only with its independently proved source/import/objective map; otherwise return the exact-decimal theory disposition, not a native floor.
2. Charge acquisition. Try the elementary source floor and a cheaper affine schedule before quadratic machinery. A supplied candidate may propose finite dyadic costates and curvature schedules. No candidate or synthesis success is guaranteed.
3. Derive feasible velocity boxes from original rows/bounds; optionally tighten with exact outward forward/backward passes. Refuse invalid/missing/empty boxes, unsupported inverse branches or cutoff-only support.
4. Bound initial term by scalar quadratic minimization. For each internal stage expand the residual exactly. Complete the square only for A>0. Admit A=0 only when the y slope is identically zero on the entire admitted product after singleton substitution. Refuse negative curvature or other zero branches.
5. Eliminate u: endpoint polynomials, plus an interior polynomial only if K>0. Omit interior only with a certified empty feasible set. A rational containing interval is safe lower-only; default V is allowed. No attainer claim follows from that relaxation.
6. Remove degree drops and duplicate endpoints. Apply sufficient derivative/curvature screens. Otherwise use complete square-free critical-root isolation with exact Sturm counts, endpoint/rational-root extraction, and certified value brackets. On a finite resource budget failure return unknown. Do not infer infeasible.
7. Pay terminal y cost and fixed v_N=0 exactly once, including nonzero q_N c_N²/2. Downward-grid round all N+1 lower estimates and sum integers.
8. Retain source/domain/schedule/map/objective/precision support. Convert objective units exactly under a proved positive scale and offset; export downward to a finite nonsentinel float with exact comparison. Refuse unsupported transformation, maximization route, overflow, flush-to-zero ambiguity or sentinel.
9. Publish lower-only unless an independently validated native incumbent for the same stored model exists. This packet publishes no native bound and authorizes no implementation.

Only a subset theorem justifies reusing source-global support under tighter bounds/additional constraints. A node-specific floor is never promoted globally. Changed dynamics/objectives/maps require fresh qualification and recomputation; a schedule may be reused only as a proposal.
