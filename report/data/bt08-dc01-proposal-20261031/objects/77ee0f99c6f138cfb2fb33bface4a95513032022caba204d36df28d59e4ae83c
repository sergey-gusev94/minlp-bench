# Exact indicator optimization after boxed two-hub elimination

2026-10-27. **Author candidate; zero of two required independent non-author
full reviews.** Parent contributions and the supporting primary-source audit
are author input. Every statement, proof, example, bit bound and certificate
below needs two later full reviews. Only repository sources were used.

The sufficient test is simple: eliminate the two coordinates incident to
the sole positive quadratic pair, and check that their Schur complement
has nonpositive off-diagonal entries. Under the original sign assumptions,
every other box-active face has the same property automatically. The
boxed partial minimum is therefore convex and submodular, even when the
original matrix cannot be made submodular by changing coordinate signs.
Four classical submodular minimizations then solve the native indicator
problem exactly, using paid original convex-QP value queries.

This is a restricted exact class, not a classification of all matrices
with one positive pair. Schur complements, parametric QPs, submodular
minimization and its dual certificates are established ingredients. No
literature priority, authenticated application or solver-speed claim is made.

## 1. Model, checkable restriction and theorem

The original problem is

\[
 f^*=\min\{x^TQx-2b^Tx+c^Tz:
              0\le x_i\le u_i z_i,\quad z\in\{0,1\}^n\}. \tag{SH1}
\]

All data are explicit rational numbers; Q is symmetric positive
semidefinite and every u_i is finite and nonnegative. The vectors b,c
may have either sign. No other physical or indicator constraints are
included. An available variable may be zero: z_i=1 does not assert
x_i>0. There are exactly two distinct coordinates, numbered 1,2, such that
Q_12>0, while every other off-diagonal entry is nonpositive. In particular
n>=2. Write x=(h,t), where h=(x_1,x_2), and partition

\[
 Q=\begin{pmatrix}H&-V\\-V^T&R\end{pmatrix},\quad
 H=\begin{pmatrix}a&\beta\\\beta&d\end{pmatrix}\succ0,
 \quad\beta>0,\quad V\ge0. \tag{SH2}
\]

Positive definiteness is required only of H, not of all Q. Set k=n-2,
and require the additional rational matrix test

\[
 S=R-V^TH^{-1}V,\qquad S_{ij}\le0\quad(i\ne j). \tag{SH3}
\]

The empty k=0 matrix passes the test. Symmetry, Q positive semidefinite,
H positive definite, the signs and SH3 are checked exactly by rational
linear algebra. Q positive semidefinite also implies S positive
semidefinite. Input length I counts every original coefficient, bound,
cost and index. These tests have polynomial bit cost; no numerical
condition number or accuracy parameter is used.

**Candidate theorem SH.** Under SH1–SH3, an algorithm returns an exact
rational original-feasible optimizer, its exact value and a certificate
checked by rational arithmetic and matrix tests. Production, output size
and certificate checking have bit cost `(I+1)^C` for an absolute constant
C. This uses the classical exact rational convex-QP and rational
separation/optimization algorithms with their paid bit bounds. It is not
a strongly polynomial bit bound. Neither graph width, numerical strong
convexity, optimizer uniqueness, an accuracy grid nor a supplied continuous
response catalog is required.

All original indicator cases are feasible at x=0 and have compact physical
domains, so attainment holds. An input failing SH2/SH3 receives no theorem
conclusion; failure is not a hardness or non-submodularity certificate.

## 2. Bounded source comparison before the proof

- [Gómez–Han](../../literature/papers/gomez2025-convex-submodular-minimization-with-indicator/fulltext.md),
  `[[gomez2025-convex-submodular-minimization-with-indicator]] p.12-16`,
  Lemma 1 and Theorems 1–3, already gives classical partial minimization,
  convex-submodular indicator optimization and its sign-switching extension.
  With one positive pair, sign switching succeeds when its endpoints lie
  in different negative-edge components. A negative path joining them
  creates an obstruction, including a positive loop after contraction.
  The present example has such a path. The source's actual theorem/proof,
  rather than a local metadata summary that drops contraction loops,
  governs this comparison.
