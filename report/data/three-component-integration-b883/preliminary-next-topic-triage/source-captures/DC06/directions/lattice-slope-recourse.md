# Finite recourse catalogs from the actual aggregate slope range

2026-10-27 UTC. **AUTHOR CANDIDATE THROUGHOUT; zero of the two required
later independent non-author full reviews.** This qualification covers
every statement, proof, example, complexity bound and comparison below.
Only repository sources were used. The separate prior-source scout is
not a proof reviewer. No worldwide priority or measured speed claim is made.

The candidate result constructs a complete affine recourse catalog for
finite-state models with local interactions and local logic. Its size
depends on the numerical range of the **total** integer slope, after
all cancellations, rather than the sum of local slope ranges. Ordinary
minimum-cost messages first reweight local slopes into nonnegative
contributions. Resource-indexed tree DP can then use the actual total
range without losing a feasible branch. A Taylor certificate converts
the catalog into original feasible solutions and global lower bounds.
A rounded-slope version applies to rational slopes without a small exact
lattice, with a stated additive original-cost error.

## 1. Actual local predecessors and the narrow increment

The [source scout](../checks/lattice_slope_recourse/prior-scout.md) records
the primary texts inspected and their exact passages. The author also
read the source passages identified here; stored hashes identify bytes,
not additional mathematical review.

- [Regional branch compression](frontier/regional-branches.md), Sections
  1–3, already proves a pointwise Taylor lower/feasible-completion bracket
  from a complete affine branch envelope. Its general coverage certificate
  reads a complete branch list. The Taylor bracket is reused here.
- [Implicit branch coverage](implicit-branch-coverage.md), Sections 1–3,
  already avoids listing joint branches for independent local clusters,
  using a comparison arrangement, and for monotone scalar graph cuts.
  It also retains an exact convex core and charges every master solve.
  The present class instead allows arbitrary finite local interactions
  and predicates on a supplied bounded-width tree decomposition. It pays
  a numerical aggregate lattice range, rather than product independence,
  comparison-arrangement size or monotone-cut structure.
- [Interface geometry](interface-geometry.md), Sections 1–3, already
  removes common affine slopes, keeps a stiff convex core exact and
  distinguishes feasible-policy output from lower values. Those principles
  are not new here.
- [de Lima et al., primary text](../../literature/papers/lima2022-arc-flow-formulations-based-on/fulltext.md),
  Sections 2.1 and 4, explicitly develops resource-indexed DP and its
  pseudopolynomial state graphs. [Severitt–Manns, primary text](../../literature/papers/severitt2023-efficient-solution-of-discrete-subproblems/fulltext.md),
  Propositions 7–8 and Remark 9, gives original feasible recovery through
  layered resource DP, including signed costs. [Mittal–Schulz, primary
  text](../../literature/papers/mittal2013-a-general-framework-for-designing/fulltext.md),
  Theorems 2.4 and 3.3, relates pseudopolynomial profiles and rounded
  approximate Pareto sets. Profile augmentation and quantization are
  classical tools, not claimed inventions.
- [The exact-message obstruction](../../paper-decomposition-aware/sections/limits.tex),
  Proposition `lim:prop:messages`, gives exponentially many quadratic
  message pieces at bag cardinality three and bounded conditioning.
  That continuous message class does not have the paid finite-state
  aggregate-lattice premise below. [Gajjar–Radhakrishnan, primary
  text](../../literature/papers/gajjar2018-parametric-shortest-paths-in-planar/fulltext.md),
  Theorem 1 and its coefficient discussion, also rules out inferring a
  short parametric path envelope from polynomial coefficient bit length
  alone. No new width-only message theorem is asserted.

The proposed useful composition is a complete signed affine envelope,
with original witnesses, whose **construction and replay** use the actual
global lattice range despite arbitrarily large local cancellations.
The underlying reweighting is the familiar minimum-cost/Bellman-potential
identity on a tree. Its proof is supplied because ordinary partial-sum
profiles do not have the claimed range bound. The local comparison is
bounded, not an exhaustive priority audit.

## 2. Native finite-state model and complete jet tables

