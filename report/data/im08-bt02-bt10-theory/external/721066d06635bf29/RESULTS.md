# A lower objective floor leaves the entire q projection unchanged

2026-10-27. **FP0--FP6 and every supporting proof, schema check, example,
cache, operator and cost claim remain 0/2 full independent mathematical/
issue reviews.** The parent must obtain a fresh complete pair. Research
uses only repository sources; no LP, original solve or numerical proposal
was acquired for this package.

On the complete retained sppb0pq relaxation, adding a lower objective row
`v>=T` with `T<=min(U,0)` does **not change the entire joint projection of
q** from the current upper-sublevel LP `v<=U`. This holds on every box of
q bounds contained in their nominal boxes, with the other declared rows
and non-q bounds unchanged. Consequently the exact q-only OBBT map is
unchanged by this added row, even as q envelopes rebuild. The objective
minimum can increase substantially, and non-q projections can change.

This is a scoped convexity/zero-flow consequence with an explicit actual-
model/operator/cache contract, not a new convexity principle or evidence
of faster solving. It relies on a universally checked section `(q,0)`
that is feasible before the upper cutoff and has objective zero. No strict
interior point, useful face oracle or root optimum is needed for that
schema. The actual cutoff U=-40835 is negative; the zero-flow reference
need not itself satisfy it. A carefully chosen convex combination satisfies
both objective rows while preserving q exactly.

The previously reviewed OG-valid floor `T=Lcert+4` therefore raises the
nominal objective minimum to T but cannot by itself tighten any q support
in the declared LP. Four existing points can be transformed without a new
LP to preserve 114 already certified raw-endpoint directions after that
floor is installed. No new endpoint filters or net solver savings are
claimed. Changing partner-flow/lift bounds, rows or the upper cutoff is
outside that conclusion.

## FP0. The abstract zero-flow-section contract

Write a lifted point as `(q,z)`, where q is the selected coordinate block
and z contains every other variable, including physical flows and path
lifts. On a given q box C let R(C) be a compact convex set, with a fixed
affine objective v. Require

```
(q,z) in R(C)  ==>  (q,0) in R(C) and v(q,0)=0.       (FP0.1)
```

This is a uniform **same-q** section, not merely the existence of one
feasible zero-flow point at a favorable q. The supplied point can have
nonzero q, for example pool simplexes sum to one. There is no implication
that `(0,0)` is feasible or that `(q,0)` satisfies a negative upper cutoff.

For finite real T,U define

```
K_U(C)={p in R(C):v(p)<=U},
K_[T,U](C)={p in R(C):T<=v(p)<=U}.                  (FP0.2)
```

Assume `T<=min(U,0)`. Rational data and rational supplied points give the
exact rational constructions below. Compactness supplies attained
extrema where they are claimed; the pointwise projection argument itself
requires only convexity and the section property.

## FP1. Joint projection equality and a constructive map

**Theorem FP1.** Under FP0,

```
projection_q K_U(C) = projection_q K_[T,U](C).       (FP1.1)
```

For any supplied p=(q,z) in K_U(C), the following full point has the same
q and belongs to K_[T,U](C):

```
if v(p)>=T: use p;
otherwise: alpha=T/v(p), use (q,alpha*z).            (FP1.2)
```

*Proof.* The right set is contained in the left, giving one inclusion.
For the reverse, start with any p in the left set. If v(p)>=T it already
works. Otherwise `v(p)<T<=0`, hence v(p)<0, so the division is defined and
`0<=alpha<1`. Both p and `(q,0)` lie in the **uncut** convex set R(C).
Their combination `(q,alpha*z)` therefore lies there, with objective
`alpha*v(p)+(1-alpha)*0=T<=U`. Its q is unchanged. This proves the reverse
inclusion and the formula. Empty sets require no special existence premise:
if the left is empty both are empty, and a point on the left constructs
one on the right. QED.

T=0 is included: a below-floor point maps to its zero-flow section with
alpha0. A point with objective zero is kept, so no zero division occurs.
If U>=0 then the zero section itself is upper-cutoff feasible for every
q represented in R(C), and the same equality still holds. No strict
cutoff margin or positive flow is assumed.

