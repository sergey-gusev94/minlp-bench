# Small-scenario certificates with hard resources and bounded reserve

Author task, 2026-10-26. **Candidate throughout; zero independent mathematical
reviews recorded here.** The author was instructed not to spawn subagents.
The parent must obtain two separate non-author mathematical reviews covering
every claim below before promoting any result. Exact finite diagnostics are
supporting evidence, not either review. Sources and computations are local;
no network was used. Repository-only comparison cannot establish priority.

The useful extension is an original-model feasibility certificate, rather than
an assertion that small objective error preserves constraints. A hard resource
model has outer/inner group problems and, when an actual repair is supplied, an
explicit global gap. A narrower original model with bounded purchased reserve
has an executable repair without changing integer decisions. For that model,
independent cover solves also give a better bound than applying a two-sided
uniform objective error separately to every group. The cover improvement is
the limited empirical-centering candidate here. Uniform approximation,
hinge Lipschitz continuity, Jensen's inequality, and reserve repair are
classical ingredients, not proposed breakthroughs.

## 1. Exact original-model interface

Let `X` be a nonempty compact native first-stage set, possibly mixed-integer
and nonconvex. For positive original probabilities `p_s`, summing to one, put

\[
 T_0(x)=F(x)=\sum_s p_s f_s(x),\qquad
 T_l(x)=C_l(x)=\sum_s p_s c_{ls}(x)\quad(1\le l\le L).
 \tag{1}
\]

Every `f_s,c_ls` is finite, bounded, and lower semicontinuous on the **same**
`X`. The hard model is

\[
 K=\{x\in X:C_l(x)\le b_l\ (l=1,\ldots,L)\},\qquad
 P=\min_{x\in K}F(x).                                      \tag{2}
\]

Whenever a finite hard optimum `P` is used, assume `K` is nonempty.
Compactness and lower semicontinuity make `K` compact and give attainment.
The bounded-reserve model below only needs its own feasible set to be
nonempty. No convexity, uniqueness,
growth, or continuous relaxation of an integer coordinate is used.

This reduced model must be an **exact projection of the original problem**,
not a collection of separately optimistic value functions. One sufficient
primitive model is as follows. Scenario `s` has a nonempty compact feasible
fiber `Z_s(x)` for every `x in X`, a compact closed full graph, and continuous
cost `g_s(x,z_s)`. Every original resource in that fiber is identically
`c_ls(x)`, independent of `z_s`. Then `f_s=min_{z_s in Z_s(x)}g_s` is finite,
bounded, lsc and attained. Minimizing scenario costs preserves all resource
rows, so (2) is exact. Each final output must include actual `z_s` from
**every original scenario**. Another sufficient interface is an attained
cost-minimizing selector that also minimizes every resource component over
the same fiber; its existence and executable construction need proof.

To justify the lsc assertion, for any convergent first-stage sequence take
fiber minimizers along a subsequence realizing the lower limit of their
costs. Compactness of the full graph supplies a further convergent
subsequence with a feasible limit. Continuity of `g_s` makes its limiting
cost at least the fiber minimum at the limiting state. Attainment and
boundedness follow from compactness and continuity. In the selector variant,
replacing each scenario choice by its simultaneous minimizer never increases
cost or any expected resource; hence restricting to those choices preserves
the original constrained optimum. Its reduced functions must still satisfy
the finite, bounded lsc hypotheses stated above.

For example, a fiber with two feasible points having `(cost,load)=(0,1)` and
`(1,0)` does **not** give the attainable vector `(0,0)`. Separate scalar
minimization would report that false vector. Nor may an infeasible scenario
fiber be replaced by an ordinary bounded cost. Incomplete recourse requires
retaining its exact projection in `X` or proving a different feasibility
interface. Testing that projection can itself require all scenarios.

Throughout, a full original feasibility claim includes this projection
contract, native first-stage feasibility, all original resource rows, and
every original recourse witness. An existence statement for value functions
alone is distinguished from an executable full feasible point.

## 2. Simultaneous response and group contracts

For `i=0,...,L`, assume a certified additive response representation

\[
 t_{is}(x)=a_{is}(x)+h_i(x)+
                   \sum_{j=1}^d q_{ij}(x,\theta_{sj}),       \tag{3}
\]

where `t_0s=f_s`, `t_ls=c_ls`, and `a_is` is known affine. For each fixed
`x`, the response on ordered descriptor axis `j` is one-sided continuous
with total variation at most supplied `V_ij`, uniformly over `X`. The
descriptor list is the union of the axes needed by all rows and the cost;
unused channels have zero variation. This is an assumption on actual
responses, not merely low-dimensional input data. Coupled multivariate
responses do not acquire (3) from marginal balancing.

