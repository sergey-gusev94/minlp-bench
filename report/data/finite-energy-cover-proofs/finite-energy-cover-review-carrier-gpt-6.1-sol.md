# Independent mathematical review: free carrier endpoint

Reviewer: GPT gpt-6.1-sol, `/root/sol_protocol_review`, independent of the note's author and of the proposed formula. I did not write or edit the note before this review.

Reviewed note: `/home/sgusev/work/minlp-campaign/finite-energy-cover/carrier-endpoint-proof.txt`.
Exact SHA-256: `da59e65046ddc0f48c92f96231d8d4fb5000638f45005ea7d3f4d7386362f442`, independently verified.
Date: 2026-10-27.

Verdict: **approved as a mathematical theorem and conditional composition argument**. No blocking mathematical finding. This is not an implementation, source-authority, code, or server-run approval.

For fixed admissible `x`, the change of variable `z=a*tau+r(x)` is a bijection because the carrier is genuinely free and `a` is a nonzero fixed coefficient. The row fiber is exactly `[L,U]`. The effective minimized objective is

`(s*k/a)*z + s*(g(x)-(k/a)*r(x))`.

Its nonzero slope proves the endpoint rule for every sign of `a` and `k` and both senses: select finite `L` for positive slope and finite `U` for negative slope. Negative `a` requires no separate inequality reversal after this substitution. The selected endpoint is feasible because `L<=U`, and its inverse gives the stated carrier and the complete reduced objective, including all of `g(x)` and nonzero row sides.

Every original feasible point has effective objective at least the endpoint value at its same `x`. Conversely, every reduced feasible `x` lifts to that endpoint without changing any other constraint, because there are no other carrier occurrences or side semantics. These two directions prove equality of infima and preserve attainment. A nonendpoint carrier has strictly worse effective objective at that same `x`, so all original optima bind the selected endpoint. This proves a unique optimizing carrier for each fixed `x`; it does not assert a unique feasible carrier for an inequality or a unique independent vector `x` without a separate theorem.

Equality is the finite singleton interval and works for all signs and senses. If the improving endpoint is absent, there is an improving ray on each nonempty fiber. Declining without a feasible `x` is correct; it avoids incorrectly declaring an infeasible whole model unbounded. Inconsistent sides, finite carrier bounds, zero coefficients, extra carrier occurrences, nonlinear carrier dependence, and unproved source domains are correctly outside the stated contract.

The normalized Discopt signs are correct: a `<=0` row has only a finite upper endpoint and needs `s*k/a<0`; a `>=0` row needs `s*k/a>0`. Both give `tau=-r/a` and reduced raw objective `g-(k/a)*r`. Two separately represented carrier rows require separate recognition; the theorem does not silently combine them.

Finite-cover composition is valid under the conditions stated in the note. The cover must contain every feasible independent `x`, and the complete reduced objective must be used in its original sense or equivalent effective minimization sense. Any necessary cover may contain infeasible points, so an unfiltered cover minimizer alone is insufficient. Publication needs a completed global bound/exclusion argument and an attaining lifted point satisfying every original bound, type, row, objective, and domain condition. A forced independent point plus an inequality carrier establishes a unique optimal carrier, not a singleton original feasible set. Exact round trips and unchanged resource limits are appropriate implementation refusal conditions; the theorem gives no authority to partial work or a merely numerical candidate.

Independent exact-rational corroboration checked 480 admitted endpoint cases and 320 missing-endpoint cases, covering four signed rational values each for `a` and `k`, both senses, finite bands, equalities, both one-sided orientations, and absent endpoints. The examples retain nonconstant quadratic `r(x)` and nonconstant full `g(x)`. All 2,720 exact fiber comparisons verify feasibility, objective equality, strict uniqueness away from the selected endpoint, or the stated improving ray. These checks support the independently derived proof; they do not replace its assumptions or approve future code.
