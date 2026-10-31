# Source applicability of the common-scalar cardinality anchor cuts

Research author/source audit, 26 October 2026. Repository sources only.
This is neither an independent review nor an application benchmark.

**Finding.** One inspected source has a low-overhead literal mapping:
`waterno2_06`, station A, period zero. Use its speed **cube** as the common
scalar, its negative speed square as a convex anchor, and the indicators
`(1-b2,b8,b14)`. The required scalar products are affine expressions in
existing source coordinates. The ordering rows exclude the all-one triple;
there is no assumption that at most two pumps operate. A second literal
mapping, `stockcycle`, has a reciprocal anchor but is dominated within each
choice group by one exact linear cost row. `batchdes` and `portfol_card`
do not supply the full useful block without additional formulation work.

**The pump mapping and displayed source row are provisional author
consequences. Two OTHER reviewers must pass the whole mapping, proof,
encoding, baseline and limitation claims before they are promoted.** This
audit and its arithmetic checks count as neither review. No strict
improvement over a strong pump baseline, practical speedup, or external
priority is established. In particular, no convincing native application
of the *higher-K* provisional theorems was established or used here.

## Scope, sources and conventions

The accepted dependencies are exactly the two versions supplied in the
assignment. Their live hashes matched:

- `research-20261026-joint-convexification/directions/three-role-cuts/note.md`:
  `45783e78c0995342dc4c5bf70899c7105c557ac81ebf6614e106ed49fe52a26b`.
- `research-20261026-joint-convexification/directions/three-role-cover-pricing/note.md`:
  `7feb5f13e876188c6414f8f4bca22229ba5f548cc0a8ef03e99d9b27180ae30f`.

Their historical author-status paragraphs are not a fresh review-status
audit. This report uses their accepted scope as specified by the parent.
The general-K and cardinality-Shor candidates remain outside the accepted
dependencies. No claim below relies on either.

Paths below are repository-relative. Let

```text
G = research-20260929/publication/minlplib-status/pages/models/gms/
A = research-20260929/publication/minlplib-status/pages/sources/gamsworld/MINLPLib/Scalar_models/
M = code/minlp_solver_lab/instances/gms/
```

Every decimal in an equation is interpreted as the exact real value of its
printed decimal string. This does not certify a binary64 interpretation,
floating cut generation, or a solver tolerance. Row names and physical line
numbers distinguish the archived source copies. The targeted checker
compares **all equation bodies** of `A/stockcycle.gms` and `A/batchdes.gms`
with their `M/` copies; they agree after whitespace normalization. This
does not assert identity of all declarations, bounds or starting points
between the copies. Source hashes are frozen in `input-manifest.json`.

This was a bounded search, not a census. Filename discovery was scoped to
the archived model directories and the model library; content discovery
was restricted to named cycle/batch/portfolio sources, relevant local
papers, and the existing practical/pump/kinetic/shared-service notes.
`batch` and `batchs101006m` were screened, but no additional application is
claimed for them. The detailed cases below are the evidence for the finding.

## 1. Exact contract and a standalone validity argument

The accepted three-role family needs a bounded scalar `s in [0,1]`, a
finite C1 convex function `h` with consistent finite endpoint derivatives,
three distinct selector roles with `0<=z<=1` and
`z_i+z_j+z_k<=2` **at each original point**, the true products `s*z`,
and an anchor `a>=h(s)`. At a convex combination write

```text
m = E s,  q = E z,  v = E(s*z),  t >= E h(s).
```

No equality `sum z=2`, prescribed scalar distribution, nonnegative anchor,
or independence of selectors is required. Other retained coordinates and
original constraints may be present; the row remains valid, without an
assertion that its intersection with those constraints is their hull.

For a fixed tangent parameter `r in [0,1]` set

```text
p0=h'(0), p1=h'(1), pr=h'(r), alpha=h(1)-p1, c=h(r)-r*pr,
R_i=(h(0)-alpha)*q_i+(p0-p1)*v_i,
H_k=q_k-v_k,
A_jk=-1+m+q_j+H_k,
D_ijk=R_i+alpha*(2-m-q_j-H_k)+p1*(m-v_j).
```

The row is

```text
t >= D_ijk + A_jk*c + v_j*pr.                         (1)
```

