# One continuous core with submodular leaves

Author candidate, 27 October 2026. Provisional; zero OTHER votes. Root
supplied the parametric-chain mechanism and is a coauthor. Read-only
prior support is author collaboration, not review. Three fresh OTHER
entire reviews and parent adjudication are required before promotion.
No external-priority or result-group claim is made.

Every box-nonnegative quadratic with arbitrary nonpositive leaf-pair
coefficients and equally oriented core-leaf coefficients has a global
affine-SOS/full-RLT certificate, provided only the core own-square
coefficient can be positive. The leaf graph need not be rank one,
complete, connected or a forest. The theorem is a coefficient/sign-class
result. It is not exactness of the ordinary full graph moment hull,
which would allow arbitrary signs on every retained edge objective.

## 1. Statement and cone

Let x,z_1,...,z_n lie in [0,1], n>=0. For arbitrary real r,v,c,s_0,s_1,
nonnegative weights w_i, and a multilinear quadratic F with every pair
coefficient <=0, put

    p(x,z)=r x^2+v x+c+F(z)-2(s_0+s_1 x)sum_i w_i z_i. (1)

Assume p>=0 on its entire box. There is no all-real-core assumption.
Constants in F may be moved into c, so take F(empty)=0.
Let C2 be sums of squares of affine functions of all physical variables,
plus nonnegative multiples of their caps u(1-u) and all distinct-pair
literal products u v,u(1-v),(1-u)v,(1-u)(1-v).

**Theorem.** Every p in (1) belongs to C2.

Neither r>=0 nor s_1!=0 is required. Zero weights and arbitrary ties
are included. Nonnegative constants and single literals also belong to
C2: 1 is a square and u=u^2+u(1-u), with the reflected identity for 1-u.
Thus using these redundant generators in the proof changes no cone.

The only nontrivial coefficient theorem imported is accepted R18:
every box-nonnegative pure star with nonnegative core-square coefficient
has an affine-SOS/full-RLT certificate. The entire immutable source
signed-torso-width/note.md was read in this agent's earlier work and its
unchanged Section 2 premises were checked here, together with the exact
accepted receipt. Its source hash is
439974c790963c384a740ef5f66c13a8b9a1e035e7e4e12ef3f9fc571ec90e13.
No ordinary graph-hull extension of R18 is assumed.

## 2. A finite parametric chain with all ties included

First assume every w_i>0 and n>=1. Identify a Boolean vector with its
selected subset S, and write w(S)=sum_(i in S)w_i. Nonpositive pair
coefficients make F submodular: F(A)+F(B)>=F(A intersect B)+F(A union B).
This also follows by summing each pair's four possible membership cases.
Subtraction of a modular function preserves submodularity.

For real lambda minimize F(S)-lambda w(S). Its minimizers are closed
under union and intersection, by submodularity and their equal optimal
values. Hence an inclusionwise-largest minimizer exists.

More strongly, if lambda<mu, A minimizes at lambda and B minimizes at
mu, then A subseteq B. Indeed optimality against A intersect B and
A union B gives

    F(A)-F(A intersect B)<=lambda w(A\B),
    F(A union B)-F(B)>=mu w(A\B).

Submodularity puts the left expression at least the second expression.
Consequently (mu-lambda)w(A\B)<=0. Positive weights force A\B empty.
This argument permits arbitrary same-parameter ties.

There are finitely many affine subset-cost lines. Away from their
finitely many intersections with distinct slopes, the minimizer is
unique. Two different equal-slope identical lines cannot both minimize
on an open interval: applying the preceding strict-parameter inclusion
at two points in that interval would force equal positive weights and
nested sets, hence identical sets. For sufficiently negative lambda
only empty minimizes; for sufficiently positive lambda only V minimizes.
Coalesce consecutive open intervals having the same minimizer. This
produces the strict chain

    S_0=empty properly contained in S_1 ... properly contained in S_m=V,
    beta_1<...<beta_m, B_j=S_j\S_(j-1), m<=n.          (2)

At a transition beta_j both adjacent sets minimize, by continuity.
Every minimizer at beta_j is contained in the next open-interval set,
by comparison with parameters just above it. Since that next set also
minimizes at beta_j, it is the maximal minimizer. Thus simultaneous
changes form one whole block; no arbitrary ordering inside ties is
required. Equality of adjacent line values gives

    beta_j=[F(S_j)-F(S_(j-1))]/w(B_j).                 (3)

No polynomial-time chain-construction claim is used. This is a finite
existence argument; the test prototype enumerates only small fixtures.

## 3. One modular lower bound tight on the entire chain

