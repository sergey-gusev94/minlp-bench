# Exact scalar closure of cached McCormick dual updates

Status: SC1/SC2 and the complete scalar-cache extension have two terminal
independent full r2 mathematical reviews, reconciled in
[ACCEPTED.md](../../reviews/ACCEPTED.md). This is restricted supporting
mathematics. Stronger cheap inference can dominate the cache closure on
the examples, and severe usefulness/novelty objections remain unresolved.
Residual correction, multiplier reuse, nonlinear range reduction and scalar
fixed-point principles are antecedents, not contributions of this note.

## 1. Prior work and the precise remaining question

`../../../paper-adaptive-obbt/sections/constraints.tex`, Proposition
`prop:corrected-dual-con`, already gives the cached corrected bound and a
scalar square example whose arithmetic iterates converge to the exact OBBT
limit. Gleixner et al. (2017), local fulltext under
`../../../literature/papers/gleixner2017-three-enhancements-for-optimization-based/`,
Section 2, already gives Lagrangian bound propagation. Caprara--Locatelli
(2010), local `caprara2010-global-optimization-problems-and-domain/`,
Sections 4--5, Assumptions 2--4 and Theorem 1, gives conditional equivalence
of direct nonlinear removal and iterated standard reduction. Caprara--
Locatelli--Monaci (2016), local
`caprara2016-theoretical-and-computational-results-about/fulltext.md`,
Section 2 and Section 4.3, restates the framework and its parametric-LP
implementation. The old manuscript also discusses
certified acceleration and fixed-point existence. None of those general
principles is claimed new here.

Question: can all repeated uses of one or more cached, rebuilt-McCormick
dual vectors on one endpoint be replaced by a finite scalar calculation,
without new LPs or active-set assumptions?

## 2. Model and cached bound

Fix a target original variable `x_i`, its lower endpoint `l_i`, and every
other original-variable endpoint. Only its upper endpoint `t` varies over
`[l_i,u_i^0]`; write the resulting original box as `B(t)`. The relaxation
has fixed rational affine rows, fixed cutoff `U`, original-variable box rows, and standard
McCormick rows for quadratic products of original variables, squares allowed.
Any rebuilt auxiliary-bound row has zero cached weight. Fixed auxiliary-bound
rows may be included among the fixed rational affine rows. The intervals and
cutoff are finite rational data, and the cache has `K>=1` records.
All corresponding rows keep the same labels as `t` changes. Extra valid rows
may be ignored; none of the positively weighted fixed rows may lose validity.
The original feasible sublevel set is preserved by the relaxation on every
`B(t)`.

For the support objective `c=e_i`, let `pi^1,...,pi^K >= 0` be rational
cached row multipliers. Require exact balance of auxiliary columns:

```
(A(t)^T*pi^k)_aux = 0 = c_aux, for every t and k.
```

For original-factor McCormick rows those columns are constant, so one rational
check per vector suffices. The vectors need not be optimal or have zero
residual in original columns. Set `r^k(t)=c_x-A_x(t)^T*pi^k`. Define

```
G_k(t) = (pi^k)^T*b(t,U)
          + sum_j max{r_j^k(t)*l_j, r_j^k(t)*u_j(t)},
G(t) = min_k G_k(t),
H(t) = min{t,G(t)}.
```

Here `u_i(t)=t`; every other `u_j(t)` is fixed. These are the established
residual-corrected dual bounds, specialized to this one-coordinate family.
The auxiliary balance avoids any need for bounds on auxiliary variables.

By nonnegative row aggregation, every `z in R_U(B(t))` satisfies
`x_i <= G_k(t)` for every `k`. By the pointwise McCormick facet identities
in `../facet-migration/main.md`, every `G_k` is continuous and nondecreasing
on `[l_i,u_i^0]`. To make this argument self-contained: on nested boxes,
old-minus-new slacks for the four target--partner McCormick rows, when
the target upper endpoint decreases from T to t, are respectively
`0`, `(T-t)*(u_j-x_j)`, `(T-t)*(x_j-l_j)`, and `0`, after matching
corner labels. All are nonnegative on the smaller box. For a target square,
the lower-end tangent is unchanged, the upper-end tangent has difference
`(T-t)*(T+t-2*x_i)`, and the secant has difference `(T-t)*(x_i-l_i)`;
these too are nonnegative. The original-variable box rows have the same
property. Hence its multiplier-weighted Lagrangian is pointwise no larger.
Its maximum over the smaller original box is no larger either. That maximum
is `G_k`, since auxiliary coefficients cancel. Continuity follows directly
from its finite sum-of-maxima formula. Finite minima preserve both properties.

## 3. Exact closure theorem

Define

```
S = {t in [l_i,u_i^0] : t <= G_k(t) for every k}.          (SC1)
```

**Theorem SC1 (safe endpoint and exact arithmetic-propagation closure).**

1. If `S` is empty, the original feasible sublevel set in `B(u_i^0)` is
   empty. This is not necessarily an infeasibility proof for its relaxation.
2. Otherwise put `t*=max S`. Every original feasible sublevel point in the
   initial box satisfies `x_i <= t*`.
3. Starting at `t_0=u_i^0`, the repeated cached update
   `t_(m+1)=H(t_m)` is well defined, remains in `[t*,u_i^0]`, and converges
   to `t*`. Thus (SC1) computes exactly the limit of this specified scalar
   cached process.

