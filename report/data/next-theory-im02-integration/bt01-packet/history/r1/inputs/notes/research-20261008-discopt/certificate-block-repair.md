# Exact small-block repair of a bilinear certificate

Date: 8 October 2026. Status: mathematical extension passed independent
adversarial review and a targeted block-oracle comparison. No solver
implementation or performance result is claimed here. Novelty remains
provisional and requires the separate literature comparison.

This extends the reviewed coupled direction in `certificate-theory.md`. The
goal is to remove a real obstruction of one-row multiplier updates while keeping
candidate generation independent of LP size. It is conditional dual block
optimization: all multipliers outside the selected block remain fixed.

## 1. Why more one-row sweeps can fail

Consider minimizing `-w` with `w=xy`, `x+y=1`, and child box
`x in [delta,1]`, `y,w in [0,1]`, `0<delta<1`. The two upper residuals are

\[
g_1=w-x-\delta y+\delta,\qquad g_2=w-y.
\]

Starting with their parent multipliers `lambda1=lambda2=1/2`, optimizing only
the equality multiplier gives `nu=(1+delta)/2`. Its reduced coefficients are

\[
(r_x,r_y,r_w)=(\delta/2,0,0),
\]

and its certificate is `q=-1/2+delta^2/2`.

This point maximizes every individual row-multiplier coordinate. The left and
right derivatives of the one-coordinate profiles at the current value are:

| Coordinate | Left derivative | Right derivative |
| --- | ---: | ---: |
| Lower McCormick `LL`, multiplier zero | Not permitted | `-1` |
| Lower McCormick `UU`, multiplier zero | Not permitted | `delta-2` |
| Upper McCormick `g1`, multiplier `1/2` | `1` | `-delta` |
| Upper McCormick `g2`, multiplier `1/2` | `1` | `-1` |
| Equality multiplier | `delta` | `delta-1` |

Every permitted right derivative is negative and every permitted left
derivative is positive. Each profile is concave, so these are global coordinate
maxima. Strictly improving row-coordinate sweeps cannot leave this point.

The exact child LP optimum is `p=-(1-delta)/(2-delta)`, leaving the positive gap

\[
p-q=\frac{\delta(1-\delta)^2}{2(2-\delta)}.
\]

The original coupled direction from the reviewed note also stalls here: it
preserves the positive `r_x` and starts with `r_y=0`. Its gain is
`(delta-1)t` for `t>=0` and `t` for `t<=0`. It works when applied to the original
transported vector, but should not be assumed to work after arbitrary coordinate
updates.

A symmetric direction fixes this specific state: transfer upper-row weight by
`(Delta_lambda1,Delta_lambda2)=(s,-s)` while changing `nu` by
`-(1-delta)s`. It preserves `r_y`, and the choice
`s=delta/[2(2-delta)]` reaches the exact child LP optimum. Rather than choose an
operand orientation heuristically, the next result optimizes both degrees of
freedom together.

The coordinate barrier and symmetric cure were independently checked by the
adversarial reviewer using exact fractions at `delta=1/10,1/4,1/2,9/10`.

## 2. The two-dimensional block

Use distinct structural columns `x,y,w`, finite bounds
`x in [lx,ux]`, `y in [ly,uy]`, and the two upper McCormick residuals

\[
g_1=w-u_yx-l_xy+l_xu_y,\qquad
g_2=w-l_yx-u_xy+u_xl_y.
\]

Let an exact linking equality have residual `a x+b y-h`, with
`(a,b)!=(0,0)`. Its multiplier `nu` is free. The upper-row multipliers
`lambda1,lambda2` are nonnegative. Keep every other multiplier and every box
bound fixed.

Write `Wx=ux-lx`, `Wy=uy-ly`, `K=lx*uy-ux*ly`. Make the changes

\[
\lambda_1' =\lambda_1+s,\qquad
\lambda_2' =\lambda_2-s,\qquad
\nu'=\nu+t,
\qquad L=-\lambda_1\le s\le U=\lambda_2.
\]

These preserve the sum of the upper weights and hence the coefficient of `w`.
If `p` and `q` are the original reduced coefficients of `x` and `y`, their new
values are

\[
R_x(s,t)=p-W_y s+a t,\qquad
R_y(s,t)=q+W_x s+b t.
\]

Only these two reduced coefficients and the constant change. Up to terms
independent of `(s,t)`, the block objective is

\[
F(s,t)=\beta+Ks-ht+
\phi(R_x(s,t);l_x,u_x)+\phi(R_y(s,t);l_y,u_y),
\qquad \phi(r;l,u)=\min(rl,ru).
\]