Here is a complete validity proof sufficient for the applications. Let
`L0(s)=h(0)+p0*s`, `L1(s)=alpha+p1*s`, `Lr(s)=c+pr*s`,
`eta=alpha-c` and `delta=c+pr-h(1)`. Supporting tangents give
`delta<=0`. The tangent at one gives
`c-alpha>=r*(p1-pr)>=0`, hence `eta<=0`. On a true product point,
direct substitution into (1) yields:

| Binary state `(z_i,z_j,z_k)` | Right side |
|---|---|
| 000 | `L1(s)+eta*(1-s)` |
| 100 | `L0(s)+eta*(1-s)` |
| 010 | `L1(s)+delta*s` |
| 001 | `L1(s)` |
| 110 | `L0(s)+delta*s` |
| 101 | `L0(s)` |
| 011 | `Lr(s)` |

All entries are at most `h(s)`. These are all binary states except the
forbidden 111. This proves validity for each binary source below. It also
proves the continuous three-selector version: the vertices of
`[0,1]^3 intersect {sum z<=2}` are binary. Indeed, two fractional entries
allow opposite perturbations if the sum is tight, and a fractional entry
allows a small perturbation when it is slack; exactly one fractional
entry cannot give an integral tight sum. Affinity in `z` now suffices.
Taking finite convex combinations proves (1). A linear inequality is
closed, so it holds on the closure as well. There is no need to exchange
closure with projection to infer this validity.

The binary weighted-cover specialization additionally needs nonnegative
weights, binary selectors, `w'z<=B`, and `w_i+w_j+w_k>B`. A budget over
unrelated quantities does not supply these premises. Nor does an expected
count. For example `w=(4/5,4/5,4/5)`, `B=2` is a binary triple cover,
but continuous `z=(4/5,4/5,4/5)` has weight `48/25<=2` and count
`12/5>2`. No such unscaled continuous-cover inference is used below.

## 2. Native pump coordinates: a valid implication-based triple

The primary source is `G/waterno2_06.gms`. This is an additional mapping
to this cut family, not a repetition of the physical-head/cubic families
already studied in the pump notes.

For station A in period zero the literal map is:

| Meaning | Source and marker |
|---|---|
| Ordered binary gates `b_1,b_2,b_3` | `b2,b8,b14`; binary declaration begins line 122 |
| Ordering | `e474: b2-b8>=0`, line 1177; `e480: b8-b14>=0`, line 1189 |
| Shared speed `w` | `x524`, bounds `[0.6,1]`, line 3092 |
| Off-speed restriction | `e450: x524-0.4*b2<=0.6`, line 1129 |
| Speed square `B` | `x950=w^2`, `e954`, line 2191; bounds `[0.36,1]`, line 3302 |
| Speed cube `C` | `x951=w^3`, `e959`, line 2201; bounds `[0.216,1]`, line 3303 |
| Gate times cube `P_1,P_2,P_3` | `x555,x585,x615`; `e960/e961/e962`, lines 2203/2205/2207 |

The three `P` variables are declared continuous/free, with no separate
nondefault bounds; the source equalities and binary types imply
`0<=P_l<=1` and `P_1>=P_2>=P_3`. The square/cube variables are also
continuous, with the explicit bounds shown above. In the mapped block
`-1<=t<=-9/25`, the complemented gates remain binary, and
`0<=v_l<=q_l`. These signs are consequences of the source map, not
additional physical assumptions.

Put `a=27/125`, `d=98/125`, and use affine expressions, not new variables:

```text
s=(C-a)/d,                         t=-B,
(z_i,z_j,z_k)=(1-b2,b8,b14),
v_i=(C-P_1-a*(1-b2))/d,
v_j=(P_2-a*b8)/d,
v_k=(P_3-a*b14)/d,
h(s)=-(a+d*s)^(2/3).                                  (2)
```

**Proof of the complete source contract.** The source bounds and cube
equality give `0<=s<=1`. Positive speed implies
`B=C^(2/3)`, so `t=h(s)` exactly. In particular, the anchor is a retained
moment equality, not an invented cost penalty or a division by an
operating count. Its derivatives are

```text
h'(s)=-(2*d/3)*(a+d*s)^(-1/3),
h''(s)=(2*d^2/9)*(a+d*s)^(-4/3)>0.
```

