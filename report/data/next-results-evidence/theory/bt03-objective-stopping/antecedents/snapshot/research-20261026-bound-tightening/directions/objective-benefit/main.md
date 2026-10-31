# Objective ceilings for selected OBBT coordinates

Date: 2026-10-26. Scope: local mathematical research; no solver integration.
Status: candidate results with complete proofs and exact finite checks below.
They have completed two fresh independent mathematical reviews of the revised
package, with the scoped clarifications recorded in `../../reviews/ACCEPTED.md`.
No publication-priority or
search-time claim is made.

The useful candidate is a constructive ceiling for **all future OBBT restricted
to a chosen coordinate set**. Repair only the products touched by those
coordinates, preserve the current original-variable point, and verify the
fixed linear rows. This can leave errors on untouched products, so its ceiling
can be strictly below every original feasible objective. A supplied linear
recourse map makes the repair and its objective cost explicit. This is a
specialized witness-persistence construction, not a new general protection,
LP-duality, or error-bound principle.

## Result status

| Item | Finding | Status and boundary |
|---|---|---|
| T1: partial exact-lift ceiling | One repaired point bounds all subsequent objective improvement when only the selected original coordinates can change. | Proved candidate construction; fixed rows, fixed cutoff, domain-local factor envelopes, and an exactly feasible repaired witness are essential. |
| T2: objective-only coverage ceiling | Pointwise, signed envelope deficits give a weighted coverage ceiling for a coordinate batch. | Proved specialization; strictly sharper than worst-case width products in some cases. The proof tools and envelope formulas are established. |
| T3: recourse-adjusted scores | A supplied equality repair converts product error into objective change through explicit reduced coefficients; row and bound budgets verify feasibility. | Proved candidate construction; certifying/discovering the repair has a counted cost. No universal cheap recourse discovery is claimed. |
| T4: batch-safe screening | Positive-part row budgets certify every subset of a coordinate batch at once. | Proved sufficient condition; can lose useful cancellation. |
| T5: best fixed-input witness | An explicit LP characterizes the strongest common-witness ceiling at the supplied input point, allowing untouched lifts to repair fixed rows. | Proved characterization within this witness class; an LP producer is not free. |
| C1: complementary actions | Two individually useless OBBT actions can jointly improve the relaxed objective, even in a four-variable bilinear fixture. | Exact counterexample; rules out a submodularity conclusion for actual objective benefit or a minimum over cached witness ceilings. |
| Failed dual shortcut | Current optimal multipliers certify lower, rather than upper, value changes under strengthening. Zero multipliers do not certify skipping. | Established LP fact; illustrated by C1 without an active-basis extrapolation. |
| Runtime relevance | An objective ceiling limits strengthening of this relaxation and its fixed-incumbent gap. | It does not bound pruning elsewhere, future dual information, numerical conditioning, or total solve time. |

## 1. Closest sources and the actual contribution boundary

All sources below were already in the repository. External links appearing in
those sources were not followed.

* `paper-adaptive-obbt/sections/certificates.tex`,
  `prop:current-round`, `thm:protected`, `cor:objective-ceiling`, and
  `sec:cert-cost`: current-round witnesses, protected boxes, objective
  ceilings, and construction versus verification costs. In particular, the
  last corollary already gives `L(C_k) <= v(z)` from a protected-box witness.
* `research-20261003-adaptive-obbt/theory/remaining-benefit.md`, R2, R3/R3a,
  R4a/R4b, and R5: frozen filtering, future-round protection, convex witness
  mixing, and matrix sensitivity bounds. T1 does not replace these results.
  Its additional content is a coordinate-dependent persistent partial-lift
  construction with explicit verification cost, including fixed-row recourse. It does not
  require finding the `2n` face witnesses for a fully protected box.
  For T2, the same manuscript's `eq:mccormick-gap` and
  `lem:reference-family` already supply the position-dependent gap identities
  and the needed lifted nesting.
* Caprara--Locatelli (2010), retained
  `literature/papers/caprara2010-global-optimization-problems-and-domain/`,
  Sections 4--5, uses a fixed-selected-variable value function for nonlinear
  removal, optimizing remaining original variables under its assumptions.
  T5 instead fixes the entire supplied original input point and optimizes
  product lifts/linear recourse to characterize common witnesses. This is
  a distinct output contract with a close fixed-variable antecedent; neither
  the slice LP nor generic best-witness minimization is a new LP principle.
