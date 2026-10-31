# Exact bounded integer quadratic optimization

This derivation applies to the committed native SCIP feature. It is re-derived for this implementation; earlier notes supply the idea only.

## Source scope

The source has one to ten declared integer or binary coordinates, each in a finite interval contained in [-10^6,10^6]. A single continuous free objective carrier is allowed. Every source constraint must be a scalar polynomial of degree at most two, represented by SCIP's linear or nonlinear constraint handlers. Source expressions use finite binary64 constants, variables, sums, products, and powers zero, one or two. SCIP exact-solving mode is refused because its separate rational source data are outside this binary64 capture contract. Unsupported operands are parsed and refused even inside a zero multiplier or zero power, so a hidden nonpolynomial domain is not silently removed. Active pricing, active Benders, active solution counting, domain holes, modifiable constraints and local constraints are refused. Unknown constraint handlers that can check or enforce feasibility without constraint objects are also refused. The recognized native rowless handlers are admitted only in the ordinary optimization scope; a counting goal cannot be preserved by selecting a single optimum. The free continuous carrier must not have an implied-integer type.

For maximization, multiply the objective by -1. In either case let s be this sign. If the objective is s(c_e e + sum c_i x_i + c_0), and the unique carrier row is oriented as a e + p(x) <= r, require k=-s c_e/a > 0. The carrier is free and appears nowhere else. At every x its minimizing value is e=(r-p(x))/a, and the reduced objective is

q(x)=k(p(x)-r)+s sum c_i x_i+s c_0.

Every other finite row side becomes a polynomial h_j(x)<=0. Integer endpoints are rounded inward by ceil and floor. Binary64 coefficients are converted to their exact dyadic rational values by frexp; decimal source tokens are not replaced with ideal decimal fractions.

## Positive definite quadratic and exact decomposition

Write q(x)=x^T A x+b^T x+c with A symmetric: a diagonal quadratic coefficient enters A_ii unchanged, while an off-diagonal monomial coefficient is divided by two between A_ij and A_ji. Compute A=L D L^T by rational Gaussian elimination, with unit lower triangular L. Every pivot must be strictly positive; otherwise refuse. Positive pivots prove A positive definite.

Solve A z=-b/2 using the same exact factors and let m=q(z). Completing the square gives

q(x)=m+(x-z)^T A(x-z)
    =m+sum_k D_k (x_k-z_k+sum_{i>k}L_ik(x_i-z_i))^2.

All equalities use rational arithmetic. The implementation additionally checks this energy identity at every enumerated leaf.

## Feasible seed and complete strict improvement search

Generate the adjacent integer cell of z, clipped to the source box, and inspect at most 2^10 candidates. Every seed is evaluated against every original h_j exactly. If no seed is feasible, refuse. The first feasible seed w supplies B=q(w), a valid feasible upper bound on the minimization objective.

Enumerate coordinates in descending index order. With a fixed suffix x_{k+1},...,x_{n-1}, let U be its accumulated nonnegative square energy, and let

lambda_k=z_k-sum_{i>k}L_ik(x_i-z_i).

For a candidate integer v at coordinate k, all completions satisfy

q(x) >= m+U+D_k(v-lambda_k)^2.

Therefore a branch with U+D_k(v-lambda_k)^2 >= B-m cannot strictly improve the incumbent. Candidate values are visited on the two sides of lambda_k in nondecreasing distance order, subject to the finite source box. Once a side fails that inequality, every more distant value on that side also fails. The incumbent bound only decreases, so any previous exclusion remains valid.

At a complete leaf, check all original rows and update the incumbent only for an exactly feasible strict improvement. If the search finishes, every source-box integer point with q(x)<B has either been visited or excluded by a valid lower bound. The retained feasible winner consequently minimizes the original source problem. Equal-objective alternatives need not be enumerated: preserving one optimum is sufficient for a strong dual reduction.

## Live source authority before fixing

A proof about the original source does not by itself authorize fixing transformed variables. Extra live constraints can exclude its winner, while deleted or weakened rows, widened boxes, changed types or a changed objective can invalidate its lower bound.

Before any fixing, map every original coordinate and the carrier to an active or fixed transformed variable. Reject unknown new active or fixed live variables and unsupported transformed rows. Integer coordinates must remain integer or binary, and the carrier must remain continuous. No transformed global or local domain hole is allowed. Every transformed box must be contained in its original box, and the full proposed point must satisfy the live global and local boxes exactly.

The live model must have no native cliques, implication records or variable-bound relations outside the captured scalar boxes and rows; these structures cause conservative refusal. Every live row must be active, enabled, checked, enforced and not deleted, so a disabled original row cannot masquerade as a retained constraint. The carrier remains genuinely continuous rather than implied integer.

Complete the carrier using the exact rational formula above. Every current transformed row must accept this full point exactly. In addition, every finite original row side, expressed as a canonical polynomial inequality, must still occur identically among the live inequalities. This conservative retention test refuses deleted, changed and weakened originals, even when the proposed point remains feasible. Together with box and type retention, it proves that the current feasible set is contained in the original region for which the lower bound was established. Refusing unknown rowless handlers and unrepresented native domain relations also ensures that this explicit-row witness is not silently excluded by another feasibility oracle. A numerical SCIPcheckSol call on a rounded carrier would not prove exact attainment for arbitrary hidden carrier semantics, so the implementation preserves conservative scope refusal instead.

On every unfixed coordinate, the live objective coefficient must equal one common positive scaling of the signed original objective coefficient. Objective offsets and fixed-coordinate terms are constants and do not affect ordering. The sign is checked through the carrier coefficient. Thus the original winner is feasible in the current model and attains a lower bound valid for every current feasible point, for the same objective ordering.

Only then, with SCIP strong dual reductions allowed (which also excludes reoptimization), fix the integer coordinates to that winner. The carrier remains free for SCIP to handle. No rational objective is rounded into a native global bound, and the proof does not require the carrier value to be representable as a binary64 number. Fixing an exactly representable integer witness preserves at least one current optimum.

## Refusal and work limits

The implementation caps the polynomial map at 78 terms, expression recursion at 64, rational numerator and denominator bit lengths below 4097, counted rational work at 200000 operations, and sphere nodes at 16384. It checks SCIP's stop condition every 256 counted operations. It accepts at most 24 original constraints and 24 live constraints. A resource or scope refusal occurs before any fixing; the ordinary solver then proceeds unchanged. No incomplete frontier bound or partial fixing is published.

Header-only Boost.Multiprecision supplies exact rational arithmetic when available (the benchmark uses Boost 1.92.0). Builds without Boost retain the ordinary solver and default-off parameter. An explicit enable request restores the parameter to false and returns SCIP_INVALIDCALL with an explanatory error.

The supported finite scope and these conservative guards establish correctness, not broad solver speed. Only the protocol's server decision run supports timing and solved-count conclusions.
