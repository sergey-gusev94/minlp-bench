# Regional recourse catalogs counted by their actual affine pieces

2026-10-27 UTC. **AUTHOR CANDIDATE THROUGHOUT; 0/2 required later
independent non-author full reviews.** This applies to every new claim,
proof, example, complexity statement and exclusion. The prior-source
scout is not a mathematical reviewer. Only repository sources were used.
This author does not edit the earlier lattice-slope source or its evidence.

The candidate refinement replaces a numerical slope-range state budget
by the number of affine policies that are uniquely optimal on an open
part of the requested region. Exact bounded-width DP supplies pricing.
An explicit rational perturbation makes every policy discovery proper
for that region, even if pricing at a boundary returns an arbitrary tied
native assignment. Hypograph vertex checks then certify the whole
regional envelope, with finite-bit construction and replay costs.

This is an output-sensitive refinement of an existing local theorem.
It is not a new convex-hull enumeration principle. The count can itself
be large, and every pricing solve, vertex computation, witness and
convex master remains charged.

## 1. Closest actual sources and scope of the increment

The closest result is [interface geometry, Section 5, Theorem 4](interface-geometry.md).
It already reconstructs a finite affine-policy envelope by querying
vertices of a compact hypograph outer approximation, certifies equality
when all outer vertices are valid, and then solves one convex master per
retained policy. Its count is in returned dictionary members `K_out`
and true hypograph vertices. It explicitly warns that a tie oracle can
return redundant policies, so the count need not be in actual pieces.
The present note addresses exactly that qualification, with an explicit
native pricing implementation and a regional proper-policy tie contract.

The [prior scout](../checks/supported_policy_recourse/prior-scout.md) records
primary passages and comparison limits. Particularly relevant are:

- [Grötschel–Lovász–Schrijver, local primary](../../literature/papers/grotschel1988-geometric-algorithms-and-combinatorial-optimization/fulltext.md),
  Lemma 6.5.1 and Remark 6.5.2, physical p.193/printed p.181. They
  explicitly use `(epsilon,epsilon^2,...,epsilon^n)` to select a unique
  optimum vertex and discuss secondary optimization on a tied face.
  Such perturbation is classical. Here it must also stay inside the
  requested region and preserve a strict violated vertex.
- [Scott–Geunes, local primary](../../literature/papers/geunes2025-a-normal-fan-projection-algorithm/fulltext.md),
  Section 4.3 and Theorem 3. A direction in a projected normal-fan
  interior has a unique coefficient point, so **any** native optimizer
  maps to that point. Their algorithm uses a supplied refinement
  arrangement. The pricing-only construction below does not receive
  the hidden policy comparison arrangement.
- Output-sensitive arrangement and Minkowski enumeration are also
  established in [Ferrez–Fukuda–Liebling, Theorem 4.1](../../literature/papers/liebling2005-solving-the-fixed-rank-convex/fulltext.md)
  and [Fukuda, Theorem 3.3](../../literature/papers/fukuda2004-from-the-zonotope-construction-to/fulltext.md).
  Their explicit geometric inputs/oracles differ from a coupled native
  recourse model. No new general enumeration principle is claimed.
- [Value-function elimination](../../paper-decomposition-aware/sections/recourse-valuefn.tex),
  Lemma `lem:valuefunction` and Theorem `thm:valuefn`, already retains
  original feasible completions, transferred curvature/growth and paid
  exact recourse work. It does not assert this proper-piece bound.
- [Implicit branch coverage](implicit-branch-coverage.md), Sections 1–3,
  already constructs product catalogs through local comparison
  arrangements, treats monotone scalar cut recourse and retains an exact
  convex core. [Regional branch compression](frontier/regional-branches.md)
  already gives the Taylor lower/completion bracket. Those are reused
  interfaces, not new discoveries.