Let `C` be a nonempty compact rational polytope in `R^k`, with a rational
center `c in C`. Put `d=x-c`. Let `psi:C->R` be continuous, initially
arbitrary. Recourse consists of variables `z_j` with explicit nonempty
finite menus, of cardinality at most `K`. Local Boolean predicate tables
define the feasible set `Z`. Predicates are independent of `x`. There are
no other recourse constraints. Each complete allowed assignment is an
original feasible recourse choice at **every** `x in C`.
Take `K=1` when there are no recourse variables. Empty menus or incomplete
tables are invalid inputs; contradictory complete predicates mean infeasibility.

The original objective and recourse value are

\[
 F(x,z)=\psi(x)+\sum_{t=1}^{M}q_t(x,z_{A_t}),\qquad
 Q(x)=\min_{z\in Z}\sum_t q_t(x,z_{A_t}).                 \tag{LS1}
\]

Every factor supplies a complete table over its local menu tuples. The
table entries are continuous functions of `x`, with rational jets

\[
 a_t(\eta)=q_t(c,\eta),\qquad
 g_t(\eta)=\nabla_xq_t(c,\eta).                            \tag{LS2}
\]

A supplied tree decomposition, with `N>=1` bags of cardinality at most `p`,
covers each entire recourse factor scope `A_t` and predicate scope.
Running intersection, menu/table completeness, distinct keys and factor
home bags are checked. Each factor and predicate is assigned once. The
master variables `x` are symbolic parameters here; their dimension,
coefficient lengths and master costs are charged separately, rather than
putting `x` on a finite-state grid. Root and orient the bag tree. With no
recourse variables, one empty root bag is valid; constant factor and
predicate records still occur once.

For now the slopes have a supplied exact common rational lattice form

\[
 g_t(\eta)=b_t+V k_t(\eta),\qquad k_t(\eta)\in\mathbb Z^r,
                                                               \tag{LS3}
\]

where `V` is a rational `k` by `r` matrix and `b_t` is independent of
the record. Rational coefficient identities check (LS3) for every record.
One may require independent columns and verify rank; the proof also works
for a redundant supplied coordinate system, with its larger state count.
Set `b=sum_t b_t` and `k(z)=sum_t k_t(z_A_t)`. All signed integers and
rational data, including large common slopes, are part of input length
`I`. No inexpensive lattice with a small numerical range is inferred
from arbitrary rational slopes.

First run ordinary Boolean bag DP to decide `Z` and recover a feasible
assignment when one exists. An empty root is an original infeasibility
certificate. Below assume `Z` nonempty. For `ell=1,...,r` define

\[
 m_\ell=\min_{z\in Z}k_\ell(z),\quad
 M_\ell=\max_{z\in Z}k_\ell(z),\quad
 R_\ell=M_\ell-m_\ell,\qquad
 H=\prod_{\ell=1}^r(R_\ell+1).                            \tag{LS4}
\]

These are actual global extrema, computed by `2r` ordinary finite bag
solves in `K^{O(p)} poly(I)` bit work. A maximum is a minimum of the
negative cost. The empty product is one. The coordinates of `m` need
not occur together in one feasible assignment.

## 3. Bellman reweighting removes cancellation from the state budget

For bag `B`, let `S_B` be its separator with its parent, empty at the
root. Let `a_B` denote a full assignment of the variables in `B`.
Let `lambda_B(a_B)` be the sum of its home integer slope vectors, and
`h_B(a_B)` the sum of its home intercepts. Let `P_B` be its home
predicate conjunction. A local assignment is usable when `P_B` is true
and all child subtrees have a feasible completion at their separators.

For each lattice coordinate, compute the usual subtree minimum message

\[
 \gamma_{B\ell}(s)=
 \min_{a_B:a_B|_{S_B}=s\atop a_B\ {\rm usable}}
 \left[\lambda_{B\ell}(a_B)+
          \sum_{D\text{ child of }B}\gamma_{D\ell}(a_B|_{S_D})\right].
                                                               \tag{LS5}
\]

An empty minimum is `+infinity`. Because all local costs are finite,
finiteness is exactly subtree feasibility and is the same for every
coordinate. With `r=0`, use the Boolean feasibility messages instead.
For a usable assignment with finite parent-separator message define

\[
 u_{B\ell}(a_B)=\lambda_{B\ell}(a_B)
       +\sum_{D}\gamma_{D\ell}(a_B|_{S_D})
       -\gamma_{B\ell}(a_B|_{S_B}).                         \tag{LS6}
\]

Never subtract infinite entries. Every usable assignment has finite
`gamma_B` at its own separator, so the subtraction is defined.

**Candidate lemma LS-A.** Every `u_B(a_B)` is a componentwise
nonnegative integer. For every original feasible full assignment `z`,

