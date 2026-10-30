# An anchor-free objective certificate for an unfinished OBBT round

Status: AF1/AF2 and their supporting claims/examples have completed two
independent mathematical reviews, with the agreed fixture/cache/cost
clarifications applied. See `../../reviews/ACCEPTED.md` for version coverage.
Local repository sources only. No solver implementation, runtime
measurement or publication-priority claim.

The proposed practical improvement is a cheap producer of a rebuilt feasible
witness. It uses a current LP point, adds that point to a directional primal
pool, and recomputes only its product lifts on the pool's box. For quadratic
products appearing only in the objective, this always produces a feasible
lift apart from an explicitly checked objective cutoff. It supplies actual
one-round objective-loss bounds without a Slater anchor, uniform inverse
bound, growth constant, or active-basis cover.

## 1. Precise antecedents and scope

This combines, rather than replaces, two concurrent candidate contracts:

- `../inexact-precision/main.md`, P1, already bounds loss relative to an exact
  frozen round using any feasible witness in an optimistic rebuilt box. P2
  constructs such a witness from a strict anchor, which can fail on boundary
  or degenerate LPs. The additional construction here uses product fibers
  and makes that witness automatic on a declared objective-only class.
- `../objective-benefit/main.md`, T1--T5, already repairs a fixed input's
  touched products to exact graph values and handles linear recourse. That
  produces common witnesses for **all future** changes of a selected
  coordinate set. Here the diagnostic box is not a singleton on those
  coordinates, so its fibers can be wider and cheaper to repair. The
  conclusion concerns **one exact frozen round**, not all future rounds.

Established ingredients include primal filtering and LVBs (local Gleixner
2013/2017 primary texts), rebuilt-point protection and support brackets
(`paper-adaptive-obbt/sections/certificates.tex` and `constraints.tex`),
McCormick fibers and coefficient-weighted objective errors (local Adams--
Gupte--Xu 2018 primary text and the earlier adaptive-OBBT rate theory).
No novelty is claimed for weak duality, interval clipping, or width-product
error estimates. The candidate contribution is this endpoint-bracket-based
witness producer and its downstream-value contract on an arbitrary affine
feasible set with a bilinear/quadratic objective.

All references above are repository paths; no external link was followed.
The two concurrent notes themselves are unreviewed or partly reviewed and
are not treated as established published sources. Proofs below are complete
without relying on their verdicts.

## 2. Model and endpoint information

Minimize

```
f(x)=c^T*x+c0+sum_e q_e*x_j(e)*x_k(e)
subject to x in B0, A*x<=d, E*x=g.                       (AF1)
```

All data are rational, `B0` is a finite nonempty rational box, and the affine
constraints can be arbitrary. Products use original coordinates; squares
are allowed. Introduce one independent auxiliary `w_e` for each distinct
monomial and its four ordinary McCormick inequalities on the current box.
Products occur in the objective and its cutoff only, not in other fixed
rows. Shared inputs are allowed. Repeated objective monomials are combined
before constructing the fixed relaxation and endpoint brackets. Merging
separate copies later can change that relaxation and requires recomputing
the endpoint information; it is not an implicit reuse operation.

Let `v(x,w)=c^T*x+c0+sum q_e*w_e`. Denote the resulting compact relaxation
by `R(B)` and its cutoff version by `R_U(B)={z in R(B):v(z)<=U}`. The
cutoff and all fixed rows stay unchanged. These direct McCormick families
are lifted-nested on contained boxes. Optional fixed square rows `w_e>=0`
are allowed: they intersect the square fiber with `[0,+infinity)` and leave
its graph value feasible. Arbitrary unary product restrictions are not
covered automatically.

Freeze `R0=R_U(B0)`, assumed nonempty. Use signed endpoints `p=(-ell,u)`
and signed support objectives `s_j=-e_j`, `s_(n+j)=e_j`. Let

```
h_d=max_{R0} s_d^T*x,
a_d^0<=h_d<=b_d<=p_d(B0).                                (AF2)
```

The inner information `a^0` may come from any valid primal lower support
certificates; it need not already define a nonempty box. The outer box
`B(b)` is nonempty and retains every point of `R0`.

Suppose a native/downstream solve supplies a point
`zbar=(xbar,wbar) in R_U(B(b))` and a lower certificate
`L<=min_{R(B(b))}v`. Let `delta=v(zbar)-L>=0`.
The point and lower certificate must be validated; they are inputs, not
free mathematical oracles. Exact optimality is unnecessary.

Enlarge the primal inner information by

```
a_d=max{a_d^0,s_d^T*xbar}.                                (AF3)
```