- [Lattice-slope recourse](lattice-slope-recourse.md) is a separate
  candidate paying a numerical aggregate integer slope range. It is
  compared below, not used as a proved premise. [Gajjar–Radhakrishnan,
  Theorem 1](../../literature/papers/gajjar2018-parametric-shortest-paths-in-planar/fulltext.md)
  shows why polynomial coefficient length alone does not imply small
  parametric output. The new count is not automatically polynomial.

The bounded comparison does not establish worldwide priority. The useful
additional contract is a finite-bit original-policy producer whose count
uses proper pieces of the **regional** envelope, rather than arbitrary
tied dictionary members, all coefficient-polytope vertices, numerical
slope range, or a supplied full comparison arrangement.

## 2. Region, native model, and exact pricing

Use coordinates on the actual affine hull of the parameter region.
Specifically, original parameters are `x=x0+T u`, where `T` is a supplied
rational matrix with independent columns and

\[
 P=\{u\in\mathbb R^d:A u\le b\}
\]

is nonempty, compact and full-dimensional, with `0` in its interior.
Remove valid zero rows; all remaining rows have `b_j>0`. Let `h` be
their number. A rational box `|u_i|<=R_i` is supplied and verified by
coordinate LP bounds or LP-dual certificates. The affine chart must
describe exactly the original region. If original inequalities are
given separately, check both inclusions and the affine-hull equations
by rational linear algebra/LP certificates, with all work charged.
This is not permission to discard a face or replace a lower-dimensional
region by an ambient full-dimensional box. Equivalently, the chart and
`P` can themselves be the native input representation of that region.

The zero-dimensional case is a singleton original parameter point and
is handled separately by one exact recourse DP. All affine policies
there restrict to constants; only their least constant is needed.

Native recourse variables `z_j` have explicit nonempty finite menus,
of maximum cardinality `K`. Complete local Boolean predicate tables,
independent of `u`, define `Z`. There is no other recourse feasibility
condition. Every `z in Z` is an original feasible choice throughout the
original region. Every objective factor has a complete rational affine
table in these region coordinates:

\[
 \ell_t(u,\eta)=a_t(\eta)+g_t(\eta)^Tu,
 \quad \eta\in\prod_{j\in E_t}Z_j,\qquad
 W(u)=\min_{z\in Z}\ell_z(u),\quad
 \ell_z(u)=\sum_t\ell_t(u,z_{E_t}).                       \tag{SP1}
\]

These may be exact original affine costs or local Taylor jets for
Section 7. A supplied tree decomposition with `N>=1` bags of cardinality
at most `p` covers every complete recourse factor/predicate scope.
Validate running intersection, scopes, home bags, keys and table
completeness. Each factor/predicate occurs once. Empty-scope constants
are charged once; no variables can be represented by one empty root.
Take `K=1` if there are no recourse variables. Contradictory predicates
are infeasibility, while empty menus/incomplete tables are invalid input.

First decide `Z` by Boolean bag DP. Its infeasible root is a replayable
original infeasibility certificate. Below assume `Z` nonempty. For a
rational query `u`, exact scalar bag messages minimize (SP1), enforcing
all original predicates. Backtracking returns an original feasible
assignment and its **aggregate** coefficient point

\[
 p_z=(a_z,g_z),\qquad a_z=\sum_t a_t(z_{E_t}),\quad
 g_z=\sum_t g_t(z_{E_t}).                                \tag{SP2}
\]

Messages are ordinary separator minima of home costs plus child
messages, conditional on the separator assignment. Subtree induction
proves exactness, including negative costs and tied assignments.
Infinite entries are skipped; no subtraction of infinities occurs.
There are at most `K^p` bag assignments per scan, giving
`K^{O(p)} poly(I+B+1)` bit work at query height `B`. Here `I` includes
the chart, region, box/inclusion certificates, all rational tables,
predicates, tree and indices. Finite message costs sum selected local
rationals once. A common product of input/query denominators has
polynomial bit length; costs do not acquire exponentially nested
denominators. Actual menu labels and full witness output remain charged.