The result concerns the **entire correlated q vector**, not merely equality
of each interval endpoint. It does not preserve z, its projection, primal
optimality for the economic objective, or an arbitrary LP basis.

## FP2. Universal raw schema for all 174 q in retained sppb0pq

Use the exact full model built by frozen
`reviews/inputs/retained-coupled-protection-r1/model.py`, main SHA256
`d226be472728daf2df506fc8df0ac068fe3fd5e84cf61659557b3e2bcee4623f`.
It imports the pinned full RCE/RCR constructors and raw exact decoder.
The complete matrix fingerprint is
`85e10fe73f2e82b6dbaa323f4165e3b2d893ae68efd7afe353ceb3c54e6ddfec`.
The source is the retained exact-decimal `pooling_sppb0pq.osil`, SHA256
`59c425121fcc924c77eda60e7f3b5f67b1f7f36ab533dd285f7e72099e9e0851`.

There are 1,537 continuous fields, partitioned into 174 q and 1,363 non-q
fields (210 physical/affine flows and 1,153 W products). The original 1,957
rows consist of 1,153 distinct definitions W=q*y and 804 affine rows.
The entire 5,705-row LP contains all804 affine rows, 4,612 McCormick planes,
115 column equalities and **all174** fixed pool-capacity RLT rows. No row,
source/quality coupling or formerly omitted target is dropped. All indices
are zero-based raw OSiL indices.

The new checker independently compares **every** actual generated row to
its raw/template identity and verifies this exhaustive schema:

1. The only raw affine rows containing q are the17 disjoint unit pool
   simplexes. They contain no z. All174 q nominal boxes are[0,1].
2. The other787 raw affine rows contain only z. Every finite lower side
   is at most zero and every finite upper side is at least zero, so z=0
   satisfies them. All original non-q box lower endpoints are zero and
   upper endpoints are finite and nonnegative.
3. Every product is a unique distinct direct W=q*y, with y a non-q outlet,
   and all products/operands are accounted for. Every column equality is
   `sum W-y=0`. Every fixed RLT is `sum W-P*q<=0` with checked P>=0.
4. Every q objective coefficient is zero, and the raw objective constant
   is zero, checked directly in the XML as well as the model objective.

Let C be **any** collection of closed q subintervals contained in their
nominal boxes. Keep all non-q bounds nominal, all raw/column/RLT rows fixed,
and rebuild all incident ordinary McCormick planes on C. A q-branch box
also fits this geometric definition. If its simplexes have no feasible q,
R(C) is empty and FP1 remains valid.

For any q in C satisfying the pool simplexes, set every z field to zero.
Raw flow rows, non-q boxes and column equalities hold. RLT rows become
`-P*q<=0`, valid since q>=0. For W=q*y with q in[l,u] and y in[0,b], the
four planes at y=W=0 reduce to

```
0>=0;       0>=b*(q-u);
0<=b*(q-l); 0<=0.
```

They hold at every q in its interval. Optional natural W clipping has
lower endpoint0 and nonnegative upper endpoint, so does not remove this
section; it is also redundant for the declared nonnegative product boxes.
The objective is zero. Thus FP0.1 holds **uniformly for every q box C**.
This proof is by exhaustive row classes and symbolic endpoint inequalities,
not an inference from a few feasible points. The LP remains compact and
convex. Finite zero-section tests in the checker are supplementary.

Additional raw demand lower bounds, coupled q costs, fixed positive flow
lower bounds, extra hulls/cuts or different generated rows must pass a new
schema check. The theorem is not transferred to a model merely because
its filename or physical topology says pooling.

## FP3. Exact q support operators and matched trajectories

For a nonempty K_U(C), the finite q bounds and compactness give attained
min/max supports for every q coordinate. FP1 implies each is identical
with and without the lower floor. If the upper-sublevel set is empty,
both models detect emptiness; there is no finite endpoint support to claim.
Every linear objective supported only on q has the same feasible value
set. Taking all coordinate supports therefore yields the same exact
parallel q-OBBT map.

