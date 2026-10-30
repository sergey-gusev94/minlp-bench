# Certified completion of mixed-port passive gas components

2026-10-28. **AUTHOR CANDIDATE, 0/2 independent ENTIRE full reviews.**
Root and helpers are coauthors, not review votes. This separate complete
main proves the native input/output composition, including production,
all original box tests, physical-state representation and full bit replay.
Both fresh NONAUTHOR ENTIRE reviews must cover this entire main, the
unchanged372-line scout, ENTIRE290-line growth support including its
optional LP route, and every used classical producer/source contract.
No old acceptance or component check supplies a new mathematical vote.
Earlier sources and their historical candidate headers remain unchanged.

**Theorem NC (native completion interface).** A classical convex producer
gives a complete rational-enclosure
and margin-decision interface for a fixed passive gas component with mixed
physical port data. Mixed-boundary existence/uniqueness and energy methods
are already classical: Vuffray–Misra–Chertkov's Theorem 2 directly treats
multiple fixed terminal potentials and other fixed injections. The narrow
composition below pays the original flow/potential enclosures, every native
box test, representation and bit/replay costs. It does not claim a new
energy solver, generic tractability principle or authenticated speedup.

## 1. Native query and exact output representation

Let an oriented loopless multigraph have n>=1 vertices, m>=0 edges and
connected underlying graph. Parallel edges and arbitrary orientation are
allowed. N has +1 at an edge's tail and -1 at its head. All input below is
finite rational data. Each edge has beta_e>0, a signed real flow x_e and
its ORIGINAL finite ordered box [l_e,u_e]. Every vertex has its ORIGINAL
finite ordered potential box [L_v,U_v]. Potentials represent squared gas
pressures when this model is used for gas; any required nonnegativity is
retained in those original boxes.

A nonempty set B consists of ACTUAL Dirichlet ports with prescribed
absolute potentials pi_B. Put R=V\B and prescribe b_R at EVERY vertex
in R, including genuine internal zero nominations and any Neumann ports.
No balance condition on sum_R b_R is imposed. The exact native equations
are

    N_R x=b_R,
    beta_e psi(x_e)=(N^T pi)_e, psi(t)=t|t|,
    pi restricted to B equals the given pi_B.                 (NC1)

Boundary net flows b_B=N_B x are OUTPUTS. They are not silently fixed,
discarded or replaced by arbitrary independent values. Their sum with
b_R is zero by the incidence identity. A caller that also fixes b_B has
an additional problem outside this query. No active element or other
physical row is represented by the present model.

First define the unique NC1 state WITHOUT imposing the native boxes.
The produced exact state is this unique solution, together with a
deterministic arbitrary-accuracy rational enclosure producer. It is not
claimed to have rational coordinates or a short expanded algebraic form.
For every nonnegative integer q the producer returns rational intervals
for all x,pi,b_B, each with half-width <=2^-q, in poly(I+q) bit work.
Here I pays the complete rational query and graph. The intervals certify
the SAME exact state; successive centers need not satisfy nonlinear NC1.
They form a fast Cauchy name with a stated error modulus.

For a positive rational input delta, a finite additional call returns:

- FEASIBLE if its intervals certify that the unique exact state satisfies
  EVERY original flow and potential box;
- INFEASIBLE if one interval certifies a true coordinate outside its box;
- UNRESOLVED otherwise, with a native bound within delta/2 of a true
  coordinate.

No false positive or false negative is permitted. If all true x/pi
coordinates are inside their bounds by >=delta, FEASIBLE is guaranteed.
If at least one violates a bound by >=delta, INFEASIBLE is guaranteed.
Exact face contact and smaller separations can remain unresolved. The
work is polynomial in I and the binary encoding length of delta, not
its numerical reciprocal. This is a margin contract, not exact arbitrary
closed-box decision. Fixed pi_B rows are checked too, without gauge shifts.

First handle the connected one-vertex/no-edge case. Nonempty B then is
that sole vertex, R is empty, x is empty, pi is its given rational value,
and b_B=0. Return singleton enclosures at every accuracy; test its original
potential box exactly. If an energy record is requested use U=ell=0 and
gap zero. No beta minimum, m denominator, forest inverse or optimizer is
formed in this branch. All later sections assume n>=2,m>=1. Empty vertex
sets, disconnected inputs, missing Dirichlet roots, nonpositive beta,
nonfinite data or unordered boxes are outside the stated contract.

## 2. Rational affine chart and the classical energy characterization