Several native assignments can have the same restricted point `(a,g)`.
They are one affine policy for this note. An arbitrary one of their
original feasible assignments suffices. Different original gradients
that agree after the affine chart are likewise one restricted policy.

## 3. Proper regional policies and uniform coefficient bounds

Call a distinct restricted point `p=(a,g)` **proper** if its affine
function is uniquely minimal among all distinct points (SP2) on a
nonempty open subset of `int P`. Let `T_*` be the number of these
points. Native duplicates and policies only tied on a boundary or
switching face do not increase `T_*`.

**Candidate lemma SP-A.** `1<=T_*<infinity` and

\[
 W(u)=\min_{p\text{ proper}}(a_p+g_p^Tu)\quad(u\in P).     \tag{SP3}
\]

**Proof.** There are finitely many native assignments. After identical
restricted planes are identified, equality of any two is a proper affine
hyperplane or the empty set. Away from this finite hyperplane union in
`int P`, a unique plane minimizes; it remains unique in a neighborhood
and is proper. Such points are dense in `P`. Both finite minima are
continuous, so agreement on this dense set extends to `P`. QED.

Every proper plane is needed in any exact catalog of original planes:
at a point where it is uniquely minimal, any catalog omitting it has
strictly larger value. Thus an exact catalog containing only proper
planes contains precisely `T_*` distinct restricted points. The count
is a property of the requested region, not of all support directions
of the full coefficient polytope. The algorithm receives neither this
count nor the hidden policy hyperplanes.

The following explicit bounds are computable from the local tables.
Let `D` be the product of the positive denominators of **all** local
intercept/gradient entries after restriction to the chart, and set

\[
 C_0=1+\sum_t\max_\eta\max_{j=0,...,d}|D p_{t,j}(\eta)|,
 \qquad G=\sum_t\max_\eta\|g_t(\eta)\|_1.                 \tag{SP4}
\]

Each `D p_z` is integral and every coordinate has absolute value less
than `C_0`. All these bounds have polynomial bit length. Every policy
gradient has `l1` norm at most `G`, so both `W` and every minimum of
stored original policies are `G`-Lipschitz in the infinity norm. Huge
slopes/common offsets affect these **bit lengths**, without introducing
a loop over their numerical values.

## 4. Realizable proper selection near a violated point

Let `u in P` be rational. Suppose a current finite original-policy
envelope `W_K` has a strict known error

\[
 \gamma=W_K(u)-W(u)>0.                                  \tag{SP5}
\]

Choose

\[
 \tau=\min\{1/2,\gamma/[16(G+1)(\|u\|_\infty+1)]\},
 \quad y=(1-\tau)u.                                    \tag{SP6}
\]

Then `y in int P` and `||y-u||_infty<=gamma/[16(G+1)]`.
Let `D_y` be the product of the positive denominators of `y_i`, and
choose the integer

\[
 U_y=1+\left\lceil2C_0D_y(1+\sum_i|y_i|)\right\rceil.
\]

For `d>=1`, choose a positive rational `epsilon` no larger than

\[
 \min\left\{\frac12,\frac1{4(d+1)U_y},
 \frac\gamma{16(G+1)},
 \min_j\frac{b_j-A_jy}{2(\|A_j\|_1+1)}\right\},
 \qquad w=y+(\epsilon,\epsilon^2,...,\epsilon^d).          \tag{SP7}
\]

All terms are positive. Taking their minimum is one explicit choice.
For initialization use `y=0` and omit the `gamma` term in (SP7).

**Candidate lemma SP-B (region-preserving proper cut).** Exact pricing
at `w` returns a unique **restricted coefficient point**, regardless
of native ties. It is proper on `P`. In the violated-point case it
also strictly cuts the original violated value:

\[
 \ell_{p_w}(u)<W_K(u).                                  \tag{SP8}
\]

Thus it is a previously absent proper point. All arithmetic and query
heights are polynomial in `I+height(u)+height(gamma)`; no numerical
policy count, separation parameter or hidden hyperplane list is used.