- The same Gómez–Han primary source, printed p.32, already obtains a
  Stieltjes marginal quadratic through the Schur formula
  `Q=D-D(P+D)^-1D` in (26), using that P+D is Stieltjes and its inverse
  is nonnegative, and then applies indicator SFM. Schur elimination plus
  SFM is therefore an explicit existing baseline. The additional issue
  here is a non-Stieltjes positive hub pair with bounded active faces,
  not a new marginalization principle.
- [Structured guards](structured-guard-decomposition.md), SGD2/SGD-V,
  and the manuscript's [mixed recourse note](../../paper-decomposition-aware/sections/recourse-mixed.tex)
  and [greedy certificates](../../paper-decomposition-aware/sections/appendix-recourse-cuts.tex)
  already compose submodular marginalization, convex-QP queries and exact
  greedy dual witnesses. Their submodularity starts before the relevant
  minimization. Here the original Hessian is non-Z; Section 3 must prove
  submodularity of its boxed two-hub minimum first. All downstream SFM and
  certificate machinery is credited to those classical principles.
- [Pang–Han](../../literature/papers/pang2023-some-strongly-polynomially-solvable-convex/fulltext.md),
  printed pp.15–17, Proposition 7.1/Theorem 7.2 and its extension, already
  uses principal submatrices and Schur complements for continuous box QPs.
  Continuous optimization is not first supplied here. The additional
  native indicator search is the issue addressed by the present test.
- The [September audit](../../research-20260928/submodular/near-stieltjes-literature-audit.md)
  and [one-edge obstructions](../../research-20260928/submodular/one-edge-obstructions.md)
  rule out unconditional endpoint-indicator branching and scalar-majorant
  unimodality. SH3 excludes their four-variable counterexamples. The
  [majorant approximation](../../research-20260927/free-frontier.md)
  and its competing endpoint grid apply more broadly with paid accuracy
  and conditioning factors; this exact subclass does not replace them.
- [Exact rational convex QP](../../literature/papers/kozlov1980-the-polynomial-solvability-of-convex/fulltext.md),
  `[[kozlov1980-the-polynomial-solvability-of-convex]] p.1-3`, and
  [GLS](../../literature/papers/grotschel1988-geometric-algorithms-and-combinatorial-optimization/fulltext.md)
  Definition 6.2.2, Theorem 6.4.9 and Lemma 6.5.15 supply the classical
  production and oracle-LP primitives used below. Lemma 6.5.15 specifically
  gives basic dual solutions using bounded-length oracle inequalities,
  which here are actual greedy rows or explicit box rows.

No inspected passage supplied this particular boxed two-hub Schur-Z test.
This bounded repository comparison cannot establish worldwide novelty.
The older linked hidden-Z folded-concave reference was not located as
local full text; no theorem or absence claim is imported from it.

## 3. The boxed partial minimum is globally submodular

Fix the two endpoint indicators `delta in {0,1}^2`. Their box is

\[
 B_\delta=[0,u_1\delta_1]\times[0,u_2\delta_2].
\]

Split b=(b_H,b_T), and define for every real t

\[
 g_\delta(t)=\min_{h\in B_\delta}
 \{h^THh-2h^TVt+t^TRt-2b_H^Th-2b_T^Tt\}. \tag{SH4}
\]

The minimizer h_delta(t) exists and is unique because B_delta is compact
and H is positive definite on its free coordinates. A singleton box is
included. Joint convexity of the original objective implies convexity
of g_delta by taking convex combinations of attaining pairs.

**Lemma SH-A (finite affine cover and continuous gradient).** The response
h_delta is continuous and affine on a finite closed polyhedral cover.
The value g_delta is continuously differentiable, with

\[
 \nabla g_\delta(t)=2Rt-2b_T-2V^Th_\delta(t). \tag{SH5}
\]

**Proof.** Coordinates whose bounds coincide are fixed at zero. Assign
each remaining hub coordinate its lower, free or upper state. There are
at most nine states in total. Let F be its free coordinates and C the
fixed ones, and let h_C be their chosen bounds. If F is nonempty, solve

