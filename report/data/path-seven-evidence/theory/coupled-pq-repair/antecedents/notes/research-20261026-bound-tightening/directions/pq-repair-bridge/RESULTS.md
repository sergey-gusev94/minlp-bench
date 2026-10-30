# A margin-preserving PQ repair producer

2026-10-26. **PB0--PB6, PB1Q, PB-X0--PB-X2 and every supporting claim,
cost and retained-file conclusion have two independent full mathematical
passes for frozen r1.** See `../../reviews/ACCEPTED.md` for exact version
coverage and the concurrent PR overlap. Nothing below establishes publication priority, common model fit,
useful pass frequency, numerical robustness or solver savings.

The candidate useful increment is a linear-work producer and validator for
**whole-pool input blocks (proportions and outlet flows)** in a termwise PQ
relaxation, with a proportions-only specialization when column consistency
already holds. It retains
every listed affine source-capacity, quality and RLT row. It does not need
a forest, a bounded cycle rank, a bounded attribute count or a constant
residual objective. Standard additive path economics is preserved by a
margin identity even though its individual path coefficients are nonzero.
This is a sufficient point producer for the old MB/T5 witness class, not
the full fixed-input LP optimum or an equivalence between P and PQ relaxations.

The producer is elementary proportional rebalancing. Margin preservation,
transportation cost potentials, sparse patch evaluation and T5 persistence
are existing principles. The contribution question concerns their concrete
PQ input, acquisition and shared-validation contract, rather than a new
normalization or protection theorem. See LOCAL-AUDIT.md for the comparison.

## PB0. Literal input and projection

For each explicitly declared pool l, let I_l and J_l be nonempty lists of
sources and physical outlets. Require the complete rectangular set of
distinct path variables

```
W_ilj = q_il * y_lj,       i in I_l, j in J_l.
```

There is one q coordinate per source--pool pair and one y per pool outlet.
No q or W belongs to two pools. Physical outlets with the same terminal
remain distinct coordinates; their terminal rows may overlap arbitrarily.
All q and y are continuous direct nonlinear inputs; W is its named product
lift, not another original coordinate whose bounds may later tighten.
Other original coordinates and bounded affine recourse are permitted and
remain fixed at their baseline values. No recursive products, STP second
product descriptions, unidentified aliases or pool-to-pool products are
included. Unsupported mappings are UNCLASSIFIED, not infeasible.

All data are rational and all variable boxes finite. For every q require
`0 <= a_il <= q_il <= b_il <= 1`. Every outlet has nonnegative bounds
`0 <= c_lj <= y_lj <= d_lj`. Use all four McCormick planes for each product
on these declared boxes, with any natural product bounds and explicitly
listed unary W restrictions. Keep **all** explicitly listed fixed affine
rows and the affine objective; there is no sign, arity, graph or attribute
restriction on these rows. In particular they may include source and pool
capacities, terminal qualities, column consistency and PQ/RLT strengthening.
They must not silently be deleted or assumed preserved from a name.

Supply an exact current feasible relaxation point zbar, checked against
every row, variable bound, product fiber and a fixed cutoff U. The main
producer does **not** require the pointwise column identities

```
sum_i Wbar_ilj = ybar_lj.                              (PB0.1)
```

These are part of strengthened PQ, but are absent as raw equalities in the
five inspected named PQ files. They are required only for the proportions-
only specialization below, and must then be checked at the supplied point.
Missing identities are not inferred from a filename or from the nonlinear
equalities that were relaxed. The main producer instead repairs y as well.
The original simplex `sum_i q_il=1` is checked among the model's rows.
The construction would also create a simplex vector without relying on
the old simplex's algebra, but does not excuse an invalid supplied baseline.

Only q and y bounds of a selected set of complete pool blocks may tighten in
the future. In the proportions-only variant only q bounds may tighten.
All W unary bounds, other variable bounds, fixed affine rows,
objective and cutoff remain unchanged. Strengthenings rebuilt from changing
bounds, nonlinear local hulls and new cuts are outside this fixed-row
contract unless their own persistence is proved. Fixed affine RLT rows are
included; arbitrary bound-dependent RLT regeneration is not.