Choose a spanning forest with one root at EACH B vertex, including all
vertices in R and exactly one B vertex per tree. A multi-source graph
search constructs it; fix original-ID tie order and one deterministic
GLS implementation throughout. Its r=|R| forest edges F give a square reduced
incidence N_R,F with determinant +/-1: order nonroot vertices by depth
and solve leaf-to-root. Each inverse entry is 0,+1 or -1. Let J=E\F,
d=m-r and set

    x_J=z, x_F=N_R,F^-1(b_R-N_R,J z),
    x=x0+Cz, C_J=I, C_F=-N_R,F^-1 N_R,J.                    (NC2)

This parametrizes EVERY N_R-feasible flow exactly. Forest cut sums show
C has entries 0,+1,-1: a free edge changes flows only along the forest
paths to its endpoint roots, with cancellation on a shared path. Also
|x0_e|<=S:=sum_R |b_v|. The dimension is cycle rank+|B|-1, not merely
cycle rank. For R empty the forest is empty and C=I. No artificial
Dirichlet injections or full balanced nomination vector is introduced.

N_R has full row rank. If N_R^T a=0, extend a by zero on nonempty B.
The resulting vector is in ker N^T, which consists of constants on a
connected graph; it is zero. Put h=N_B^T pi_B and define

    F(x)=sum_e beta_e |x_e|^3/3 - h^T x,
    f(z)=F(x0+Cz).                                          (NC3)

F is strictly convex and coercive on all of R^m; its restriction to the
nonempty affine space therefore has a unique minimizer x*. Stationarity
gives grad F(x*)=N_R^T pi_R for unique pi_R, since N_R has full row rank.
Thus beta x*|x*|=N_B^T pi_B+N_R^T pi_R=N^T pi, exactly NC1.
Conversely any NC1 state is stationary on the affine space, hence is this
unique minimizer and potential vector. All Dirichlet values enter h.
There is no post-hoc common shift that preserves arbitrary fixed pi_B.

This mixed existence/uniqueness is included to prove the reduction, not
claimed as new. For |B|=1 it is already Gross's fixed balanced-nomination
energy state with its one prescribed gauge. Multiple B is directly within
the classical mixed-boundary predecessor noted in Section 8.

## 3. Explicit coercive radius, original metric and rational queries

Write beta_min=min beta_e, beta_max=max beta_e, H=||h||_1 and
F0=F(x0). For t=||x||_infinity,

    F(x)>=beta_min t^3/3-Ht.

Set the positive rational

    T=1+3(H+|F0|+1)/beta_min.                                (NC4)

For t>=T, t>=1 and beta_min t^2/3>=H+|F0|+1, so
F(x)>=t(|F0|+1)>F0. Therefore ||x*||_infinity<T, and the free-coordinate
identity in NC2 gives |z*_j|<T. Minimize f on the ARTIFICIAL cube
Q=[-2T,2T]^d. Its minimizer is exactly the unboxed physical optimizer.
These artificial bounds are not native caps; putting the native caps
into the energy minimization could introduce bound multipliers and change
NC1. F0 can be negative, so bisection between zero and F0 is not valid.

If d=0, the flow is x0, forest integration gives exact rational pi, and
all box tests are exact; no ellipsoid or positive-dimensional query is
needed. Set U=ell=F0, Dgap=0 and use empty chart/gradient vectors and
singleton intervals for x,pi,b_B. Every accuracy request returns this
same exact state. This includes the one-Dirichlet-root tree case.
Assume d>0 below.
On Q put

    M=max(1,S+2dT),
    W=1+m beta_max M^3/3+HM,
    G=1+dm(beta_max M^2+H),
    L_f=1+2 beta_max M md, K0=max(1,16dT^2 L_f).              (NC5)

Then |x_e(z)|<=M, |f(z)|<=W and ||grad f(z)||_2<=G.
The Hessian is C^T diag(2 beta_e |x_e(z)|) C, hence
0<=Hess f<=L_f I, using ||C||_F^2<=md. Zero flows are allowed and cause
no positive-curvature claim. Value and gradient use the signs of the m
rational affine flows to evaluate the absolute cubes and x|x| exactly.
No global polynomial/orthant expansion, radical or derivative oracle is
used. Query/output arithmetic is polynomial in input and rational query
heights. All constants in NC2-NC5 have polynomial binary length, even
when their numerical values are large.

## 4. Fully paid convex value production and exact chart repair