\[
 h_F=H_{FF}^{-1}(b_F+V_Ft-H_{FC}h_C). \tag{SH6}
\]

All principal submatrices H_FF are positive definite. Free-variable bound
inequalities and the original lower/upper KKT signs on C give closed
affine inequalities in t. They define a possibly empty polyhedron.
Zero-width coordinates are equalities and impose no KKT sign restriction.
For F empty the response is simply h_C. The non-strict free bounds allow
degenerate ties. Convex-QP KKT conditions show that these regions cover
all parameter space and that the formulas agree on overlaps, since the
physical minimizing response is unique. No regions need be constructed
by the optimization algorithm.

If t_j tends to t, compactness gives a convergent subsequence of any
sequence of responses. Evaluating the defining minimum inequality at
every fixed h in B_delta and passing to the limit proves that any limit
minimizes at t. Uniqueness makes the limit h_delta(t). Thus the response
is continuous.

For a small parameter displacement e, compare the two minimum values by
evaluating each objective at the other parameter's minimizing response.
The lower and upper first-order expressions use respectively
h_delta(t+e) and h_delta(t); their difference is o(||e||) by continuity,
while the common quadratic remainder is O(||e||^2). This proves SH5.
Its right side is continuous. ∎

On a critical region with free set F the affine gradient matrix is

\[
              2S_F,\qquad S_F=R-V_F^TH_{FF}^{-1}V_F, \tag{SH7}
\]

where S_empty=R. Every off-diagonal entry of S_F is nonpositive:
for F={1,2} this is SH3; for F={j} it is
`R_il-V_ji V_jl/H_jj<=0` because V>=0; and for F empty it is the
original R_il<=0. This is why checking only the full Schur complement
is sufficient for two hubs under the original sign pattern.

**Lemma SH-B (global submodularity).** For all retained vectors s,t,

\[
 g_\delta(s)+g_\delta(t)\ge
 g_\delta(s\wedge t)+g_\delta(s\vee t). \tag{SH8}
\]

**Proof.** Fix every retained coordinate except t_j and restrict t_j to
a finite interval. Intersect the finite cover in SH-A with this line.
Each intersection is a closed interval, a point or empty. Their finitely
many endpoints partition the interval into open pieces on each of which
one of the face formulas holds throughout. This remains true if the
line lies in a lower-dimensional critical region: that formula still
represents the response along the line. By SH7, gradient_i has a
nonpositive slope on each piece whenever i!=j. Its continuity from SH-A
prevents an upward jump at a piece endpoint. Therefore gradient_i is
globally nonincreasing in every other coordinate.

Let A be the coordinates where s_i>t_i. Increase these coordinates in a
fixed order from s meet t to s. Make the same increases in the same order
from t to s join t. In the second sequence every other coordinate is at
least the corresponding first-sequence coordinate. The nonincreasing
gradient property, integrated over each coordinate increment, makes
each second increment no larger than the first. Summing the increments
gives SH8. ∎

This proof does not minimize independently on the critical regions.
Their coupled inequalities need not form lattices. It establishes a
global property of the single boxed value g_delta, including all face
crossings. Neither all-Q strict convexity nor a generic nonsmooth Hessian
criterion is assumed.

## 4. Native support values and four exact submodular problems

Let T={3,...,n}. For A subset T define the full original QP value

\[
 F_\delta(A)=c_H^T\delta+\sum_{i\in A}c_i+
 \min\{g_\delta(t):0\le t_i\le u_i\ (i\in A),
                              \ t_i=0\ (i\notin A)\}. \tag{SH9}
\]

This fixes the original retained indicator vector to 1_A; it does not
require its positive physical support to be exactly A. Bounds u_i=0 and
negative c_i are permitted. Every value is attained. Its oracle directly
solves the original convex box QP with indicator tuple (delta,1_A),
including all original h bounds and the positive quadratic pair. No
parametric formula, eigenvector basis or response catalog is required.

**Lemma SH-C (support submodularity and exact reduction).** F_delta is a
submodular set function and