For a prescribed serial schedule that chooses only q coordinates/sides,
use the same initial q box, same upper U, same other boxes and rows, and
exact support extrema at each step. At the first box both support values
agree. Install the identical endpoint, rebuild the corresponding q planes,
and apply FP2/FP1 at that new common box. Induction gives identical exact
q-bound trajectories through every finite prefix, including matching
emptiness outcomes. Parallel rounds follow by the same argument. Any
sequence of lower floors satisfying `T_j<=min(U,0)` can be compared this
way to the no-floor map at the same boxes.

This is an operator identity, not a policy or runtime identity. It does
not cover a schedule chosen from changed bases, LVBs, numerical statuses
or economic values; different upper cutoffs; integer/original-valid
rounding routines; non-q bounds or partner-envelope rebuilds; new cuts or
stronger regenerated rows. It does not assert that q-only OBBT is useless:
its common map can still tighten q and change the economic relaxation.
It says that adding this lower floor alone does not change that q map.

## FP4. Reusing already certified q support data

Suppose a stored nominal/no-floor upper-cutoff support problem has a valid
outer certificate and an attaining primal p. Add `-v<=-T` with the same
C,U and other data. Its old dual/outer certificate remains valid with
multiplier zero on the new row; FP1.2 transforms p into a feasible point
retaining exactly the same q vector and directional value. Consequently
its old exact support is still certified, without another support LP.
The original cache acquisition and validation remain paid work.

For a raw endpoint attainer, the corresponding trivial variable-bound
certificate already supplies the matching outer bound. The same rule
preserves that exact current-round endpoint filter after the lower floor
is added. It is not a persistent protected-box certificate by itself.

Across **replacement** of one lower floor by another admissible lower
floor, FP1 proves equality of the true support values. Retain a nominal
outer certificate or use the projection theorem as a semantic certificate
of the transferred value. An arbitrary old-floor dual may put a nonzero
price on its old row; simply zeroing that price need not retain dual
stationarity or its exact bound. No identical dual/LVB representation is
promised. This distinction is illustrated in FP6.

If the cache has approximate optimality brackets rather than exact support,
its primal point must still have **validated exact feasibility**. Approximate
row feasibility is insufficient; scaling cannot automatically repair an
arbitrary residual. With a validated feasible primal and valid outer bound,
those bounds retain the same certified precision under the stated nominal
row embedding and primal transformation. A later solve may still improve
certification of the unchanged true extremum or acquire useful dual
information. No claim says an approximate solve can always be skipped,
that a baseline always recomputes2n cold LPs, or that net time is saved.

## FP5. Economic minimum and retained cached examples

Let `ell(C)=min_R(C) v` when R(C) is nonempty. Its zero section gives
ell(C)<=0. If K_U(C) is nonempty, ell(C)<=U and its optimum is ell(C).
For an admissible floor,

```
min_K_[T,U](C) v = max(ell(C),T).                   (FP5.1)
```

Indeed every feasible value is at least both lower quantities. If
ell(C)>=T, a minimizing point is retained. Otherwise ell(C)<T<=0 and
FP1.2 scales its minimizer to value exactly T. Compactness supplies the
minimizer. If R(C) or K_U(C) is empty, there is no finite minimum in this
statement; both upper/floor slices are empty. When ell(C)=0, any admissible
floor is at most it and no division is needed.

Thus a lower objective floor can raise the economic LP value while leaving
all q-domain information unchanged. On the actual nominal model the
reviewed lower certificate is

```
Lcert=-499909896036266595911038569027629
       /10995116277760000000000000000,
T=Lcert+4
 =-499865915571155555911038569027629
   /10995116277760000000000000000.
```

OG independently proves every original feasible objective is greater than
T, so adding `v>=T` is original-valid. The supplied nominal primal value
V is below T and at most U=-40835; the checker replays all rows and the
entire lower-certificate coefficient/residual identity. Hence nominal
ell<=V<T<=U<0. Formula FP5.1 gives floor minimum exactly T, without an
original solve or a new LP. This reproduces the already reviewed CP lower-
cut value conclusion; the new distinction is preservation of the entire
q vector/projection rather than mixing points with different q values.

