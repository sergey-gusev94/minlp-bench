# R11: an anytime certified version with actual non-square-root powers

22 October 2026. ALGORITHM / PROOF DESIGN ONLY; no implementation or tests. Intended to extend R9/R10 to h(z)=z^p with the ACTUAL stored exponent0<p<1, including binary64 six-tenths semantics. It must not replace that exponent by3/5.

Assume the common-box, fixed-total, signed-integer-power objective subclass already satisfies the analytic curvature-ratio conditions. R10 reduces the candidate family to O(n) one-level searches and O(n) one-sided two-level searches. The objective at rational trial points is exact rational arithmetic; the concave power budget is evaluated with directed MPFR enclosures.

## Do not equate ambiguous arithmetic with an absent candidate

For any monotone candidate budget function H(t), distinguish H_upper(t)<=B (proved feasible), H_lower(t)>B (proved infeasible), and an overlapping interval (unresolved). Refine precision or stop that search conservatively. Never discard a whole structural candidate because an equality is hard to decide.

For a decreasing-ratio two-level pattern, the objective G(a) decreases and budget F(a) increases. Maintain a largest proved feasible a_left when one is available, and a possible maximum a_right that is guaranteed not to lie below the true feasible endpoint. Then G(a_right) is a valid lower bound for the candidate optimum, even if a_right is itself infeasible; G(a_left) is an upper bound only when its full original budget was proved feasible. A pattern with no proved witness can still contribute a lower bound. The increasing-ratio orientation reverses the monotone search and objective endpoint roles.

For a one-level integer count search at fixed upper count s, R10 gives H(r) decreasing and objective F(r) increasing. A bracket on the smallest feasible integer count produces the opposite objective enclosure: the smallest still-possible count gives a lower bound; the smallest proved-feasible count gives an upper bound. An unresolved endpoint does not justify assuming that a feasible count exists, but it also does not justify deleting the pattern.

## Combine candidate bounds without losing global validity

A structural theorem guarantees that some global optimizer is in the candidate family. Give every possible candidate a valid lower bound, including unresolved and not-yet-refined candidates. The minimum of those lower bounds is a global lower bound. The least objective among proved feasible candidate points is a global upper bound; in a full general model these points must additionally satisfy every omitted constraint before they can be called primal solutions.

For the pure restricted class, if the global lower bound exceeds an extra objective-budget row C, infeasibility is proved. If a proved feasible point has objective<=C, feasibility is proved. If the interval straddles C, continue refinement or return unresolved. This permits useful safe deductions before exact root or equality decisions have completed.

To support a hard work limit, initialize each candidate with the objective minimum obtained by ignoring the concave budget on that candidate's box/resource interval. This is computed at its closest-to-balanced endpoint. For a one-level count pattern it is the smallest box-admissible count. These cheap bounds remain valid for every unprocessed candidate, so interruption cannot silently omit a better candidate from the global minimum. The global Jensen lower bound is also always valid and can strengthen the result.

## Important numerical safeguards

- Evaluate the ORIGINAL complete power sum, or use a jointly proved surrogate, rather than subtracting two unrelated outward intervals and assuming the difference is an increment lower bound.
- Preserve exact rational/binary64 input semantics before MPFR conversion.
- A rational perfect-power endpoint may permit an exact equality test. If not, an arbitrarily small but nonzero dyadic enclosure may still fail to decide equality; return a bounded unresolved result rather than loop indefinitely.
- Charge initialization, recognition, imports, interval refinement and witness verification to the same solve budget. A bounded optional computation can still cause slowdown; correctness of its interval does not establish runtime benefit.
- The oracle-operation count does not imply a polynomial bit-complexity bound. Small exponent denominators are not assumed; the binary64 representation of0.6 has a very large denominator.

This design is deliberately more conservative than an ordinary floating-point root solver. It produces certified intervals or a refusal, not a rounded root treated as an exact global certificate. The square-root R9 kernel and its measured pilot remain separate evidence; they do not validate this general-power algorithm.
