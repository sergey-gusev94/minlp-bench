# Persistent objective ceilings with movable coordinate blocks

2026-10-26. **Two independent full r2 mathematical reviews are complete**
for MB1--MB4, MB-X1/MB-X2 and every supporting/cost claim.
The corrected replicated cutoff and version coverage are recorded in
[ACCEPTED.md](../../reviews/ACCEPTED.md). Repository sources only. No solver integration
or performance claim. This extends the fixed-input witness class of T5;
block fixing, affine substitution, LP optimization and witness persistence
are established ingredients. Novelty and practical value remain open.

The proposed useful contract is one LP that constructs the best persistent
witness with a fixed complement of input coordinates. Selected coordinates
may move when constructing the witness. This can succeed when every repair
at the supplied full input point fails. The LP producer has a charged cost;
a feasible proposal suffices if exact optimality is unnecessary.

## Model and scope

Use the direct-product family of objective-benefit T1/T5: finite input box
`B`, continuous linear recourse `y in Y` with a finite box, products
`w_e=x_i*x_j`, an affine objective `v(x,w,y)`, fixed affine equalities and
inequalities, and four McCormick planes for every declared product. Natural
product range bounds may be included. No recursive product DAG, other
changing auxiliary bounds, new cuts or unmodeled nonlinear factors are
included. Fix a finite rational objective cutoff U and compare the same lifted family
R(C), before adding that cutoff, on nested boxes. Write L(C) for its cutoff
relaxation optimum when nonempty. The current lower certificate satisfies
`Lcert<=L(B)`. The constant-cutoff interpretation needs a valid incumbent
only when a pruning claim is made.

Choose selected input coordinates S such that each product has **at most
one factor occurrence in S**. A selected square is forbidden: its two
occurrences cannot be counted as one. In the ordinary product graph this
means an independent set excluding every vertex with a declared square.
Choose a fixed complement value `a in B_{outside S}`. It can be the complement
of a current LP point; full current-point feasibility is not needed to form
the construction. Linear recourse is free to change during construction.
Later operations change only input bounds in S, retain every point of their
current continuous cutoff relaxation, and keep complement bounds, Y, fixed
rows, objective and cutoff unchanged. Certified outward endpoint updates
satisfy this contract. Integer rounding requires the separate qualification
below.

Let I(S) be the products incident to S. Define P(S,a) by the following rules:

1. `x_{outside S}=a` and `x_S in B_S`.
2. For each `e in I(S)`, put `w_e=x_i*a_j` when i is selected and j is not,
   or the corresponding formula with i,j reversed.
3. For every untouched product, retain its old McCormick fiber at its fixed
   complement inputs. Squares outside S use their actual old square fiber;
   replacing it by the exact square graph range would change the model.
4. Impose every fixed affine row and every recourse bound.

Do not put the cutoff in P; minimize v there and compare its value to U.
After substitution this is an LP. Denote its attained optimum Vmov, or
`+infinity` if it is empty. Bounded input, product and recourse coordinates
make every nonempty P compact.

## MB1: exact characterization of the movable witness class

For each candidate complete input p in B with `p_{outside S}=a`, let C(p) be
the boxes contained in B, unchanged outside S, and containing p. The smallest
member collapses each selected interval to `{p_i}`. A common witness at p
means one lifted point `(p,w,y)` feasible in R(C) for **every** C in C(p).

**Theorem MB1.** P(S,a) is precisely the union, over all such p, of the
common-witness fibers at p. Hence its LP computes the smallest objective
among these witnesses. A common cutoff witness with this fixed complement
exists if and only if `Vmov<=U`.

Proof. For any p, the smallest box C_p belongs to C(p). Lifted nesting gives
`intersection_{C in C(p)} R(C)=R(C_p)`. At the fiber x=p, each touched product
has a selected input fixed to an endpoint and therefore is forced to its
exact product. Each untouched product has unchanged input intervals and
fixed input values, hence exactly its old fiber. Fixed rows and Y are the
same in every box. This proves the fiber identity with rules 1--4.
Taking the union permits selected p to vary. Because each touched product
has only one selected occurrence, its graph equation is affine, so that
union is exactly the single LP P, not a nonconvex union requiring another
relaxation. Compactness proves attainment and the cutoff equivalence. QED.

If the exclusion of internal products/squares is dropped, the union still
has the graph-equation characterization, but it need not be an LP. No
tractability claim is made for that larger class. The empty-S case reduces
to T5 at the supplied complement point. Empty P excludes only this witness
class, not the original feasible set or an actual OBBT trajectory.

## MB2: all-future bound for the declared block

**Theorem MB2.** If a feasible point z* of P has `v(z*)=V<=U`, then every
permitted later box C contains its input p*, its cutoff relaxation is
nonempty, and

```
 Lcert <= L(B) <= L(C) <= V,
 L(C)-L(B) <= V-Lcert,
 U-L(C) >= U-V.
```

Proof. MB1 makes z* feasible in the initial cutoff relaxation. A permitted
update therefore retains p*. Bounds outside S are unchanged. MB1 again
supplies the same complete lifted witness at the new box, so induction
retains it through arbitrarily many such updates. Lifted nesting and a
common objective give the lower value inequality; the feasible witness
gives the upper inequality. The two differences follow by subtraction. QED.