\[
 \sum_B u_B(z_B)=k(z)-m\in\prod_\ell\{0,...,R_\ell\}.      \tag{LS7}
\]

Every partial sum of these contributions along such an assignment is
also in that box. Thus a profile construction can discard any partial
sum outside the box without discarding any original feasible assignment.

**Proof.** The expression before subtraction in (LS6) is one of the
competitors defining (LS5), so its difference from the minimum is
nonnegative. Integrality is preserved by finite sums and minima. In the
sum of (LS6) over all bags, a nonroot message occurs once positively in
its parent's term and once negatively in its own term, evaluated at the
same separator assignment. Running intersection makes these assignments
agree. Only the root negative message remains, equal to `m_ell` by
(LS5). The local slopes sum to `k_ell(z)`. This proves (LS7), including
when the different coordinate minima have different minimizers. Each
contribution is nonnegative, so no partial sum exceeds the full sum.
QED.

Raw partial slopes can be arbitrarily large outside this box. The lemma
applies to the reweighted contributions, not to raw prefix sums. It does
not rely on modifying the original objective, feasible set or metric.
The added separator functions cancel exactly.

## 4. Exact intercept profiles and a complete catalog

For each separator assignment and count `s in prod{0,...,R_ell}`, store
the minimum **original** intercept sum over the bag subtree, with
reweighted count exactly `s`. For each usable full bag assignment,
start at count `u_B(a_B)` with cost `h_B(a_B)`. Convolve child profiles
one child at a time, adding counts and costs; use only the child's
separator fixed by `a_B`. Discard counts outside the box. Minimize over
full bag assignments agreeing with the parent separator. Keep an original
backpointer whenever a finite minimum is stored. With no counts, this is
ordinary scalar DP. Every original predicate is still enforced.

Write `alpha_s` for the resulting root value and retain finite entries.
Backtracking yields an original feasible assignment `z^s` for each one.

**Candidate theorem LS-B (complete global-slope catalog).** The catalog
has at most `H` assignments and, throughout all of `R^k`,

\[
 \begin{split}
 A(d)&:=\min_{z\in Z}\sum_t[a_t(z_{A_t})+g_t(z_{A_t})^Td]\\
 &=\min_{s:\alpha_s<\infty}
       [\alpha_s+(b+V(m+s))^Td].
 \end{split}                                                   \tag{LS8}
\]

Each catalog entry uses an actual original feasible assignment, without
enumerating `Z`. The bag-DP construction and full recurrence replay cost