**Proof.** For each region row, its slack at `y` is
`(1-tau)(b_j-A_ju)+tau b_j>0`. In (SP7), the perturbation has infinity
norm at most `epsilon`; its row displacement is at most
`||A_j||_1 epsilon`, less than half the allowed slack. Thus `w` is
strictly interior. Initialization has the same property.

For two distinct restricted policy points, multiply their value
difference at `y+(e,e^2,...,e^d)` by `D D_y`. It is a nonzero
integer-coefficient polynomial in `e`, of degree at most `d`. Its
constant coefficient is bounded by
`2 C_0 D_y(1+sum |y_i|)`, and each other coefficient by `2 C_0 D_y`.
Every coefficient therefore has absolute value less than `U_y`.
If `j` is the first nonzero coefficient index, that coefficient has
absolute value at least one. At `0<e<=1/[4(d+1)U_y]`, the tail has
absolute value at most

\[
 U_y e^{j+1}/(1-e)\le2U_y e\,e^j<e^j/2.
\]

It cannot cancel the first term. Hence all distinct restricted policies
have different values at `w`; the minimizing point is unique. Since
`w` is interior and the dictionary is finite, that point remains
uniquely minimal nearby and is proper.

For (SP8), the total displacement satisfies
`||w-u||_infty<=gamma/[8(G+1)]`. A minimizing original policy at `w`
has

\[
 \ell_{p_w}(u)\le W(w)+G\|w-u\|_\infty
 \le W(u)+2G\|w-u\|_\infty
 <W(u)+\gamma=W_K(u).
\]

Every policy already in `K` has value at least `W_K(u)` at `u`, so
the new point was absent. Products of input denominators, rational
slacks and minima have polynomial bit length. Raising `epsilon` to
powers at most `d` multiplies bit length by at most `d`, itself charged
in `I`. This proves the stated finite-bit bound. QED.

The perturbed policy need not minimize at the **unperturbed** point.
Only its strict cut there and proper regional exposure are asserted.
This distinction is essential: ordinary exact lexicographic selection
on the original minimizing face could select a plane relevant only
at a boundary of `P`.

## 5. Complete hypograph construction, stopping rule and output cost

Compute the rational bound and floor

\[
 B_0=\sum_t\max_\eta\left[|a_t(\eta)|+
                              \sum_i|g_{t,i}(\eta)|R_i\right],
 \qquad m=-B_0-1.                                       \tag{SP9}
\]

Every original affine policy, hence `W`, is strictly above `m` on `P`.
Use the initialization part of SP-B to get one proper policy `K`.
Maintain the compact outer polytope

\[
 H_K=\{(u,t):u\in P,\ m\le t\le\ell_p(u)\ (p\in K)\},
 \quad H=\{(u,t):u\in P,\ m\le t\le W(u)\}.             \tag{SP10}
\]

These have dimension `d+1`, and `H subset H_K`. At each stage enumerate
every vertex of `H_K` by all subsets of `d+1` independent active rows,
solving the rational system and checking every inequality. Deduplicate
vertices. Base vertices with `t=m` belong to `H`. For any unchecked
other vertex, some upper-policy row must be active, or a small vertical
motion of either sign would contradict extremality. Therefore
`t=W_K(u)>=W(u)`. Price at its `u` by the original exact DP.

- If `t=W(u)`, cache that geometric vertex as verified.
- If `t>W(u)`, use its gap as `gamma` in SP-B, add the resulting proper
  original policy, and restart vertex enumeration.
- When all nonbase vertices are verified, return `K` and their pricing
  certificates. No mesh or tolerance stopping rule is used.

**Candidate theorem SP-C (proper-policy production and replay).** This
algorithm terminates with exactly the `T_*` distinct proper restricted
planes and an original feasible witness for each. It proves

\[
 W(u)=\min_{p\in K}\ell_p(u)\quad(u\in P).               \tag{SP11}
\]

