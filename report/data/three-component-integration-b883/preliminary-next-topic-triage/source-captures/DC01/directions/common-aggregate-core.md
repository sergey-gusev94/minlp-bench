# Exact indicator optimization through one aggregate private-core interface

2026-10-27 UTC. **AUTHOR CANDIDATE THROUGHOUT; 0/2 later independent
non-author FULL reviews.** Coauthors are the parent lead and this author.
Source scouts and parent suggestions are author input, not either review.
Every result, example, cost and comparison below remains candidate.
Only repository sources were used. The [owned evidence](../checks/common_aggregate_core/README.md)
binds the source and checks. Prior sources and artifacts were unchanged.

A large continuous convex quadratic subsystem can interact with on/off
leaf variables through one nonnegative scalar aggregate without losing
exact submodular optimization of the leaf indicators. The private core
may have a coupled rational polytope, arbitrary dimension, positive
quadratic pairs and nonunique minimizers. The complete original quadratic
must be PSD. Every value query is an ordinary paid exact rational QP
over the original variables; no parametric value pieces are constructed.
Native discrete core modes are enumerated, with their full count paid.

The structural certificate is elementary concavity of a scalar envelope,
equivalently classical Topkis marginalization through a scalar fiber
profile. Convex QP, SFM and greedy certificates are established tools.
The proposed increment is the original-model class and its complete
rational production/replay contract, not a new optimization principle,
worldwide priority or demonstrated solver advantage.

## 1. Actual predecessors and the limited distinction

The [bounded author scout](../checks/boxed_hub_frontier/scout.md) records
the investigation. Its separate all-face and three-hub obstruction are
not premises or claims of this note.

- [Gomez–Han 2025](../../literature/papers/gomez2025-convex-submodular-minimization-with-indicator/fulltext.md),
  Proposition 1 and Section 2.2, pp.5–7, and Lemma 1/Theorems 1–2,
  pp.12–15, already gives submodularity, indicator lattices, Topkis
  marginalization and SFM. Theorem 3, pp.15–16, gives a signed-graph
  route to Stieltjes structure. Equation (26), p.32, explicitly uses
  \(D-D(P+D)^{-1}D\) and then SFM. Schur elimination followed by SFM
  is therefore an existing baseline. The sufficient structure here
  allows a non-Z, coupled private core and uses original QP queries
  across its active faces. Its specialized cubic-time Stieltjes
  extreme-base implementation is not imported.
- [Mixed residual recourse](../../paper-decomposition-aware/sections/recourse-mixed.tex)
  and [its appendix](../../paper-decomposition-aware/sections/appendix-recourse-cuts.tex),
  propositions cr-submod and cr-greedy, already compose convex-QP
  values, submodular marginalization, rational completion and greedy
  lowers. Their machinery is restated with the original coupled-core
  QP and the explicit oracle-dual condition below.
- [Structured guards](structured-guard-decomposition.md), SGD2,
  SGD-V and Sections 7,9, already supports convex submodular cores and
  QP certificates. Its private-completion input requires a COMPLETE
  finite cover of EXACT AFFINE values on scalar guards and a charged
  original completion algorithm. That is not an oracle for an unknown
  piecewise-quadratic private value. This result needs no such cover.
  The literal SGD theorem is not claimed to accept this nonquadratic
  marginal without checking its input contract.
- [Lattice-slope recourse](lattice-slope-recourse.md), LS1–LS9, and
  [supported policies](supported-policy-recourse.md), SP1–SP3 and its
  producer, construct finite affine envelopes using paid finite-state
  pricing, slope ranges or actual regional pieces. Here a continuous
  quadratic core remains in exact QP queries; no affine private catalog,
  aggregate lattice or policy enumeration is supplied.