They are finite at both endpoints because `a>0`. The three expressions
for `v` are the true products `s*z` by the three gate-cube equalities.
Finally `b2>=b8` gives
`1-b2+b8+b14<=1+b14<=2`. Thus this is a true pointwise triple, including
the all-off and all-three-pumps-on cases. The four ordered gate states
`000,100,110,111` map respectively to `100,000,010,011`. No at-most-two
restriction on operating pumps has been inserted. Applying the standalone
proof of (1) completes validity on every full source feasible point and
its convex hull/closure. The local graph is compact; retaining the speed
and other source coordinates does not invalidate the row. Exactness of
the resulting full-network relaxation is not asserted.

The natural common scalar is the **cube**. The source does not need to
contain `b*w` or `b*w^2` for (2). Using speed itself and calling the
stored gate-cube variables its products would be an incorrect map.
The complement is also essential: the raw three positive gates can all
be one. The exclusion here follows from a stronger two-role implication,
so it is not evidence that a new minimal knapsack cover was discovered.

For a concrete exactly encoded row choose tangent speed `4/5`, hence
`r=37/98`. Then

```text
h(0)=-9/25, h(1)=-1, p0=-196/225, p1=-196/375,
pr=-49/75, c=-59/150, alpha=-179/375.
```

Substitution of (2) into (1), with the displayed role ordering, gives
the source-coordinate cut

```text
x950 <= 159/700 + (253/252)*x951 + (16/75)*b2
        - (4/9)*x555 - (3/25)*b8 - (3/28)*b14
        + (1/6)*x585 + (3/28)*x615.                     (3)
```

There are no additional lifted variables, nonlinear rows, binary
variables, or count branches needed to issue (3). It has rational
coefficients. More generally a rational tangent speed `w_r in [3/5,1]`
gives rational `r=(w_r^3-a)/d` and rational coefficients. The tangent
residual has the exact factorization

```text
h(s(w))-L_r(s(w)) = (w-w_r)^2*(2*w+w_r)/(3*w_r) >= 0.   (4)
```

Equation (4) proves the support property over the whole speed interval,
not just at sampled speeds. Generic exact pricing over arbitrary queried
moments for this power anchor may involve cube roots; this audit does
not import the square/reciprocal polynomial-bit rational-pricing claim
or their specialized order-two SOC encoding. A fixed rational row needs
none of those promises. Six ordered roles suffice for this one triple;
no large-family pricing benefit is established.

**Strong baselines and practical limits.** Compare first with the exact
scalar hull of `(w,w^2,w^3)`, every single-gate anchored hull, all ordinary
gate-cube McCormick rows, the ordering rows, and their product/RLT
consequences. Comparing only with independent power secants is inadequate.
`results/shared-variable-term-links.md`, section “The exact hull of
`(x,x^2,x^3)` in Gurobi,” already supplies the two rotated-cone scalar hull.
There is also a small exact disjunctive baseline for this gate/moment
subblock: split the four ordered gate states and put the bounded scalar
cubic moment hull on each state, with the all-off speed fixed to `3/5`.
Each state's `P` is its binary gate vector times its cube moment.
Conversely, any convex combination in those branch hulls is a mixture
of permitted speed/gate points, so this is the exact subblock hull.
Consequently it dominates (3) and every valid mapped cut. It is not the
full physical network hull.

No point surviving the first strong baseline and violating (3) was
established. No dominance over that baseline, the four-state formulation,
or the existing pump-head cuts is claimed. The positive audit result is
the literal zero-variable mapping and cheap valid source rows; useful
additional strength remains open. Only this first-period station-A block
has been fully mapped here. Similar filenames or repeated periods are
not counted as additional audited applications.

Prior overlap is substantial. `directions/pump-moment-hull/note.md`,
Sections 1–2, and `directions/pump-head-band-cuts/note.md`, Section 2,
already map other cubic/head families to this network. Huang's original
local thesis, `literature/papers/huang2019-optimal-operation-of-water-supply/original.pdf`,
PDF page 133/printed page 123, Figure 5.20 and Example 5.41, presents
this network and six-to-eight pump-cost hyperplanes; see the preserved
page extraction. That example concerns a different station's speed box
`[0.85,1]`, so its constants are not substituted into station A. The
classical ingredients here are polarity/complementation of binary
implications, affine normalization, convex power tangents, and the
accepted family. Whether this exact source consequence has appeared
elsewhere remains unresolved.

