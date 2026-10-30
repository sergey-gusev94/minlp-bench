# Monotone reuse of corrected dual bounds after McCormick rebuilds

Status: supporting result with two completed independent mathematical reviews;
their containment, normalization, fixed-cache and cost clarifications are
applied below. See `../../reviews/ACCEPTED.md` for reviewed versions and limits.
The corrected-dual formula itself is already in the adaptive-OBBT manuscript
and is classical safe residual bounding. The candidate addition is a sharp
facet-improvement identity and a quantitative monotonicity contract for that
formula over nested McCormick boxes. This is not yet a major novelty claim.

## 1. Antecedents and question

Read `../../../paper-adaptive-obbt/sections/constraints.tex`, subsection
`sec:rebuilt-con`, especially Proposition `prop:corrected-dual-con`, its square
example and the interpretation after it. That proposition already permits
reusing multipliers with changing coefficients and correcting the residual
over a box. The scalar square example already gives LP-free repeated bounds.
Gleixner et al. (2017), local
`../../../literature/papers/gleixner2017-three-enhancements-for-optimization-based/fulltext.md`,
Section 2.1--2.3, already gives Lagrangian variable bounds, propagation and
dependency graphs. No novelty is claimed for those ingredients.

Question: for corresponding McCormick facets rebuilt on *nested* boxes, can
the residual correction make a cached bound worse? Can cheap, explicit gains
over frozen-row reuse be guaranteed without active-set or sensitivity premises?

## 2. Exact facet gains

Let the old intervals be `[l_i,u_i]`, `[l_j,u_j]`, and the new ones
`[L_i,U_i]`, `[L_j,U_j]`, contained in the old ones. Put
`d_i=L_i-l_i`, `e_i=u_i-U_i`, and similarly for `j`. Let `w` represent
`x_i*x_j`. Write each McCormick inequality in `a^T z <= b` form and
write its slack as `s=b-a^T z`. Match old and new rows by their corner labels.
For every `x` in the new box (no restriction on `w`),

```
s_old,LL - s_new,LL
 = d_i*(x_j-L_j) + d_j*(x_i-L_i) + d_i*d_j >= d_i*d_j;
s_old,UU - s_new,UU
 = e_i*(U_j-x_j) + e_j*(U_i-x_i) + e_i*e_j >= e_i*e_j;
s_old,LU - s_new,LU
 = d_i*(U_j-x_j) + e_j*(x_i-L_i) + d_i*e_j >= d_i*e_j;
s_old,UL - s_new,UL
 = e_i*(x_j-L_j) + d_j*(U_i-x_i) + e_i*d_j >= e_i*d_j.
```

Here LL and UU are the lower-estimator rows; LU uses the corner `(l_i,u_j)`
and UL uses `(u_i,l_j)`. The LU row, for example, is
`w-u_j*x_i-l_i*x_j <= -l_i*u_j`.

Each displayed constant is sharp for two distinct independent factors:
evaluate at the corresponding corner of the new rectangle and at its exact
product lift. That point satisfies all four new McCormick inequalities.

If `i=j`, both lower-estimator identities still hold, with exact gains
`d_i^2` and `e_i^2`. The two upper-estimator rows coincide with the secant.
Their sharp common gain is

```
g_secant = min{d_i*(u_i-l_i-d_i), e_i*(u_i-l_i-e_i)}.
```

Indeed the difference between old and new secant slacks is affine in `x`.
At the new lower and upper endpoints it equals the two displayed quantities,
so its minimum over the interval is their minimum. This also covers a
singleton new interval. It can exceed the generic two-factor bound `d_i*e_i`.

## 3. Quantitative monotonicity theorem

Let `Z(B)` be the explicit compact rectangular bounds on every variable used
to evaluate residuals. Consider rows `A(B)z <= b(B,U)` comprising fixed rows,
box rows, a fixed-affine-objective cutoff, and corresponding McCormick rows.
All product-factor bounds are among those of `Z(B)`. Assume nested boxes give
nested `Z`, all fixed rows keep their identity, and the cutoff only decreases.
Explicitly, `Z(B)` must contain the supplied relaxation, and each factor
projection of `Z(B)` must lie in its stated McCormick interval. A bound true
only on exact nonlinear graph points cannot replace a bound on the larger
relaxation. Corresponding rows use the canonical McCormick normalization of
Section 2 and fixed box/cutoff normals; bound-dependent row rescaling is not
covered without transforming multipliers. Every positively weighted local
row and auxiliary bound must remain valid on the declared continuation domain.
For any fixed vector `pi >= 0`, define the already-established corrected bound