For a concrete cache transformation, reconstruct only these four existing
frozen points: the RCE root, and AS representatives attaining q99 lower0,
q144 lower0, and q59 upper1. Their non-q fields are the root's; their q
patches are supplied in frozen AS replay.json. All four have actual value
V and pass all1,537 boxes and5,705 rows. The root covers111 raw q lower
bounds. Together they cover113 lower bounds and q59's upper bound, giving
114 already certified exact q directions.

Apply the common factor alpha=T/V≈0.9999120232175897 to **every** non-q
field, leaving all174 q unchanged. Its numerator/denominator have1,310/
1,310 bits. All four expanded transformed points are replayed against every
actual bound/row, the lower floor and upper cutoff, at value exactly T.
Every old raw q endpoint remains attained. examples.json records the full
source identities, compact q patches, alpha and coverage lists; no new
q endpoint filter is claimed. All original cache/face acquisition costs
remain outside the transformation cost.

The general theorem does not depend on these points, OG's gap proof, an
AS optimal-face premise or a selected q85 face. The actual floor's original
validity uses OG; the projection statement itself holds for every admissible
scalar T, whether or not someone chooses to add it as an original-valid
cut. No unfrozen cut-retargeting/frontier package is used as a premise.

**Composition with the reviewed q85 protected interval.** The accepted
frozen CP core protects P=[0,1/20] under every permitted old-LP-sound
q85-only prefix, retaining all other boxes nominal. On any retained box I
its uncut minimum satisfies `Lcert<=ell(I)<=V`. OG puts every genuine
original-incumbent cutoff above the CP face threshold. These are explicit
reviewed CP/OG dependencies, not newly acquired points or an assumed face
oracle.

Start from the nominal q85 interval or a current q85 interval containing
P, with all other boxes nominal. This composition cannot restore P after
a prior singleton or other phase has already removed part of it. Now
install any original-valid floor T satisfying `T<=min(U,0)`, retain the
same declared rows/non-q bounds, and let a q85 bound update be sound for
the **new** floor LP. FP1 says its q85 projection equals the old upper-
sublevel projection on that same I,U, so this bound update is also sound
for the old q85 projection. The old CP endpoint-retention induction
therefore still retains P. This argument permits changing admissible floors
and genuine upper cutoffs between updates; it does not assert identical
policy-selected schedules when those data change.

At every such stage FP5.1 gives

```
max(Lcert,T) <= new minimum =max(ell(I),T) <=max(V,T).
```

In particular, for a fixed admissible T>=V the value is **exactly T at
every finite q85-only prefix**, so those bound updates add zero economic
value in the floor-augmented family. If floors are changed, their own
changes in T must not be attributed to q85 tightening. For T<V a remaining
q85-only value ceiling is at most `V-max(Lcert,T)<=V-Lcert<1e-7`.
The optional CP nonfactor/zero-factor bound-update mask is **not** inherited;
all bounds other than q85 remain nominal here. No unfrozen cut-retargeting
result is used. This is a composition of the proved projection/value
statements with the existing protected-interval theorem, not a new generic
protection principle or a claim about all coordinates/cuts.

## FP6. Failure boundaries and complete costs

Each omitted assumption below can matter; these are scope counterexamples,
not a claim that every model outside FP0 must fail.

- **No zero-flow section.** Let q in[0,1], y=1+q and v=-y, with U=-1 and
  T=-3/2. Before the floor every q is feasible; after it, y<=3/2 forces
  q<=1/2. The positive flow demand excludes the required section.
- **q objective cost.** On the unit square use v=-q-y, U=-1/2,T=-3/4.
  Its geometric zero-flow section exists, but its value is -q, not0.
  The old q projection is[0,1] (choose y=max(0,1/2-q)); the new one is
  [0,3/4], because q+y<=3/4 is necessary and that choice suffices there.
- **A positive floor.** On0<=q,y<=1 with q+y<=1, v=y,U=1,T=1/2,
  the old q projection is[0,1], while the new one is[0,1/2]. This model
  has a zero-value section, but T>0 is outside the guarantee.
