# IM09 scoped preparation: bounded minimum-count certificate

Reviewer scope: the proposed new bounded affine-norm theorem, its exact arithmetic and affected attainment contracts. This is preparation, not a final packet approval. No mutable solver checkout, archived program, native solver or whole-report review was used. The frozen IM09 task was read completely. This reviewer wrote only this file.

## Finding

The proposed first-neighbor test is sound and sharp for minimum-count optimality, under the stated complete full-cycle identities. It gives a useful bounded improvement over the older all-budget negative-slope test. No mathematical objection remains in the claims below. The complete-source admission and actual native payoff remain separate gates.

Let the reachable counts be exactly `r,r+2,...,kmax`, and let

`F(k,beta)=a+b*k-sqrt((beta-g*k)*(alpha+sigma*k))`,

with `g>0` and all reachable `alpha+sigma*k>=0`. At a fixed budget, the feasible counts form an initial segment. On the continuous interval joining these feasible counts, both factors of the radical are nonnegative. In the positive interior, writing the radical as `R(k)`, direct differentiation gives

`R''(k)=-(sigma*beta+g*alpha)^2/(4*R(k)^3)<=0`.

Continuity extends concavity to zero-radicand endpoints. If the radical vanishes identically, it is already concave. Thus `F` is convex in the count, and its consecutive divided differences are nondecreasing. If there is a feasible count after `r`, then `r` is a minimum if and only if `F(r+2,beta)>=F(r,beta)`. If none is feasible, `r` is the only count to compare. This result relies on the complete parity progression, not an arbitrary count subset or an arbitrary per-count center objective.

## Uniform bounded predicate

Put `j=r+2`. For `B<g*r`, the whole query interval is energy-infeasible. For `g*r<=B<g*j`, only count `r` can occur, so no slope predicate is needed. Otherwise let

`D(beta)=F(j,beta)-F(r,beta)`.

For positive norms and interior budgets,

`sign(D'(beta))=sign(-(j-r)*(sigma*beta+g*alpha))`.

Consequently, the minimum of `D` on `[g*j,B]` occurs at

- `beta*=min(B,-g*alpha/sigma)` when `sigma<0`;
- `beta*=B` when `sigma>=0`.

Nonnegative `N_j` ensures `-g*alpha/sigma>=g*j` for negative `sigma`, so the first case is inside the interval or to its right. For positive `sigma`, nonnegative `N_r` gives `-g*alpha/sigma<=g*r`, so `D` is nonincreasing throughout the comparison interval. For zero `sigma`, the same conclusion follows directly; when both norms vanish, `D` is constant.

The bounded uniform certificate is exactly `D(beta*)>=0`. Together with count convexity it is necessary and sufficient for count `r` to minimize at every feasible budget at most `B`. It does not construct the general envelope when this predicate fails. A query-only predicate at the actual budget can still succeed after the uniform certificate fails.

For negative `sigma`, zero `N_j` puts the common turn exactly at `g*j`; then `D` is increasing on its domain and the minimum is attained at activation. Zero `N_r` with positive `sigma` makes `D` decreasing. Zero norms therefore require direct formulas or continuity, not division by zero.

For at least two reachable counts, the older all-budget negative-slope predicate is recovered by evaluating at the common turn:

`b>=-sqrt(-g*sigma)`.

It is equivalent to `b>=0 or (b<0 and b*b<=-g*sigma)`. An unconditional squared comparison is wrong. For `sigma=0`, the all-budget predicate is `b>=0`; for `sigma>0`, no finite slope can keep the smallest count optimal for all unbounded budgets, since the larger norm eventually wins at order `sqrt(beta)`.

## Exact comparison

For nonnegative rational `X,Y`, decide

`d+sqrt(X)-sqrt(Y)>=0`

without a floating root. Set `t=-d`.

- If `t=0`, test `X>=Y`.
- If `t>0`, put `z=X-Y-t*t` and test both `z>=0` and `z*z>=4*t*t*Y`.
- If `t<0`, put `u=-t`, `z=Y-X-u*u`, and test `z<=0 or z*z<=4*u*u*X`.