- [Han–Gomez 2025](../../literature/papers/han2025-compact-extended-formulations-for-low/fulltext.md),
  Theorem 1 and Sections 2–3, pp.6–11, uses low affine rank of the
  ENTIRE convex function \(g(Ax)+c^Tx\), giving \(O(n^k)\) hull copies
  at rank k. [Shafiee–Kilinç-Karzan 2024](../../literature/papers/abadeh2024-constrained-optimization-of-rank-one/fulltext.md),
  Theorem 3 and Sections 3.2–3.3, treats an entire rank-one convex loss
  and prescribed indicator/sign structure. Here one cross block has
  rank at most one while the full Hessian can have full rank. Those
  results do not directly give this class's stated polynomial bound.
  [Atamturk–Gomez](../../literature/papers/atamturk2019-rank-one-convexification-for-sparse/fulltext.md)
  already provides rank-one component strengthening and strong sparse
  regression formulations; no new perspective principle is claimed.
- [Kozlov–Tarasov–Khachiyan 1980](../../literature/papers/kozlov1980-the-polynomial-solvability-of-convex/fulltext.md),
  physical pp.1–3, supplies exact polynomial-bit PSD QP, rational
  optimizers/values and determinant bounds. [GLS](../../literature/papers/grotschel1988-geometric-algorithms-and-combinatorial-optimization/fulltext.md),
  Theorem 6.4.9 and Lemma 6.5.15, supplies exact rational oracle-LP
  optimization and produced oracle duals. The latter actually tightens
  the RHS of returned normals; Section 6 handles this explicitly.

The separately authored boxed two-hub source is not an accepted premise
or an object of review here. A general nonproportional two-hub cross
block need not have rank one, while the present core can be large and
coupled. The sufficient classes need not contain one another. The parent’s
[oracle repair manifest](../checks/continuation_parent/schur-hub-oracle-repair/manifest.json)
was read only as an author warning; the proof below uses actual GLS.

Full mode enumeration, ordinary mixed-integer convex QP and strong
perspective formulations remain competing baselines. A continuous private
subsystem with a common aggregate exchange is a possible interpretation,
but no authenticated full native model or solver speed was established.
Repository-only comparison cannot establish global priority.
The separate [native-model audit](../checks/common_aggregate_native/scout.md)
found no complete useful mapping: nearby portfolio/regression/resource
models retain coupling rows, several interfaces or incompatible leaf
signs. This mathematical family is not promoted as one of those models.

## 2. Original model, modes and checked input

There are n nonnegative continuous leaf coordinates y, n native binary
availability decisions z, and d continuous private-core coordinates h.
The integers n,d are nonnegative and unrestricted. An explicit original
core mode list \(\Sigma\) has positive integer size M. Each mode gives the rational polytope

\[
 B_\sigma=\{h:E_\sigma h=e_\sigma,\ A_\sigma h\le b_\sigma,
                         L_\sigma\le h\le U_\sigma\}.       \tag{CA1}
\]

The finite bounds are original bounds. Equations may be redundant, the
polytope may be lower-dimensional or a singleton, and emptiness is allowed
and detected by exact LP. No constraint involves both h and y; no core
integer variable hides in CA1. A core mode does not impose conditions on
a leaf indicator. A d=0 record is the empty tuple with constant rows
checked directly. The original leaf domains and charge are

\[
 z\in\{0,1\}^n,\qquad 0\le\ell_i\le u_i<\infty,\qquad
               \ell_i z_i\le y_i\le u_i z_i,\qquad d_L^Tz. \tag{CA2}
\]

Data are rational and \(d_L\) may have either sign. Positive minimum
loads, \(\ell_i=u_i\), zero-width intervals and unused indicators are
allowed. There are NO other leaf predicates, cardinality constraints,
resources, guards or unrelated mode menus.

For every nonempty core branch give rational symmetric H,R, vectors
v,a,b_H,b_R and constant c, suppressing dependence on \(\sigma\). Check

\[
 Q_\sigma=\begin{pmatrix}H&-va^T\\-av^T&R\end{pmatrix}\succeq0,
       \qquad R_{ij}\le0\ (i\ne j),\qquad a\ge0.           \tag{CA3}
\]

The vector v has arbitrary signs. Exact rational linear algebra checks
PSD. No PD, conditioning, rank bound on Q, graph width or unique minimizer
is assumed. Define