The ONLY non-elementary optimization primitive is the classical GLS
weak-separation-to-weak-optimization bit theorem, with the exact near-
feasible/eroded-body output in Definition 2.1.10 and Corollary 4.2.7.
Its complete existing specialization is the bounded-epigraph part of
[convex-patch-evaluation](../../research-20261002/new-direction/convex-patch-evaluation.md).
No strong-convexity conclusion from that lemma is imported. Here are
all hypotheses and the repair for this piecewise-cubic f.

Use the full-dimensional compact convex body

    K={(z,t):z in Q, f(z)<=t<=W+2}.

It contains the radius r0=1/2 Euclidean ball about a0=(0,W+1), since
T>1 and |f|<=W on Q. It lies within radius R0=2dT+2W+2 about a0.
Check the cube and top cap before evaluating a tangent. A violated linear
row separates directly; if t<f(z), use
t'>=f(z)+grad f(z)^T(z'-z). Its normal has last component -1 and is
nonzero even at a zero gradient. Divide by its rational infinity norm.
This is a polynomial-query-bit strong separator, hence a valid weak one.
Translate by a0 when supplying the circumscribed-body theorem.

For requested rational value gap v>0 put

    A0=1+(2W+1)/r0, C0=G+2+(2W+1)/r0,
    e=min(r0/2,v/C0).

GLS for objective -t returns rational (ztilde,ttilde) within distance e
of K and compared within e against K eroded by e. Empty erosion cannot
occur: with lambda=e/r0, the point
(1-lambda)(z*,f*)+lambda a0 has its radius-e ball in K by convexity and
the known inner ball. Its last coordinate is <=f*+e(2W+1)/r0. Hence
ttilde<=f*+A0 e.

Clip ztilde COORDINATEWISE to Q, obtaining rational zhat. A nearby
(zbar,tbar) in K has ||zhat-zbar||_2<=e, by box projection's nonexpansiveness,
and |tbar-ttilde|<=e. Both chart points lie in Q, so
f(zhat)<=ttilde+(G+1)e<=f*+C0 e<=f*+v. NC2 maps zhat to a rational
flow satisfying EVERY prescribed Neumann balance exactly. It need not
satisfy nonlinear pressure laws. All near-feasible and erosion errors
are paid; no exact-feasible output is assumed from GLS itself.

GLS's oracle-polynomial Turing composition applies because its body radii,
center, tolerances and normalized separator answers have polynomial binary
length. Sections 4.1 and 1.2-1.3 of GLS supply the bit model; there is no
unrounded real-arithmetic ellipsoid assertion here. The explicit rational
piecewise queries above meet the same hypotheses as a polynomial oracle.
This is classical weak convex optimization, not a new optimization engine.

## 5. A finite tangent lower and a guaranteed small certified gap

For rational zhat in Q compute g=grad f(zhat). A linear minimizer over Q
has w_j=-2T sign(g_j), choosing w_j=0 when g_j=0. Define

    U=f(zhat), ell=U-g^T zhat-2T||g||_1,
    Dgap=U-ell=g^T(zhat-w)>=0.                               (NC6)

Convexity makes ell<=f*=F(x*)<=U. The radius proof makes this a GLOBAL
unboxed optimizer lower, not merely a bound for an artificially clipped
physical model. The tangent LP has a direct closed-form solution, so no
LP oracle or unknown multiplier is needed in production or replay.

To produce Dgap<=eta for any positive rational eta, first run Section 4
with v=min(eta/4,eta^2/(16K0)). Smoothness on the feasible segment from
zhat to w gives, for 0<=a<=1,

    f(zhat)-f* >= a Dgap - K0 a^2/2.

If Dgap>eta and Dgap<=K0, choose a=Dgap/K0; the right side exceeds
eta^2/(2K0)>v. If Dgap>K0, choose a=1; it exceeds Dgap/2>eta/2>v.
Both contradict the produced value gap. Thus NC6's ACTUAL rational gap
is <=eta, with only polynomial additional accuracy bits. Replay checks
zhat in Q, exact values/gradient, ell and this gap; it need not replay
GLS's internal rounded ellipsoids.

## 6. Original-state flow, potential and boundary-output enclosures

For scalar u,v,

    (u|u|-v|v|)(u-v)>=|u-v|^3/2.

On equal-sign half-lines factor the difference; on opposite signs use
u^2+v^2>=(|u|+|v|)^2/2. Integrating along a segment gives the cubic
Bregman bound beta_e |u-v|^3/6 for beta_e |x|^3/3. The linear field in
NC3 cancels. At x*, grad F(x*) is orthogonal to every N_R-feasible
direction. Thus for EVERY affine-feasible y,

    F(y)-F(x*)>=beta_min sum_e |y_e-x*_e|^3/6.                (NC7)