Define h_i=beta_j w_i for i in B_j. For any subset S, set T_j=S intersect
B_j and U_j=S intersect S_j. Breakpoint optimality of S_(j-1), compared
with S_(j-1) union T_j, gives

    F(S_(j-1) union T_j)-F(S_(j-1))>=beta_j w(T_j).

Diminishing returns, since U_(j-1) subseteq S_(j-1) and T_j is disjoint
from both, gives

    F(U_j)-F(U_(j-1))
       >=F(S_(j-1) union T_j)-F(S_(j-1)).

Sum these inequalities over j. Because F(empty)=0,

    F(S)>=sum_(i in S)h_i.                             (4)

At every S_j there is equality, by telescoping (3). Thus

    D(z)=F(z)-sum_i h_i z_i                             (5)

is a multilinear submodular quadratic, nonnegative at every Boolean
vertex, zero at empty and at each S_j. Multilinear interpolation proves
D>=0 on the full leaf cube. Negative beta_j or negative individual F
values cause no exception: only (4) and tightness are used.

## 4. The discarded leaf polynomial is pair-RLT certified

For completeness the needed pair-RLT fact holds for ANY box-nonnegative
multilinear quadratic D whose pair coefficients d_ij are nonpositive.
Consider its bounded mean/pair McCormick polytope with 0<=a_i<=1 and
max(0,a_i+a_j-1)<=X_ij<=min(a_i,a_j). For fixed a, the objective is
minimized by X_ij=min(a_i,a_j), since d_ij<=0. These pairs have one true
joint law: choose U uniform on [0,1] and bits Z_i=1[U<=a_i]. Its objective
is E D(Z)>=0. Therefore the finite pair-RLT LP has nonnegative minimum.
For (5) its minimum is exactly zero, attained at the empty vertex.

Finite LP duality expresses D as a nonnegative combination of the
literal and pair-RLT inequalities, plus its nonnegative optimum as a
constant (zero in (5)). The polytope is nonempty and bounded, so an
optimal finite dual exists; no SDP image-closedness or Slater premise
is needed. Hence D belongs to C2. This is the established attractive
Boolean-quadratic/RLT argument; it is not claimed as a new LP theorem.
No polynomial-bit certificate recovery algorithm follows merely from
invoking finite LP duality here.

## 5. The remaining polynomial is a valid physical star

Set A(x)=r x^2+v x+c and define, in the ORIGINAL variables,

    q(x,z)=A(x)+sum_j sum_(i in B_j)
                         w_i[beta_j-2(s_0+s_1 x)]z_i. (6)

Then p=D+q exactly. No aggregate variables or generator pullback is
needed. For fixed x, the beta_j are increasing and the w_i positive.
A minimizing Boolean pattern of q therefore selects all negative
blocks, excludes all positive blocks, and may select a whole tied
zero block. A chain prefix S_j is always a minimizer. On such a prefix,

    q(x,1_(S_j))=A(x)+F(S_j)-2s(x)w(S_j)
                  =p(x,1_(S_j))>=0.                  (7)

Thus q is nonnegative on its entire box. It is precisely a pure star,
with no leaf own squares or leaf pairs. If r>=0, accepted R18 supplies
its C2 certificate, with every premise now checked.

If r<0, use the exact interpolation

    q=(1-x)q(0,z)+x q(1,z)-r x(1-x).

Each endpoint function is nonnegative affine in z. It equals its attained
nonnegative minimum plus nonnegative multiples of the literals z_i or
1-z_i. Multiplication by x or 1-x gives ordinary pair literals and
nonnegative core literals; the last term is a nonnegative cap. This
certifies q in C2 directly. The same argument covers r=0, though R18
already includes it. When s_1=0 the block decision is constant in x;
nothing in the proof requires a threshold to cross the core interval.
Adding D's certificate proves the theorem for positive weights.

## 6. Zero weights by a fixed-dimensional closed-cone limit

With arbitrary negative leaf edges, a zero-weight leaf may remain
coupled to positive-weight leaves. It CANNOT be peeled as an independent
linear term. Instead use the following exact limit argument.

C2 is closed for this fixed finite list of physical variables. Integrate
against uniform product probability on the full continuous cube. Every
nonzero cap/pair-literal generator has positive integral, and the affine
Gram reference J=E[(1,x,z)(1,x,z)^T] is PD: a nonzero affine function
cannot vanish throughout a cube with interior. For a coefficient-
convergent sequence of certificates, the integral of the sum is bounded.
All summands have nonnegative integrals, bounding every nonnegative
multiplier and tr(JG), hence the PSD Gram G. A common convergent
subsequence of this finite collection supplies a certificate for the
limit. This proves closedness directly, as already done for C2 in R18.