For a weighted group `w_g` on original scenarios define

\[
 Q_{ig}=\sum_s w_{gs}t_{is}+\bar a_i-a_{ig},\quad
 \bar a_i=\sum_s p_sa_{is},\quad a_{ig}=\sum_s w_{gs}a_{is}.
 \tag{4}
\]

Let `D_gj` be the maximum of the strict and non-strict CDF discrepancies
between the original descriptor marginal and the group marginal. The
inherited BV argument gives the simultaneous bounds

\[
 |Q_{ig}(x)-T_i(x)|\le\delta_{ig}:=\sum_j V_{ij}D_{gj}
                         \quad(x\in X).                    \tag{5}
\]

A cover additionally supplies `alpha_g>0`, `sum alpha_g=1`, and
`sum_g alpha_g w_gs=p_s` **exactly**, hence

\[
                  \sum_g\alpha_gQ_{ig}=T_i\quad\text{on }X. \tag{6}
\]

These facts are reused from [scenario grouping](scenario-grouping.md),
[weighted two-channel groups](weighted-two-channel-groups.md), and
[multichannel groups](multichannel-weighted-groups.md), rather than claimed
as a new grouping theorem. In two channels a support budget `k` gives
`D_gj<=1/k`. With `d` channels, the existing rank-fragment construction has
`m=1+floor((k-1)/d)`, support at most `1+d(m-1)<=k`, and `D_gj<=1/m`.
There are at most `S+d(m-1)` pieces and that many cover groups. One group's
construction needs no full cover. Sorting, splitting heavy atoms, rational
vertex/matching work, and any repeated scenario incidences remain charged.
Constraints can increase `d` and the required support budget substantially.

For completeness, the mathematical step used from the BV argument is that a
signed descriptor law of mass zero integrated against a one-sided BV response
has magnitude at most `D_gj V_ij`. Represent its increments by a signed
variation measure and integrate strict or non-strict prefix/tail indicators;
each indicator integral is bounded by `D_gj`. The common term cancels, the
affine term is corrected exactly in (4), and summing proves (5). Summing (4)
under the exact cover proves (6). Arbitrary probability rounding is excluded.

## 3. Hard constraints: two solves and their limits

**Claim C1 (outer/inner certificate; routine uniform-bound algebra).** For a
fixed group write `delta_i=delta_ig`, `Q_i=Q_ig` and define

\[
 O_g=\{x\in X:Q_l(x)\le b_l+\delta_l\ \forall l\},\qquad
 I_g=\{x\in X:Q_l(x)\le b_l-\delta_l\ \forall l\}.          \tag{7}
\]

Then `I_g subset K subset O_g`. A global lower bound
`ell_g^+<=min_{O_g}Q_0` and any inner-feasible point `x_g^-` with
`Q_0(x_g^-)<=u_g^-` give the full value-function certificate

\[
 \ell_g^+-\delta_0\le P\le F(x_g^-)\le u_g^-+\delta_0.
 \tag{8}
\]

The reported gap is `u_g^- - ell_g^+ + 2 delta_0`. In particular, an inner
global solve is useful but is unnecessary for validity of the upper bound.
A certified empty outer problem proves original infeasibility; an empty
inner problem proves neither original infeasibility nor a small gap.

If the outer solve also returns `x_g^+ in O_g` and
`Q_0(x_g^+)<=u_g^+<=ell_g^++tau_g`, then

\[
 [C_l(x_g^+)-b_l]_+\le2\delta_l,\qquad
 F(x_g^+)\le\ell_g^++\tau_g+\delta_0.                      \tag{9}
\]

Equation (9) is a violation bound, not a feasible incumbent certificate.
All minima asserted on nonempty outer/inner sets are attained, since those
sets are closed subsets of compact `X` and `Q_0` is lsc.

**Proof.** For `x in K`, `Q_l<=C_l+delta_l<=b_l+delta_l`; for `x in I_g`,
`C_l<=Q_l+delta_l<=b_l`. At any original optimum,
`ell_g^+<=Q_0<=P+delta_0`. At the inner point,
`F<=Q_0+delta_0<=u_g^-+delta_0`. The two applications of (5) at the outer
point prove (9). The empty-set implications follow from the inclusions. QED.