\[
                     f^*=\min_{\delta\in\{0,1\}^2}\min_{A\subseteq T}F_\delta(A).
                                                               \tag{SH10}
\]

**Proof.** Let retained points p,q attain the minima for A,B. Their
coordinatewise minimum is feasible for A intersection B: a coordinate
absent from either set is zero in that point, and all retained points
are nonnegative. Their maximum is feasible for A union B. Apply SH8 to
the physical values. The modular costs satisfy exact equality under
intersection/union, so the required support inequality follows. Every
original indicator tuple occurs in SH9, and every SH9 optimizer is
original feasible for that tuple; this proves SH10. ∎

The algorithm performs four exact rational submodular minimizations,
then recovers an original QP optimizer for the least case. The following
explicit classical implementation and certificate pay the oracle costs.

## 5. Classical exact SFM production and a rational certificate

Fix delta and abbreviate F=F_delta, F0=F(empty). For a permutation pi of
T, let A_j be its j-element prefix, with A_0 empty, and form

\[
            w^\pi_{\pi(j)}=F(A_j)-F(A_{j-1}). \tag{SH11}
\]

Submodularity gives `w^pi(A)<=F(A)-F0` for every A: insert A's elements
in pi order and compare each marginal at the smaller selected prefix
with its marginal at the full prefix. Thus every such vector is a
global modular lower function.

For rho in [0,1]^k, sort coordinates in decreasing order and take the
corresponding pi. Telescoping and integrating threshold subsets gives

\[
 F0+\max_\sigma(w^\sigma)^T\rho
   =F0+(w^\pi)^T\rho
   =\int_0^1 F(\{i:\rho_i\ge s\})\,ds. \tag{SH12}
\]

The minimum of this expression equals min_A F(A): Boolean vectors give
one inequality, and the displayed average of subset values gives the
other. Minimize its rational epigraph LP over the cube, with epigraph coordinate eta. Section 6 gives
M=E+1 and imposes only eta<=M; the greedy rows already imply eta>=-E.
A strong separation query first checks the cube and upper-eta bounds,
then sorts rho and evaluates its k+1 prefix original QPs to obtain the
maximally violated greedy row. It NEVER returns a lower-eta bound:
even when eta<-M, an inside-cube query is separated by a greedy row. Exact rational oracle-LP
optimization and dual extraction produce an optimum and a convex
combination of greedy rows. An optimal rho gives a minimizing subset
by evaluating its chain prefixes and taking one of minimum value; the
average in SH12 proves it is optimal. Minimizing the modular dual
combination alone is not used as a substitute for this primal recovery.

The exact oracle-dual theorem may replace the right side for a returned
normal by its tight value on the polytope. Every returned row here already
has that tight right side: each greedy row is tight at (rho,eta)=(0,F0),
each cube bound is attained with eta=M, and eta<=M is attained. All these
points satisfy every greedy row, since their Lovasz values are at most E.
Thus this tightening preserves precisely the explicit rows above. The
redundant normal for eta>=-M must be excluded: its tight right side would
instead be the unknown minimum value.

LP duality gives a convex combination

\[
 \bar w=\sum_{j=1}^q\lambda_jw^{\pi_j},\qquad
 \lambda_j\ge0,\quad\sum_j\lambda_j=1,\quad q\le k+1,
\]

such that

\[
       \min_A F(A)=F0+\sum_{i\in T}\min(0,\bar w_i). \tag{SH13}
\]

The upper-eta bound is strict at an optimum and has zero dual multiplier;
there is no returned lower-eta bound. The greedy weights therefore sum to
one from that LP coordinate. The cube's
linear minimum of barw is the displayed sum. A basic dual solution or
algorithmic Carathéodory compression in R^k gives at most k+1 rows;
classical oracle-dual extraction produces them in polynomial bit time.
This is the usual exact submodular/Lovász certificate, not a new SFM
method. It requires no common denominator over all 2^k support values.

A certificate for each delta contains these orders and rational weights,
the chain-QP primal points and KKT multipliers, and F0. For a queried
original indicator tuple z, the checker verifies