## 3. Stockcycle: authentic reciprocal mapping, stronger elementary baseline

The original archived model is `A/stockcycle.gms`. Its objective `e1`,
lines 100–109, is `objvar=sum_{r=1}^{48} c_r/x_r`, with all `c_r>0`.
For item one, `c_1=30.06`, `x1 in [3,156]` (line 359), and

```text
e3:  x1=3*b49+6*b50+9*b51+12*b52+18*b53
        +36*b54+52*b55+78*b56+156*b57,                 lines 117–118
e51: b49+...+b57=1.                                   line 261
```

The source binary declaration starts at line 58. The other 47 groups
repeat these same nine lengths; `check.py` verifies all 48 equation
pairs and positive costs. The global coupling is `e2: sum_r x_r<=300`,
lines 111–115. It does not make all 48 cycle lengths one common scalar.

For each item separately let `D=(3,6,9,12,18,36,52,78,156)`, `z` be
its nine binary choices, and

```text
s=(x_r-3)/153,  d_l=(D_l-3)/153,
v_l=d_l*z_l,  h(s)=1/(3+153*s),  tau_r=1/x_r.           (5)
```

One-hot selection makes `s*z_l=d_l*z_l` pointwise, so these product
coordinates require **no** new variables. The anchor is an actual
positive reciprocal term. Introducing its natural expression carrier
`tau_r` makes `objvar=sum c_r*tau_r` affine; retaining its graph is exact.
Alternatively an objective **epigraph** can use positive-cost lower
epigraph carriers. That is an epigraph/minimization equivalence, not an
identity of the original objective graph at larger `objvar` values.
The reciprocal is C1 convex on the entire interval: its denominator is
at least three, and its second derivative is positive. One-hot selection
implies every triple cap and therefore validity of (1).

But the exact local retained graph hull is already

```text
z>=0, sum z=1, s=sum_l d_l*z_l,
v_l=d_l*z_l, tau_r=sum_l z_l/D_l.                       (6)
```

**Proof.** The original local graph has exactly nine points, one per
choice. Their convex combinations give (6), and every point of (6) is
the combination with weights `z_l`. Thus this polytope is compact and
is the ordinary, already closed hull. For the lower epigraph replace
the last equality by `>=`; this is the compact graph hull plus the
nonnegative anchor ray and is closed. Every mapped affine anchor cut
holds at the nine vertices, hence everywhere in (6) and its epigraph.
This proves local dominance by a single exact cost row, without relying
on a solver or a sampled comparison. Intersecting (6) across items with
the global budget need not give the full integer model hull.

For example half the weight on lengths three and six gives `x=9/2`,
`tau=1/4`; the plain convex reciprocal only requires `tau>=2/9`.
The exact discrete row improves that lower bound by `1/36`. With the
other 47 items at length three, the budget is still respected. This is
a fractional relaxation example, not a new integer feasible solution.
The checker prices all 504 ordered three-role assignments and their
whole parameter interval on this point and obtains `1403/8112`, below
even `2/9`. Thus the three-role family alone adds nothing to the scalar
convex lower bound on this particular point. The universal dominance
claim by (6) rests on the finite-choice proof, not this example.

Thus stockcycle is a true low-overhead mapping but a poor motivation for
this family: use (6) first. Across different items, `e2` yields real
weighted binary covers after substituting the length choices, but the
costs depend on different scalars and there are no natural cross-item
products `x_r*z_{u,l}` for `u!=r`. The weighted-cover pricing result
does not supply those missing common products. This report does not
reinterpret an inventory budget as a shared physical cycle length.

## 4. Batchdes: real one-hot choices, absent common-scalar product coordinates

Use `A/batchdes.gms`, rows and lines as follows:

- `e14`, line 58: `x17=a*b4+b*b7`, where the exact stored decimals are
  `a=0.693147180559945`, `b=1.09861228866811`.
- `e17`, line 64: `b1+b4+b7=1`; all nine `b` variables are binary,
  declaration line 26. `e15/e18` and `e16/e19` give two other groups.
- `e20`, lines 70–71: objective terms
  `250*exp(0.6*x10+x17)`, `500*exp(0.6*x11+x18)` and
  `340*exp(0.6*x12+x19)`.