This is the existing cubic modulus specialized to mixed boundaries, not
strong convexity. Given rational rho>0 with
6 Dgap<=beta_min rho^3, NC7 certifies |xhat_e-x*_e|<=rho for all e.
No cube-root operation or false exact nonlinear claim about xhat is used.

To obtain native-coordinate half-width theta in (0,1], set

    Kphys=1+m+m beta_max(2T+1), rho=theta/Kphys,
    eta=beta_min rho^3/6,

and produce NC6 at that eta. Use flow intervals xhat_e+[-rho,rho].
For each forest root b in B set pihat_b=pi_B,b EXACTLY. Along its path
to a vertex v in R put

    pihat_v=pi_B,b-sum_path sigma_e beta_e xhat_e |xhat_e|,

where sigma_e is +1 in the original edge direction, -1 against it.
The true KKT potential satisfies this same path sum with x*. Since
||x*||_infinity<T and rho<=1,

    |beta_e psi(xhat_e)-beta_e psi(x*_e)|
                    <=beta_e(2T+1)rho.

Every path has <=m edges. Hence potential intervals with half-width
m beta_max(2T+1)rho enclose pi_R and have half-width <theta; B intervals
are exact singletons. All Dirichlet roots are used, not one overwritten
common gauge. Compatibility across off-forest edges and different roots
holds for the TRUE KKT state; the rational centers need not satisfy it.

Boundary outputs have centers N_B xhat and half-width deg(b)rho, <=m rho
<theta. The true sum of boundary outputs and prescribed b_R is zero.
These are the ACTUAL port outputs, not new fixed input nominations.
Choosing theta=2^-q gives the stated deterministic Cauchy/enclosure
producer. Numerators/denominators in chart recovery, cubes, path sums,
gap checks and output intervals have polynomial height in I+q. There
are polynomially many of them, so production/output/replay is poly(I+q).
No Hessian inverse, nonzero-flow condition, optimizer algebraic expansion
or hidden numerical condition parameter is required.

## 7. Every native box, the margin trichotomy and replay

For rational delta>0 choose theta=min(1,delta/4) and produce Section 6.
Keep every original flow/potential interval unchanged. Return FEASIBLE
if every enclosure is a subset of its original box. Return INFEASIBLE
if any enclosure is strictly disjoint from its box. Otherwise select a
noncontained enclosure: because none are disjoint, it contains at least
one native bound. Its width is <=2theta<=delta/2 and it contains the
true coordinate, certifying the UNRESOLVED boundary-nearness statement.

These outcomes are sound because NC1 has exactly one unboxed state.
Any bounded native solution must be that state; no alternative capped
energy optimum can replace it. If all true coordinates have inside margin
delta, their enclosures lie in their boxes. If any violates by delta,
its enclosure is disjoint. Thus either stated margin promise forces the
corresponding decision. Exact contact, narrow boxes and zero-width boxes
have no invented margin: unresolved is allowed. The d=0 rational branch
and fixed pi_B singleton coordinates can be tested exactly.

A finite certificate contains the input/forest/chart, NC4-NC5 constants,
rational zhat,xhat,g,ell,U and rho, exact gap/radius inequalities, path
centers and all native intervals/status comparisons. The verifier checks
graph/connectivity, beta positivity, all input data, chart identities and
Neumann balances, cube membership, sign-selected evaluation, NC6 and
6 Dgap<=beta_min rho^3, signed paths and ALL original box tests. Its
polynomial cost counts actual expanded rational heights. The universal
physical meaning follows from NC1-NC7 and uniqueness, not evaluation of
nonlinear rows at rational centers. This returns a certified exact-state
name/enclosures, NOT a rational exactly physical point.

## 8. Prior overlap, evidence limits and stopping scope

The frozen [105-line audit](../checks/native_multiport_gap_prior/scout.md),
[212-line audit](../checks/next_flow_extension_prior/scout.md) and
[128-line source gate](../checks/native_completion_margin_prior/scout.md) identify
this native input/output gap and the strong existing engines.
Actual [Gross pp.2-4,6-7](../../literature/papers/gro2017-algorithmic-results-for-potential-based/original.pdf)
supplies signed native gas laws, every flow/potential box and the classical
fixed-all-injection energy baseline with a gauge. We retain its bounds,
not just its energy relaxation. Its single-pair/SP reductions are stronger
predecessors on their own classes; none is claimed new here.