* `research-20261003-adaptive-obbt/theory/constrained-obbt.md`, C1–C4 and
  §7/C5: stored dual envelopes, valid basis regions, and a nonlinear feasible
  repair with explicit constants. T1–T4 use neither an unverified basis region
  nor a uniform nonlinear repair constant. They check one explicit repair
  algebraically. That distinction is computational and scoped, not a claim
  that feasible repair itself is new.
* `paper-adaptive-obbt/sections/constraints.tex`,
  `prop:corrected-dual-con`, and
  `appendices/numerical-validation.tex`, `prop:dual-residual`: changed-row
  Lagrangian certificates and exact lower bounds. Those supply possible
  `Lcert` values below; they do not themselves supply an upper improvement
  ceiling.
* `paper-adaptive-obbt/sections/algorithms.tex`, “Directions and limits,”
  lines around 479–488: the existing heuristic sums coefficient magnitudes
  times factor widths over objective and constraint rows. T2 instead uses
  signed deficits at an actually feasible LP point, and T3 accounts for
  linear-row geometry rather than summing absolute row coefficients.
* `paper-adaptive-obbt/sections/local-rates.tex`, “Two scalar bounds,” and
  `appendices/local-proofs.tex`, `lem:envelope-gap`;
  `research-20260922/iterated-obbt/theory.md`, §§2–4b;
  `proofs-12-11.md`, A.1–A.3: curvature-width bounds, position-dependent
  McCormick errors, and recursive factor errors already exist. The pointwise
  formulas in T2 are **not new envelope-error theorems**. Their role here is
  to construct subset-specific objective certificates, rather than infer
  contraction near an unknown minimizer.
* `research-20260922/iterated-obbt/literature.md`, entries on Caprara–Locatelli,
  Gleixner et al., and software; `literature-cluster.md`, comparison section;
  `paper-adaptive-obbt/evidence/literature-audit.md`, “Contribution boundary”
  and the Gleixner/Coramin/cluster-paper entries: repeated reduction, stalling,
  screening, reusable dual bounds, and generic error orders are prior art.
  The present local comparison does not clear publication novelty.
* `research-20261003-adaptive-obbt/literature/source-ledger.md`, GBMW2017,
  especially Remark 5, and `CLOSEOUT.md`, “Remaining research questions”:
  a direction with no width gain can still produce a useful Lagrangian bound;
  fewer directional LPs did not establish overall solver speedup.
* Later local comparisons: `results/mccormick-gap-degeneracy-bound.md`,
  “Setting” and “Theorem”; `results/mccormick-hereditary-density-characterization.md`,
  “Cut-range and face identities,” concern the *vertical McCormick-versus-hull
  gap*, not improvement from selected OBBT actions. Graph density does not
  supply a replacement for the row-feasibility premise below.
  `notes/potential-flow-goal-oriented-certificates.md`, Certificates A/B,
  already uses conservation and weighted projection to improve goal-specific
  error estimates. T3's use of affine-row geometry belongs to that established
  goal-oriented tradition; it concerns a different object, a persistent
  partial lift in a rebuilt MINLP relaxation.
  `results/shared-variable-term-links.md`, “Limitations,” and
  `results/extended-rpd-supporting-flow.md`, Proposition 4, respectively warn
  that additional term links change the relaxation and give a coupled-row
  dual refinement. Neither is a justification for ignoring such links here.

## 2. Setting and exactly what is allowed to change

Consider minimization with original nonlinear-input variables `x in B`,
linear recourse variables `y in Y=[yL,yU]`, and one lift `w_e=x_i x_j` for
each edge `e={i,j}` of a finite interaction graph. Distinct endpoints suffice
for the statements below. All data and supplied points are rational.

The relaxation `R(B)` contains the four McCormick rows for each edge, any
natural product bounds, and fixed affine rows

```text
 A x + H w + D y = b,
 G x + J w + F y <= g.                                      (1)
```

Its objective is `v=c^T x+q^T w+h^T y+c0`, and
`L(B)=min{v(z): z in R(B)}`. All relevant variables have finite bounds.
The current cutoff is the fixed rational number `U`; OBBT uses
`R_U(B)={z in R(B): v(z)<=U}`.