It is a concave piecewise-affine function on a closed strip. The only possible
kink lines are `Rx=0` and `Ry=0`.
Assume the omitted box contributions and the constant are finite. Otherwise
this block need not supply a finite certificate, because it leaves those
contributions unchanged.

## 3. Five-candidate theorem for an equality

**Theorem.** Assume the linking equality intersects the coordinate box:

\[
\min_{[l_x,u_x]\times[l_y,u_y]}(ax+by)
\le h\le
\max_{[l_x,u_x]\times[l_y,u_y]}(ax+by).
\]

The maximum of `F` over `L<=s<=U`, `t` free is finite and attained at a point in
the following candidate set:

1. Intersections of `Rx=0` with `s=L` and `s=U`, when `a!=0`.
2. Intersections of `Ry=0` with `s=L` and `s=U`, when `b!=0`.
3. The intersection of `Rx=0` and `Ry=0`, when their coefficient matrix is
   nonsingular and the resulting `s` lies in `[L,U]`.

There are at most five points before deduplication. The initial point `(0,0)`
may also be retained as a baseline. It is feasible because both original upper
multipliers are nonnegative.

**Proof.** Fix `s`. The dependence on `t` is a scalar equality-multiplier
profile. Its slope at large negative `t` is

`max_box(ax+by)-h >= 0`,

and its slope at large positive `t` is

`min_box(ax+by)-h <= 0`.

Thus it has a finite maximum. If it depends nontrivially on `t`, a maximum
occurs at a knot

\[
t_x(s)=(W_y s-p)/a\quad(a\ne0),\qquad
t_y(s)=(-W_x s-q)/b\quad(b\ne0).
\]

If the profile is constant, either available formal knot is also a maximizer;
at least one is available because `(a,b)!=(0,0)`. Zero-width coordinates can
have zero-weight formal knots, which do not invalidate this choice.

It remains to maximize `F(s,t_x(s))` and/or `F(s,t_y(s))` over the compact
interval `[L,U]`. On either affine line one reduced coefficient is zero. The
objective is an affine function of `s` plus one box-minimum of an affine
function. Its maximum occurs at an interval endpoint or at the zero of that
remaining reduced coefficient. The latter is precisely the intersection of the
two kink lines. If there is no such isolated intersection, the function is
affine or constant along the line, so interval endpoints suffice. This proves
the candidate list and attainment without requiring strict concavity or
coercivity.

**Degenerate cases.** If `L=U`, the strip is a line and the side-intersection
candidates reduce to the scalar problem. If the kink lines are parallel or
coincident, omit their nonexistent isolated intersection; side candidates still
suffice. If `a=0` or `b=0`, only the other multiplier-dependent kink is needed
in the scalar argument; its intersection with the possible vertical kink is
already candidate 3. Zero coordinate widths are allowed by the same proof.

If the equality misses the box, this free-multiplier objective is unbounded in
one direction. The finite-candidate rule does not purport to compute that
unbounded supremum. An implementation can retain any valid finite candidate
and the baseline, without making an infeasibility claim from approximate
activity calculations. Other solver mechanisms can establish infeasibility.

For the resource example in Section 1, the block optimum equals the full child
LP optimum from any starting upper weights with sum one and any starting
equality multiplier, with all other row multipliers zero. The block includes

\[
\lambda_1'=\nu'=1/(2-\delta),\qquad
\lambda_2'=(1-\delta)/(2-\delta),
\]

whose certificate matches a feasible child LP point. Thus the block avoids the
coordinate-order dependency of the single coupled direction on this family.

## 4. Nine-candidate extension for an inequality

Suppose the linking row instead is `ax+by-h<=0`, with multiplier `nu>=0`.
Use the same block changes, now restricted to `t>=T=-nu`.
Assume this inequality has some point in the coordinate box, equivalently
`min_box(ax+by)<=h`.

An exact block maximum is attained among:

- The two corners `(L,T)` and `(U,T)`.
- The four possible kink/vertical-side intersections from Section 3 that
  satisfy `t>=T`.
- The intersections of each kink with `t=T`, when isolated and inside the
  strip.
- The isolated intersection of the two kinks, if feasible.

This is at most nine points, plus an optional baseline. Parallel or coincident
boundary lines need no separate candidate along their full length.

**Proof.** For fixed `s`, the scalar maximization over `t>=T` attains its
maximum at `t=T` or an available knot lying above it. The right-tail slope is
`min_box(ax+by)-h<=0`. If the profile is constant, `t=T` suffices.
The value along `t=T` is piecewise affine in `s`, with at most two knots, so
its maximum occurs at a strip endpoint or a kink intersection. Along either
multiplier-dependent kink line, feasibility `t>=T` cuts out a closed interval
of `s` values. Its endpoints occur at strip sides or at `t=T`; its only other
possible maximizing point is the intersection with the remaining kink.
These are exactly the listed candidates.