The signs before squaring are part of the predicate. Equality is included. In the first-neighbor test use `d=2*b`, `X=(beta-g*r)*N_r`, `Y=(beta-g*j)*N_j`.

## Source and attainment contracts

A signed simple connected cycle of length `n>=3` has edge preferences `s_e` and violations `v_e=b_i xor b_j xor s_e`. The parity of their sum is `r=xor_e s_e`. Every violation vector of that parity is realizable, and every such vector determines exactly two binary assignments by choosing the first bit and propagating. Therefore count `k` has exactly `2*binomial(n,k)` binary branches. The minimum count has two branches when `r=0`, and `2*n` branches when `r=1`.

Exact Schur completion of positive diagonal active energy coefficients yields center `z_t=-a_t(b)/(2*d_t)` and support norm `N(b)=sum(c_t(b)^2/d_t)`. For excess energy `T=beta-g*k>=0`, the minimum is `H(b)-sqrt(T*N(b))`. If `T>0` and `N>0`, the active minimizer is `y_t=z_t-sqrt(T/N)*c_t/d_t`. At `T=0` use the center; at `N=0` the objective is constant throughout the feasible fiber and the center suffices. No division by zero is valid.

For a constant PSD energy matrix, an exact rational congruence/rank decomposition can reduce to this active diagonal form only if the energy and objective linear terms vanish on its nullspace. Null coordinates are then free and inert. If the energy nullspace coefficient vanishes but the objective coefficient does not, the feasible fiber is unbounded in objective at that binary branch. If the energy nullspace coefficient is nonzero, this ellipsoid reduction must refuse; such a halfspace direction can have other finite or unbounded behavior, so it is incorrect to declare every such case unbounded. Zero rank with all those coefficients zero reduces to a pure count objective and energy test. An indefinite matrix is outside this theorem.

Each optimal count can have multiple binary branches; positive-definite positive-radius support has one active continuous minimizer per branch, while nullspace directions remain arbitrary. At zero norm there may be a continuum of optimal continuous points. The value-only smaller-count convention preserves the optimum value and one witness, not all solutions. At the negative-slope threshold and the common turn, every reachable count ties, including its branch multiplicity.

Extra original rows or fixings invalidate equality-to-original-optimum and may invalidate the selected witness. They do not invalidate a lower bound if an explicit source-bound relaxation map drops those restrictions and preserves the objective. That relaxation-only pruning route needs no native primal attainment consumer. Its status and bound direction must be explicit; a failed witness check never licenses discarding alternative counts. Exact-source attainment requires every original row, bound, equality, objective and coordinate map to be accounted for.

## Independent bounded arithmetic check

A new stdin-only stdlib `Fraction` program checked the fixed-budget equivalence with the sign-aware comparator above for `n=3..6`, both cycle parities, `sigma` in `{-2,-1,0,1,2}`, integer `alpha=-4..14` filtered for full reachable-count nonnegative norms, slopes `{-3,-9/8,-1,0,2}`, and half-integer budgets from zero through sixteen. It also checked every successful uniform certificate on quarter-integer budgets and at its exact critical budget, for upper budgets `3,4,7,10`.

Retained stdout:

```text
PASS fixed-budget exact cases: 82500
PASS uniform certificates and critical-witness checks: 10320
Methods: rational sign/squaring only; no float radical comparisons; no imports outside stdlib.
```

The grid check is supplementary finite evidence; it does not replace the continuum proof. No runtime or native speed evidence follows. No execution or reasoning failure occurred in this preparation. The proof was considered first on positive interiors, then extended separately to zero-radicand endpoints; the endpoint formulas above are the retained completion of that initial restriction.

## Dispositions for the author

Implement the first-neighbor fixed-query and bounded-uniform predicates in the new small checker if the packet claims this improvement. Keep the generalized two-phase algebraic envelope deferred: the first-neighbor result is enough for a useful cheap minimum-count certificate and does not require algebraic breakpoint ordering. State whether the checker implements PSD rank conversion or only the diagonal/inert-zero-rank cases; the general congruence theorem does not establish a tested extraction adapter. Bind `B`, source budget offset and the full objective sense to any detached bounded certificate.