Lifted nesting puts `zbar` in `R0`, so `a<=h<=b`. Equation (AF3) makes
`Abox=B(a)` nonempty and guarantees `xbar in Abox`. In original endpoints,
write `B(b)=[ell,u]`, `Abox=[ell',u']`, and

```
eta_i=(ell'_i-ell_i)+(u_i-u'_i)>=0.                        (AF4)
```

`Abox` is only a diagnostic box. It is generally invalid as a new search
domain and must not be installed as the node's box.

## 3. AF1: direct fiber witness and actual downstream loss

At fixed `xbar`, write `[m_e(B,xbar),M_e(B,xbar)]` for product `e`'s
McCormick fiber. Its endpoints are the maximum of the two lower planes
and minimum of the two upper planes, intersected with the optional fixed
square-nonnegativity row. These fibers are nonempty on every box containing
`xbar`, because the exact product belongs to each one.

Choose independently

```
w'_e = m_e(Abox,xbar) if q_e>0,
       M_e(Abox,xbar) if q_e<0,
       any feasible fiber value if q_e=0,
V=v(xbar,w').                                             (AF5)
```

**Theorem AF1.** This point satisfies every row of `R(Abox)`. If `V<=U`,
it also satisfies the cutoff, and

```
L <= v_b <= v_h <= V,
0<=v_h-v_b<=V-L,                                         (AF6)
v_b=min_{R(B(b))}v,    v_h=min_{R(B(h))}v.
```

Consequently `V-L<=epsilon` certifies that ending the frozen directional
round and reporting `L` loses at most `epsilon` of lower bound relative
to completing that exact round and rebuilding once. No support solve is
needed to construct (AF5).

**Proof.** The input `xbar` satisfies all fixed affine rows, and those rows
do not involve products. It lies in `Abox` by (AF3). Every independently
chosen product lift lies in its required fiber; there are no other fixed
product links. This proves feasibility for `R(Abox)`. If `V<=U`, the cutoff
holds as well. Since `a<=h<=b`, lifted nesting gives
`R(Abox) subset R(B(h)) subset R(B(b))`. The supplied point gives nonemptiness,
while minimization and the certified outer floor give (AF6). Subtracting
proves the claimed loss. QED.

This characterizes the cheapest lift **at the supplied fixed input** in
`R(Abox)`, by independent signed minimization. It need not be the optimum
of `R(Abox)` over other inputs. Failure of `V<=U` or a large `V-L` is
inconclusive about the usefulness of further tightening.

## 4. AF2: automatically available endpoint weights

For any nested boxes `Abox subset B` containing `xbar`, put
`w_i=u_i-ell_i` and `eta_i` as in (AF4). For a product with indices `j,k`,

```
0<=m_e(Abox,xbar)-m_e(B,xbar)<=w_k*eta_j+w_j*eta_k,
0<=M_e(B,xbar)-M_e(Abox,xbar)<=w_k*eta_j+w_j*eta_k.          (AF7)
```

**Proof of (AF7).** Along the straight path between the old and new
endpoints, `xbar` stays inside every intermediate box. A lower-plane
partial derivative with respect to one endpoint has magnitude at most
the old width of its partner variable; the same holds for an upper plane.
Its sign gives monotone improvement along an inward endpoint change.
Integrating bounds the change of each plane by the corresponding widths
times inward movements. The difference of maxima of paired lower planes,
or minima of paired upper planes, is bounded by the largest paired-plane
change, which is at most the right side of (AF7). For a square, both
factor occurrences use the same endpoint and their derivative contributions
add, giving `2*w_i*eta_i`. Fixed square clipping by zero cannot enlarge a
fiber-endpoint difference. No division by a width is used, so degeneracy
is included. QED.

Define coefficients by counting each factor occurrence:

```
beta_i=sum_e |q_e| * sum_{occurrences of i in e} width_B(partner).
```

Thus a distinct-factor edge contributes `|q_e|w_k` to `beta_j` and
`|q_e|w_j` to `beta_k`; a square contributes `2|q_e|w_i` to `beta_i`.

**Theorem AF2.** The witness in (AF5) obeys

```
V-L <= delta+sum_i beta_i*eta_i.                           (AF8)
```

In particular `delta+sum beta_i*eta_i<=epsilon` and
`v(zbar)+sum beta_i*eta_i<=U` are sufficient stopping conditions for AF1.
Direct evaluation of (AF5) can certify substantially more cases than these
sufficient weighted conditions.

**Proof.** At `xbar`, let `v_B^min` be the objective after independently
minimizing the outer product fibers. The supplied lift gives
`v_B^min<=v(zbar)`. The difference between the inner and outer minimized
values is nonnegative by fiber nesting and at most
`sum_e |q_e|(w_k eta_j+w_j eta_k)` by (AF7). The affine input objective
does not change. Therefore `V<=v(zbar)+sum beta_i eta_i`; subtract `L`.
The second sufficient inequality guarantees the cutoff; then AF1 applies.
QED.