**Proof.** Let `z` be an original feasible lifted sublevel point, and let
`s=x_i`. It belongs to the valid relaxation rebuilt on `B(s)`, because its
target coordinate is exactly the upper endpoint of that box. Aggregation
therefore gives `s<=G_k(s)` for every `k`; hence `s in S`. This proves 1
and 2. Continuity makes `S` compact, so its nonempty maximum exists. If
`t>=t*`, monotonicity gives `G_k(t)>=G_k(t*)>=t*`, so
`t*<=H(t)<=t`. The iterates decrease to a limit `a>=t*`. Continuity gives
`a=H(a)`, which means `a<=G_k(a)` for every `k`; thus `a in S` and
`a<=t*`. Consequently `a=t*`. QED.

This proof uses feasibility of the *original* point in every smaller box
containing it. A generic relaxed point from the initial box may not be
feasible after rebuilding, so 2 must not be described as computing its
original relaxation's coordinate support. No nonempty-relaxation assumption
is needed at parameters never containing an original feasible point.

## 4. Finite degree-two construction and complexity

**Theorem SC2 (polynomial-time exact scalar closure).** In the rational
model above, `S` is a finite union of closed intervals and points whose
endpoints are real algebraic numbers of degree at most two. It can be
computed in time polynomial in the rational input length, including the
stored multipliers. When nonempty, `t*` has algebraic degree at most two.
No directional LP solve or active-set enumeration is needed.

**Proof.** Each entry of `A(t)` is affine in `t`, and each entry of `b(t,U)`
has degree at most two. Thus each `r_j^k(t)` is affine. Split the interval
at its roots with nonzero slope. There are at most `n` such roots for one
cache vector, all rational. On each resulting closed subinterval the signs
are fixed; choose the appropriate lower or upper endpoint in each maximum.
For `j!=i` the selected term is affine. For `j=i` it is affine or quadratic
because the chosen upper endpoint is `t`. Therefore `G_k(t)-t` is a rational
polynomial of degree at most two on each subinterval. At a sign root either
choice agrees. Its nonnegative set is computed by isolating its at most two
real roots, checking intervals and retaining roots with equality. Constant
zero polynomials retain the whole subinterval; constant negative polynomials
retain none.

Each of `K` caches has `O(n+1)` pieces, giving `O(K(n+1))` candidate
breakpoints and quadratic roots when all pieces are processed separately.
Intersect their closed feasible sets using sorted endpoints and interval
membership. This never introduces endpoints outside that same finite list.
All rational coefficients have polynomial bit length, since they are formed
by additions and products of the input rationals, and the degrees are fixed.
Exact comparison and isolation of real quadratic algebraic numbers have
polynomial bit cost. The total procedure is therefore polynomial in the
complete input length, and every retained endpoint has degree at most two.
QED.

The theorem is not an implementation or a claim that generic symbolic
arithmetic beats a solver on every small instance. A rational conservative
upper bound with outward error at most `2^-p` for a requested integer
precision `p>=0` follows by root isolation, with additional work polynomial
in the complete input length and `p`, including reading that precision.
This is a precision-bit bound, not a bound polynomial in `log(1+p)`. An exact root
representation avoids a strict threshold being mistaken for an integer
fixing. For lower endpoints apply the same construction to the signed
coordinate `y=-x_i`, with all rows transformed consistently: negate a lift
involving `x_i` once so it represents `y*x_j`, and retain a target square
lift because `y^2=x_i^2`. Transform the fixed rows and cutoff, permute the
corresponding corner labels, and keep the same nonnegative multipliers.

## 5. A sharp reason not to propagate the cache naively

Take `0<=x<=1`, a square lift `w`, and cutoff `w<=0`. The finite square
McCormick relaxation has upper-endpoint tangent `2x-w<=1` and cutoff
`w<=0`; weights `1/2,1/2` prove the old support `x<=1/2`.
Rebuild on `[0,t]` and reuse exactly those weights. Then

```
G(t) = t^2/2 + max_{0<=x<=t}(1-t)*x = t-t^2/2,
H(t)=G(t),                          0<=t<=1.
```

The scalar closure constraint is `t<=t-t^2/2`, hence `S={0}` and `t*=0`.
By contrast repeated arithmetic propagation has

```
t_(m+1)=t_m-t_m^2/2,
1/2 <= 1/t_(m+1)-1/t_m <= 1,
1/(m+1) <= t_m <= 2/(m+2).
```

The reciprocal bounds follow from
`1/t_(m+1)-1/t_m=1/(2-t_m)` and telescope from `t_0=1`.
Consequently reaching `t_m<=epsilon` needs `Omega(1/epsilon)` cache
evaluations; the quadratic closure calculation returns zero directly.
Exact OBBT for this example halves the upper bound per solve, taking
`O(log(1/epsilon))` directional LPs. The direct calculation uses no further
LP after obtaining the cached vector.

The square itself is trivial and native square propagation can already fix
it. Its role is to prove the propagation-work separation, not to exhibit a
difficult MINLP or a competitive solver result. The positive general theorem
allows arbitrary fixed affine coupling rows and any number of quadratic
products of original variables; it is not restricted to this fixture.

## 6. Limits and next questions

- This is the closure of a specified cached surrogate with other endpoints
  held fixed, not the full iterated exact-OBBT closure.
- Multiple endpoint changes require recalculating their scalar problems;
  simultaneous use must preserve row validity and auxiliary balance.
  An exact scalar root used as a fixed parameter in another coordinate can
  be irrational. SC2's rational-input degree-two/bit theorem then does not
  apply automatically. Conservative rational outward endpoints preserve
  the current contract; multicoordinate algebraic closure needs a separate proof.
- New cuts can be ignored; obsolete or invalid positive-weight rows cannot.
- Products involving auxiliary factors require a separate representation
  analysis and can raise degrees; SC2 does not cover them automatically.
- No solver performance or new general nonlinear-range-reduction principle
  is claimed. A primary-source comparison and independent mathematical
  review are still required before promoting this direction.