The best ceiling within MB1's fixed-complement class is `Vmov-Lcert` when
Vmov is finite and at most U. An arbitrary feasible LP proposal gives a
weaker ceiling without an optimal solve; validate all rows and the cutoff.
If rounding selected integer coordinates is also allowed, p*_S must satisfy
that integrality. An integral proposed point can still be verified, but a
fractional LP optimum does not establish an integer-rounding certificate.
Other enforced integrality needs its own witness. For exclusion of pruning
at `L>=U-tau`, require `V<U-tau`; equality is insufficient. Nothing here
predicts profitable calls, useful branching information or total solver time.

## MB3: relation to the old fixed-input class

Given any full point xbar in B with outside part a, T5's entire slice at xbar
is P intersected with `x_S=xbar_S`. Thus `Vmov<=Vslice(S,xbar)` when the
latter is finite. This follows by set inclusion, with no optimal-current-
point premise. Strict improvement and feasibility improvement are possible.
The improvement does not dominate certificates with a different complement
or general protected regions. Minimizing over complements is a different,
usually nonlinear problem and is not included.
T5 already permits a different supplied complete input point. Thus this
construction does not enlarge its class when arbitrary input proposals are
allowed; it supplies an LP producer that optimizes the chosen block with
its complement fixed. The strict comparison below is with T5 evaluated at
the one original supplied xbar, not every possible T5 proposal.

## MB-X1: failure of fixed-input repair, zero movable ceiling

Let x1,x2 be in [0,1], s,t in [1/4,3/4], w=x1*x2, q=s*t,
with fixed rows `w>=1/2`, `s+t=1`, objective `min x1-q`, and cutoff U=1/4.
There is no affine row fixing an individual nonlinear input. The original
optimum is 1/4: w>=1/2 and x2<=1 imply x1>=1/2, while s+t=1 implies
q<=1/4. Equality is attained at `(x1,x2,s,t)=(1/2,1,1/2,1/2)`.

The current McCormick LP has optimum 3/16, attained at
`x1=x2=s=t=1/2`, `w=1/2`, `q=5/16`. Indeed w<=x1 gives x1>=1/2;
adding the two upper q planes and using s+t=1 gives q<=5/16.
The displayed point attains both bounds and satisfies the cutoff.

Take S={x2}, a=(x1,s,t)=(1/2,1/2,1/2). T5's fixed-input slice is empty:
it forces w=1/4, contradicting w>=1/2. P instead chooses x2=1, w=1/2,
and retains q=5/16. Thus Vmov=3/16 and MB2 certifies **zero objective
improvement through all future permitted updates in x2**, below the original
optimum 1/4. The witness deliberately keeps q relaxed.

Repeating the (x1,x2,w) block r times, summing its x1 terms, and keeping one
(s,t,q) block gives S of size r with the same mechanism: original optimum
`r/2-1/4`, LP and movable ceiling value `r/2-5/16`; every fixed-input slice
touching one of the displayed half-valued x2 inputs fails. Use the replicated incumbent cutoff
`U_r=r/2-1/4` and lower certificate `Lcert_r=r/2-5/16`. The earlier
single-block cutoff 1/4 is not retained when r changes. The displayed
movable value lies below U_r by 1/16, so the replicated cutoff witness is
feasible. One generic block LP can certify the whole selected set.
This is an algebraic family, not
evidence that the LP producer beats good propagation: after fixing each
complement, its repair is the elementary ratio x2=w/x1=1. A native
postprocessor may produce exactly the same witness with linear work.

## MB-X2: a fixed-input forest need not survive substitution

The fixed-input side rows `w1+y=0`, `w2+y=0` form a forest on w1,w2,y.
Let w1=z*a, w2=z*b and S={z}, with fixed complement a=1,b=2. Substitution
gives `z+y=0`, `2z+y=0`. Their row-variable incidence is a four-cycle.
The equalities are individually one factor each. Accordingly, a forest
before this movable substitution does **not** automatically authorize FM.
Recognize the reduced incidence graph afresh; even a small selected block
may introduce cycles. This example is feasible at z=y=0 and makes no
hardness claim about the two-row system.

## MB4: explicit cost and practical use

Let H count input coordinates, products, recourse coordinates, fixed rows
including constants, listed coefficient entries before zero removal and
their bounds. Recognize
the selected-occurrence condition and compute touched products in O(H) graph
work from explicitly supplied S membership. Forming product fibers, making
affine substitutions and combining repeated coefficients takes O(H)
rational arithmetic with indexed row workspaces and stage marks. This
includes initialization, constant rows, and zero coefficients; index setup
is charged. Deterministic comparison-based grouping can instead be charged
O(H log(2+H)). The substituted LP has at most
`|S|+|E outside I(S)|+dim(y)` potentially free variables and O(H) listed data.
The original input point can be reconstructed in O(H) work. A supplied
candidate is validated in O(H) arithmetic; an optimal certificate must
additionally be produced and checked. LP solving is not included in this
assembly/verification bound.

For finite rational input/complement, substitution uses bounded-degree
products and polynomially many sums, so its encoding length is polynomial
in their total supplied bit length. Standard rational LP primal/dual
certificates have polynomial size and are checkable in polynomial bit time.
This is not a constant-bit arithmetic promise or a cheap producer theorem.
If the **reduced** side incidence is a forest, the FM oracle can be used
conditionally on FM's separate validity/complexity reviews, with its own
resulting input size/bit length and dense objective cutoff contract.

A proposed use is to screen one large independent coordinate block with
one native-information repair LP or feasible proposal before repeated
directional work. Compare all discovery, assembly, solve, validation and
output work to the endpoint LPs actually avoided. Neither the r-fold example
nor fewer nominal LPs proves a net saving. Choosing S, finding a good
complement, mixed future blocks, changes in cutoff/rows, and practical
advantage over existing primal repair/propagation remain open.