\[
 0\le x\le u\odot z,\quad \alpha,\gamma\ge0,\quad
 2Qx-2b-\alpha+\gamma=0,\quad
 \alpha_i x_i=0,\quad \gamma_i(x_i-u_i z_i)=0. \tag{SH14}
\]

These conditions prove global QP optimality by convexity, even with
singular Q, singleton boxes or nonunique original optimizers. Exact
polyhedral normal-cone optimality needs no Slater assumption. The
checker adds the original activation costs and recomputes every greedy
row and barw. Its branch lower is the right side of SH13; greedy lower
validity holds for any checked convex combination, independently of how
it was found. Taking the minimum of the four branch lowers is a valid
original lower. Finally verify an original feasible tuple and point
whose objective equals that minimum. Equality proves exact global
optimality. No optimization is required during this replay.

For k=0 there is one original QP per delta; the orders/mixtures can be
omitted and its exact value is the branch lower. Zero upper bounds are
kept as original equalities in all QP witnesses. There is no infeasible
support branch, since x=0 always satisfies SH1.

## 6. All bit costs and continuous output

SH2/SH3 require polynomially many exact rational matrix operations.
H is only two by two. Exact symmetric elimination checks Q positive
semidefinite, including singular cases. All resulting rational heights
are polynomial in I; no inverse of Q is taken.

For each support query, the rational convex QP has original polynomial
encoding length. Its compact nonempty box gives a finite attained value.
Classical exact rational convex-QP algorithms return a rational optimizer
and exact value of polynomial height in polynomial bit time. Rational
KKT multipliers of polynomial height exist: primal feasibility and the
active-row normal-cone equations form a feasible rational linear system
with nonnegative multipliers, so rational-polyhedron height bounds and
an exact multiplier-feasibility LP supply them. Active faces are not
enumerated by this production algorithm.

A computable uniform height bound follows directly from these systems:
clear the original input denominators, bound determinants of active KKT
systems in at most 3n variables by their dimensions and coefficient
magnitudes, and apply Cramer's rule and the quadratic value formula.
These bounds use only I and n, not the unknown selected support. The
box and nonnegative-multiplier bounds make each nonempty active KKT
polyhedron pointed, so a rational vertex supplies this bound even when
the original QP has many minimizers.

Consequently every coefficient of every potential greedy row SH11 has
polynomial height uniformly over all permutations. This is a bound on
each queried value and coefficient; it does not multiply denominators
over exponentially many supports or assume a small common denominator.
An explicit rational objective bound is
`E=sum_ij |Q_ij|u_i u_j+2 sum_i |b_i|u_i+sum_i |c_i|`.
Every original feasible objective and support value lies in [-E,E]. By
SH12 the epigraph minimum does too. Set M=E+1 and impose only eta<=M. The greedy rows imply eta>=-E,
so the cube epigraph is still bounded within [-M,M]. Its upper bound is
strict at an optimum. The separator never returns a redundant lower-eta
normal, as required by the tight-row argument in Section 5.
E and M have polynomial height. The epigraph LP in k+1 variables
is well described by this uniform coefficient bound and explicit bounds. Strong
separation uses k+1 exact QP calls and sorting. The classical exact
separation/optimization and oracle-dual extraction theorems give a
polynomial number of calls and polynomial-height rational weights.
This pays their bit work; an unspecified cutting-plane heuristic is not
assumed to terminate exactly.

Each branch certificate has at most (k+1) orders, with at most k+1
chain values each, so O((k+1)^2) original QP witnesses suffice. Repeated
values may be shared. Four branches, the final rational original point,
matrix tests and rational identity checks remain polynomial in I. The
continuous output is the original QP point, not a rounded endpoint or
an algebraic-real placeholder. Nonuniqueness of a full QP is allowed;
only the two-hub minimizing response used in SH-A needs uniqueness.
These observations prove the stated production/output/checking bound.

## 7. Separation example and material limits

The rational matrix

\[
 Q=\begin{pmatrix}
 2&1&-1&-2\\1&2&-1&-1\\-1&-1&3&0\\-2&-1&0&4
 \end{pmatrix}
\]