Widths in `B0` give fixed larger coefficients `beta^0>=beta` for every
later subbox. Consequently these endpoint weights can be supplied before
refinement, without a strict feasible anchor, provided a valid native primal
point is added to the pool at each certificate stage and the cutoff test is
passed. This supplies a concrete objective-only class for weighted precision
allocation such as concurrent P3. It does not establish that a generic LP
engine has the geometric refinement/work contract required by that theorem.

## 5. Exact coupled example and useful distinctions

Minimize `-w`, with `w=x*y`, `x,y in [0,1]`, fixed equality `x+y=1`, and
cutoff `-w<=-1/4`. The original optimum is `-1/4`. On `R0`, the cutoff and
McCormick upper rows imply `x,y>=1/4`; hence the exact frozen supports give
`B(h)=[1/4,3/4]^2`. Every coordinate value in that interval is feasible
with `w=1/4`, so these supports are exact.

Let `B(b)=[1/5,4/5]^2`. The current rebuilt optimum has
`xbar=ybar=1/2,wbar=17/50`, hence `L=v(zbar)=-17/50`.
The upper fiber along `x+y=1` is
`17/50-(3/5)|x-1/2|`, proving the optimum. The old primal pool can contain
`(3/10,7/10,1/4)` and its reflection; both belong to `R0`.
Adding the native point leaves `Abox=[3/10,7/10]^2`.

Refibering gives `w'=29/100`, so `V=-29/100<=-1/4` and

```
V-L=1/20,
v_h=-5/16,
v_h-v_b=11/400 < 1/20.                                  (AF9)
```

The current point has original objective `-1/4`, so replacing every lift by
its exact graph value would give the weaker ceiling `9/100`. The new witness
is deliberately relaxation-feasible and below the original optimum. Its
one-round certificate cannot be reused as an all-future ceiling on the
relaxed objective bound.

The simple weights give `beta_x=beta_y=3/5`, `eta_x=eta_y=1/5`, hence
the conservative loss allowance `6/25`; exact fiber evaluation improves
this to `1/20`. This illustrates why the actual feasible witness, not just
width-product weights, should be retained.

For a boundary example without a strict row-interior anchor, give x the
degenerate bound `[0,0]`, so `B0={0} x [0,1]`,
let `y in [0,1]`, `w=x*y`, and minimize `w`. A current feasible point has
`w=0`, and the repaired point has `V=0`. The evident valid outer floor
`L=0` makes the certificate exact on every diagnostic box containing
it, even when several directional brackets have positive width. The fixed
input and product rows prevent strict slack in all inequalities, but AF1
needs none. This is a boundary fixture, not a difficult MINLP instance.

## 6. Costs, applicability and remaining work

Let m be the number of distinct monomials; `q_e` denotes their coefficients.
Given already validated current primal/support information, (AF3) costs
`O(n)`, and all fibers, `V`, and the weights cost `O(n+m)` rational arithmetic
operations. With valid retained records, only products incident to endpoints
whose inner/outer boxes differ need changed-fiber work; building and using
incidence indexes and maintaining baseline sums must be charged separately.
This sparse statement requires cached outer-fiber minima and objective sums
at the same xbar, coefficients, row identities and endpoints. A changed
input point requires refreshing every dependent record or charging its
recomputation. Without such records, use the full `O(n+m)` construction.
Fresh primal validation costs at least reading the relevant affine/product
rows; a nonnegative cached row flag is not a validity proof after a row change.
Validation of the supplied lower certificate is also charged separately.
Scalar rational bit costs are polynomial in the combined explicit encoding
of the model and supplied certificate data, including `a^0,b,zbar,L,U`,
since the construction uses only a bounded number of products per term and
finite sums, not recursively generated exact endpoints.

No theorem here says that an OBBT call should be made. It provides a certificate
for ending a specified frozen round with a controlled one-rebuild objective
loss. Product-linked fixed constraints, changing cutoffs, integer rounding,
new cuts, auxiliary-factor DAGs and later exact OBBT rounds require new
arguments. A supplied linear recourse correction or the reservoir lift-repair
oracles may extend the witness producer, but their feasibility and costs
must be verified rather than presumed.

The important next question is extending this anchor-free construction to
product-linked constraints with inexpensive feasible repair. The concurrent
forest-cutoff direction may provide one such oracle. Publication relevance,
net savings and the exact contribution boundary still require independent
review and local primary-source comparison.