Select `S subset {1,...,n}`. During the certified sequence only endpoints of
`x_i`, `i in S`, may tighten. The other original-variable bounds, `Y`, fixed
rows, objective, and cutoff stay fixed. Every update retains the projection
of *every* point in its current `R_U(C)`. Thus exact continuous coordinate
OBBT, partial rounds, and valid inexact outward bounds qualify. No fairness
or convergence rate is required. Interleaved integer rounding may also be
allowed if it retains the selected witness: its coordinates on rounded
variables must be integral, and rounding may change only coordinates in `S`.
Rounding is an additional operation, not an operation retaining every point
of a continuous relaxation. Branching, new cuts,
changed cutoffs, tightening `y`, and changing coordinates outside `S` require
reverification.

Write `I(S)={e: e intersects S}`. A product outside `I(S)` has unchanged
envelope data throughout this sequence. A product in `I(S)` can change its
envelope, but its exact graph point is feasible whenever its two input
values stay in the box. This is the key structural premise. It also allows
independent direct-input factors with monotone, domain-local graph outer
relaxations, provided their exact evaluations and feasibility can be certified.
It does **not** automatically apply to a recursively lifted nonlinear DAG;
see §8.

Fix an exactly feasible current point
`zbar=(xbar,wbar,ybar) in R_U(B)` and a certified lower bound
`Lcert <= L(B)`. Optimality of `zbar` is unnecessary. Define
`delta=v(zbar)-Lcert >=0`. This lower bound must concern this LP relaxation,
not merely the original nonlinear optimum.

## 3. T1: a partial exact lift gives an all-future ceiling

For a proposed `S`, define

```text
 d_e = xbar_i*xbar_j-wbar_e,
 d^S_e = d_e if e in I(S), and 0 otherwise.
```

Supply any rational correction `a^S` to the linear variables satisfying

```text
 D a^S = -H d^S,
 yL <= ybar+a^S <= yU,
 J d^S+F a^S <= g-G xbar-J wbar-F ybar.                    (2)
```

Set `zS=(xbar,wbar+d^S,ybar+a^S)` and

```text
 VS = v(zbar)+q^T d^S+h^T a^S.
```

**Theorem T1.** If (2) holds and `VS<=U`, every box `C_k` in the allowed
sequence contains `xbar`, `zS in R_U(C_k)`, and

```text
 L(B) <= L(C_k) <= VS,
 0 <= L(C_k)-L(B) <= VS-Lcert
                       = delta+q^T d^S+h^T a^S.            (3)
```

Consequently `U-L(C_k)>=U-VS`. If `VS<U`, this restricted OBBT procedure
cannot close that fixed-incumbent gap. A tolerance-based pruning test also
needs the corresponding strict margin below its threshold.

*Proof.* In any box `C subset B` containing `xbar` and with unchanged
coordinates outside `S`, every unchanged product row still accepts the old
pair `(xbar,wbar_e)`. Every changed product has been set to
`xbar_i*xbar_j`, which satisfies its new graph relaxation and natural
product bounds. Equations (2) preserve all fixed equalities, inequalities,
and recourse bounds. Thus `zS in R(C)`; its fixed objective is `VS<=U`.
This applies initially to `B`. If it applies to `C_k`, every permitted
coordinate update must retain `xbar`, because `zS` is one of the points
used in that update's cutoff relaxation. The same row argument then proves
`zS in R_U(C_{k+1})`. Induction proves persistence and nonemptiness.
The common witness bounds the minimum by `VS`. Standard McCormick
monotonicity with fixed rows gives `L(C_k)>=L(B)`. Subtracting the certified
current lower bound gives (3). QED.

The result supplies a feasible point directly; there is no claim that an
old LP basis or dual vector stays optimal. `zS` generally remains relaxed
on products outside `I(S)`. In particular `VS` need not be an upper bound
on the nonlinear optimum. This is why (3) can be more useful than just
the incumbent ceiling.