```
G_pi(B,U) = pi^T b(B,U)
            + max_{z in Z(B)} (c-A(B)^T*pi)^T*z.
```

It is an upper bound for `max c^T z` over the supplied relaxation. Let
`gamma(B,B',U,U')` contain zero on fixed rows, the appropriate inward
displacement on each box row, `U-U'` on the cutoff row, and the facet gains
of Section 2 on McCormick rows. Then

```
G_pi(B',U') <= G_pi(B,U) - pi^T*gamma(B,B',U,U').       (1)
```

**Proof.** Define
`L_B(z)=c^T*z + pi^T*(b(B,U)-A(B)z)`.
The facet identities, box-row identities and cutoff identity give, pointwise
for `z in Z(B')`,
`L_B'(z) <= L_B(z)-pi^T*gamma`.
Taking the maximum first over `Z(B')`, then using `Z(B') subset Z(B)`, proves
(1). Expanding the separable rectangular maximum gives the formula for `G`.
The support bound follows by nonnegative aggregation of valid rows. QED.

If auxiliary columns are unchanged and balanced exactly by `pi`, the residual
on them is zero and their bounds can be omitted. This includes original-factor
quadratic McCormick lifts with `A(B0)^T*pi=c`. In that case only original
variable bounds are needed, as already explained in the prior manuscript.

The full-box version also admits products involving auxiliary variables,
provided valid nested bounds on those variables are explicitly available.
Neither variant requires optimality of `pi`, unchanged active sets, or strict
complementarity. All claims concern mathematical rows and exact arithmetic;
floating-point evaluations need outward bounds.

## 4. Comparison with frozen rows

At an extraction box `B0`, suppose `A(B0)^T*pi=c`. On a descendant `B`, define
`D_frozen(B,U)` by updating only box and cutoff right-hand sides of that
fixed old row family and aggregating with `pi`. This is the same-multiplier
frozen-row bound, not a newly optimized frozen LP. Then

```
G_pi(B,U) <= D_frozen(B,U)
             - sum_{r a McCormick row} pi_r*gamma_r(B0,B).
```

**Proof.** Use the old normals, updated box/cutoff slacks, and the original
dual identity to make their Lagrangian constant `D_frozen`. The McCormick
slack gains hold pointwise on the new box; take its maximum. QED.

Thus residual-corrected reuse cannot deteriorate relative to this frozen
bound under these specific nesting/row assumptions. This is more precise
than a generic warning that the residual grows with coefficient changes.
It says nothing for expansions, arbitrary changing cuts, unidentified row
replacements, or nonnested auxiliary bounds. Adding further valid rows can
be ignored by giving them zero multiplier; deleting a positively weighted
fixed row loses the certificate unless its validity is independently kept.

## 5. Practical interpretation and boundaries

A cached multiplier vector can be re-evaluated after bound changes using
only row arithmetic and a rectangular support calculation. Given current
valid bounds and row identities, direct evaluation costs
`O(|supp(pi)|+sum_{r in supp(pi)}nnz(a_r)+|J|)` arithmetic operations,
where `J=supp(c) union the supports of the weighted row normals`. This
includes constant work per weighted RHS row. Cache evaluation sums that work
over its entries and charges their comparisons. It is not an incremental-
update or bit-time bound: bound generation/validation, incidence construction,
cache acquisition/storage and rational arithmetic growth cost extra. A finite
minimum over a fixed valid cache is also monotone; arbitrary eviction or
multiplier replacement is a separate operation.
The explicit products identify guaranteed additional gains from two-sided
factor reductions. Aggregate residual cancellation can give larger gains;
the sum of individual facet gains is a floor, not an exact global prediction.

This supports inexpensive valid bound updates and event triggers. A fixed
point of this weaker cached update does **not** certify a fixed point of exact
OBBT. The theorem therefore cannot be used as an all-future exact-OBBT stopping
certificate. It gives no general contraction factor or solver-speed guarantee.

The theorem is an elementary structural corollary of the prior corrected-dual
formula. Its mathematics has passed paired scoped review, but practical
usefulness and substantial distinctness remain unestablished. It is not
counted separately from the shared monotonicity component M2 elsewhere.