\[
 \begin{aligned}
 f_\sigma(h,y,z)
  &=\tfrac12h^THh+b_H^Th-(v^Th)(a^Ty)
       +\tfrac12y^TRy+b_R^Ty+c+d_L^Tz,\\
 F_\sigma(S)
  &=\min\{f_\sigma(h,y,\mathbf1_S):h\in B_\sigma,
                                      y\text{ satisfies CA2}\},\\
 f^*&=\min_{\sigma\in\Sigma,\ S\subseteq[n]}F_\sigma(S).
 \end{aligned}                                                   \tag{CA4}
\]

Every nonempty branch has a nonempty leaf box for every S. Compactness
gives finite attained values. If all branches are empty, the original
problem is infeasible. Input length I includes all coefficients, actual
rows, finite bounds, mode identities/coverage, dimensions and rational
bits. There is no optimizer, private value or profile catalog in the input.

For the main fully listed input, M is already paid in I. A useful compact
special case has q native core binary indicators on designated core
coordinates, a common Q and original polytope, and explicit affine on/off
bounds and a modular core charge. Enumerate all \(M=2^q\) masks, append
those original rows and charge that full enumeration. Each branch has
polynomial size in the compact input. General native mode products require
their complete charged branch list or a separately checked explicit
polynomial-cost compilation. No unlisted branch-description oracle or
polynomial dependence on q is claimed.

## 3. Scalar concavity and original indicator submodularity

Fix one nonempty core mode. Introduce only for the proof

\[
 \phi(s)=\min_{h\in B}\{\tfrac12h^THh+b_H^Th-sv^Th\},\qquad
 g(y)=\tfrac12y^TRy+b_R^Ty+c+\phi(a^Ty).                  \tag{CA5}
\]

**CA-A (marginal structure).** The function g is convex and submodular
on \(\mathbb R^n\); its core minimizers may be nonunique.

The minimum defining phi exists and is finite for every real s because
B is nonempty and compact. An infimum of affine functions of s is
concave, so phi is concave without differentiability or strict convexity.
For leaf points x,y put \(u=a^T(x\wedge y)\), \(w=a^T(x\vee y)\),
\(s=a^Tx\), \(t=a^Ty\). Nonnegative a gives
\(u\le\min(s,t)\le\max(s,t)\le w\) and \(u+w=s+t\).
If u<w, s,t are complementary convex combinations of u,w; concavity
therefore gives \(\phi(s)+\phi(t)\ge\phi(u)+\phi(w)\).
If u=w all arguments coincide. Thus \(\phi(a^Ty)\) is submodular.
A symmetric Z-quadratic and every affine function are submodular:
unary terms cancel in a meet/join comparison and each nonpositive pair
coefficient has the required inequality. This proves submodularity of g.
Separately, full PSD and convex fixed B make g convex by taking convex
combinations of minimizing core witnesses. No inverse of H is used.

Equivalently the image of B under \(u=v^Th\) is a compact interval,
and the exact-fiber profile
\(\psi(u)=\min\{\tfrac12h^THh+b_H^Th:h\in B,v^Th=u\}\) is convex.
In (u,y) the objective consists of unary psi, a Z-quadratic and
attractive coupling \(-u a^Ty\). Classical Topkis marginalization
explains the same conclusion. This constructs neither psi nor the image
endpoints. The algorithm never enumerates their parametric pieces.

**CA-B (indicator values).** \(F_\sigma\) is submodular on \(2^{[n]}\).
Choose minimizing leaf points x,y for masks S,T after core minimization.
Their meet is feasible for \(S\cap T\) and their join for \(S\cup T\).
At a coordinate active in just one mask, the inactive value is zero
and the active value is nonnegative. If both masks are active, min/max
stay in \([\ell_i,u_i]\). This holds for positive minimum loads and
singleton intervals. Apply CA-A, then minimize at the new masks.
Modular charges cancel because
\(\mathbf1_S+\mathbf1_T=\mathbf1_{S\cap T}+\mathbf1_{S\cup T}\).

## 4. Exact whole-original QP values and completions

Every fixed-mask value in CA4 is the FULL original rational convex QP
over CA1 and its leaf box. Production uses ordinary polynomial-bit exact
QP, not a piecewise formula, unconstrained Schur solution, projection of
an unknown optimizer or active-face enumeration. Its rational optimizer
and value have polynomial height uniformly over all masks.