Let M=max(|s_0|,|s_0+s_1|). For epsilon>0 define

    p_epsilon=p-2epsilon s(x)sum_i z_i+2n epsilon M.

On the box its difference from p is nonnegative, since |s(x)|<=M and
0<=sum z_i<=n. It has weights w_i+epsilon>0, the same submodular F,
and only its constant additionally changed. The positive-weight theorem
puts p_epsilon in C2. Let epsilon decrease to zero and use the fixed-
dimensional closedness just proved. This includes all-zero weights.
For n=0 the theorem is the elementary interval quadratic certificate
(or R18 with no leaves), and no parametric chain is necessary.

This limiting proof is coefficient existence only. No continuity or
bit bound for a selected Gram certificate, uniform-in-n closure modulus,
or rational feasible-Gram theorem is asserted.

## 7. Consequences and limits

Nonpositive leaf own-square coefficients may be added. If the original
polynomial has coefficients d_i<=0 on z_i^2, replace each by endpoint
interpolation: p_ml=p+sum_i d_i z_i(1-z_i)>=0. Conditional independent
Bernoulli rounding of leaves proves this inequality and preserves every
cross term. It removes all leaf squares while changing only their linear
coefficients. The theorem certifies p_ml, and
p=p_ml+sum_i(-d_i)z_i(1-z_i) is certified too.

After complementing the core when necessary, (1) has every mixed
coefficient nonpositive. Conversely a quadratic with all mixed
coefficients nonpositive and at most one positive own-square coefficient
has this form after the preceding leaf-cap reduction: choose s(x)=x/2
and w_i equal to the magnitudes of its core-leaf coefficients. Zero
coefficients use Section 6. Complementing the core preserves C2 and its
own-square coefficient. Thus the equally oriented version also holds.

For any fixed objective in this class, subtract its attained box minimum.
The theorem gives an exact affine-SOS/full-RLT lower-bound certificate.
Hence its minimum equals the full shared Shor/RLT minimum. This is a
sign-restricted objective assertion, not equality of the ordinary dense
quadratic graph hull or a law preserving an arbitrary supplied leaf-pair
matrix. No arbitrary added model rows are included. No extension to two
positive-curvature cores is made. The accepted R22 counterexamples and
the revised primary continuous-submodular counterexample preclude
silently replacing this hypothesis by generic submodularity.

The formulation is the existing one full PSD block of order n+2 and
O(n^2) ordinary RLT constraints. This statement counts dimensions, not
solver time, polynomial-bit exact optimization, explicit rational Gram
recovery or a new conic algorithm. The proof's finite LP dual and R18
certificate are existence statements at fixed dimension.

## 8. Prior comparison and targeted checks

This extends the frozen localization source's negative rank-one leaf
pairs to an arbitrary nonpositive leaf graph. Its pooling idea and use
of accepted R18 are antecedents, not independent votes or claims of a
new general submodular principle. Parametric submodular minimization,
base-polyhedron support and Boolean attractive-quadratic LP exactness
are established methods. The finite chain/support proof here is given
in full and uses no oracle algorithm as a hidden premise.

The revised Burer--Natarajan--Willemsen primary manuscript, March 2026,
revised September 2026, proves generic continuous-submodular SDP/RLT
exactness only for dimension at most three and has a four-variable
counterexample. An older blanket all-dimensional citation must not be
used instead of that revision. Its other sufficient condition on linear
coefficients is different from arbitrary linear coefficients with only
one positive own-square coefficient. Padberg's PRIMARY Proposition 9,
for maximization with nonnegative pair terms, is the direct negated
antecedent for Section 4; its Proposition 10 is a different bipartite case.
The inspected Dadush primary Section 5 records parametric submodular
functions and their concave piecewise-linear lower envelope, not this
specific C2 consequence. Exact paths, read ranges and hashes are saved
in source-pins.json. Repository-only no-hits establish no external
priority; this candidate requires a separate independent prior audit.

The exact standard-library prototype enumerates only small subset
families. It checks strict positive-weight chains, simultaneous ties,
negative/zero breakpoints, modular support on EVERY subset, tightness
on EVERY chain set, arbitrary sparse/non-rank-one graphs, exact scalar
box minima for all Boolean leaves, common-threshold RLT comparisons,
zero-weight epsilon guards, concave/affine/convex cores and outside-cap
identities. It supplies author confidence; arbitrary-n proofs above and
three future OTHER whole reviews carry the theorem. No numerical solver,
network, install, original writer, project-wide checks, CI or commit is
used. All new writes have canonical exact-owner containment guards.