## PB1. Canonical input acquisition and preserved path margins

For a pool let

```
A_il = sum_j Wbar_ilj.
C_lj = sum_i Wbar_ilj,
T_l = sum_i A_il = sum_j C_lj.
```

When `T_l>0`, define `r_il=A_il/T_l` and the canonical patch

```
qhat_il = r_il, yhat_lj=C_lj, What_ilj=r_il*C_lj.       (PB1.1)
```

When `T_l=0`, use `qhat_il=qbar_il`, `yhat_lj=0` and `What_ilj=0`.

**PB1.** The canonical y lies in its original boxes. The canonical q lies
in the unit simplex; it lies in the original q boxes automatically when
all those boxes are [0,1], and otherwise must be explicitly checked. Each
What is nonnegative and graph-exact at the **new q and y**. Both path
margins are preserved:

```
sum_j What_ilj = A_il,       sum_i What_ilj = C_lj.     (PB1.2)
```

For positive T, (PB1.1) is the unique graph-exact pool preserving both W
margins **and satisfying column consistency at its new y**. Thus it is
complete in that margin-preserving class, not among all MB/T5 repairs.

*Proof.* Write q in [a,b], y in [c,d]. McCormick at the baseline gives

```
Wbar >= a*ybar+c*(qbar-a) = c*qbar+a*(ybar-c) >= c*qbar,
Wbar <= a*ybar+d*(qbar-a) = d*qbar+a*(ybar-d) <= d*qbar.
```

Summing over sources and using the checked old simplex shows
`c_lj <= C_lj <= d_lj`. Nonnegativity also follows. At positive T the
nonnegative row margins sum to T, so r is in the unit simplex; (PB1.2)
follows by summation. A graph-exact point satisfying column consistency
has yhat=C and row margin qhat*T, proving uniqueness. At T=0 every old W
and every C is zero; the proved column-bound property allows yhat=0, and
the old q remains an in-box simplex vector. No division by zero occurs.

**Proportions-only specialization PB1Q.** If (PB0.1) holds, then C=ybar
and T=sum ybar, so the main producer leaves outlets unchanged. Moreover
its q lies even in arbitrary narrowed original q boxes. Two other forms
of the planes give

```
Wbar >= a*ybar + c*(qbar-a) >= a*ybar,
Wbar <= b*ybar + c*(qbar-b) <= b*ybar,                 (PB1.3)
```

since c is nonnegative and qbar is in its box. Summing over j yields
`a*T<=A<=b*T`. Division by positive T proves the strengthened in-box
property. The zero-throughput convention is already covered above.

Without column consistency narrowed q boxes really can reject the main
producer: take one outlet ybar=1/5, qbar=(1/5,2/5,2/5), q boxes
[(3/20,1/4),(1/5,3/5),(1/5,3/5)], y box [0,1], and Wbar=(3/100,3/25,3/25).
Every old fiber passes, but C=27/100 and r_1=1/9<3/20. The producer must
reject this canonical patch; no infeasibility of other repairs follows.

Graph-exact points are in all four McCormick planes on any containing box.
But their new What must still satisfy all separately supplied W bounds and
affine rows. PB1 does not assert these checks pass. In particular one must
**not** demand that What lie in the old fiber at qbar: the original q value
has changed. PB-X1 exhibits a strict false rejection by that test.

## PB2. The economics and capacity bridge, with exact limits

**PB2(a).** Every affine function depending on a pool's W only through its
row margins and column margins has the same value before and after its
canonical patch. Consequently source totals, intake totals, pool totals
and terminal mass totals expressed in these margins are preserved, as are
their listed lower/upper capacity rows. This holds across arbitrary shared
source and terminal topology. This statement requires all other terms of
the row to be fixed: direct q/y coefficients of the main producer must be
included in the PB3 delta test, not silently treated as unchanged.

In particular suppose the path cost coefficients on each pool satisfy

```
k_ilj = alpha_il + beta_lj,                            (PB2.1)
```

and there are no q **or y** coefficients in the objective. Other objective
terms are unchanged. Then the complete objective equals vbar under **every**
combination of canonical pool patches. It may be a nonconstant global
objective; nothing says source totals are fixed by the model or that a
generic repair has constant cost. Only these particular patches preserve
their current source--pool totals and outlet totals.