- **Changed upper cutoff.** On0<=y<=q<=1 with v=-y, changing U from-1/4
  to-3/4 changes the q projection from[1/4,1] to[3/4,1]. Same-q radial
  scaling that raises v cannot repair an arbitrary tighter upper cutoff.
- **Non-q projection and economic value.** On the unit square with v=-y,
  U=0,T=-1/2, q remains[0,1], y shrinks from[0,1] to[0,1/2], and the
  minimum rises from-1 to-1/2.
- **Missing convexity/segment closure.** If y is restricted to{0,1}, with
  q in[0,1], v=-y,U=-1/4,T=-1/2, the old slice is nonempty but the band
  is empty. Its zero section alone is insufficient; arbitrary integrality
  or original-valid nonlinear deductions are not the LP operator here.
- **Incompatible or empty cutoffs.** If T>U the band is empty despite
  a potentially nonempty old slice. A valid lower bound above an incumbent
  can prune the node; that closing-cut case is outside invariance. If both are empty there are no finite endpoint
  supports. FP1 explicitly requires the scalar domain and covers emptiness.
- **Arbitrary old-floor dual prices.** On the unit square, v=-y,U=0,Told=0,
  maximize q. Unit prices on q<=1,-y<=0,y<=0 give a stationary optimal
  upper certificate1. Replacing the floor by Tnew=-1/2 makes the last RHS
  1/2; the same prices yield the weaker bound3/2. Zeroing only its price
  instead leaves coefficient(q,y)=(1,-1), not the objective(1,0). The
  nominal bound-only certificate has the claimed zero-multiplier embedding.

**Paid work and encodings.** Let H count all raw and actually expanded
variables, product/row/coefficient/bound/objective/index/provenance entries,
including zeros and repetitions before normalization. Let N be the complete
lifted dimension and Q the q count. Given indexed explicit native row roles,
the zero-section schema can be checked by reading every actual source row
and comparing every generated row once in `O(H+N)` rational/index work and
storage. This is a schema-validation contract, not a free arbitrary nonlinear
frontend or proof that the retained constructor sorts/indexes in linear
time. Its actual parsing, sort/name work, source bytes/fingerprints and
external lower/cache certificate acquisition/validation remain charged.
The concrete validator constructs each RLT template by rescanning its pool
path list for each q, so that stage pays sum_p |Q_p| |paths_p| candidate-path
visits; parsing, sorting, hashing and JSON encoding also pay their actual
costs. The O(H+N) statement is the indexed schema-checking contract, not a
whole-helper runtime bound.

Given the validated schema and one supplied complete upper-cutoff point,
objective evaluation, the exact alpha and materialization cost O(Hobj+N)
arithmetic, with Hobj the actual objective entries; full raw replay adds
O(H). For k cached points, producing k full scaled vectors costs its actual
O(kN) output plus objective/replay work, not a constant-cost cache handle.
A compact handle references the immutable point, unchanged q and one alpha;
its source acquisition, encoding and later expansion/query costs are paid.
Old support duals are not generated for free by this theorem. No new support
LP is needed solely to apply the proved transformation to already certified
supports; no stronger blanket savings comparison is made.

Let L include actual raw coefficients, C endpoints, floor/cutoff, cached
points and certificates. Reading costs its actual bit length. A finite
objective dot product has polynomial exact encoding. If scaling is needed,
v<T<=0 proves a nonzero denominator; reduced rational T/v has polynomial
encoding in L and the point/objective size. Each scaled field is one product,
and every row replay a finite rational sum. Thus exact verification and
output have polynomial bit cost/size, with actual large operands charged.
The arithmetic count is not a linear bit-time, numerical robustness,
conditioning or constant-size-rational claim.

All FP0--FP6 proofs, universal row-role/template checks, cache/value/operator
scope, failure examples, concrete transforms and full cost/bit/output claims
require two complete independent reviews before promotion. Positive author
replay and local-source comparison supply neither review vote. Publication
priority, broad useful prevalence, solver-time savings and identity of
arbitrary dual/LVB/policy behavior remain unestablished.