\[
 (N+M+\#\text{predicates}+r+1)K^{O(p)}H^2\,poly(I+1)       \tag{LS9}
\]

bit operations, for an absolute polynomial exponent. Integer range zero
means one count state; unreachable separator keys and count states remain
infinite and have no backpointer. A direct scan has
at most `K^p` full bag assignments and `H^2` count pairs per convolution;
the `O(p)` permits ordinary scope/index validation. The number of child
convolutions summed over the tree is `N-1`. Writing all witnesses costs
an additional `O(H * #variables)` menu indices, included in (LS9).

**Proof.** The standard separator induction proves that an untruncated
profile gives the minimum original intercept at each subtree count.
Every finite profile has a genuine feasible subtree witness. Conversely,
take any original feasible full assignment. Its local choices and child
counts appear in the induction. By LS-A, every partial count generated
along those choices lies within the cap, so truncation cannot erase this
assignment. Thus every original full assignment appears in its root
count, possibly replaced by one with a smaller intercept and the same
count. At the root, (LS7) implies the same original aggregate slope for
all assignments with that count. This proves both inequalities in (LS8).

There are at most `K^p H` entries at each bag. Sequential child
convolutions and minimization give (LS9). A finite message cost is a sum
of a subset of original intercepts, not a recursively multiplied
rational expression. A common product of all original denominators has
bit length at most their total input length. Every such sum therefore
has `poly(I)` bits. The same argument applies to integer slope sums and
potentials; reweighting can enlarge their bit lengths only polynomially.
Count indices cost `O(sum log(R_ell+1))=poly(I)` bits, since the extrema
are sums of input integers. Feasible backpointers and recurrence replay
have the same bounds. QED.

The certificate can simply provide the complete `gamma` and profile
tables, plus backpointers; the checker recomputes the recurrences from
the original input. It verifies the max/min extrema and each original
predicate. No omitted-branch list, trusted catalog completeness, exact
real comparison or nonlinear solve occurs in this affine construction.
An arbitrary short list of promising branches without this replay is
not such a certificate.

This is a pseudopolynomial theorem in numerical lattice ranges. It is
FPT in `p,K,H`, with an absolute input exponent. At fixed `p,r` and
`R_ell=O(M)`, it gives a polynomial in the input, with an exponent that
can depend on `p,r`. It is **not** an FPT claim in `p,K,r` alone. A huge
lattice denominator or numerical range can make `H` exponential.

## 5. Valid nonlinear lower bounds and original feasible completion

Assume each local record has a valid uniform Taylor remainder

\[
 |q_t(c+d,\eta)-a_t(\eta)-g_t(\eta)^Td|
       \le\tfrac12d^TW_td\quad(c+d\in C),\qquad W_t\succeq0.
                                                               \tag{LS10}
\]

The same `W_t` dominates every record of that factor. Put `W=sum W_t`
and supply `e_C>=max_{x in C}(x-c)^TW(x-c)/2`. This is a valid bound,
not a free PSD-quadratic-maximization oracle. Coordinate radius and
absolute-entry bounds give a direct rational conservative choice.

**Candidate corollary LS-C.** Let `s(d)` minimize (LS8). Set

\[
 L(x)=\psi(x)+A(d)-e_C,\qquad
 U(x)=F(x,z^{s(d)}).
\]

Then, for every `x in C`,

\[
 L(x)\le\psi(x)+Q(x)\le U(x),\qquad U(x)-L(x)\le2e_C.     \tag{LS11}
\]

**Proof.** Sum (LS10) along each original full assignment. All assignments
have error at most `e_C`; taking a minimum preserves the absolute error
between `Q` and `A`. The selected original assignment has Taylor value
exactly `A`, so its true value is at most `A+e_C`. Add `psi`. QED.

If `psi` is convex and `C` is convex, the global lower master is a finite
minimum of at most `H` convex problems

\[
 \lambda=\min_{s:\alpha_s<\infty}\min_{x\in C}
  [\psi(x)+\alpha_s+(b+V(m+s))^T(x-c)-e_C].                \tag{LS12}
\]

Their minima are attained. A global minimizing pair `(s,xhat)` supplies
an original feasible upper point `(xhat,z^s)` and

\[
 \lambda\le\min_{x\in C,z\in Z}F(x,z)\le F(\hat x,z^s),
 \qquad F(\hat x,z^s)-\lambda\le2e_C.                     \tag{LS13}
\]

Indeed, at such a winning pair its branch is also an envelope minimizer
at `xhat`: a smaller branch there would contradict global minimality.
Alternatively, reselect a minimizing catalog branch at `xhat`.
All master problems must supply valid lower bounds, not only the winner.
If every master call supplies a lower value `l_s` and a feasible point
whose surrogate cost is at most `l_s+tau`, use `min_s l_s` and the
point associated with its smallest lower value; the gap is at most
`2e_C+tau`. General convex solve costs and output representations remain
explicit oracle costs. Nonconvex cores need global master solves and
have no polynomial-time claim here.

A concrete bit implementation takes rational convex quadratic `psi`,
rational polyhedral `C`, and explicit sparse rational polynomial records
of charged numerical total degree `D<=I` (or a fixed degree bound).
Uncharged binary exponents and arbitrary circuits are excluded. A rational
enclosing box is supplied and its
containment is verified by coordinate LP bounds or rational LP-dual
certificates. The point `c` verifies nonemptiness. At
`c` all jets are rational. Interval monomial bounds on Hessian entries,
followed by absolute row sums, give a rational scalar `W_t=M_t I`
valid on the whole enclosing box. The charged degree makes this a fixed
polynomial-bit scan, including all records. The classical convex QPs
have rational optimal points and polynomial-length primal/KKT
certificates; use polynomial-bit convex-QP algorithms, charging every
one of the at most `H` calls. Checking PSD and rational KKT identities
is part of replay. No polynomial optimizer for a nonconvex record is
queried: evaluating its original feasible polynomial cost is sufficient.
See also the rational QP interface in the local
[implicit-coverage master result](implicit-branch-coverage.md), Section 3.

If records are themselves optimized continuous recourse values, (LS10),
exact jets and globally attaining original completions require their own
valid certificate interface and all its construction/checking costs.
The polynomial bit implementation just stated does not grant that
interface for arbitrary nonlinear subproblems. Changing recourse
feasibility as `x` varies is outside (LS1).

## 6. Quantized slopes, with an explicit original-cost error

The exact lattice may be too fine. Instead suppose complete rational
coordinate tables give `g_t(eta)=b_t+V c_t(eta)`, with `c_t` rational.
The identity is checked recordwise; no nonnegative-coordinate or monotone
outer objective assumption is needed. Choose rational `delta_ell>0` and
round each coordinate to the nearest multiple:

\[
 k_{t\ell}(\eta)=\lfloor c_{t\ell}(\eta)/\delta_\ell+1/2\rfloor,
 \quad\widetilde g_t=b_t+V\operatorname{diag}(\delta)k_t.
                                                               \tag{LS14}
\]

Ties round upward. Hence the coordinate residual has absolute value at
most `delta_ell/2`, also for negative values. Let `v_ell` be the columns
of `V` and verify rational bounds `D_ell>=max_{x in C}|v_ell^T(x-c)|`.
Two LPs per coordinate, or an enclosing-box scan, suffice. Put

\[
 Z_C=M\sum_\ell\delta_\ell D_\ell.                        \tag{LS15}
\]

Apply LS-A/LS-B to the rounded slopes, with lattice basis
`V diag(delta)`, and compute their **actual** aggregate integer ranges
`tilde R_ell`. Let `tilde A` be their exact catalog envelope, and retain
the original feasible backpointers and intercepts.

**Candidate corollary LS-D (uniform rounded catalog).** With

\[
 \widetilde L(x)=\psi(x)+\widetilde A(x-c)-e_C-Z_C/2,
\]

select a rounded-envelope minimizing original witness for `tilde U(x)`.
Throughout `C`,

\[
 \widetilde L(x)\le\psi(x)+Q(x)\le\widetilde U(x),\qquad
 \widetilde U(x)-\widetilde L(x)\le2e_C+Z_C.               \tag{LS16}
\]

The same global-master and replay conclusion holds with gap
`2e_C+Z_C` (or `+tau` for certified inexact masters). Recourse logic is
not rounded and no infeasible original assignment is introduced.

**Proof.** For every original feasible assignment, its original and
rounded Taylor expressions differ in absolute value by at most
`(M/2) sum delta_ell |v_ell^T d| <= Z_C/2`. Combine this with (LS10).
Taking minima and selecting the rounded winner gives (LS16), exactly
as in LS-C. The master remains a finite minimum of convex problems,
because the extra allowance is constant on `C`. QED.

Let `W_ell` be the actual global range of
`sum_t c_tell(z_A_t)`, computable by ordinary rational min/max DP. Then

\[
 \widetilde R_\ell\le W_\ell/\delta_\ell+M,\qquad
 \widetilde H\le\prod_\ell(1+M+W_\ell/\delta_\ell).        \tag{LS17}
\]

For any two feasible assignments, their rounded aggregate difference
times `delta_ell` differs from the true aggregate difference by at
most `M delta_ell`: each endpoint has error at most `M delta_ell/2`.
Take a rounded maximum and minimum to prove (LS17). Thus the bound is
again sensitive to **global cancellation**, not sums of local ranges.
Large common coordinate offsets affect bit lengths but not `W_ell`.

For `M>0` and `r>0`, the explicit choice
`delta_ell=epsilon/[M r (D_ell+1)]` gives `Z_C<=epsilon`. It avoids
division by zero when the region has no variation in a column. At fixed
`p,K,r`, bounded numerical `W_ell,D_ell` give polynomial work in
`I+1/epsilon`, via (LS9) and (LS17). This is polynomial work for an additional slope-quantization allowance
`epsilon`; the certified original gap is at most `2e_C+epsilon`.
It gives arbitrary additive accuracy for the original objective when
`e_C=0`. With positive Taylor error, an arbitrary-accuracy scheme also
needs a separately charged construction making `2e_C+Z_C` no larger
than the requested tolerance. The stated work is not polynomial in
accuracy bits, not a relative FPTAS claim, and not FPT in `r` alone. The rational length of
every rounded integer and potential is polynomial in `I+bits(epsilon)`;
its numerical state range remains explicitly charged. With `M=0` or
`r=0`, no rounding error or profile dimension is needed.

## 7. Explicit examples and sharp boundaries

**Distant cancellation.** Take binary `z_1,...,z_n`, `n>=3`, with path
predicates `z_i=z_(i+1)`. Give two unary slope factors
`k_1=A z_1`, `k_n=-(A-1)z_n`, where `A=2^B`, and arbitrary rational
local intercepts. The recourse graph has bag cardinality two and two
feasible assignments. Its actual total slope is zero or one, so
`R=1`, `H=2`, regardless of `B`. Raw local ranges sum to `2A-1` and
a natural subtree can have slope range `A-1`. LS-A eliminates that
intermediate numerical cost; all original `B`-bit data remain charged.
The example demonstrates the range statement, not optimization hardness.

**Coupled operating settings with many feasible modes.** Let `z_i` be
binary on a path, forbid adjacent ones, and use

\[
 q_i(x,z_i)=a_i z_i+z_i x+\epsilon_i z_i x^2,\qquad
 q_{i,i+1}(z_i,z_{i+1})=J_i(z_i-z_{i+1})^2.                \tag{LS18}
\]

Take scalar `x in [-D,D]`, center zero, arbitrary rational `a_i,J_i,
epsilon_i`, and convex quadratic `psi`. The exact slopes are the
number of active units, so `R=ceil(n/2)` and the catalog has at most
`ceil(n/2)+1` settings. There are at least `2^ceil(n/2)` feasible full
settings, obtained by activating any subset of alternating vertices.
All scopes fit path bags of size two. A valid Taylor allowance is
`e_C=D^2 sum_i |epsilon_i|`; pair terms have no `x` curvature. The
global master therefore uses at most `ceil(n/2)+1` convex QPs and has
gap at most `2D^2 sum_i |epsilon_i|`. When all `epsilon_i=0`, it is
exact for the original mixed-binary model. No point-growth constant,
mode gap, monotonicity of `J_i`, or positive minimum mode cost is needed.
The branch-count theorem is useful also when the transparent examples
admit an even simpler specialized algorithm.

**Many independent slope directions.** With `m` unconstrained binary
variables, `q_i(d,z_i)=z_i d_i`, and `d in [-1,1]^m`, every one of
the `2^m` branches is uniquely minimal on an open sign orthant. A
catalog restricted to original affine branches must retain all of them
for exact coverage. Bag cardinality one does not remove exponential
dependence on the number of independent slope coordinates; here
`r=m`, `R_ell=1`, `H=2^m`. This concerns this catalog representation,
not hardness of minimizing the displayed separable example.

**Lattice scale matters.** For `n>=1`, a single recourse menu `j=0,...,n` with
`q_j(x)=(j/n)^2-2(j/n)x`, `x in [0,1]`, has all slopes in `[-2,0]`.
Each line is uniquely active near `j/n` (including a relative endpoint
neighborhood for `j=0,n`), because adding the common term `x^2`
gives squared distances to these distinct points. Every exact original
branch catalog needs `n+1` entries. The physical slope diameter is
bounded, but its lattice-coordinate range is `n`. The explicit menu
already costs `Omega(n)` input; this example makes no succinct-input
hardness claim.

The theorem neither handles arbitrary `x`-dependent recourse feasibility
nor asserts that a polynomially encoded continuous recourse block has
finite menus. It does not compress arbitrary quadratic messages, prove
a cheap recognition test for favorable lattice parameters, replace
global nonconvex master solves, or establish practical speed over MILP
or specialized combinatorial baselines. Exact parameter reweighting and
rounding costs cannot be omitted from such comparisons.

## 8. Author diagnostics and full-review handoff

[The check record](../checks/lattice_slope_recourse/README.md) records
actual targeted commands and their results. Exact finite diagnostics
compare the reweighted profile catalog with independent exhaustive
enumeration, include branching bag trees and signed costs, test distant
`2^80` cancellation, verify rounded original-cost brackets, and check
scalar convex-master certificates. Those finite checks are neither
universal proofs nor either independent review. No repository-wide
verification or CI inspection was run.

Two later fresh non-author FULL reviewers must each check LS1–LS18,
all zero/empty/constant branches, complete input semantics, the Bellman
telescoping and safe caps under arbitrary cancellation, root intercept
completeness, bit and witness output costs, nonlinear/rounded error
constants, master lower certificates, every example and exclusion, and
the actual bounded predecessor comparison. All claims remain CANDIDATE
until that process finishes. No shared author source or status file was
edited. The note and owned diagnostics are frozen after final handoff.