For a strict example, fix four inputs to `1/2` by affine rows while retaining
nominal bounds `[0,1]`. Use products `w1=x1*x2`, `w2=x3*x4`, objective
`w1+w2`, and cutoff `U=1/2`. The initial LP point has both products zero
and is optimal with value zero. For `S={1}`, repair only `w1` to `1/4`.
The ceiling is `VS=1/4`, below the original optimum `1/2`; the remaining
gap is at least `1/4` throughout every allowed round. Full OBBT on the
other inputs closes this gap. A singleton containing all four fixed input
values would require both graph products to be exact and would give only
the weaker ceiling `1/2`. The stronger ceiling uses the restriction on
which coordinates may change.

Without `VS<=U`, (2) still supplies an objective ceiling on **any given**
box containing `xbar`, including the result of a frozen round that retains
`zbar`. It no longer proves that subsequent rebuilt cutoff rounds retain
`xbar`. A failed witness check proves neither a large benefit nor that any
particular direction should be solved.

## 4. T2: position- and sign-sensitive coverage scores

First suppose products appear only in the objective: `H=J=0`. Fixed affine
rows depend on `x,y` only, so set `a^S=0`. At any fixed `xbar`, choose each
`wbar_e` to minimize `q_e w_e` over its McCormick fiber. Such a choice can
always be made for an objective-optimal current solution; for a nonoptimal
proposal it is an explicit check or a beneficial replacement.

Put `li<=xbar_i<=ui`. For `q_e>0`, its objective deficit is

```text
 r_e = q_e min((xbar_i-li)(xbar_j-lj),
              (ui-xbar_i)(uj-xbar_j)).                     (4a)
```

For `q_e<0`, it is

```text
 r_e = |q_e| min((ui-xbar_i)(xbar_j-lj),
                (xbar_i-li)(uj-xbar_j)).                  (4b)
```

For `q_e=0`, put `r_e=0`. These nonnegative quantities equal
`q_e(xbar_i*xbar_j-wbar_e)` by subtracting each McCormick affine bound
from the exact product. Their formulas follow immediately from the four
rows; they are established pointwise envelope errors.

**Corollary T2.** Define the weighted coverage function

```text
 Hcov(S) = sum_{e in I(S)} r_e.                             (5)
```

If `v(zbar)+Hcov(S)<=U`, all-future objective improvement for this selected
set is at most `delta+Hcov(S)`. In particular, a proposed batch can be
screened for objective strengthening at tolerance `epsilon` whenever
`delta+Hcov(S)<=epsilon` and the cutoff condition holds.

For each term,

```text
 0 <= r_e <= |q_e|(ui-li)(uj-lj)/4.                        (6)
```

To prove the upper bound, normalize the two relative positions to
`s,t in [0,1]`. The smaller of `st` and `(1-s)(1-t)` is at most `1/4`:
if `s+t<=1`, then `st<=((s+t)/2)^2<=1/4`; otherwise apply the same
argument to `1-s,1-t`. Replacing `s` by `1-s` proves (4b)'s bound.
Zero-width factors give zero directly, without normalization.

`Hcov` is monotone and submodular: the marginal for adding coordinate `i`
is the sum of weights of its incident terms not yet covered, which can
only decrease as the selected set grows. Shared products must be charged
once, not once per selected endpoint. This is a property of the **ceiling**,
not of the actual relaxed-objective improvement.

This pointwise ceiling can be arbitrarily smaller than a worst-case
width-based error proxy. On nominal
`[0,1]^2`, impose `x1=0` and minimize `M w12`, `M>0`. McCormick already
forces `w12=0`. OBBT can reduce the width of `x1` by one, while `r12=0` and
all objective improvement is zero. A ratio to this zero ceiling is not
defined. For a positive comparison, instead fix `x1=eta`, `x2=1/2` with
`0<eta<=1/2` on the same nominal box. The relaxed minimum is zero, and
exactly repairing that product costs `M*eta/2`; the worst-case envelope
proxy `M/4` exceeds this ceiling by the ratio `1/(2*eta)`. The worst-case envelope-error scale in the zero fixture is
`M/4`, and the earlier width-product ranking scale is `M`. Replacing the
fixed input by `x1=x2=1/2` gives an objective gain of exactly `M/4` when
one input is tightened to its fixed value. The nominal widths alone do
not distinguish the two situations.