*Proof.* Expand an affine margin function into sums of A and C and apply
(PB1.2). For costs,
`sum_ij k_ij*What_ij = sum_i alpha_i*A_i + sum_j beta_j*C_j`, exactly
the same expression as for Wbar. Summing the disjoint pool identities
proves the objective statement. Original capacity rows that do not have
this stated form are tested under PB3 rather than declared preserved.
In PB1Q, y is unchanged, so direct y objective terms also remain unchanged.
Arbitrary direct y economics in the main producer are explicitly charged
in delta_0l; additive W coefficients do not cancel those terms.

**PB2(b).** On a complete rectangle, (PB2.1) is equivalent to

```
k_ij-k_ij0-k_i0j+k_i0j0 = 0 for every i,j.             (PB2.2)
```

Choose one source i0 and outlet j0; set `alpha_i=k_ij0` and
`beta_j=k_i0j-k_i0j0`. This proves sufficiency and tests the property with
O(|I||J|) exact operations. Necessity follows by substitution. Moreover
(PB2.1) characterizes the linear functionals constant on every pair of
nonnegative matrices with common row/column margins: necessity follows by
the signed 2x2 rectangle perturbation of any strictly positive matrix;
sufficiency is PB2(a). For a one-row or one-column rectangle the condition
is vacuous and every coefficient array is additive. This is the classical
transportation-potential characterization, included to avoid assuming
economic cancellation for arbitrary path costs. If it fails, PB3 still
computes the actual objective delta and uses it in the cutoff and ceiling.

Terminal **quality** rows depend on source composition within each outlet
and need not be preserved. Individual path bounds, q-dependent activation
rows and general RLT inequalities need not be preserved either. Every one
is retained and evaluated. No P concentration or P fiber is manufactured,
and no comparison of the strengths of P and PQ relaxations is asserted.

## PB3. Shared exact validation of all individual pool patches

Let each pool patch change only its q, y and W coordinates (q and W for
PB1Q). These coordinate
sets are disjoint across pools. For fixed affine row r, write `h_r(z)` for
its complete left side, `b_r^- <= h_r <= b_r^+` for its range, and let

```
delta_rl = sum_(v in patch l) h_rv*(zhat_v-zbar_v).
delta_0l = the same sum with objective coefficients.   (PB3.1)
```

Missing one-sided bounds are symbolic; no infinity subtraction is needed.
Bound checks on changed q, y and W are assigned locally to the unique pool.
By PB1 the generated McCormick rows pass at the new graph point; all
unchanged product rows retain their baseline values. All baseline checks
must pass first.

**PB3.** A pool's canonical full point passes precisely when its local
changed-variable bounds pass and, for every row touched by that pool,

```
b_r^- <= h_r(zbar)+delta_rl <= b_r^+,
vbar+delta_0l <= U.                                    (PB3.2)
```

These are necessary and sufficient for feasibility of **this canonical
point** in the declared current relaxation. All singleton pool flags,
objective values, compact changed-coordinate patches and row deltas cost
O(H) rational/index operations and O(H) storage in total under PB6. They
are not independent LP calls, nor a completeness claim for all possible
feasible repairs. A rejected canonical point may have another good repair.

*Proof.* Every modified coordinate belongs to one pool. An affine row at
the single patched point differs from its checked baseline by exactly
(PB3.1). Untouched rows and bounds remain satisfied. PB1 covers every
changed product envelope, and local tests cover each independently supplied
variable bound. This accounts for all declared constraints and cutoff.
For shared cost, scan each explicit raw row once, accumulating its terms
by pool ID. Row-local touched-ID lists let one reset only visited entries;
each distinct touched (row,pool) pair has at least one listed coefficient
entry. Thus there are at most H such pairs even when every quality row
touches many pools. Check every accumulated pair once. Do not scan each
complete row or full point once per pool. Repeated coefficients may be
accumulated without dropping their raw reading cost. All pool patches
together contain one entry per q, y and W and have total size O(H).

## PB4. One chosen joint set and exact all-subset safety of this family