Actual [Vuffray–Misra–Chertkov pp.3-5, Theorem 2](../../literature/papers/vuffray2015-monotonicity-of-dissipative-flow-networks/original.pdf)
already fixes multiple terminal potentials and other injections and
recovers terminal net flows and nonterminal potentials by convex energy.
Mixed uniqueness/existence is therefore not this note's increment.
Actual [nonlinear Kron pp.3-6 and Theorem 2.10 p.9](../../literature/papers/schaft2024-kron-reduction-of-nonlinear-networks/original.pdf)
has smooth/global-solvability/fixed-reduced-incidence hypotheses and
additional cyclic integrability; Remark 1.1 distinguishes native r=2
gas behavior. No native bounded-query or finite reduced-map catalog is
imported from that implicit theorem.

Local [05-boundaries, lines310-442](../../paper-potential-flow/complexity/sections/05-boundaries.tex)
already supplies piecewise cubic value/gradient, a fixed-nomination chart,
weak optimization and beta_min/6 growth. Local
[11-certified-computation, lines39-216](../../paper-potential-flow/complexity/sections/11-certified-computation.tex)
already supplies rational energy/flow certificates and path-potential
enclosures. The new proof does not relabel those principles as new. Its
mixed field requires a new coercive radius; the old bound based solely
on fixed total nominations is unavailable when boundary injections are
outputs. The negative energy field also prevents using a zero-to-F0
threshold bracket. Direct GLS bit accounting avoids assuming a real-
arithmetic Dadush stopping assertion proves rational Turing output.

[Convex-polytope-value-interface Section 1](../../research-20261002/new-direction/convex-polytope-value-interface.md)
already proves capped-epigraph repair and tangent-LP certificates. The
[convex cubic point theorem Section 1](../../research-20261002/new-direction/convex-cubic-polytope-point-oracle.md)
already gives stronger no-strong-curvature point approximation for an
explicit convex cubic on any bounded rational polytope. Neither is a
new solver here. The absolute-cubic sum is handled by the same paid
oracle proof without an exponential sign catalog. An alternative lifted
cubic formulation would also need its geometry/recovery paid; none is
used as an assumed point oracle in this note.

## 9. Complete author packet, evidence and review scope

The [author packet](../checks/native_mixed_port_gas_completion/README.md)
archives this whole main, ENTIRE372 scout and its original receipts,
ENTIRE290 growth support and its complete source receipts, the old
272-line convex-patch producer and actual classical GLS contracts.
The main uses the artificial CHART CUBE and direct tangent minimum in
Sections 3-5. It does not invoke the support's alternative coupled-flow
polytope or LP-dual lower as a hidden oracle. The ENTIRE support, including
that optional route and its paid LP primitive, nevertheless belongs to
both new independent review scopes. Exact source identities and individual
whole/partial read limits are recorded; a full-file copy is not a
whole-paper reading assertion.

Every query has a finite replayable rational certificate. Production uses
the classical bit algorithm, exact rational degree-three value/gradient
queries and coordinate clipping. Native KKT/growth/path arguments provide
its exact physical meaning. The original boxes are neither relaxed nor
inserted into the energy minimization; unresolved boundary cases are not
silently called feasible. Boundary injections remain explicit outputs.
No finite numerical sample proves these universal implications.

No mathematical numerical or structural experiment is performed. Only
NEW bounded metadata capture/hash/link checks are run. No saved program,
validator or old helper is executed/imported. The bounded scout's earlier
source-search incident displayed historical process-review snippets and
coverage lines; its exact available locators, the corrected nonexistent
lookup and no-op patch failure are preserved in its immutable receipts.
No raw transcript is invented and no verdict is adopted as mathematical
evidence. One support-receipt filename lookup was corrected during main
preparation; it changed no source bytes. No current independent review or
preparation/status body, moving other proof, network, project-wide check
or CI is read or run. Previous sources, packages and shared ledgers remain
unchanged.

The result is a complete classical-method native I/O interface. Mixed
uniqueness/energy, generic convex optimization, cubic certificates and
path enclosures are substantial existing predecessors. No useful actual
component with a checked margin is authenticated here. This theorem does
not construct a guarded menu, affine guard catalog, derivative jet,
response-block geometry, outer policy or whole MINLP solver; none follows
just from one completion interface. There is no new general tractability,
exact arbitrary-threshold, native-speed or publication-priority claim.
All new native reduction, radius, production, representation, every-box
margin, certificate and bit/output/replay claims require both fresh
NONAUTHOR ENTIRE reviews. Root, authors and helpers supply zero votes.
Freeze this current main and packet, then stop; no further topic is opened.