The ceiling is not always small: on a fully repaired component it can equal
the entire current relaxation gap. If `delta>epsilon`, this witness cannot
screen at tolerance `epsilon` even when every `r_e` is zero. A better current
primal-dual pair, or a different certificate, is then necessary.

## 5. T3: equality recourse and effective objective coefficients

Products in constraints cannot be ignored merely because `q_e=0`. Suppose
a supplied matrix `K` satisfies

```text
 D K H_e = H_e        for every relevant product column e. (7)
```

This asks for a right inverse only on these row images; redundant equality
rows and singular `D` are allowed. Set

```text
 a_e = -K H_e d_e,
 kappa_e = q_e-h^T K H_e,
 rho_e = kappa_e d_e,
 t_e = J_e d_e+F a_e.                                    (8)
```

For a batch, use `a^S=sum_{e in I(S)} a_e`. Equations (7) enforce the
equalities in (2). The remaining checks are the finite box and row budgets

```text
 yL <= ybar+sum_{e in I(S)} a_e <= yU,
 sum_{e in I(S)} t_e <= slack,
 v(zbar)+sum_{e in I(S)} rho_e <= U,                       (9)
```

where `slack=g-G xbar-J wbar-F ybar`. If (9) holds, T1's improvement
ceiling is `delta+sum rho_e`. This proves T3. The coefficient `kappa_e`
is the objective coefficient after the supplied equality repair. It is
an elimination/recourse identity, not an assumed optimal LP multiplier.
No positivity of `rho_e` is required, and signed cancellation is retained.

A more general producer may supply an aggregate `a^S` satisfying (2),
without (7). This can work even when no individual product column has a
repair: two product changes can cancel in an equality. T1 accepts that
aggregate certificate; T3's additive score is a sufficient specialization.

**Constraint-only amplification example.** Fix `x1=x2=1/2` by fixed affine
rows, keep nominal bounds `[0,1]`, let `w=x1*x2`, and impose `y-Mw=0`,
`0<=y<=M`, objective `min y`, `M>0`. The current LP has `w=y=0`, value
zero. A signed endpoint update reaching `x1=1/2` makes `w=1/4`, so the
bound becomes `M/4`. Here `q=0`, `H=-M`, `D=1`, `K=1`, `h=1`, so
`kappa=M`; the repair and the ceiling are exact. A score using only direct
objective coefficients of nonlinear terms misses an arbitrarily large
effect. The constraints and recourse, not graph distance alone, determine
objective relevance.

Conversely, with the fixed equality `y+Mw=0`, objective `y+Mw`, and wide
enough fixed `Y`, the effective coefficient is zero. The objective is
identically zero despite arbitrarily large raw term and row coefficients.
Checking the recourse bounds remains necessary even in this cancellation
case.

## 6. T4: simultaneous screening with cheap row budgets

For a candidate set `S`, let `I=I(S)`. Under (7), suppose

```text
 ybar_j+sum_{e in I} min(0,(a_e)_j) >= yL_j,
 ybar_j+sum_{e in I} max(0,(a_e)_j) <= yU_j,
 sum_{e in I} max(0,(t_e)_r) <= slack_r   for every row r,
 v(zbar)+sum_{e in I} max(0,rho_e) <= U.                   (10)
```

**Theorem T4.** For every `T subset S`, its hybrid witness is feasible and
persistent for OBBT restricted to `T`. Its improvement is at most
`delta+sum_{e in I(T)} rho_e`, and hence at most
`delta+sum_{e in I(S)} max(0,rho_e)`.

*Proof.* `I(T) subset I(S)`. Each partial sum of a scalar collection lies
between the sum of its negative entries and the sum of its positive
entries. Apply this separately to every recourse variable, inequality
row, and the objective. Equations are preserved by (7), so (2) and the
cutoff condition hold for each `T`. T1 proves the rest. QED.

This is a verifiable batch screen with one shared witness and row budgets.
It may be conservative: product sets `I(T)` cannot be arbitrary subsets of
edges, and positive-part budgets discard signed cancellation. Use exact
batch sums (9) when this matters. A maximum-coverage algorithm applied to
the scores would optimize a ceiling, not maximize guaranteed benefit.
Neither T2 nor T4 provides such a selection approximation theorem.

## 7. T5: complete characterization of the fixed-input witness class