Let `V_H` be the number of vertices of the true polytope `H`. The number
of exact pricing DP calls is at most

\[
             2T_*-1+V_H,\qquad
 V_H\le {h+T_*+1\choose d+1}.                            \tag{SP12}
\]

This counts one initial proper query, one failed-vertex value query and
one proper-selection query per addition, and successful value queries.
Feasibility, chart verification, box bounds, rational arithmetic, vertex
enumeration and original witness writing are additional charged work.
A direct complete implementation has the coarse bit bound

\[
 (T_*+1)(h+T_*+1)^{d+2}K^{O(p)}\,poly(I+1),              \tag{SP13}
\]

for construction, output size and replay; the polynomial exponent in
`I` is absolute. Consequently this is output-polynomial for fixed
relative interface dimension `d` and fixed `p,K`, independently of
numerical slope range. It is not an FPT input bound in `d` and is not
a claim that `T_*` is small or computable cheaply in advance.

**Proof.** Every addition cuts the failed vertex by (SP8) and adds a new
proper point. There are at most `T_*-1` additions after initialization.
If a verified vertex belongs to `H` and is extreme in the current
`H_K`, it is also extreme in `H` and in every subsequent outer polytope
containing `H`. Cache it: it is never priced successfully twice. Thus
there are at most `V_H` successful queries. This proves termination and
the first bound (SP12).

At stopping, every outer vertex belongs to `H`. A compact polytope is
the convex hull of its vertices, and `H` is convex. Hence `H_K subset H`;
the reverse containment always held. This proves (SP11). By SP-A and
necessity of every proper plane, the catalog has exactly `T_*` points.
Equation (SP3) gives an `H` description with at most `h+T_*+1` rows.
Each vertex has `d+1` independent active rows, so the second bound
(SP12) follows even with degeneracies and redundant region rows.

For the bit bound, every stored plane is a sum of input rational entries,
with height polynomial in `I`. A current vertex solves a system of
dimension `d+1` of region/plane/floor rows. Rational determinants give
height polynomial in `I`; it does not grow recursively with the number
of discoveries. Its exact priced value and gap have polynomial height.
SP-B therefore produces polynomial-height new queries. There are at
most `T_*` enumeration stages. Each scans at most
`binomial(h+T_*+1,d+1)` active-row sets, validates all rows, and uses
polynomial-bit linear algebra. Together with (SP12), paid DP and full
witness output this is bounded by (SP13). QED.

For final replay, check the original input/chart and each stored original
witness, reconstruct its restricted affine point, recompute all vertices
of the final `H_K`, and rerun exact pricing at every nonbase vertex.
Require equality there. This proves coverage without trusting search
history, a supplied completeness list, a value oracle or `T_*` itself.
Supplied message tables can instead be checked by complete finite
recurrences; arbitrary scalar lower numbers are insufficient. Proper
selection is needed for the producer's count, not certificate soundness.
The final coverage replay is smaller than the full search bound (SP13).

For `d=0`, one scalar recourse solve gives the exact least constant and
one original witness; take `T_*=1`. Constant factors, no objective factors,
no recourse variables, huge rational labels and duplicate native optima
are included. No exact real comparison or supplied hyperplane arrangement
is assumed. The producer uses exact rational pricing throughout.

## 6. Exact original affine models and convex masters

Suppose original costs are exactly (SP1), plus a continuous convex core
`psi(x0+T u)`. Then

\[
 \min_{u\in P,z\in Z}[\psi(x_0+Tu)+\ell_z(u)]
 =\min_{p\in K}\min_{u\in P}[\psi(x_0+Tu)+\ell_p(u)].     \tag{SP14}
\]

Each inner problem is a convex problem on the complete original regional
domain and is attained. At most `T_*` **certified global convex solves**
give the exact optimum and an original feasible witness. Every branch
needs its lower certificate, not only the winning branch. There is no
restriction to the parameter points where that branch was discovered.
For rational convex quadratic `psi` and rational polyhedral `P`, use
polynomial-bit convex QP algorithms with rational primal/KKT certificates;
charge all `T_*` solves and their complete original output. General convex
core representation/solve costs remain an explicit additional interface.
A nonconvex core requires global inner solves, with no polynomial claim.