has `H=[[2,1],[1,2]]`, `V=[[1,2],[1,1]]`, R=diag(3,4) and
`S=[[7/3,-1],[-1,2]]`. Both H and S are positive definite, so Q is
positive definite. V's columns are nonproportional. The negative path
1–3–2 joins the endpoints of the only positive edge 1–2, so no diagonal
sign switching makes Q a Z-matrix. This proves a separation of sufficient
conditions, not practical prevalence. With hub bounds 1/2, retained
bounds 2 and `b_H=(-1/4,-1/4)`, varying retained values actually reaches
lower/lower, free/lower, free/free, upper/free and upper/upper hub faces.
The proof cannot simply use one unconstrained Schur formula everywhere.

Full-Q strict convexity is unnecessary. For example retain the same H,
take both columns of V equal to (1,1), and let
`R=[[5/3,-1/3],[-1/3,5/3]]`. Then
`S=[[1,-1],[-1,1]]` is positive semidefinite and singular. The original
Q is positive semidefinite with a nonnegative null direction. At b=0
the all-available box can have multiple physical minimizers, while the
boxed hub response at each fixed t remains unique. SH still applies.

The old unperturbed four-variable obstruction has full hub Schur entry
S_34=1/3; its perturbed version has S_34=7/30. Both fail SH3, consistently
with the older conditional-support counterexamples. SH3 is sufficient,
not asserted necessary: an inaccessible all-free face or favorable b/u
may permit submodularity even if the global matrix test fails.

There is a narrower sharpness statement about a matrix-only guarantee.
For fixed Q satisfying SH2, SH3 is necessary and sufficient for the
all-available continuous boxed marginal to be submodular for **every**
rational hub linear field, positive finite hub box and finite nonnegative
retained box.
Sufficiency is SH-B. If S_ij>0, take retained point t0=1 and hub point
h0=(1/2,1/2), choose hub box [0,1]^2 and
`b_H=H h0-V t0`. At t0 the unconstrained hub minimizer is h0, so on
a sufficiently small rational neighborhood it remains strictly inside
the box. There the exact marginal is quadratic with Hessian 2S. A
sufficiently small positive rational eta gives rectangle defect
`g(t0+eta e_i)+g(t0+eta e_j)-g(t0)-g(t0+eta e_i+eta e_j)`
equal to `-2 S_ij eta^2<0`. All four retained points fit, for example,
the box [0,2]^k. This characterizes that uniform continuous-marginal
guarantee only. It is not a necessary condition for exact indicator
tractability or for submodularity at a particular original b/u.

Other useful boundaries remain explicit:

- An arbitrary extra resource equality, cardinality condition or indicator
  logic need not preserve the support lattice. SH does not include it.
- Signed physical activation intervals, several positive pairs, indefinite
  Q or singular H require separate arguments. No such extension is made.
- Checking a larger exceptional core's full Schur complement alone would
  not check its intermediate free faces. No larger-core theorem is claimed.
- Ordinary exact convex QP is simpler when indicators have no effect;
  known sign-switching/SFM, exact tree algorithms and favorable structural
  solvers remain competing methods on their own domains.

This supplies no hardness result, full one-edge classification, new
submodular minimization principle or authenticated solver advantage.

## 8. Evidence and full-review handoff

The [owned evidence](../checks/schur_hub_submodularity/README.md) records
targeted exact diagnostics, source identities and actual command outcomes.
Finite diagnostics are not universal proofs or a polynomial QP/SFM
implementation. The [bounded author scout](../checks/one_positive_edge_frontier/scout.md)
and supporting source reader have no independent review credit.

Two fresh non-author full reviewers must each inspect SH1–SH14, theorem
SH and SH-A/B/C, all face/continuity/line-partition cases, original-support
min/max arguments, four-case completeness, exact QP/SFM/dual production,
coefficient and certificate heights, degeneracies, examples and source
comparisons. Every claim remains CANDIDATE until both complete reviews
and any required repairs finish. Source and evidence freeze at handoff.