The sparse repair above is sufficient. There is also an exact way to say
how much it loses, while keeping `xbar` fixed. Let `CS` be the box obtained
by fixing each selected input to `xbar_i` and leaving the other nominal
bounds at `B`. Define the following LP, called the fixed-input slice:

```text
 minimize c^T xbar+q^T w+h^T y+c0
 subject to (1) at x=xbar, y in Y,
            w_e=xbar_i*xbar_j                   if e in I(S),
            w_e in its old McCormick fiber at xbar otherwise. (12)
```

Write its attained optimum as `Vslice(S,xbar)`, or `+infinity` if empty.
Unlike T1's particular repair, (12) may change an untouched product to
preserve a fixed row. At the fixed input point that product's graph rows
are simply the two fiber bounds, so this is still an LP.

**Theorem T5.** Among all lifted points with input `xbar` that are feasible
in *every* box `C` containing `xbar`, contained in `B`, and unchanged
outside `S`, (12) computes the smallest objective. Such a common witness
with objective at most `U` exists if and only if
`Vslice(S,xbar)<=U`. When it does, it gives the all-future restricted-OBBT
ceiling `Vslice(S,xbar)-Lcert`.

*Proof.* `CS` is the smallest box in this collection, and belongs to the
collection. By lifted monotonicity,
`intersection_C R(C)=R(CS)`: one inclusion uses that `CS` is a member,
and the other uses `CS subset C` for every member. At `x=xbar`, each
product incident to `S` has an input fixed at its endpoint. The four
McCormick rows then force its exact product. Every other product retains
its old fiber, and all other rows are fixed. Thus the fiber of `R(CS)` at
`xbar` is exactly (12). The finite variable bounds imply compactness, so
every nonempty slice attains its minimum. This proves the optimality and
cutoff equivalence. A slice minimizer is a common cutoff witness; the
induction in T1 proves its all-future persistence and ceiling. QED.

This is completeness only for a common witness with this one fixed input
point. Actual OBBT need not visit `CS`; different input points or protected
regions can give stronger ceilings. An infeasible slice does not prove
infeasibility of an actual OBBT trajectory.

**Untouched lifts can be necessary recourse.** Fix four inputs to `1/2`,
with nominal unit intervals, products `w1=x1*x2`, `w2=x3*x4`, equality
`w1=w2`, objective `w1+w2`, and cutoff `1/2`. Initially `w1=w2=0` is
optimal. Selecting only `x1` forces `w1=1/4`. T1's repair that changes
only `w1` fails the equality and is correctly rejected. The slice sets
the untouched `w2` to `1/4` inside its unchanged fiber. Its exact value is
`1/2`, and that is the actual bound after the action. Ignoring the row
would incorrectly cap the gain at `1/4`. This is a concrete reason to
include untouched lifts in a recourse producer when fixed rows couple them.

For objective-only products, under T2's minimizing-fiber choice of wbar
for every nonzero-cost product, if ybar also minimizes the fixed-input
linear recourse objective (in particular both hold if zbar is a current LP optimum),
`Vslice=v(zbar)+Hcov(S)`. Each selected product is forced exact and each
unselected product independently minimizes its signed coefficient, while
the linear recourse is unchanged. Thus T2 is *sharp within this common
fixed-input witness class*, rather than just an arbitrary error estimate.
Its ceiling may still exceed actual OBBT improvement because OBBT can
choose a different input point.

The slice has `|E|-|I(S)|+dim(y)` potentially free variables and the fixed
rows plus interval bounds. Finding its optimum can require another LP;
there is no claim that it is cheaper than the directional LPs it would
screen. A feasible primal slice proposal suffices for a ceiling without
solving it to optimality. T3 supplies a native-algebra proposal, and its
extension to sparse corrections of untouched lifts should check those
fixed fibers as well as the original recourse bounds.

## 8. C1: actual OBBT actions can be complementary

Use four original variables `x1,y1,x2,y2`, each with nominal bounds `[0,1]`,
and fixed affine rows setting all four to `1/2`. Introduce separate
products `w1=x1*y1`, `w2=x2*y2`. Add the valid fixed row
`w1+w2>=1/4`, minimize `w1+w2`, and use cutoff `U=1/2`.
The original nonlinear optimum is `1/2`.