**Claim C2 (boundary obstructions).** A uniform error tending to zero, even
on a finite integer domain with exact cover cancellation, gives neither
near-optimal inner feasibility nor a bounded repair price by itself.

*Inner loss.* Take `X={0,1}`, `b=0`, `F(0)=0`, `F(1)=1`, and
`C(0)=0,C(1)=-1`. For any rational `0<delta<1/2`, let `Q=C+delta`.
Both native points are truly feasible, but (7)'s inner problem contains only
`1` and loses one unit of objective for arbitrarily small `delta`.

*Outer repair loss.* Take the same `X,F,b`, but `C(0)=epsilon>0,C(1)=0`
and `Q=C-delta`, `delta=epsilon/2`. The outer global minimizer is `0`,
with violation `epsilon=2delta`. The only true feasible point is `1`,
so any repair pays one. A linear price must be at least `1/epsilon`.
Both examples have finite attained optima and lsc functions on compact `X`.
They can be exact-cover examples: use two equally likely scenarios with
resource functions `C+delta` and `C-delta`, singleton groups, zero affine
terms, common `h=C`, and a two-level descriptor response of variation
`2delta`. Their average is exactly `C`. The stated values directly prove
both obstructions. No general complexity lower bound is inferred. QED.

## 4. What a useful repair contract must actually deliver

**Claim C3 (repaired outer certificate).** In C1, suppose an executable map
`R:O_g -> K` has been supplied and proved, with finite prices `rho_l>=0`
satisfying

\[
 F(Rx)\le F(x)+\sum_l\rho_l[C_l(x)-b_l]_+\quad(x\in O_g).
 \tag{10}
\]

Then one outer global solve, the actual repair, and full original completion
give

\[
 \ell_g^+-\delta_0\le P\le F(Rx_g^+)
 \le u_g^++\delta_0+2\sum_l\rho_l\delta_l,
 \quad U-L\le\tau_g+2\delta_0+2\sum_l\rho_l\delta_l.        \tag{11}
\]

Use the smaller actual violation allowance in (10) when it is evaluated
certifiably. This contract includes native feasibility, capacity, and the
cost of changing a decision. Neither a distance-to-feasibility assertion
without an executable map nor a repair to a convex hull suffices.

**Proof.** C1 supplies the lower bound, (9) bounds each violation, and (5)
bounds `F(x_g^+)` by `u_g^++delta_0`. Apply (10). Feasibility of `R` supplies
the original upper bound. Subtract the endpoints. QED.

The existence of such a map is substantive; C2 prevents deriving a modest
`rho` from compactness or an integer first-stage domain. Section 5 proves
one for a concrete original model. It is not an assertion that arbitrary
hard resource models have reserve.

## 5. Original bounded-reserve model and executable repair

Let the original problem, before any grouping, actually contain independent
continuous reserve purchases `y_l` with bounds `0<=y_l<=R_l` and linear
costs `rho_l y_l`, with finite `R_l>=0` and `rho_l>=0`:

\[
 P_R=\min\{F(z)+\sum_l\rho_l y_l:
       z\in X,\ 0\le y_l\le R_l,\ C_l(z)\le b_l+y_l\}.
 \tag{12}
\]

The scenario fibers, base cost and loads depend on `z`, not on `y`; the
reserves affect only the displayed rows, bounds and costs. The projection
interface of Section 1 is still required. Supply a certified capacity bound

\[
                C_l(z)\le b_l+R_l\quad(z\in X).             \tag{13}
\]

This is a real full-domain capacity requirement, not a conclusion of small
group discrepancy. One elementary sufficient certificate is
`c_ls(z)<=U_ls` for all `z`, and `sum_s p_s U_ls<=b_l+R_l`. This may be
conservative; exact affine extrema or other valid global load bounds can
be better. Certifying them and encoding `R_l` are additional work.

**Claim C4 (bounded-reserve elimination and repair).** Under (13), (12) is
exactly equivalent in value to

\[
 P_R=\min_{z\in X}\Phi(z),\qquad
 \Phi(z)=F(z)+\sum_l\rho_l[C_l(z)-b_l]_+ .                 \tag{14}
\]

The function is bounded lsc and attains its minimum. The explicit lift
`y_l(z)=[C_l(z)-b_l]_+` is feasible within the **original** reserve limits.
Moreover, for any `(z,y) in X times prod_l[0,R_l]`, the map