The master interchange and feasible lift already occur in the local
interface theorem. The added point here is that the constructed catalog
contains only proper regional planes and that its pricing and arithmetic
are supplied by the native input contract.

## 7. Local nonlinear Taylor records, with the original-domain gap

Let the original objective be
`F(x,z)=psi(x)+sum_t q_t(x,z_E_t)`, on the same original charted region
and native `Z`. Assume the original local records have verified rational
jets at `x0`; their restricted jets are
`a_t=q_t(x0,eta)`, `g_t=T^T grad_x q_t(x0,eta)`. Suppose uniform local
remainder certificates imply, for every original feasible `z` and `u in P`,

\[
 \left|\sum_t q_t(x_0+Tu,z_{E_t})-\ell_z(u)\right|\le e_P,
 \qquad e_P\ge0.                                       \tag{SP15}
\]

For example, valid matrices `W_t>=0` on the original region with
`|q_t(x0+Tu,eta)-ell_t(u,eta)|<=u^TT^TW_tTu/2`, followed by a verified
rational region bound, give (SP15). This is not an assumed cheap
PSD-quadratic-maximization oracle. An enclosing box and absolute-entry
bounds suffice conservatively. Keep the core exact.

**Candidate corollary SP-D.** Apply SP-C to the jets. At a parameter `u`,
select any minimizing stored plane and its original native witness `z^p`.
Then

\[
 L(u)=\psi(x_0+Tu)+\min_{p\in K}\ell_p(u)-e_P
 \le\min_{z\in Z}F(x_0+Tu,z)\le F(x_0+Tu,z^p),
 \qquad F(x_0+Tu,z^p)-L(u)\le2e_P.                       \tag{SP16}
\]

Minimize the lower master with all `T_*` certified convex calls as in
(SP14), subtracting `e_P`. Complete at a minimizing parameter with a
minimizing stored plane. This yields a global original feasible
lower/upper gap at most `2e_P`. If each master returns a valid lower
bound and an exactly feasible point within `eta` of it, the gap is
`2e_P+eta`, using a point for the smallest branch lower bound.

**Proof.** Apply (SP15) to every original policy. Taking a minimum
preserves its absolute error from the exact jet envelope (SP11).
The selected original policy has its jet equal to that envelope, so
its original cost is at most the envelope plus `e_P`. The master
argument is the finite minimum identity and this pointwise bracket.
QED. This is the existing Taylor interface, now using the proper catalog.

A concrete implementation uses explicit sparse rational polynomial
records of charged total degree (`D<=I`, or a fixed degree bound),
original rational region data and rational convex quadratic `psi`.
Compute jets and transformed gradients without expanding a multivariate
polynomial after affine substitution. Original monomial evaluation and
differentiation have fixed polynomial bit cost with charged degree.
Interval Hessian-entry bounds on a verified original enclosing box give
local scalar PSD remainders by absolute row sums. Evaluate the final
original polynomials at the lifted rational point. All these scans,
certificates, output bits and convex solves are paid. The transformed
jet encoding has polynomial length in the original encoding; use that
length in `I` above.

If local records are themselves minimized continuous recourse values,
their exact jets, verified global remainders and original feasible
attaining completions need separate paid certificates. They are not
supplied by an arbitrary stationary NLP solve. No such generic oracle
is included here. Approximate pricing, changing native feasibility with
the parameter and uncharged degree/circuit encodings are outside scope.

## 8. Where the parameter helps, and stronger baselines