- `x10,x11,x12 in [5.52146091786225,7.82404601085629]`,
  lines 75–77. The different stages do not have a shared volume variable.

For the first group a plausible scalar is
`s=(x10-L)/(U-L)` and a convex function is
`h(s)=exp(0.6*(L+(U-L)*s))`. The cost at a binary point is

```text
cost_1/250 = h(s)*(b1+exp(a)*b4+exp(b)*b7).             (7)
```

The exact source decimals are not `log(2)` and `log(3)` identities, so
`exp(a),exp(b)` must not silently be replaced by the integers two and
three in exact algebra. Equation (7) follows directly from the one-hot
states. It is a **weighted** selected anchor. Neither `s*z_l` nor
`h(s)*z_l` is retained by these source rows.

Two different proposals must be distinguished. First, because `a,b>=0`,
`cost_1/250>=h(s)` is a justified lower anchor. Yet adding otherwise
unlinked products `y_l=s*z_l` with (1) cannot strengthen the projection
of the original continuous convex cost epigraph: at any fractional
one-hot `q`, choose `v_l=s*q_l`. Mix the three binary choices at this
same scalar with probabilities `q_l`. This realizes `m=s,q,v` with
anchor `h(s)`, hence also with any larger anchor `cost_1/250`.
The source convex cost at fractional `x17=a*q4+b*q7` is already at
least `250*h(s)`. This proves the claimed projection redundancy for
this weak proposed lift, including its ordinary McCormick and product
sum rows. It is a local cost-block statement, not an equality of full
source graph hulls.

Second, introducing true variables `H_l=z_l*h(s)` does recover an
unweighted anchor by the exact affine identity
`T=sum H_l=h(s)` and represents (7) as `sum exp(a_l)*H_l`.
But also retaining `s*z_l` requires a further product family. A full
one-hot perspective formulation can instead represent each selected
convex cost directly. Its convex mixture proof is the usual one:
branch mass `q_l` and scalar moment `v_l` require branch cost at least
`q_l*h(v_l/q_l)`, with `0<=v_l<=q_l`; mass zero forces `v_l=0`.
Keep `sum q_l=1` and `sum v_l=m`; with `a_l=(0,a,b)`, the cost row is
`cost_1/250>=sum_l exp(a_l)*q_l*h(v_l/q_l)`. At zero branch mass
the term is defined to be zero. Bounded scalar domains make this
extension continuous along the permitted `0<=v_l<=q_l` cone at zero.
For positive masses choose the scalar `v_l/q_l` in each branch to
attain those lower costs, and distribute nonnegative epigraph slack.
Therefore the perspective sum is the exact lower cost hull for this
one-hot block and dominates the corresponding common-anchor cuts.
The positive weights `exp(a_l)` are retained. This is classical convex
disjunction, not a new application theorem. A cheaper nonredundant
partial lift has not been established here. Batchdes is consequently
not counted as a native useful match.

## 5. Portfolio cardinality and original paper formulations: reject shortcuts

`M/portfol_card.gms` supplies actual integrality and cardinality, but
not the desired shared scalar allocation:

- `b10,...,b17` are binary, line 24; `e21`, line 204, fixes their sum
  to **five**, not two. Any particular triple restriction would need
  a separate source proof. The general-K candidates are provisional.
- Holdings `x1,...,x8` are nonnegative (line 22). `e4`, line 170, fixes
  their sum to one. `e5`–`e20`, lines 172–202, impose
  `0.05*b_{9+i}<=x_i<=b_{9+i}`. These imply `x_i=0` when off, not
  `x_i=S*b_{9+i}` for one shared `S`.
- The risk epigraph `e3`, lines 102–168, is a square root of a sum of
  squared **different affine residuals**, with positive coefficient
  `0.0476190476190476`. `e2`, lines 32–100, also contains that norm
  in the risk-adjusted return condition. Neither row supplies a
  shared scalar times all holding selectors.

The nonnegative cost carrier `x9` has no declared finite upper bound;
introducing a bounded scalar equal to the actual norm would require
its own exact definition and bounds. This is another distinction
between the cost epigraph and a retained square or reciprocal graph.