For a supplied pool set S, use all its disjoint canonical patches and leave
every other coordinate at its baseline value. Then, exactly,

```
h_r(zhat(S))=h_r(zbar)+sum_(l in S) delta_rl,
v(zhat(S))=vbar+sum_(l in S) delta_0l.                 (PB4.1)
```

**PB4(a).** Local bound flags and (PB4.1) decide this joint point exactly
in O(H) work, or in the number of selected patch entries and selected
row--pool incidences plus touched rows when shared baseline data are reused.
They do not choose the largest feasible S or classify every subset.
Individual passes do not in general compose; see PB-X2.

**PB4(b).** For a supplied family B of pools whose local bounds all pass,
**every subset S of B** has a feasible canonical point if and only if,
for every row with a finite corresponding side,

```
h_r(zbar)+sum_(l in B) max(0,delta_rl) <= b_r^+,
h_r(zbar)+sum_(l in B) min(0,delta_rl) >= b_r^-,
vbar+sum_(l in B) max(0,delta_0l) <= U.                (PB4.2)
```

These exact all-subset conditions for this prescribed disjoint patch
family cost O(H). They are not necessary for the existence of some repair
for every subset, and do not certify a common witness for the union unless
the union itself is feasible. A failing family-wide test does not reject
its individual members. For equality rows (PB4.2) requires every included
delta to vanish separately.

*Proof.* Equation (PB4.1) is linearity on disjoint coordinate supports.
For each separate row, its maximum over all subsets is obtained by selecting
exactly the positive deltas, and its minimum by the negative ones. Every
subset meets every row exactly when these rowwise extremes meet their
respective sides. The maximizing subset may differ by row; the universal
quantifier permits this independent necessity argument. Objective cutoff
is one more upper row. The empty subset is the checked baseline.

## PB5. Persistent ceiling and the stronger primal baseline

For a passing chosen S let xhat(S) be the original input part of the patched
point and let X(S) be **all** q and y coordinates in its pool blocks (only
q coordinates for PB1Q). Every product touched by X(S) is graph-exact at
xhat(S). Untouched product
envelopes have unchanged original bound data and baseline input values.
Thus the old smallest-box/T5 proof yields the following scoped statement.

**PB5.** Given a certified lower bound `Lcert <= L(B)` on this same current
relaxation, a passing canonical joint point of value vhat bounds every
finite future prefix of relaxation-sound endpoint updates restricted to
X(S), followed by their declared McCormick rebuilds:

```
Lcert <= L(B) <= L(C_t) <= vhat,
0 <= L(C_t)-L(B) <= vhat-Lcert.                        (PB5.1)
```

The future boxes retain xhat(S), by induction: the witness is feasible in
the current cutoff relaxation, sound endpoint updates retain its selected
coordinates, graph-exact touched products survive any containing rebuilt
box, and all other rows/envelopes stay valid. Its repaired q and y may
differ from the old inputs. Changed y is in-box by PB1; changed q is in-box
by its automatic case or explicit validation. The claim permits any subset
of X(S) to be updated, but is not a singleton-proportion-only
producer and does not patch just one q while violating the pool simplex.

Cutoff U and fixed rows must remain fixed; a later cutoff at least vhat
also retains the same witness. Branching, new cuts, changed W bounds,
unselected pool input bounds, extra nonlinear links and original-valid deductions
that remove relaxation witnesses require a new certificate. All queried q
and y are continuous; integer rounding of a selected coordinate needs its own
integral retained point. Integral affine-only inputs require their actual
interpretation to be checked. A continuous relaxation witness is not an
integer feasibility witness.

With additive economics vhat=vbar even though paths have nonzero objective
coefficients. If vbar=Lcert, zero objective strengthening follows within
this restricted update class; LP optimality/certification acquisition is
not free. A positive gap is useful only for a specified matching tolerance.
This says nothing about useful directional duals, widths, search or runtime.

If **all** pools jointly pass, all path products are exact. Under the
literal model PB0 the resulting point is already original nonlinear
feasible (and must also satisfy any separately required integrality).
At vhat=Lcert it solves that node's original objective problem. This
stronger primal recovery should be checked before describing the outcome
merely as an OBBT screen. A singleton pass does not imply the all-pool case.