**Large slope range, only two proper pieces.** On a nonempty binary path forbid
adjacent ones. Give unit `i` the affine cost `2^(B+i) z_i u`, with
`u in [-1,1]`, `B>=0`. Let `W_max` be the maximum feasible total weight.
For `u>0`, only the zero-weight plane is minimal; for `u<0`, only the
maximum-weight plane is minimal. At zero every feasible weight ties.
Thus `T_*=2`, even though at least `2^ceil(n/2)` native assignments
are feasible and the actual integer slope range is `W_max`, exponential
in the coefficient bit parameter. With a supplied unit lattice, the lattice source's dense range bound
pays `W_max+1`. Its supplied rational lattice can instead use the common
spacing `2^(B+1)`, removing the common B scale. The normalized range
still is at least `2^(n-1)`, because the last singleton is feasible.
The present theorem pays two policies, scalar geometry, ordinary path
pricing and the input bits. All constraints fit size-two
bags. Policies tied only at the switch are never added.

This family has a stronger elementary baseline: all coefficient points
are collinear, so two min/max-weight DPs already solve its complete
envelope. It illustrates the difference in parameter contracts, not a
new tractability class for that example or practical superiority over
that direct baseline. The generic method does not assume this global
collinearity or receive the proper policies beforehand.

**Boundary ties.** Replacing the unit costs by `2^(B+i) z_i (u+1)` on
the same region gives `T_*=1`: zero is uniquely best throughout its
interior, while every feasible native assignment ties at `u=-1`.
Ordinary exact or lexicographic pricing there may return a nonproper
plane. The reconstruction uses its value, without adding that plane
when equality already holds. A discovery after a strict violation uses
SP-B and therefore adds an interior proper plane. Boundary-only policies
cannot inflate the production count.

**Affine-hull restriction.** On the physical line
`x=(1,2,3)+u(1,0,1)`, `-1<=u<=1`, the distinct physical affine costs
`0`, `A(x_2-2)`, `x_1-1`, and `x_3-3` restrict to just `0` and `u`.
There are two proper regional planes, regardless of the size of `A`.
Native witnesses still refer to the original four choices. Counting
ambient coefficient vertices, rather than restricted planes, would not
express the guarantee proved here. A singleton region has just the one
least constant, regardless of tied ambient gradients.

**No dimension-only tractability.** For independent binary choices
`ell_z(u)=sum_i z_i u_i` on `[-1,1]^d`, every sign orthant has its own
unique minimizing plane. Hence `T_*=2^d` even at recourse bag size one.
This is a catalog-size statement, not hardness of this separable example.
The parametric shortest-path primary predecessor supplies a separate
warning that even a scalar interface and polynomial coefficient bits
need not imply a polynomial-size envelope in general native models.

Small proper output, a low-dimensional **explicitly represented** region,
cheap exact native pricing and paid certified convex masters remain
substantive conditions. Eliminating a high-dimensional projection for
free, enumerating a hidden comparison arrangement for free, or treating
all continuous recourse as finite choices would change the theorem.
The result does not replace existing growth-based methods' logarithmic
accuracy guarantees; a regional nonlinear error still pays its Taylor
allowance and any required regional cover construction.

## 9. Author checks and independent-review handoff

[The check record](../checks/supported_policy_recourse/README.md) identifies
the targeted exact diagnostics, sources and artifact checks actually run.
They test hypograph coverage against exhaustive native pricing, proper
policy counts against a separate finite LP oracle, boundary/switch ties,
large slopes, lower-dimensional restriction and exact/Taylor master gaps.
Finite diagnostics and the separate source scout provide neither full
proof review. No network, project-wide verification or CI was used.

Two later independent non-author FULL reviewers must each cover SP1–SP16,
all of SP-A/B/C/D, chart/relative-interior and zero-dimensional semantics,
exact native pricing, uniform hidden-policy coefficient bounds, violation
preservation, proper-policy production, vertex persistence/completeness,
bit and output costs, original-domain replay, all examples and stronger
baselines, and the local predecessor comparison. All claims remain
CANDIDATE until both reviews and any required repairs are complete.
The note and owned evidence freeze after the final author handoff.