Initially each relaxed product fiber is `[0,1/2]`. Thus the current lower
bound is `1/4`. Action A tightens only `x1` to `1/2` using its coordinate
OBBT; action B tightens only `x2`. Both lower and upper signed directions
are included in each action. In this affine-fixed fixture either signed
endpoint reaching `1/2` already forces the corresponding product to `1/4`;
the stated actions include both for definiteness. After A, `w1=1/4` and `w2` can still be zero,
so the bound remains `1/4`. The analogous statement holds for B. After
both actions, `w1=w2=1/4`, and the bound is `1/2`. These are actual OBBT
outcomes: the affine rows force the stated coordinate supports, and the
cutoff set is nonempty before and after every action.

Writing `benefit(S)=L(B_after_S)-L(B)`, we have

```text
 benefit(empty)=benefit({A})=benefit({B})=0,
 benefit({A,B})=1/4.                                     (11)
```

This violates the submodular inequality. Scaling the objective scales the
violation by any positive rational factor when the cutoff is scaled by
the same factor.

It also defeats an old-dual upper-ceiling shortcut. Write the fixed row as
`1/4-w1-w2<=0`. Lagrangian multiplier one on that row and zero on every
McCormick row gives the constant dual value `1/4`, equal to the current
optimum. Thus there is a valid optimal dual solution assigning zero
weight to every envelope that will change, but their combined tightening
raises the objective. A fixed-matrix old dual gives a lower bound after
strengthening, not the desired upper improvement bound. For changing
McCormick matrices, even continued dual feasibility needs verification.

Finally consider the two old optimal witnesses
`(w1,w2)=(1/4,0)` and `(0,1/4)`. T1 gives a zero ceiling for A using the
first and for B using the second, but every hybrid witness for A and B
together has value `1/2`. The minimum of cached ceilings need not be
submodular, and individual zero ceilings cannot be combined into a zero
ceiling for their union. Every reported ceiling must name its allowed
coordinate set and witness. In particular, these certificates do not
justify permanently discarding both coordinates from all later mixed
action sequences.

## 9. Failed routes, validity boundaries, and next direction

1. **Current dual weights as upper benefit scores.** C1 refutes this even
   without a change in the old objective-optimal value before the joint
   action. A valid repair is a primal upper bound; a stored dual generally
   supplies the opposite side. Uniform multiplier bounds could give a
   sensitivity ceiling only with a separately certified parameter region,
   returning to the existing parametric-LP work.
2. **Raw widths or graph reachability.** Equal nominal widths can have zero
   or large objective effect (§4). A constraint-only product can have
   unbounded objective leverage (§5). Conversely exact affine elimination
   can make a large coefficient irrelevant. Widths, distance, and incidence
   alone are insufficient; they become useful only with the explicit
   error and feasibility data.
3. **All-future conclusions from an arbitrary old feasible point.** The
   graph repair and fixed-row checks are substantive. With fixed
   `x1=x2=1/2` and the row `w<=0`, the old point `w=0` is McCormick feasible
   on `[0,1]^2`, but its exact repaired value `1/4` violates the row.
   Tightening one input to `1/2` proves infeasibility. Ignoring (2) would
   incorrectly certify persistence. This node is intentionally infeasible
   in the original model, so infeasibility is the correct outcome.
4. **Only repairing descendants in a lifted DAG.** Suppose intermediate
   variables satisfy `a=x1*x2`, `b=a*x3`. Replacing `b` by its true
   original-expression value while leaving a relaxed `a` does not set
   `b=a*x3` in the hybrid point. For instance, with all inputs `1/2`, old
   `a=0` is feasible on the first unit-box envelope; the putative true
   `b=1/8` fails any rebuilt second-factor envelope with `x3` fixed to
   `1/2`, because it requires `b=a/2=0`. A DAG extension must repair an
   appropriate ancestor closure or certify its actual parent-value rows.
   Direct-input factor locality cannot be assumed after recursive lifting.
5. **An optimal ceiling predicts profitable LPs.** It does not. A large
   ceiling merely permits a large improvement. A small ceiling certifies
   small strengthening for the named restricted procedure, while an LP
   might still generate valuable dual information or affect later actions.
   Cost-normalizing an upper ceiling gives no performance guarantee.