## PB6. Complete costs and source-fit scope

H counts 1 plus every explicitly listed original/recourse/lift coordinate,
box, baseline field, pool/source/outlet/product identity, row and raw
coefficient entry, including zeros, repetitions, objective, unary and
provenance/evaluation data that must be processed. Count expanded incidences
when a compact table is expanded; no linear bound in compressed source
length alone is claimed. Dense integer IDs and declared rectangles permit
linear list/incidence recognition; arbitrary external name indexing has
its own cost. Validate every input before relying on PB1. Recognizing a
general nonlinear frontend is not included.

The baseline, valid literal termwise-relaxation representation, cutoff and
lower certificate are supplied. Their acquisition is additional; let Ccert
be the actual lower-proof validation cost. Baseline/raw row validation,
fiber and optional (PB0.1) checks, canonical patches, coefficient-additivity check,
all row--pool deltas, all singleton flags/values and one supplied joint or
all-subset test take O(H) rational/index operations and O(H) stored
rationals/words. Reading and materializing any one full witness costs O(H).
All pool patches together have O(H) changed entries and lazy handles;
printing P complete points costs their actual Omega(P*n) scalar output
when all n coordinates are requested. There is no constant-time arbitrary
query to an expanded point hidden in this claim. Full total cost is input
acquisition + Ccert + the stated arithmetic and requested output costs.

Let Lraw be the full rational input/certificate encoding length. Every
margin is a finite explicit rational sum; each positive-throughput ratio
uses one division; each target then uses one product. Their total encoding
is polynomial in H+Lraw by ordinary numerator/denominator bounds for sums
of explicitly listed rationals. A small positive T is allowed with its
actual bits. All row deltas are explicit coefficient-times-patch sums, so
their intermediate and output encodings are likewise polynomial. Reduced
exact rational arithmetic therefore gives polynomial bit time/storage,
not O(H) bit time or a conditioning guarantee. Index words add
O(H log(2+H)) bits, and reading alone costs Omega(Lraw) bits.

`check_retained.py` checks only five selected retained PQ files, using the
previous bounded parser/explicit role maps. In all five it verifies complete
source-by-outlet pool rectangles, unit [0,1] q boxes, absence of q or y
objective coefficients and exact additive path costs. The five have
respectively 10,10,17,30,2 pools,
and 329,968,1153,2826,20 paths. It also records whether each expected column
consistency is an explicitly listed affine equality: no outlet y occurs
in any raw affine row in these five files, so none has such an equality,
even rescaled; see feature-fit.json. This negative result prevents
assuming the PB1Q premise at arbitrary relaxation points. The main q+y
producer removes that premise; strengthened builders that add column rows
can instead use PB1Q. The raw named models are not being relabeled as a
stronger relaxation.
No current point, graph fiber, row delta, flag or objective-gap certificate
for those files is supplied. These feature checks establish **neither**
the whole input contract nor useful frequency. In particular different
frontends may retain W as originals, impose extra nonlinear hulls or use
other aliases. STP is excluded because it has a second distinct product
description per path. The native P Lee2 model is a different formulation.

## PB-X0. Missing column rows and explicit changed-y economics

One pool, two sources and two outlets with unit boxes, qbar=(1/2,1/2),
ybar=(1/2,1/2), and Wbar=((1/10,1/10),(1/5,1/5)) satisfies the old fibers
and simplex but not column consistency. Suppose no column equality is a
raw row. The main producer gives yhat=(3/10,3/10), qhat=(1/3,2/3), and
What=Wbar. Every new product is graph-exact and both W margins unchanged.
An original demand yA+yB=1, if supplied, would correctly reject it under
PB3; a demand on total path flow need not. The objective term yA+yB changes
by -2/5 and is **not** canceled by additive W economics. A producer that
ignores direct-y objective/row terms is invalid. This is an acquisition
boundary, not a full physical instance or proof of a useful flag.

## PB-X1. New q fibers, preserved economics and stronger original recovery

One pool, two sources, two outlets. Both q and y boxes are [0,1]. Let