\[
 R(z,y)=(z,y'),\qquad y'_l=\max\{y_l,[C_l(z)-b_l]_+\}      \tag{15}
\]

is an original feasible repair, keeps every integer coordinate unchanged,
and increases the original objective by exactly

\[
                 \sum_l\rho_l[C_l(z)-b_l-y_l]_+.           \tag{16}
\]

Thus C3 applies to the original product domain in `(z,y)`, with rows
`C_l(z)-y_l<=b_l`, objective `F(z)+rho.y`, affine reserve terms represented
exactly, and the same response error constants as for `z`. Its certificate
is `tau_g+2delta_0g+2 sum_l rho_l delta_lg`. This is one concrete hard-row
repair theorem; the rows themselves are not discarded.

**Proof.** For fixed `z`, the smallest feasible `y_l` is the hinge in (14).
It is within `[0,R_l]` by (13) and minimizes a nonnegative linear price,
including the case `rho_l=0`. Substitution proves value equivalence and the
lift. The hinge is a continuous nondecreasing function of its scalar
argument, so composition with lsc `C_l` is lsc. Compactness proves
attainment. Formula (15) is in the reserve box and satisfies every resource
row. The identity `max(y,[C-b]_+)-y=[C-b-y]_+` for `y>=0` gives (16).
No scenario fiber changes, since `z` is unchanged. Applying C3 proves the
last assertion. QED.

Capacity condition (13) is essential for these unconditional statements.
If it fails, the exact domain in (14) must instead retain
`C_l(z)<=b_l+R_l`. Ignoring that domain can return an impossible purchase.
Clipping reserve to `R_l` leaves the resource row violated. One may test
capacity only at a returned point to get an a posteriori feasible incumbent.
Section 6 shows that the same cover lower bound and gap remain valid if its
selected point passes that exact capacity test. What is lost without (13)
is the guarantee that the proposed repair will fit. A reserve with integer
units or a fixed activation charge also lacks the continuous linear repair
price in (16).

### A genuine integer-recourse class with explicit capacity

Here is a sufficient original class, rather than a promise that all recourse
has the interface. Let `z` range over any compact mixed-integer native set,
and let bounded continuous `t_l(z) in [0,M_l]`, with integer `M_l>=0`.
Scenario demand is `d_ls=N_ls+theta_ls`, where `N_ls>=M_l` is integer and
`0<=theta_ls<1`. Original recourse includes integer variables

\[
 0\le n_{ls}\le U_{ls}:=N_{ls}+1,\qquad
 n_{ls}\ge d_{ls}-t_l(z).                                  \tag{17}
\]

Its base cost is `sum_l gamma_l n_ls`, with fixed `gamma_l>=0`, plus any
common nonconvex native recourse value `H(z)`. For example `H` may be the
attained minimum of a continuous nonconvex objective over a compact closed
graph with nonempty fibers. There are no other couplings involving `n_ls`.
Original resource `l` is `sum_s p_s n_ls<=b_l+y_l` as in (12).

All feasible `n_ls` can be reduced componentwise to
`n_ls^*(z)=ceil(d_ls-t_l(z))`, preserving every native row and reducing
both base cost and resource. This proves the exact projection interface
even though the primitive resources do depend on recourse. With
`R_l>=max(0,sum_s p_s U_ls-b_l)`, (13) is certified. These are bounded
original reserves, not an unbounded artificial penalty.

The ceiling has the response representation

\[
 n_{ls}^*(z)=d_{ls}-t_l(z)+
 \psi(\theta_{ls}-t_l(z)),\qquad \psi(u)=\lceil u\rceil-u.   \tag{18}
\]

The one-periodic `psi` is left-continuous and has circular total variation
two. Thus loads have `V_lj=2` in their own channel and zero otherwise;
the base cost has `V_0j=2gamma_j`. The scenario-dependent affine constants
`d_ls` (and their cost-weighted sums) are corrected exactly. The native
common part includes `H(z)-sum_l gamma_l t_l(z)`. The ceiling is lsc in
its scalar argument, and its composition with continuous `t_l` is lsc.
Its minimum and the common recourse are attained. This verifies all the
stated contracts; it does not supply a cheap global solver for `H` or the
group model. Independent copies of the common native recourse can be lifted
at the final `z`. Every required original witness remains charged.

The example uses componentwise domination, an established recovery idea.
General recourse with resource/cost tradeoffs or extra couplings among
`n_ls` cannot use this reduction without a new proof.

## 6. Cover centering for reserve costs

Under (13), single-group optimization of

\[
 H_g(z)=Q_{0g}(z)+\sum_l\rho_l[Q_{lg}(z)-b_l]_+            \tag{19}
\]

has uniform error `kappa_g=delta_0g+sum_l rho_l delta_lg` from (14).
It therefore has the routine gap `tau_g+2kappa_g`. This proof uses only
`|[u]_+-[v]_+|<=|u-v|`, followed by the two endpoint inequalities.

Here `H_g` is a finite surrogate on `X`. Its predicted hinge amount can
exceed `R_l`; it is not a feasible reserve purchase in an original group
model. The optimization uses that hinge expression algebraically, and the
final actual original purchase is computed from `C_l`. Either (13) or the
explicit output check in C5 proves its capacity. Adding predicted-capacity
constraints to (19) can exclude states used in the proof and is not
justified by this certificate.

An exact cover permits a different estimate. Define

\[
 E_i=\sum_g\alpha_g\delta_{ig},\qquad
 \beta=\tfrac12\sum_l\rho_lE_l.                            \tag{20}
\]

**Claim C5 (cover certificate for the original bounded-reserve problem).**
Use the cost/resource response contracts of Sections 1–2 and the original
bounded-reserve model (12), assumed feasible. The reduced feasible domain is
`K_R={z in X:C_l(z)<=b_l+R_l for all l}`; on this domain (14)'s `Phi` is the
exact cost. Suppose independent certified global solves of (19) over the
**whole native domain `X`** return

\[
 \ell_g\le\min_X H_g,\quad z_g\in X,\quad
 H_g(z_g)\le u_g\le\ell_g+\tau_g.
\]

Put `B=sum_g alpha_g ell_g`, `tau_bar=sum_g alpha_g tau_g`, and select
`g_* in argmin_g(u_g+kappa_g)`. The lower bound `L_R=B-beta<=P_R` is valid
without (13). If the selected state passes the exact original capacity test

\[
                 [C_l(z_{g_*})-b_l]_+\le R_l\quad\forall l, \tag{27}
\]

lift it by (14). Then

\[
 L_R:=B-\beta\le P_R\le\Phi(z_{g_*})\le
 U_R:=u_{g_*}+\kappa_{g_*},
 \qquad U_R-L_R\le\bar\tau+E_0+
                                  \tfrac32\sum_l\rho_lE_l. \tag{21}
\]

Condition (13) guarantees (27) for every output. Otherwise, a failed (27)
rejects this candidate as a feasible incumbent; it does not prove original
infeasibility. Any other feasible candidate gives a valid observed gap
against `L_R`, but selection only among passing groups does not inherit the
weighted-average cap in (21). The stated a priori bound is for the selected
minimum-cap state when it passes (27).

In particular, two channels give `E_i<=sum_j V_ij/k`; the existing
`d`-channel construction gives `E_i<=sum_j V_ij/m`. A sufficient budget is

\[
 m\ge\frac{\sum_jV_{0j}+
                   (3/2)\sum_{l,j}\rho_lV_{lj}}
                  {\varepsilon-\bar\tau-\eta},             \tag{22}
\]

with positive denominator, support at most `1+d(m-1)`, completion allowance
`eta` defined below, and capacity either guaranteed by (13) or checked by
(27). For two channels replace `m` by the matching support `k`. Using all
`S` scenarios instead gives zero discrepancy, but a native-domain optimum
that violates reserve capacity is still rejected if (13) was not supplied.

**Proof.** Let `e_lg=Q_lg-C_l` and `t=C_l-b_l`. By (6),
`sum_g alpha_g e_lg=0` pointwise. Write `[v]_+=(v+|v|)/2`. Then

\[
 J_l(z):=\sum_g\alpha_g[t+e_{lg}]_+-[t]_+
 =\tfrac12\left(\sum_g\alpha_g|t+e_{lg}|-|t|\right),
 \qquad 0\le J_l(z)\le E_l/2.                             \tag{23}
\]

The lower inequality is the triangle inequality applied to the weighted
mean `t`; the upper follows from `|t+e|<=|t|+|e|` and (5).
Together with exact objective centering,

\[
        \Phi(z)\le\sum_g\alpha_gH_g(z)\le\Phi(z)+\beta.
 \tag{24}
\]

The original feasible set in `(z,y)` is compact: its resource constraints
are closed since `C_l` is lsc. Its bounded lsc objective attains a minimum.
At the projected original optimum `z^* in K_R`,
`B<=sum_g alpha_g H_g(z^*)<=P_R+beta`, proving the lower bound.
The hinge Lipschitz inequality gives `Phi(z_g)<=u_g+kappa_g` for every
group, whether or not its state is in `K_R`. Condition (27) puts the
selected state in `K_R`, so its lift is truly feasible and `P_R<=Phi(z_g*)`.
The selected cap is at most its weighted mean:

\[
 U_R\le\sum_g\alpha_g(u_g+\kappa_g)
 \le B+\bar\tau+E_0+\sum_l\rho_lE_l.
\]

Subtract `B-beta` to prove (21). Substitute the inherited discrepancy bounds
and add a completion allowance to obtain (22). Each `H_g` is bounded lsc on
compact `X`, so its minimum is attained. QED.

Unlike the linear-cost predecessor, `B` alone need not be a lower bound:
Jensen bias is nonnegative. On a singleton `X`, take two equally weighted
singleton groups with `C=b=0`, `Q_l1=delta`, `Q_l2=-delta`, and `F=0`.
Then `P_R=0`, `B=rho delta/2=beta`. This also proves sharpness of (23)'s
`1/2` constant from these data. No sharpness is claimed for the entire
`3/2` optimality-gap coefficient.

The possible additional contribution over the existing notes is precisely
using cancellation of group resource errors to bound this hinge bias by
half their average absolute error. It reduces the naive cover allowance
`2E_0+2sum rho_l E_l` to `E_0+(3/2)sum rho_l E_l`, at the cost of all
cover solves. It is elementary and scoped to the reserve model, rather than
a new theory of hard-constrained value stability. The checked-output form
also avoids requiring worst-case reserve coverage of all native states;
it gives a certificate when the selected original repair actually fits.
If a smaller certified
global bound on `sum_l rho_l J_l(z)` is available, it may replace `beta` in
the same proof. In regions where each row's group predictions all lie on
one common side of its hinge, that row's bias is zero by (6).

## 7. Chance rows: step response, exact meaning, and boundaries

An original finite-distribution chance row has

\[
 C_l(x)=\sum_s p_s\,1_{\{G_l(x,\theta_s)>0\}}\le\epsilon_l.
 \tag{25}
\]

The event and its strict endpoint convention are part of the model. For
continuous `G_l` in `x` the violation indicator is lsc, including zero
violation at `G_l=0`. Changing `>` to `>=` changes atom probabilities and
may lose lsc/attainment. For joint chance constraints, the indicator is for
**any** component violation; summing separate marginal violation
probabilities is generally a different constraint.

**Claim C6 (step-response interface).** Suppose, in one ordered scalar
descriptor, the exact violation indicator is a finite step function with
specified strict/non-strict endpoints and at most `J_l` unit jumps for every
native `x`, including endpoint jumps when applicable. Its variation is at most
`J_l`. Then

\[
       |Q_{lg}(x)-C_l(x)|\le J_lD_g\quad(x\in X),           \tag{26}
\]

where `Q_lg` is the group violation probability, with no affine correction.
An exact single tail has variation one; a union of at most `r_l` disjoint
intervals has variation at most `2r_l`. C1 applies with `b_l=epsilon_l`,
and C3 applies only if an actual original chance-feasible repair has also
been proved. C4–C5 apply to a chance row only when a paid bounded risk
allowance is already in the **original** model; they do not certify the
hard chance row (25) by buying a new allowance.

**Proof.** A finite step response is its initial constant plus the sum of
its jumps times strict/non-strict tail indicators. The difference of their
integrals is bounded by `D_g` per unit jump. Sum the absolute jump sizes.
An interval has two boundary jumps and a tail has one. This proves (26)
and its stated cases; the consequences follow from the proved inclusions
and repair theorems. QED.

For this finite-step special case different jumps may use different endpoint
conventions; the direct indicator proof supplies (5) even when a single
global left/right-continuity convention in (3) is unavailable. An isolated
included descriptor point needs two unit jumps in this representation.

The number of descriptor jumps must be uniformly small over `X`. The mere
fact that there are finitely many original scenarios only gives a possibly
`S`-dependent variation bound and no useful reduction. A joint event formed
by several thresholds in the same scalar descriptor may satisfy C6; a
general event depending jointly on several descriptor axes does not satisfy
the additive contract (3). Low input rank is insufficient.

A scalar monotone chance constraint deserves a simpler treatment when
available. For violation event `theta>t(x)` and `0<=epsilon<1`, sort the
distinct original atoms and let `a_*` be the first atom whose cumulative
probability is at least `1-epsilon`. The row is exactly `t(x)>=a_*`:
its probability condition is `Pr(theta<=t(x))>=1-epsilon`, and the finite
CDF first reaches that value at `a_*`. If `epsilon=1`, the chance row is
vacuous. This classical weighted-quantile preprocessing is preferable to
an approximate row.

More generally, if the endpoints of at most `r_l` disjoint violation
intervals can be computed exactly at a given `x`, sorted descriptors and
prefix probability sums evaluate its exact finite probability in
`O(r_l log(S+1))` comparisons after sorting. For instance the mass of
`(a,b)`, with `a<b`, is `Pr(theta<b)-Pr(theta<=a)`; choose the appropriate
strict or non-strict prefix at either included endpoint and add the
disjoint masses. An interval with reversed endpoints is empty. With equal
endpoints only the closed singleton `[a,a]` has nonzero possible mass,
`Pr(theta<=a)-Pr(theta<a)`; the other endpoint conventions are empty.
Handle these cases before using a difference formula for distinct endpoints.
Each prefix needs one binary search. This proves the stated query bound
and provides cheap original-row verification in that class. It does not
automatically provide a short global optimization formulation. Endpoint
computation, exact comparisons, and all physical recourse constraints still
need their own certificates. There is no population/out-of-sample claim.

## 8. Full completion, numerical evidence, and costs

For C1/C3/C4/C5, output the selected or repaired native first-stage state,
the actual original reserve purchases if present, every original resource
value, and original feasible recourse witnesses. If resource loads are
fixed by the first-stage state and scenario completions have feasible cost
errors at most `eta_s`, add `eta=sum_s p_s eta_s` to the reported upper
endpoint and gap. In the componentwise-minimum class (17), use the exact
minimal `n_ls` in the witnesses. For a more general selector interface,
approximate cost optimality alone does **not** guarantee resource-safe
witnesses; resource safety must be established separately.

A group global solve uses at most its support many original scenario
models, plus all affine corrections, resource rows and hinges. Neither
native dimension, integrality nor nonconvex recourse becomes easy. C1 uses
two globally bounded problems if both endpoints are obtained by solving;
C3/C4 use one outer problem plus repair; C5 uses every chosen cover group.
The latter trades many independent small problems for the sharper cover
certificate and may be slower than one larger problem. All repeated
scenario incidences, all bounds, descriptor/variation/capacity certificates,
original load evaluations and final all-scenario completions are charged.
No project-wide scalability, runtime, or bit-complexity theorem for a global
MINLP solver is claimed.

For an executable **rational certificate**, probabilities, group weights,
affine coefficients, `b,R,rho,delta`, solve bounds, tolerances and returned
states/evaluated values must be explicitly encoded rationals, with exact
feasibility and comparison checks; alternatively use a specified exact
algebraic representation and its certified operations. In the rational
case, finite cover identities, C1's row tests, (15), and endpoint arithmetic
have polynomial bit cost in the total explicit supplied certificate length.
The existing rank construction charges its rational preprocessing separately.
This says nothing about finding polynomial-length optimizers or proving
global MINLP bounds in polynomial time. Rational input does not imply
rational nonlinear optimizers. Exact-real statements above require exact
evaluation/comparison oracles and do not promise finite binary output.

For inexact evaluation use certified lower/upper enclosures in the
appropriate directions. For example, reserve feasibility needs an upper
load bound and an actual available purchase within `R`; a rounded-down
hinge or a floating-point residual is insufficient. All solver objective
and feasibility tolerances must enter the valid bracket or reserve budget.
The original `p_s` are preserved, not rounded to equal probabilities.

## 9. Closest local sources and contribution boundary

This is a targeted comparison of the named sources and relevant primary
passages, not an exhaustive repository/literature audit. In particular, no
publication priority claim follows.

| Local source read | Existing result or warning | Relation to this candidate |
| --- | --- | --- |
| [Prior-result audit](../audit/prior-results.md), §§1–4; [scenario grouping](scenario-grouping.md), Theorems 1–5 and feasibility boundary | Corrected-grid algorithms, conditional recourse and TU exact feasibility already exist. Scenario grouping already gives empirical centering, affine correction, uniform BV bounds, and independent cover solves on a fixed common native domain. | Reuse the grouping results. The new scope is original resource feasibility and the reserve hinge bias, not a new objective approximation or global solver. |
| [Weighted two-channel](weighted-two-channel-groups.md), W/W1/W2; [multichannel](multichannel-weighted-groups.md), Lemmas 1–2/Theorems 3–4 | Weighted rank fragments preserve arbitrary probabilities, sparse support and all-channel discrepancies, with repeated incidence and bit costs. | Apply one common construction to all cost/resource axes. Neither weight preservation nor multichannel balancing is new here. |
| [Primal recovery](primal-recovery.md), §§2–3; [moment-safe recovery](moment-safe-recovery.md), §§1–3 | Executable reserve maps, explicit capacity conditions, lower bounds and full feasible native recovery already exist; second-moment safety can avoid unsafe support combinations. | C4 changes only an original independently purchased continuous reserve and holds fixed an actual native integer state. It does not round convexified block supports, use covariance, or improve those recovery theorems on their domain. |
| [GDD cached primary text](../../research-20260928b/scouting/decomposition-duality-gaps/sources/2605.14273.txt), §4.2, printed pp.17–18 | Chance constraints already have a scenario-decomposed exact functional-regularizer representation, retaining the full vector of scenario risk binaries and the probability budget. | Chance decomposition itself is established. C6 only supplies a deterministic finite-distribution response error for a restricted step class; arbitrary exact regularizers can still carry the whole problem. |
| [Ogbe–Li primary text](../../literature/papers/ogbe2019-a-joint-decomposition-method-for/fulltext.md), Theorem 1 and Remark 5, physical pp.17–19 | Conditional convex recourse/global bounds and a suggestion to soften complicating constraints. | C4 uses a reserve already present in the original model, with explicit finite capacity. It is not a claim that adding penalties preserves the optimum of the hard model. |
| [Kerdreux et al. primary text](../../literature/papers/kerdreux2023-stable-bounds-on-the-duality/fulltext.md), §7, Proposition 7.1 | Nonlinear separable coupling bounds concern a resource-perturbed value and account separately for objective/resource nonconvexity. | C1–C2 retain the distinction between a small resource error and exact feasibility. C3 supplies a price only from an actual repair. |
| [Dubois-Taine–d'Aspremont primary text](../../literature/papers/taine2025-frank-wolfe-meets-shapley-folkman/fulltext.md), Assumption 2.1, §3.3.2, Theorems 3.4–3.5 | Native dominating-point recovery and resource contraction plus Slater are established routes to feasibility for nonconvex domains. | Componentwise domination in (17) is an established ingredient, not a novel recovery principle. This note concerns shared first-stage scenario grouping, rather than summand convexification and support trimming. |
| [Kılınç-Karzan–Küçükyavuz–Lee primary text](../../literature/papers/karzan2022-joint-chance-constrained-programs-and/fulltext.md), physical pp.2–3 | Finite joint linear chance constraints admit original binary/knapsack formulations and mixing-set strengthening. | A finite step or weighted quantile is not a new formulation. C6's assumptions must be checked before replacing a large original scenario row by a certified group row. |
| [Exact-penalty manuscript](../../paper-exact-penalties/sections/03-lower-bound.tex), `thm:lower`; [audited comparison](../audit/literature-map.md) | Even smooth compact native slices can require enormous linking exact-penalty coefficients. Key grouping/TV priority comparisons still lack primary local texts. | C3 does not infer cheap repair from native slack; C4's price is an actual original reserve price. Global novelty for C5 remains unassessed outside the repository. |

## 10. Claim coverage and targeted diagnostics

Every result is **candidate**, including the short auxiliary statements.
Independent mathematical review A: pending. Review B: pending. The parent
must obtain both; the author spawned no agents. Each reviewer should cover
the following units and all their corollaries/counterexamples:

- **C1:** outer/inner inclusions, attainment, endpoint/violation bounds.
- **C2:** both boundary examples, including exact-cover realizability.
- **C3:** actual repair hypotheses, a posteriori and a priori certificates.
- **C4:** bounded-reserve equivalence/map, capacity failure, and the full
  integer-ceiling primitive class (17)–(18).
- **C5:** single-group bound under (13), hinge bias identity/constant,
  lower-bound correction without (13), checked-output cover certificate,
  budget, zero-bias observation and example.
- **C6:** step-response bound, strict endpoints, joint-event distinction,
  interval verification/quantile observations and original chance feasibility.
- **Interface/cost assertions:** exact projection, incompatible scalar
  minima example, original completions, lsc/attainment, rational arithmetic
  scope, and inherited-result dependencies (3)–(6).

See [targeted diagnostic README](../checks/constrained_scenario_groups/README.md)
and [exact diagnostic script](../checks/constrained_scenario_groups/check_exact.py).
Recorded run outcomes are maintained there and in its `results.json`.
Checks are exact finite rational examples and generated cases; they do not
prove the uniform response hypotheses, general global solver correctness,
or the universal theorems. No project-wide verification or CI was run.