The named budget/buy-in rows allow five different positive holdings,
for example `(1/10,3/20,1/5,1/4,3/10)` with the other three zero.
This is only a witness for those named selection/budget rows; it is
not asserted to satisfy the risk/return conditions. It disproves the
suggested common-holding implication from those rows. A factor
exposure or risk scalar could be introduced, but its products with
every selector would be additional cross products, with no mapping
of holdings to those products. No useful source lift is established.

Two original local papers independently show why matching a cardinality
keyword is insufficient:

- Bai–Cardonha, `literature/papers/bai2023-cardinality-constrained-continuous-knapsack-problem/original.pdf`,
  PDF/printed page 6, formulation `(CKP-o)`, has
  `x_j>=0`, `x_j<=omega_j`, `sum x_j<=W`,
  `sum ||x_j||_0<=C`, and objective `sum R_j(x_j)` with item-specific
  concave piecewise linear utilities. The count is pointwise and real;
  the utilization amounts remain separate. Writing binary activity
  indicators is possible but does not imply common utilization or
  create a shared nonlinear scalar anchor. See the preserved original
  page extraction; the formulation itself carries an editorial note
  about a missing knapsack coefficient, so no unstated weighted row
  is inferred from that note.
- Maity–Hartman–Baras, `literature/papers/maity2022-sensor-scheduling-for-linear-systems/original.pdf`,
  PDF/printed pages 2–3, Section 2, equations (3a)–(5) and Problems
  1–4, selects exactly one sensor `sigma(t)` at each time. Its common
  prior `P_{t|t-1}` is a **matrix**, updated through
  `g_t(i,M)=M-M*C_i'*(C_i*M*C_i'+V_i)^(-1)*C_i*M`.
  The objective is `sum tr(P_t)` and the information update is
  `Q_t=Q_{t|t-1}+C_i'*V_i^(-1)*C_i`. These are not one scalar
  times all selectors. The original PDF was inspected because the
  retained Markdown omits displayed formulas. Specializing to a
  one-dimensional state and proving finite scalar bounds and suitable
  lifted products would be separate work. It is not silently assumed.

The expectation defining estimation error in the second paper is over
system/noise uncertainty. It does not replace the source's deterministic
pointwise schedule, nor establish a cardinality law for arbitrary mixtures
of separately convexified matrix quantities.

## Verification, frozen handoff and unresolved work

The classical ingredients are already represented in the accepted notes,
the repository's scalar moment hulls and the local perspective/disjunctive
literature. The potentially useful author consequence is the explicit
mixed-polarity pump map (2) and its zero-variable source row (3).
Stockcycle's finite-choice hull and the rejection arguments avoid
claiming benefit where a simpler baseline is stronger or a premise is
absent. No external priority clearance follows from this scoped audit.

The targeted commands actually run were:

```sh
python3 -B research-20261026-joint-convexification/audits/cardinality-native-applications/check.py > research-20261026-joint-convexification/audits/cardinality-native-applications/checks.json
python3 -B research-20261026-joint-convexification/audits/cardinality-native-applications/freeze.py
python3 -B research-20261026-joint-convexification/audits/cardinality-native-applications/freeze.py --verify
```

`checks.json` records source assertions, all four ordered pump states,
exact mapped-product and displayed-row identities, 840 exact
state/speed/role/tangent inequalities, 48 stock choice groups and
positive costs, and 504 exact stock role/continuum comparisons. The
whole-interval proofs are in this report, especially (4) and the
finite-choice hull proof; finite arithmetic checks do not replace them.
The first checker run stopped because its cost-coefficient reader did
not allow whitespace before a division sign. That reader and whitespace
normalization for the source-copy comparison were corrected before the
successful run; no mathematical claim changed.
`freeze.py` hashes only explicitly listed inputs and files in this new
directory. It does not scan the project, change inputs or consult CI.
The original PDF extraction commands are recorded in `commands.md`.

All writes were confined to this assigned new directory. No browsing,
downloads, installations, other-project sources, solver calls/integration,
commits, project-wide verification, CI inspection, or children were used.
The final freeze is the handoff. The parent owns review assignment and
any follow-up. Required before promotion: two OTHER whole-claim reviews
of the pump map and proof, and a separate decision whether it merits
comparison with the named strong baselines. This audit itself makes no
solver experiment or further research task part of its completion.