```
qbar=(1/5,4/5), ybar=(9/10,1/10),
Wbar=((1/5,1/10),(7/10,0)).
```

These satisfy simplex, column identities and all product McCormick planes.
Their row margins are (3/10,7/10). Canonical qhat=(3/10,7/10) gives

```
What=((27/100,3/100),(63/100,7/100)).
```

The first old fiber is [1/10,1/5]; its new target 27/100 is outside it,
but is graph-exact at the new in-box q. Likewise 63/100 is below the old
second-source/first-outlet fiber's lower endpoint 7/10. Old-fiber checking
would falsely reject the producer. All margins stay unchanged.

Take source costs (2,1), outlet path addends (3,5), and the listed affine
rows `yA+yB=1`, source-0 throughput at least 3/10, and source-0 flow into A
at least 1/5. The old and patched points satisfy all of them. Their common
cost is `13/10 + 3*(9/10)+5*(1/10)=9/2`. This cost is not a constant of the
full model, but no lower-bound/zero-ceiling claim is made from this primal
alone. Since this is the only pool, the passing patch is already original
nonlinear feasible, a stronger conclusion than a restricted screen.

## PB-X2. Singleton full-pool passes do not compose

Two pools P,Q, each with high/low source proportions in [0,1] and two outlet
flows in [0,1]. At the baseline each q vector is (1/2,1/2), each outlet
vector is (1/2,1/2), and each path matrix is

```
Wbar=((2/5,7/20),(1/10,3/20)).
```

Each old fiber is [0,1/2]. Every pool has high/low margins (3/4,1/4), so
its ratio qhat=(3/4,1/4) and canonical matrix has rows (3/8,3/8) and
(1/8,1/8). Impose complete column identities, demand one at each terminal,
high-source total at least 3/2, and the genuine terminal-A quality lower
row `W_HPA+W_HQA >= 31/40`; its total incoming flow is one. A unit upper
quality is redundant but permitted. All source supplies may have upper
bound two and pool throughputs upper bound two. Cost is two per high-source
unit and one per low-source unit; no bypass or other cost exists, and U=4.

The baseline terminal-A high mass is 4/5. One pool patch changes it by
-1/40, reaching exactly 31/40 and passing. Both patches yield 3/4<31/40
and fail. Source margins, demands and cost 7/2 are unchanged. An exact
same-relaxation lower certificate is: column identities and terminal demands
give total path mass two; objective is total mass plus high-source mass,
and the latter is at least 3/2. Thus Lcert=L(B)=7/2. Each passing pool
patch gives the PB5 zero ceiling for that complete pool q block.

This small example still has an original optimum of 7/2: take qP=(1,0),
qQ=(1/2,1/2), yP=(11/20,9/20), yQ=(9/20,11/20) and exact products. Then
terminal-A high mass is 31/40 and all displayed capacities hold. That
simple original-feasible point is a stronger primal baseline; the fixture
does not establish computational hardness, a useful unknown optimality gap
or an advantage over physical optimization. It proves only a repaired-q
class distinction, additive-cost certificate and joint-validation boundary.

## Review register

| Unit | Required scope | Status |
|---|---|---|
| PB0 | Literal projection, complete rectangles, all fixed rows and future-update scope | 0/2 |
| PB1/PB1Q | New outlet bounds, checked/unit-box q, narrowed-box rejection, zero throughput, margins, uniqueness and new-fiber boundary | 0/2 |
| PB2 | Economics/capacity bridge, coefficient characterization and limitations | 0/2 |
| PB3 | Exact canonical singleton validation, shared raw-incidence cost | 0/2 |
| PB4 | Joint and all-subset equivalence, costs and noncomposition | 0/2 |
| PB5 | T5/MB persistence, lower-bound/cutoff/integer scope, stronger primal conclusion | 0/2 |
| PB6 | Complete arithmetic/output/bit cost and five-file static conclusions | 0/2 |
| PB-X0/X1/X2 | Every exact example, certificate, feasibility and limitation | 0/2 |

Author checks supplement complete proofs. Two distinct independent full
mathematical/issue reviews must cover every unit and the source-fit numbers
before promotion; source comparison alone is not one of those reviews.
