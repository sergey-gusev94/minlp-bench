# Binary alias and strong-bond audit

This audit reads the R237–R239 source notes as ideas. It does not certify a new implementation or repeat historical timing claims.

## Exact affine-row theorem

After substituting fixed values, write an original equality as

`c + a_z z + sum_i a_i x_i = 0`,

where `z` is binary, every participating `x_i` is binary, every listed coefficient is nonzero, and all arithmetic is exact. Set

`L = sum_i min(0,a_i)`, `U = sum_i max(0,a_i)`, `T_0=-c`, `T_1=-c-a_z`.

Every feasible point has `sum_i a_i x_i=T_z` in `[L,U]`. Thus a selector value with target outside that interval is impossible. If exactly one target remains, the selector can be fixed to it. Interval membership alone never proves that a target is attained by binary coordinates.

When `L<U` and `{T_0,T_1}={L,U}`, each remaining coordinate is determined by `z`. At target `L`, a positive coefficient requires `x_i=0` and a negative coefficient requires `x_i=1`; at target `U`, these endpoints reverse. A sum reaches its lower endpoint only if every summand does, since every summand minus its minimum is nonnegative and their sum is zero. The upper endpoint case is the same after negation. Consequently each `x_i` equals either `z` or `1-z` at every original feasible point.

The selective magnitude test `abs(a_z)=sum_i abs(a_i)` is necessary for this two-endpoint case but is insufficient without constant alignment. With at least three nonzero row coefficients, at most one coefficient can be at least half the sum of coefficient magnitudes. Two-term rows need their own direct classification.

Counterexamples that must remain tests:

- `z=u+v` has feasible `(z,u,v)=(1,1,0)` and implies no consensus.
- `2z>=u+v` has feasible `(1,0,0)`; equality cannot be replaced by inequality.
- `2z-u-v=epsilon` for nonzero exact epsilon does not meet the endpoint theorem, regardless of a solver feasibility tolerance.
- A target inside `[L,U]` can remain unattainable, for example `2x+2y=1`.
- Fixed and zero-coefficient coordinates must be handled exactly; zero coefficients convey no endpoint information.

Native SCIP aggregation can apply the proved equality/complementarity while preserving all original constraints. Exact aliases alone do not justify dropping unrelated rows or folding quadratic terms in a continuous relaxation and claiming bound dominance.

## Strict objective domination

For a binary quadratic objective

`F(x)=c+sum_i a_i x_i+sum_{i<j} q_ij x_i x_j`,

let `s_i=2x_i-1`. Then

`4F = K+sum_i H_i s_i+sum_{i<j} J_ij s_i s_j`,

with `H_i=2a_i+sum_{j!=i}q_ij`, `J_ij=q_ij`, and `K=4c+2sum_i a_i+sum_{i<j}q_ij`.

For minimization, fixing the other spins makes the coefficient of `s_i` equal to `H_i+sum_j J_ij s_j`. If `abs(H_i)>sum_j abs(J_ij)`, its sign equals `sign(H_i)` for every other assignment, so every optimum has `s_i=-sign(H_i)`.

Similarly, if `abs(J_ij)>abs(H_i)+sum_{k!=i,j}abs(J_ik)`, every optimum has `s_i=-sign(J_ij)*s_j`. Flipping only `s_i` establishes the strict improvement when this relation fails. Strictness is necessary if the intended claim preserves every optimum rather than selecting at least one optimum.

These objective rules require that the flip preserves feasibility. They apply directly to an unconstrained binary box. They do not apply to arbitrary side-constrained quadratic programs. A nonlinear objective carrier also needs care: `z=F(x)` together with finite bounds on `z` adds side constraints and can invalidate the unconstrained argument. A conservative recognizer should require a genuinely free carrier, or prove its finite bounds inactive for every binary assignment with exact activity bounds. Maximization requires negating the objective before applying the rules.

After a proved fix or relation, exact substitution combines all resulting fields/edges; any repeated domination test must use the substituted objective. Original-point reconstruction and objective checks remain required. Numerical coefficient cancellation must not be treated as exact cancellation.

## Polynomial and domain scope

The selected R239 wrapper restricts the entire owned model to supported polynomial syntax of degree at most three. This is a prudent guard for new native aggregation because the archive records an unresolved raw logarithmic objective/bound failure. A whole-expression grammar check must inspect every child, including subexpressions under zero multipliers or exponent zero: an expression such as `0*log(x)` can still retain an eager source domain. Unsupported constraint handlers and nonlinear operators should refuse without model mutation.

## Network covers are a separate feature

R226–R236's finite network energy covers use a different theorem. For integer edges in a simple bipartite balance graph, let an integer center satisfy the balances and box, and suppose a positive diagonal resource has residual energy `sum_e w_e (x_e-c_e)^2<=B`. If `B<min(E6,2E4)` where `E4,E6` are sums of the four/six smallest distinct edge weights, conformal integer cycle decomposition leaves only the center or a single signed unit four-cycle. Exact rectangle objective updates enumerate this necessary cover; a minimizing candidate must pass all original rows to attest the original optimum, or the whole cover must be searched. This requires energy/resource recognition and candidate enumeration and should not be bundled with affine alias aggregation.

## Source notes read

Paths are relative to `solver_improvements/oct25/MINLP-implementation-r243/compiled-source-r243`:

- `theory/release237-status.md`, `release238-status.md`, `release239-status.md`.
- `theory/theory_extremal_alias3983.md`.
- `theory/theory_dominant_selector4001.md`.
- `theory/theory_unique_quotient4027.md`.
- `theory/theory_alias_quotient3987.md`.
- `theory/theory_relaxation_preserving_alias4033.md`.
- `theory/theory_quadratic_transport3526.md`.

The equality and domination arguments above were independently reconstructed. They support implementation choices, not a solve-speed claim. Reported constructed gains in the archive are not current-protocol measurements; R237's narrow official screen admitted zero of 954 imported models.