As with the equality, an infeasible linking row makes an allowed multiplier
direction unbounded. Finite trials remain valid lower bounds, but the candidate
rule makes no infeasibility claim. It does not confuse a missing equality
hyperplane with an infeasible inequality.

The lower-boundary candidates cannot be omitted. For example, let
`x,y,w in [0,1]`, objective `2x+2y`, linking row `x+y<=3`, and multipliers
`lambda1=lambda2=1/2`, `nu=1`. Then `L=-1/2`, `U=1/2`, `T=-1`, and
`p=q=5/2`. All kink/side and kink/kink intersections have `t<=-2`, outside
the permitted half-strip. The baseline bound is `-3`, while either corner
with `t=-1` gives the exact block maximum zero. The linking inequality is
feasible even though its equality hyperplane misses the box.

## 5. A concrete implementation scout

The smallest useful experiment is to add this block as a candidate generator
beside the current one-row repair, without changing production solver behavior
until the panel supports it.

1. Identify a bilinear product's two actual assembled upper rows and one
   box-independent row involving just its two operands. Prefer rows incident to
   the variable just branched on. Shared affine products and large linking rows
   can wait; they are outside the constant-size theorem.
2. Use the inequality version directly when the fixed row is an inequality.
   For an equality represented by exactly opposite inequalities, use a free
   effective multiplier. Do not require an equality when a useful inequality
   already supplies a valid block.
3. Recover the structural Lagrangian residuals and constant for this candidate
   consistently. Free-sign native multipliers include bounded slack effects;
   do not silently convert them to nonnegative inequality multipliers. Either
   recompute after a valid sign projection/canonical representation, or treat
   the block merely as a proposal and fully certify the resulting native dual.
4. Generate the at-most-five or at-most-nine candidates in ordinary floating
   point. Skip nonfinite intersections and inconsistent sign constraints.
   Handle exact zero determinants explicitly. Near singularity is a candidate
   quality concern, not a license to trust a predicted gain.
5. Rank candidates by their cheap two-coordinate score, then evaluate selected
   complete candidate vectors with the directed certificate primitive. Retain
   the best certified result together with the unrepaired baseline. Count all
   candidate generation and full-evaluation time.

For exact opposite fixed rows, `Aminus=-Aplus` and `bminus=-bplus`, their native
dual entries give effective `nu=yminus-yplus`. A new `nu` has canonical native
representation

\[
y_+'=-\max(\nu,0),\qquad y_-'=-\max(-\nu,0).
\]

This preserves the intended structural residual and constant and avoids an
adverse slack contribution. Match coefficients and right-hand sides exactly,
and normalize signed zeros. The smallest scout can require exactly two distinct
nonzero entries and reject duplicate columns. If duplicates are supported,
coalesce them in exact arithmetic: rounded aggregation can make unequal
exact-real stored rows appear opposite. Tolerance-based
matches can suggest trial vectors, but do not support the exact equality
theorem; full actual-LP evaluation is then essential.

Stable row semantics are required to claim the incremental identities above.
By contrast, complete standard-form evaluation accepts any correctly sized
finite multiplier vector even if parent and child row identities differ. Such
a vector can lose quality but does not lose the weak-duality guarantee.

The constant candidate count does not make the entire screen constant-time.
Finding row triples, constructing candidate vectors, and certifying a full LP
have their own costs. A pilot should first establish that suitable two-variable
linking rows occur in the benchmark models, then measure whether these blocks
close children that one-row repair misses. If that structural opportunity is
rare, the theorem may remain a useful explanation rather than a production
feature.

## 6. Current verification limits

The parent requested this extension after the previous report review. No code
or solver benchmark has been changed for it. Independent review approved the
finite-candidate proof, including parallel lines, zero widths, collapsed
strips, and unbounded multiplier directions. The reviewer also ran:

```
python /tmp/certificate-block-adversarial-s4vkgA/check.py
```

Its script and results are preserved in `block-proof-check/check.py` and
`block-proof-check/results.json` beside this note. The seeded panel contained
500 equality blocks and 500 inequality blocks, including 429 zero-width cases,
112 collapsed strips, and 165 parallel-kink cases. Every rational candidate
maximum dominated the sampled values in 247,590 exact rational grid checks.
Every one of the 1,000 cases also matched a separately formulated four-variable
SciPy/HiGHS block LP within `3.56e-15` absolute. The run used seed `61008` and
SciPy `1.18.0`.

These checks support the mathematical audit; they neither replace the proof
nor establish correctness of a future floating-point implementation. A solver
implementation would need its own targeted candidate-generation and directed
evaluation tests, followed by actual timing and saved-LP measurements. No
project-wide checks or CI inspection were performed.