6. **This construction replaces protected boxes for a complete OBBT run.**
   If `I(S)=E`, every product is repaired to its true value. A feasible
   hybrid is then an original feasible point, so `VS>=f*`, where `f*` is
   the original optimum in this box. Consequently this construction alone
   cannot certify a permanent relaxation floor strictly below `f*` when
   all nonlinear products can be affected. The earlier protected-box
   certificates can do so, because their surviving witness can remain
   relaxed. The potential advantage is inexpensive verification for restricted
   action sets when suitable witnesses and sparse recourse are already
   available. Cheap production or net savings have not been established.
   It is not a stronger universal all-coordinate stopping theorem.

The strongest next direction is to discover **sparse recourse certificates
from native fixed-row elimination**, including untouched lifted variables
whose fixed-input fibers have slack, then maintain the shared row budgets
in (9)–(10). This has a testable premise and a finite verifier:
find sparse corrections, compute their exact effective coefficients, and
count construction plus verification cost against the directional LPs
avoided. Cache several current primal points when already available, but
verify the union of proposed actions; C1 prevents independent zero scores
from being composed. The research question is whether nontrivial batches
with objective ceilings well below the current gap arise at low overhead.
There is no evidence here of a generic solver speedup.

## 10. Arithmetic cost, bit premises, and targeted verification

Assume finite rational data, a supplied feasible rational `zbar`, rational
`Lcert`, and rational corrections or `K`. For bilinear factors each exact
product needs one multiplication; checking one product fiber needs a
constant number of rational operations. Check base feasibility once in
`O(nnz(A,H,D,G,J,F)+m+n+|E|+dim(y))` arithmetic operations, including
the `m` fixed rows even when they are constant. The existing
objective LP or witness producer, and production of `Lcert`, must be
charged separately; they are not free oracle calls.

With coordinate-to-product adjacency lists, constructing `I(S)` costs
`O(|S|+sum_{i in S} deg(i))`, including deduplication. Building those indexes
is charged separately. For T1, computing `d^S` costs `O(|I(S)|)` multiplications, and checking
changed rows uses the corresponding sparse matrix columns plus the cost of
applying the supplied correction. A full recheck is always possible in
linear time in the displayed sparse certificate. Discovery of an aggregate
correction might require an LP and is **not** included in this check cost.

For T3, a supplied `K` is checked on the relevant columns by (7). A dense
`K` can be expensive to form, multiply, and store; no sparse bound is implied.
Alternatively, supply each `a_e` and verify `D a_e=-H_e d_e`, avoiding the
matrix `K`. This is another sufficient certificate, not an equivalence to
one common `K`: for `d_e=0`, a nonzero supplied correction may satisfy the
displayed equation even though `K H_e d_e` must vanish. For these supplied
corrections use the direct objective contribution `q_e*d_e+h^T*a_e` and
their actual row activities. Sparse corrections make per-candidate work
proportional to the actual sparse matrix products for the affected columns
and correction supports, after base checks and construction of incidence
indexes. Merely counting support entries does not charge those products. The
objective-only case needs no recourse search and computes every singleton
score in `O(n+|E|)` arithmetic work, including initialization and output for
isolated coordinates. After the charged discovery of `I(S)`, a batch score
charges each distinct touched edge once. Cached witnesses multiply these
costs by their number.

All verifier expressions are finite products and sums of explicitly encoded
rationals. Their exact bit lengths, including products of denominators in
dot products, are polynomial in the total input/certificate bit length;
therefore verification has polynomial bit cost. This does not bound the
size or discovery cost of a useful `K`, correction, witness pool, or optimal
point. The direct bilinear restriction avoids treating exact transcendental
evaluation as a unit-cost operation. Outward interval certificates could
replace exact data only after feasibility and objective rounding errors
are included explicitly.

The local checker `check_objective_benefit.py` uses only Python's standard
library and `Fraction`. It checks McCormick fiber identities, hybrid
persistence across rational subboxes, equality-recourse amplification and
cancellation, the row-infeasibility rejection, T4 budget boundaries,
necessary untouched-lift recourse in T5, and C1's exact values and old dual.
Finite checks are regression evidence for
these formulas and boundary cases; the proofs above establish the general
statements.

Commands and results are recorded in `VERIFICATION.md`. No project-wide
checks or CI inspection were performed.