For replay combine original inequalities into \(A'x\le b'\), equalities
into \(E'x=e'\), and let \(x=(h,y)\), with objective
\(q(x)=x^TQx/2+b^Tx+c'\), including its actual mask charge. An optimum
\(x^*\) and rational multipliers satisfy

\[
 \begin{gathered}
 A'x^*\le b',\quad E'x^*=e',\quad\lambda\ge0,\\
 Qx^*+b+A'^T\lambda+E'^T\nu=0,\qquad
 \lambda_j(b'_j-A'_jx^*)=0\quad\forall j.                 \tag{CA6}
 \end{gathered}
\]

For every original feasible x these give

\[
 q(x)-q(x^*)=\tfrac12(x-x^*)^TQ(x-x^*)
                         +\lambda^T(b'-A'x)\ge0.         \tag{CA7}
\]

Original core equations, including redundant ones, remain checked.
Convex QP over a polyhedron has such multipliers without LICQ or strict
feasibility. After returning x*, a paid rational LP can produce them:
impose stationarity, nonnegativity and zero multipliers on positive-slack
rows. Rational-polyhedron height bounds give polynomial-bit multipliers
and production. The ordinary QP determinant/height proof also bounds
the primal optimizer and value; it is not an enumeration algorithm.

An empty core branch has rational Farkas multipliers
\(\lambda\ge0\), \(\lambda^TA+\nu^TE=0\) and
\(\lambda^Tb+\nu^Te<0\), including bounds among A. Exact LP produces
this polynomial-bit witness. For d=0 a contradictory constant row
suffices. Every discarded core mode is covered.

## 5. Greedy lower functions and correct primal recovery

Fix a branch. Write \(F_0=F(\varnothing)\). For an ordering pi with
prefixes \(S_0=\varnothing,S_1,\ldots,S_n=[n]\), define

\[
                      w^\pi_{\pi(j)}=F(S_j)-F(S_{j-1}).   \tag{CA8}
\]

For every subset S, \(w^\pi(S)\le F(S)-F_0\). Insert the members of
S in pi order and compare each marginal with its larger full prefix
by diminishing returns, then telescope. Equality holds on every prefix.
Thus any convex mixture \(\bar w=\sum_\pi\lambda_\pi w^\pi\) gives

\[
                     F_0+\sum_i\min(0,\bar w_i)
                                      \le\min_SF(S).     \tag{CA9}
\]

For \(\rho\in[0,1]^n\), sort entries decreasingly with fixed index tie
breaking. With \(\rho_{\pi(n+1)}=0\), telescoping and the subset lower give

\[
 \begin{aligned}
 f_L(\rho)&=F_0+(w^\pi)^T\rho\\
  &=(1-\rho_{\pi(1)})F_0+
       \sum_{j=1}^n(\rho_{\pi(j)}-\rho_{\pi(j+1)})F(S_j)\\
  &=F_0+\max_\tau(w^\tau)^T\rho .
 \end{aligned}                                                   \tag{CA10}
\]

For the last equality, apply the subset lower to every threshold set
and average; the sorted chain attains it. Coefficients on the values
are nonnegative and sum to one. Therefore the cube minimum of f_L
equals the subset minimum of F: all averages are at least that minimum
and indicator points attain it. An optimal rho supplies a minimizing
prefix. Evaluate all its chain prefixes and return one of minimum value
with its ORIGINAL core/leaf QP completion.

An arbitrary modular minimizer of the dual mixture is not substituted
for this primal step. For instance
\(F(S)=(\mathbf1_S(1)-\mathbf1_S(2))^2\) belongs to the class with
zero cross interface, a PSD Z leaf quadratic and ell=u=1.
Its greedy vectors (1,-1), (-1,1) have mean zero. Every subset minimizes
that modular lower, but the singleton subsets are not original minima.

## 6. Rational oracle-LP production and known tight RHSs

Let \(r_i\) bound each absolute original coordinate value of x=(h,y),
from CA1 and \(0\le y\le u\). Compute

\[
 E=1+\tfrac12\sum_{ij}|Q_{ij}|r_ir_j+\sum_i|b_i|r_i+
                      |c|+\sum_i|d_{L,i}|,\quad M_\eta=E+1. \tag{CA11}
\]

Every original feasible objective and support value lies in [-E,E].
These rationals have polynomial height, and CA10 bounds f_L there too.
Minimize eta over the rational polytope

\[
 P=\{(\rho,\eta):0\le\rho\le1,\quad
       \eta\ge F_0+(w^\pi)^T\rho\ \forall\pi,\quad
       \eta\le M_\eta\}.                                  \tag{CA12}
\]

There is NO explicit lower-eta inequality. Greedy rows imply eta>=-E,
so P is bounded, and its upper bound is strict at every optimum.
A strong separator checks cube rows, then eta<=M_eta. Inside those
bounds it sorts rho, makes n+1 original QP queries and returns the
maximally violated greedy row if eta<f_L(rho), otherwise accepts.
An inside-cube query eta<-M_eta is separated by a greedy row.
A redundant lower-eta normal is NEVER returned.

All returned normals and RHSs have uniform polynomial height: cube and
upper rows are fixed, while greedy coordinates are fixed-mask QP-value
differences, independent of the query length except for choosing its
order. P is well described, and exact strong optimization has polynomial
oracle bit work, including the original QP work.

The ACTUAL GLS Lemma 6.5.15, original PDF pp.198–199/printed pp.186–187,
collects returned normals and replaces each RHS by its tight value over
P before solving an explicit dual. Every returned row here already has
the stated tight RHS:

- a greedy row is tight at \((\rho,\eta)=(0,F_0)\);
- every cube row is attained with eta=M_eta;
- the upper-eta row is attained there as well.

The latter points satisfy all greedy rows since f_L<=E<M_eta.
Thus tightening preserves precisely these explicit inequalities. The
excluded lower-eta normal would instead acquire the unknown minimum
as tight RHS and would not justify the desired greedy dual.

Apply GLS strong optimization and Lemma 6.5.15 to maximize -eta.
A basic optimum dual on the polynomially many returned rows has at most
n+1 positive rows. Complementary slackness gives zero multiplier on
the upper-eta row; eta stationarity makes the greedy weights sum to one.
The remaining cube dual is coordinatewise linear minimization, giving
the PRODUCED mixture

\[
 \min_SF(S)=F_0+\sum_i\min(0,\bar w_i),\qquad
 \bar w=\sum_{j=1}^{k}\lambda_jw^{\pi_j},
 \lambda_j\ge0,\quad\sum_j\lambda_j=1,\quad k\le n+1 .    \tag{CA13}
\]

This proves existence and polynomial production. It assumes neither a
floating cutting-plane loop's finite success nor preservation of arbitrary
returned RHSs. The primal optimal rho and CA10 recover the mask separately.

## 7. Full original certificate, bit costs and branches

**Candidate theorem CA.** On CA1–CA4 input, an algorithm either certifies
original infeasibility or returns an exact rational original optimizer
and an exact lower certificate. Production, output length and checking
have bit work

\[
                              M\,\operatorname{poly}(I+1) . \tag{CA14}
\]

The exponent is absolute. I bounds actual branch descriptions and original
data; the compact native core-indicator specialization pays M=2^q.
Continuous dimensions and row counts enter I, not its exponent. There
is no numerical conditioning, accuracy, growth, private-piece count or
treewidth parameter. This is a polynomial-bit claim, not a strongly
polynomial operation count.

For a nonempty branch, at most n+1 orderings and O((n+1)^2) original QP
witness/value pairs certify CA13. Each QP's data, optimizer, value and
primal/dual witness has polynomial height. Thus all potential greedy
coordinates have a UNIFORM polynomial height, not a product over all
orders. Exact oracle algorithms use polynomially many polynomial-height
queries and return polynomial-height dual weights. Branch compilation,
QP solves, multiplier LPs, sorting and full original point output are
charged. No parametric phi/psi solve is a unit-cost oracle.

A checker verifies mode coverage, all signs/factor identities and PSD,
then each branch certificate. For every greedy chain it checks CA6 on
the ORIGINAL fixed-mask domains and exact values, forms CA8 and the
convex mixture, and computes CA9. It checks an original mask and
completion attaining that scalar lower exactly. CA-A/B and CA8 prove
that lower on the branch's entire original continuous/discrete domain.
Checking uses rational arithmetic, PSD tests and the supplied identities,
with no optimization. Empty branches carry original Farkas witnesses.
If a nonempty branch exists, take the smallest certified branch value
and its original point. Every core mode is covered, proving exact original
global optimality. If every branch is empty, their original Farkas
witnesses certify original infeasibility; no feasible output is claimed.

If n=0, solve one original QP per nonempty branch. If d=0, CA5 has its
single empty-core point and reduces to the ordinary Z leaf case.
If a or v is zero, independent core QP work may be reused; the general
algorithm also works. Singular matrices, degenerate intervals and zero
leaf upper bounds require no division or perturbation. Core constants
and every leaf charge occur once in each original value. Extra leaf
logic/resources and unenumerated core integer optimization are outside CA.

## 8. Examples and the boundary of the sufficient class

**Full-rank nonlattice core.** For d>=3 and n>=1, use
\(H=I_d+\mathbf1\mathbf1^T\), \(v=(1,2,\ldots,d)^T\),
nonzero a>=0, \(R=\beta I_n\) with
\(\beta=1+\|v\|^2\|a\|^2\), and
\(B=\{h\ge0:\sum_i h_i\le1\}\), with original bounds 0<=h<=1.
Use finite nonnegative leaf intervals and any rational fields/charges.
Since H>=I, \(v^TH^{-1}v\le\|v\|^2\), and the full Schur complement
is at least I. Thus Q is PD of rank d+n. Every hub pair is positive,
while both cross edges to a leaf with a_i>0 are negative. Their signed
triangle cannot be changed to an all-nonpositive pattern. The core
simplex is not a lattice, since e1,e2 are feasible but their join is not.
Neither full-objective rank one nor original submodularity on a full
product lattice explains this example. It is a structural separation,
not an authentic application or evidence of speed.

**Singular core and nonunique completion.** Let d=2,
\(H=\mathbf1\mathbf1^T\), \(v=(1,1)^T\), \(a=(1,2)^T\), R=6I,
zero fields and the core simplex h>=0,h1+h2<=1. Writing u=h1+h2 and
s=a^Ty, the physical objective is
\((u-s)^2/2+y^T(6I-aa^T)y/2\).
The second matrix is PD, but the core direction (1,-1) is null, so
full Q is PSD and singular. The core optimum has u=clip(s,0,1).
For 0<s<1 infinitely many core points attain it. CA needs neither
H inverse nor unique completion.

**Mixed a need not preserve this coordinate order.** Take core scalar
h in [-10,10], H=1, v=1, a=(1,-1), R=3I, zero fields and 0<=y<=1.
Full Q is PD, but interior elimination gives
\(g(y)=y_1^2+y_2^2+y_1y_2\).
At (1,0),(0,1),(0,0),(1,1), the submodular difference is -1.
With ell=u=1 this also refutes submodularity of the ORIGINAL native
leaf subset values. It is not a hardness or tractability boundary:
flipping leaf two and reversing its label order may recover a sign-based
method in this example. In general sign flips can create positive pairs
in DRD; no unrestricted transformation or new sign-lifting theorem is
claimed. Actual Gomez–Han/sign-based baselines remain relevant.

Rank-one coupling does not remove core discrete complexity. Forcing
all leaves to zero leaves the original core mixed problem. The M
branches must remain paid or be handled by a separately proved method.
These examples supply no generic low-rank optimization or native-fit claim.

## 9. Evidence and required later reviews

[Owned checks](../checks/common_aggregate_core/README.md) use exact small
QP and finite enumerations for the examples, original KKT/equality
feasibility, subset values, greedy certificates and safe epigraph
separator. They are neither the polynomial QP/GLS implementation nor
a proof of general complexity. No network, CI or project-wide checks
were used.

Two later independent non-author FULL reviewers must cover CA1–CA14,
CA-A/B, all unnumbered arguments/examples, original mode completeness,
QP/Farkas/KKT bit costs, the ACTUAL GLS tight-RHS bridge, primal prefix
recovery, original-domain checking and every source comparison.
The boxed-hub scout's all-face/p=3 claims receive no automatic coverage
from this note. All mathematics stays candidate until both complete
reviews and any necessary reconciled repairs finish.
