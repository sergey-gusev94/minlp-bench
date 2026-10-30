# Relative tracking-cost approximation with one exact physical resource

2026-10-27. **AUTHOR CANDIDATE: 0/2 independent nonauthor full reviews.**
Root and the author co-developed this result. Supporting source/algebra
readers are authors, not reviewers. Every theorem, proof, example, bit and
replay claim below requires two fresh complete independent full reviews.
Only repository sources were used; no priority or solver-speed claim follows.

The proposed unit-row algorithm in Sections 1–10 retains the complete
nonnegative tracking objective, native off/on bands and one original unit
upper or equality resource row. At fixed objective-graph bag cardinality
and bounded actual spectral condition, it is an FPTAS with exact original
feasibility and rational lower/upper replay. Its explicit resource counter
pays separately for the dense row, without a denominator-sized balance mesh.

Section 11 adds the separate TR-U theorem for ONE arbitrary strictly
positive rational weighted UPPER row. It uses cost indices and minimum
exact rational resource, with its own work/replay bound. Unit equality
remains as before; weighted equality is not added. The adjacent TR-B
limitation gives a separable two-weighted-upper no-FPTAS implication under
P!=NP. All ratios retain the original objective constant.

## 1. Model, input and output (TR1–TR2)

**TR1.** An explicitly supplied finite simple undirected graph has n vertices
and nonnegative rational edge weights `w_ij`. Delete zero-weight edges from
its objective graph. Supply rational `a_i>0,c_i>0,t_i` and rational b. Targets
may be negative, zero or outside the on band. The original model is

```
G(x,z)=sum_i a_i(x_i-t_i)^2
       +sum_ij w_ij(x_i-x_j)^2+sum_i c_i z_i,
z_i=0,x_i=0, or z_i=1,1<=x_i<=2,                         (TR1)
sum_i x_i<=b, or separately sum_i x_i=b.
```

There are no other predicates, physical rows or private variables. Every
functional term is nonnegative. Off coordinates still pay tracking loss.
The constant `C0=sum a_i t_i^2` is retained in every value and ratio.
In particular this is not relative approximation of a shifted benefit.

Supply a tree decomposition of the positive-weight objective graph, with
N bags and maximum bag cardinality p. The producer/checker verifies edge
coverage, vertex coverage and running intersection. The physical resource
row does NOT need its whole scope in a bag. Sections 1–10 pay its unit
resource-count range explicitly; Section 11 instead pays a rounded-cost
index range and exact rational weighted-resource arithmetic. Let
`Delta<=n-1` be the objective graph's maximum degree.

Write `K=diag(a)+L_w`, where `v^T L_w v=sum w_ij(v_i-v_j)^2`.
Then K is rational SPD, and the physical Hessian of G is `2K`. Let
`kappa_2(K)=lambda_max(K)/lambda_min(K)`. Binary input length I includes
all graph, rational objective/resource and decomposition data, and the
requested rational tolerance `0<epsilon<=1`. Invalid signs, graph records
or decompositions are rejected as invalid inputs, not certified infeasible
original optimization problems. Every size and rational bit is charged.

**Theorem TR (candidate).** There is a deterministic finite-bit algorithm
which either certifies original infeasibility or returns an original-feasible
rational `(xhat,zhat)` and rational `beta,Uhat` satisfying

```
0<=beta<=OPT<=Uhat=G(xhat,zhat)<=(1+epsilon)beta.           (TR2)
```

For fixed p its production and replay work is polynomial in I,
`1/epsilon` and numerical `kappa_2(K)`. Thus bounded ACTUAL condition gives
an FPTAS, with arbitrary binary rational targets, fees, scales and b.
Section 9 gives the UNIT-model bound paying every probe, shifted case,
resource convolution, exact QP, rational value and certificate table.
The separate weighted-upper theorem TR-U in Section 11 has output TR2
under its own stated input and cost-state bound TR-U9; TR16 is not its
resource complexity formula. There is no claim of polynomial dependence
on the logarithm of condition, strong polynomiality, or FPT dependence on p.

All feasible domains are finite unions of compact rational polytopes, so
an optimum exists whenever feasible. Each fixed-support objective is
strictly convex. Exact global optimization is not assumed by the algorithm.

## 2. Initialization and automatic rational spectral bounds (TR3–TR4)

Handle n=0 first: the unique empty point has cost zero and resource zero;
check the stated row at zero. For n>=1, upper-row feasibility is exactly
`b>=0`. Equality feasibility is exactly `b=0` or `1<=b<=2n`.
Necessity uses the unit on lower bound and total upper bound. For positive
feasible equality put `s=ceil(b/2)<=n`; choose any s vertices and give each
amplitude `b/s in[1,2]`. This proves sufficiency and gives an explicit
polynomial-height original-feasible upper bound UB by evaluating TR1.
For the upper row all-off supplies UB. If b=0 either row forces all-off;
return its exact value as `beta=Uhat=C0`. All infeasibility tests are exact
rational comparisons and are independently replayable.

For the remaining cases, G can be zero only if all fees vanish on the
selected support, hence only at all-off because every c_i>0. It has value
zero exactly when C0=0 and the original resource row permits all-off.
Return that zero case directly. Otherwise define the positive rational

```
cmin=min_i c_i,
LB=cmin if all-off is infeasible,
LB=min(C0,cmin) otherwise.                              (TR3)
```

Every nonempty support pays at least cmin, while all-off has value C0;
therefore `0<LB<=OPT<=UB`. In particular C0=0 with a positive equality
balance uses cmin, not an invalid zero lower scale. Initial UB and LB
have polynomial binary height. They are costs of the full original model.

No spectral oracle is needed. Compute a rational inverse of K by exact
linear algebra and put

```
L=||K||_infinity,
mu=1/||K^(-1)||_infinity,
kappa=L/mu.                                            (TR4)
```

For symmetric matrices, the one-norm and infinity norm agree, and
`||A||_2<=sqrt(||A||_1||A||_infinity)`. Thus `0<mu I<=K<=L I`.
Each row's absolute sum is at most sqrt(n) times its Euclidean norm,
which is at most sqrt(n) times the spectral norm. Applying this to K and
its inverse gives `kappa<=n kappa_2(K)`. Determinant/minor bounds give
polynomial-height rational inverse entries; exact elimination and row
norms take polynomial bit work in I. Dense inverse entries are used only
for these two bounds; they create no objective factors or physical scopes.
A supplied checked pair of rational spectral bounds may replace TR4, with
its numerical ratio paid. This is standard linear algebra, not a new
preconditioner or uncharged inverse operation.

Put `tau=epsilon/4` and choose, by exact rational ceiling,

```
M=ceil(20n kappa(4+Delta)/tau),
S=2nM.                                                 (TR5)
```

Generate guesses `U_j=2^j LB`, beginning at j=0 and ending at the first
one at least UB. Let J be their number. All guesses have polynomial binary
height; `J<=2+ceil(log2(UB/LB))` is polynomial in the actual evaluated
UB/LB heights. One guess lies in `[OPT,2OPT]`. Neither a log evaluation
nor a trial through numeric objective magnitudes is required: double and
compare rational numbers. The number of probes is not asserted exactly O(I).

## 3. Label filtering and the cost-to-curvature bound (TR5–TR7)

Fix any guessed U>0. Compute the rational unary minima

```
q_i0=a_i t_i^2,
q_i1=c_i+a_i dist(t_i,[1,2])^2.                          (TR6)
```

The distance uses exact clipping to `[1,2]`; square roots occur only in
analysis below. Forbid a label if its q value is STRICTLY greater than U.
Every original point of total cost<=U retains its labels because all cost
terms are nonnegative. If `w_ij>U`, such a point has equal labels on i,j:
an off/on edge has amplitude difference at least one and already costs
more than U. Keep edges of weight exactly U unless another test excludes
an assignment; all threshold equalities remain eligible.

Find the connected components of edges with `w_ij>U`. Intersect every
vertex's allowed labels within its component and propagate that intersection.
An empty intersection is a conflict, proving that no original point has
cost<=U. If all components have one label, exactly one support survives;
Section 4 solves its ORIGINAL convex QP. Otherwise call the probe ambiguous.

**Only activation labels are identified.** On amplitudes remain separate
original coordinates, and every original pair/tracking term remains.
Heavy-edge label equality is enforced on its existing graph edge; no new
long-scope constraint or physical contraction is introduced.

In an ambiguous probe without conflict, take a component C with both labels
allowed. For i in C, TR6 implies
`|t_i|<=sqrt(U/a_i)` and `dist(t_i,[1,2])<=sqrt(U/a_i)`.
The distance from 0 to `[1,2]` is one, so the triangle inequality gives
`a_i<=4U`. Every edge crossing C has weight<=U. The Rayleigh quotient of
its nonzero indicator vector therefore proves

```
lambda_min(K)
 <=[sum_(i in C)a_i+sum_(ij crossing C)w_ij]/|C|
 <=(4+Delta)U,
L=kappa mu<=kappa lambda_min(K)<=A_U,
A_U:=kappa(4+Delta)U.                                   (TR7)
```

Every vertex has at least one allowed unary option. Consequently for every i
there exists `y_i in {0} union[1,2]` with `a_i(y_i-t_i)^2<=U`.
This is a local existence bound, not a jointly feasible completion.
For every physical x in the FULL box `[0,2]^n`,

```
|2a_i(x_i-t_i)|<=4a_i+2sqrt(a_i U)<=6A_U,
|2sum_j w_ij(x_i-x_j)|<=4sum_j w_ij<=4K_ii<=4A_U.
```

Here `a_i<=K_ii<=L<=A_U` and `A_U>=U`. Thus every physical partial
of the original tracking/pair objective has absolute value at most `10A_U`.
The bound holds for arbitrary rational targets, forced vertices and heavy
internal edges: the supplied/global spectral ratio ties their scales to
one ambiguous component. Fees do not change on a fixed support.

## 4. Unique-support exact QP production and replay (TR8)

If no component is ambiguous, let T be its unique support and s=|T|.
Its feasibility is elementary: an upper row needs `s<=b`, and equality
needs `s<=b<=2s`; empty support requires the row at zero. On nonempty T,
write `h_i=a_i t_i` and solve

```
min y^T K_TT y-2h_T^T y+C0+sum_(i in T)c_i,
1<=y_i<=2, and the ORIGINAL sum y<=b or=sum y=b.          (TR8)
```

The diagonal of K_TT retains penalties on edges incident to off vertices.
This is an ordinary compact rational strictly convex QP, not independently
minimized runs or a profile oracle. Use the paid polynomial-bit exact
convex-QP algorithm of Kozlov–Tarasov–Khachiyan. Clearing rational
coefficient denominators is polynomial in their total binary height.
Its result is an attained rational optimum/value, with polynomial height;
active-face enumeration is NOT claimed to be the polynomial producer.

A rational multiplier-feasibility LP can produce KKT evidence after the
optimizer is known. For original rows `Ay<=d,Ey=e`, check primal
feasibility, `lambda>=0`, complementarity and

```
2K_TT y*-2h_T+A^T lambda+E^T nu=0.                       (TR9)
```

Equality multipliers are unrestricted; redundant active rows and nonunique
multipliers are allowed. No Slater/LICQ premise is needed for a polyhedral
normal cone. Rational LP/determinant bounds give polynomial-height
multipliers. For every original feasible y, expansion gives

```
G_T(y)-G_T(y*)=(y-y*)^T K_TT(y-y*)+lambda^T(d-Ay)>=0.
```

Constants and all fees remain in the certified value v. Empty feasible
support returns C0 directly. For infeasible support the scalar comparison
also yields an explicit Farkas combination: sum native lower rows and the
upper resource row if b<s; for equality combine lower rows with the row
if b<s, or upper rows with its negation if b>2s. The contradictions are
`0<=b-s<0` or `0<=2s-b<0`. An empty support uses its constant false row.
This is restricted-support infeasibility, not a claim of global infeasibility.

Set `beta_U=min(U,v)` for a feasible unique-support QP; use beta_U=U
if it is infeasible. Every cost<=U original point has this support, and
all other points cost more than U. Thus beta_U bounds every original point.
Save every feasible QP output as a possible global upper point.

## 5. Same-support grids with exact original resource (TR9–TR10)

Now take an ambiguous conflict-free probe. For any original feasible point
of cost<=U keep its support unchanged. Round each on amplitude down to
`q_i=floor(Mx_i)/M`; keep off zero. Since one and two are grid points,
q remains in its native bands. For an upper row, `sum q<=sum x<=b` and
`||q-x||_1<n/M`; this is already the required nearby grid point.

For equality put

```
rho=b-floor(bM)/M in[0,1/M),
d=b-sum q=h/M+rho, h a nonnegative integer.              (TR10)
```

The total remaining on-grid capacity `sum_on M(2-q_i)` is an integer
at least `h+M rho`. Distribute h whole grid units among on vertices,
never exceeding two. If rho>0, integer capacity was at least h+1, so
some on vertex still has a whole unit; add rho there. If rho=0 stop.
The resulting point x' has the same support, satisfies exact original
balance, and has

```
||x'-x||_1<=||q-x||_1+||x'-q||_1=2d<=2n/M.
```

For rho=0 use ordinary menus: off zero or `j/M`, `M<=j<=2M`.
For rho>0 enumerate the exceptional vertex i and FORCE it on, with menu
`rho+j/M`, `M<=j<=2M-1`; all other vertices use ordinary menus.
At most n such cases are needed. A positive balance with rho>0 has an on
vertex, and the capacity proof shows that one enumerated case contains x'.
At the fixed exception its physical value is its integer menu count/M plus
rho; every other value is its count/M. Thus exact balance is the integer
count target `floor(bM)`, between zero and S. The denominator of b affects
rational bit arithmetic, not the number of resource states. No resource
rounding or tolerance is introduced.

The original quadratic optimum may have many fractional amplitudes.
This conclusion is only ONE OFF-MESH coordinate in a nearby same-support
point, not one partially loaded coordinate in an optimizer. Classical
one-partial-component allocation geometry is a predecessor, not a new
LP extreme-point principle claimed here.

On the segment from x to x', support/fees are fixed and the physical
points lie in `[0,2]^n`. TR7 and the mean-value identity therefore give

```
|G(x',z)-G(x,z)|<=10A_U(2n/M)<=tau U.                    (TR11)
```

Every filtered heavy-edge label predicate is retained because support
is unchanged. The rounding needs no solution profile or optimizer oracle.

## 6. Explicit resource-count dynamic programming (TR11)

For each fixed ordinary/exceptional case, keep its finite physical menus,
propagated unary label restrictions and heavy-edge equality predicates.
A physical value determines its label uniquely: off is zero, on is positive.
Let `k_i(v)` be its nonnegative integer menu count. All counts are at most
2M, including the forced-on exception. Upper-row acceptance is total count
at most `cap=min(floor(bM),S)`; equality acceptance is exact target
`floor(bM)`, with the known single rho added to the physical sum at the end.
Earlier feasibility tests ensure nonnegative caps and valid equality size.

Convert the supplied decomposition to a nice rooted binary decomposition
with empty root and empty leaves. Duplicate bags to make joins binary and
insert intersection/one-vertex-change chains on edges and empty chains at
root/leaves. Running intersection is preserved, bag cardinality stays at
most p, and its bag count `N'=O((p+1)(N+1))` is paid. A vertex may be
introduced in several branches, but has one highest disappearance because
its occurrence bags form a connected subtree. The following invariant
handles copies without double counting.

At node t let B_t be its bag, V_t the union of its subtree's bags, and
`F_t=V_t\B_t` the forgotten vertices. The table `D_t(alpha,s)` minimizes:
all original unary costs on F_t and every pair cost/filter with at least
one endpoint in F_t, conditional on the physical assignment alpha on B_t
and `s=sum_(i in F_t)k_i`. Only rows with `0<=s<=S` are retained; negative
costs are not introduced, but count monotonicity alone justifies this
truncation. Pair predicates involving two bag vertices wait until forgetting.
Infeasible entries are infinity, represented by a separate tag.

- **Empty leaf:** `D(empty,0)=0`; other counts are infinity.
- **Introduce v:** the child bag lacks v. Running intersection implies v
  was absent from the entire child subtree. For each allowed extension
  alpha, copy the child value at the same count. No resource or cost is
  added. An edge from v to an already forgotten child vertex would have
  no possible edge-covering bag, so no pair term is missed here. An empty
  menu gives no finite extension.
- **Forget v:** the child bag is `B_t union{v}`. Enumerate its allowed
  physical value v0 and minimize the child entry with count `s-k_v(v0)`.
  Add v's original unary tracking cost and fee exactly once. Add every
  original pair cost vu whose other endpoint u remains in B_t; reject
  the transition if its heavy-edge label equality fails. Edges to already
  forgotten vertices were charged earlier. No neighbor of v can lie outside
  V_t once v disappears above t: an edge-covering bag containing v,u and
  running intersection would be impossible. This proves complete edge
  coverage without adding any nonlocal physical scope.
- **Join:** both children have bag B_t. For each alpha and total count s,
  minimize `D_left(alpha,s1)+D_right(alpha,s2)` over `s1+s2=s`.
  The two forgotten sets are disjoint: a vertex occurring in both child
  subtrees would occur at their separating join by running intersection.
  No edge joins those two forgotten sets, by the same property plus edge
  coverage. Counts and charged terms therefore add without overlap.
  Bag resources, unary costs and bag–bag edges have not yet been charged.

Induction proves the invariant and all Bellman recurrences. At the empty
root every vertex is forgotten, so the accepted root counts minimize the
COMPLETE original grid objective with exact original resource. Store
predecessors to recover original labels and physical values. A path is
the simpler last-physical-value/forgotten-count specialization.

Let f_U be the minimum of all accepted root values over EVERY enumerated
exceptional case, or infinity if none finishes. Complete tables, including
all infinity entries and case minima, are kept for replay. A certificate
for only the winning case would not certify f_U's global lower role.

## 7. Whole-original-domain lower and relative certificate (TR12–TR13)

For an ambiguous probe with finite f_U put

```
beta_U=min(U,f_U-tau U); otherwise beta_U=U.              (TR12)
```

A conflict also gives beta_U=U. The unique-support branch uses Section 4.
These are lower bounds on EVERY original feasible point. If its cost is
more than U, the bound follows from beta_U<=U. If its cost is at most U,
its labels survive filtering. In the ambiguous case TR10–TR11 supply an
accepted original-feasible grid point of cost at most its cost+tau U;
therefore `f_U-tau U` bounds it below. In particular an empty grid cannot
coexist with such a cheap original point. In the unique-support case its
original cost is at least the exact restricted QP value. These arguments
never replace the physical row by a count-only relaxation or a price.

Keep the initial feasible upper point and every feasible QP/grid output.
Return the best one with original value Uhat. Put
`beta=max(0,beta_U over all probes)`. Each term is valid, so
`0<=beta<=OPT<=Uhat` independently of any good-probe argument.

Take the probe `U in[OPT,2OPT]`. It cannot have a filter conflict. A unique
support yields the global original optimum exactly. In the ambiguous case,
rounding an original optimizer gives

```
OPT<=f_U<=OPT+tau U,
beta_U=f_U-tau U<=OPT<=U,
f_U-beta_U=tau U,
beta_U>=OPT-tau U>0.                                   (TR13)
```

Thus `Uhat-beta<=2tau OPT` and `beta>=(1-2tau)OPT`.
For `tau=epsilon/4` and `0<epsilon<=1`,
`2tau/(1-2tau)=epsilon/(2-epsilon)<=epsilon`.
This proves TR2, including its replayable ratio to beta. The zero and
infeasible branches were handled explicitly in Section 2. All values use
the original nonnegative tracking objective and original native feasibility.

## 8. Rational bits, production and replay (TR14)

Let Q be a positive integer clearing the denominators of every expanded
original node/pair coefficient, fee and the retained constant. Its binary
height is polynomial in I; a product of the finitely many input-derived
denominators suffices. Write `d_b=denom(b)` in lowest terms.
Every grid coordinate has denominator dividing `M d_b`, since rho is b
minus a multiple of `1/M`. Consequently one COMMON denominator

```
Dcost=Q M^2 d_b^2                                      (TR14)
```

clears every local grid cost in every shifted case. Represent their exact
values as integers in these common units. Original coefficients, target
squares, norms, rational inverse entries, UB/LB, U_j, tau and M have
polynomial height in `I+log(M+1)`. Summing at most n+|E| original local
costs adds only `O(log(n+|E|+1))` numerator bits. Joins and successive rows
do not multiply independent value denominators. Menu values cost
`poly(I+log M)` bits, counts cost `O(log(nM+1))`, and minima use exact
integer/rational comparisons. Certificate lower values involving tau U
have polynomial height as well; maximizing over probes does not sum their
denominators. Exact fixed-support QP/KKT values have their separate
ordinary polynomial-in-I production/height bound.

A checker verifies input signs/domains, graph and both supplied/nice
decompositions, including empty root/leaves and every node type, feasibility
branch, original initial upper, the inverse identity `K Kinv=I`, exact
row norms/ceiling M, positive LB and complete doubling schedule. For every
probe it recomputes unary/strict-heavy tests and component intersections.
Conflicts and unique support are checked at their actual scope; QP outputs
have original KKT evidence or the explicit false resource inequality.
For each grid case it checks every menu/count domain and regenerates all
Bellman minima, filters and accepted root/case minima. It checks the common
rational cost scaling against ORIGINAL node/pair costs, every beta_U rule,
max/min aggregation, and the final original labels/physical point/resource
and objective. Complete-table replay costs at most the production transition
bound, without optimization over unknown real profiles or an original MINLP
oracle. The analytic lemmas above justify the whole-domain lower direction.

The checker also checks `Uhat<=(1+epsilon)beta` explicitly. Its soundness
uses the verified algebra, original coverage and QP/DP witnesses, not a
trusted claim that some selected mode or empirical grid was near-optimal.
No transcript is a substitute for the required proof reviews of these lemmas.

## 9. Conservative total work and limits (TR15–TR16)

Set `A=M+2` and `S=2nM`; at most A physical values occur at a vertex.
A fixed case has at most `N' A^p(S+1)` states. Introduce/forget scans and
join count convolutions, including indexing/local edge checks, fit within

```
O((p+1)(n+|E|+N'+1) A^(p+1)(S+1)^2)                   (TR15)
```

arithmetic/index work. This deliberately overcounts local evaluation and
menu transitions. There are at most n+1 cases per probe and J probes.
Full DP tables, predecessor recovery and all-case certificate output are
paid by the same bound times polynomial bit work. At most J original
convex-QP/multiplier-LP calls have polynomial bit cost; no active-set search
is substituted for them. Spectral inverse/decomposition preprocessing and
all input/output checks are polynomial in I and included separately.
Thus for an absolute fixed polynomial P, a safe combined production/replay
bound is

```
[1+J(n+1)(p+1)(n+|E|+N'+1)
             (M+2)^(p+1)(2nM+1)^2] P(I+log(M+1)).       (TR16)
```

Certificate size is no larger than its charged explicit construction.
Since `kappa<=n kappa_2(K)`, `Delta<=n-1`, and J/N' are polynomial in
input at fixed p, this is polynomial in I, `1/epsilon` and numerical
actual condition for fixed p. Large target/fee/coefficient/b denominators
contribute their binary heights, rather than an uncharged numerical
coefficient ratio. Ill-conditioned input may still cause large numerical
work. The result is not a generic accuracy-bit polynomial theorem.

The common native endpoints one and two, nonnegative functional costs,
positive activation fees and conditioned tracking Laplacian are substantive.
Sections 1–10 require one UNIT upper/equality row. Section 11 supplies the
separate exact state/recovery argument only for ONE positive rational
weighted UPPER row, and the two-weighted-upper boundary TR-B. Weighted
equality, extra balance, state, ramp, history, scenario or logical rows
remain outside both positive theorems. No native industrial benchmark,
measured solver gain, general unconstrained-QP speedup or worldwide
originality is established. Arbitrary-graph PC no-FPTAS is outside the fixed
objective-width conclusions; graph width cannot be omitted from their bounds.

## 10. Existing methods, evidence and required full reviews

The [bounded prior audit](../checks/tracking_resource_fptas_prior/scout.md)
and [weighted-resource audit](../checks/weighted_resource_prior/scout.md)
record actual closest sources and missing-primary limits. Classical cost
guessing, resource/cost DP, exact convex QP, threshold tests, correlation/TU
rounding, one-exact Pareto dominance and bounded-width optimization are
established ingredients. The candidate increment is the paid native
continuous relative-scale/original-row contract, not a new generic
allocation, knapsack, Pareto or treewidth principle. Bounded repository
comparison gives no literature-priority clearance.

[Bienstock–Chen](../../literature/papers/bienstock2024-solving-convex-qps-with-structured/fulltext.md),
Assumption 13/Theorem 14, actual pp.1–3, permits structured indicator blocks
and exact combinatorial constraints while generally approximating mixed
continuous rows after coefficient normalization. Its p.6 thresholding
paragraph already enforces positive on minima exactly. Side-row
representability is not the distinction. Its pp.6–8 banded application
repairs artificial LDL equations and obtains a data-dependent additive
guarantee; exact recovery of the ORIGINAL physical row and the cost-filtered
relative scale here need their separate proofs.
[Bienstock–Muñoz](../../literature/papers/bienstock2018-lp-formulations-for-polynomial-optimization/fulltext.md),
actual pp.7–8, and [Faenza et al.](../../literature/papers/faenza2022-new-limits-of-treewidth-based/fulltext.md),
p.6, explicitly use scaled feasibility tolerance and additive objective
error. These are strong sparse-polynomial predecessors.

[Mittal–Schulz](../../literature/papers/mittal2013-a-general-framework-for-designing/fulltext.md),
Theorems 2.4/3.3, physical pp.4–5, already gives finite-objective
minimization FPTASs from a paid pseudopolynomial exact oracle. Section 5.2
item 3, physical p.7, explicitly retains knapsack capacity inside that
oracle. [Bökler–Chimani–Jasper](../../literature/papers/bokler2026-one-exact-approximate-pareto-sets/fulltext.md),
Definition 3/Theorem 6, physical pp.4–6, supplies a one-exact Pareto
framework using its paid RelaxedDualRestrict oracle and positive rational
value bounds. Exact capacity and scaling are therefore not absent from
the prior; TR-U must produce its native continuous oracle and ratio.

[Bai–Cardonha](../../literature/papers/bai2023-cardinality-constrained-continuous-knapsack-problem/fulltext.md),
Algorithm 1/Theorem 1, physical pp.8–10, already stores minimum ACTUAL
capacity for rounded utility, retaining its upper row exactly. This is a
direct predecessor of TR-U's resource dominance. Its Section 3/Remark 1
and Appendix D/Theorem 4 also give a separable
utility-maximization FPTAS, including injective continuous Lipschitz utility
through inverse approximation, and classical one-partial-component geometry.
It does not give the coupled relative minimization/exact-balance result by
subtracting a constant. Our one-off-mesh statement is a nearby-point
rounding fact, not a one-fractional-coordinate optimality assertion.
[Existing exact TU grids](../../research-20261002-decomposition/constraints/tu-filtered-grid.md)
already preserve rows and labels through correlated rounding, with aligned
mesh/resource units, full physical-row scopes, growth and paid ranges.
Those exact-feasibility precedents are credited, not dismissed as approximate.

Gómez–Han–Lozano's banded indicator approximation, Liu's exact path
indicator algorithms, fixed-support continuous allocation, Qu's identical-
variable aggregation, perspective/BnB and ordinary single-unit UC remain
stronger baselines on their stated domains, as detailed in the prior audit.
Literal UC/MPC demand, ramps, history and condensed state inequalities cannot
be removed in an application mapping. Haberl's closest fixed-charge package
is metadata-only, and Lu's precise primary is missing locally; no theorem
from either is imported or excluded.

[Kozlov–Tarasov–Khachiyan](../../literature/papers/kozlov1980-the-polynomial-solvability-of-convex/fulltext.md),
actual original pp.1–3 and5, supplies the paid exact rational convex-QP
producer and polynomial-height optimum/KKT argument used in Section 4.
Rational clearing and standard exact LP suffice for multiplier production.
This source imports no unknown conditional-value oracle.

[Owned author evidence](../checks/tracking_resource_fptas/README.md) preserves
immutable copies/receipts of the earlier mechanism diagnostic, not relabeled
old current validators. Distinct new controls exercise full probe/lower
aggregation and resource-count DP joins. Finite diagnostics are supporting
arithmetic/implementation checks, not proofs of universal bounds or a
performance experiment. The [weighted amendment package](../checks/tracking_resource_weighted_amendment/README.md)
separately preserves its exact base/proposed copies, literal diff, complete
addendum and immutable scout evidence. Its distinct new diagnostic covers
weighted-support QP/KKT/Farkas; historical programs/validators were not
rerun on the proposal. Prior scouts/helpers supply zero independent votes.

Both fresh independent nonauthor FULL reviewers must inspect every TR1–TR16,
TR2/theorem, lemma proof, all strict/equality/empty/zero cases, arbitrary
rational targets/fees/scales/b, automatic spectral producer/actual-condition
bound, label-only components, same-support resource rounding, every nice-DP
transition and complete case count, QP production/KKT/Farkas, probe lower
coverage, relative original constant, denominator/bit/complexity/output and
replay, every example/source/scope assertion and actual frozen evidence.
Both reviewers must additionally inspect all of Section 11 (TR-U1–TR-U9,
TR-B1–TR-B3), its weighted support/Farkas, automatic-condition import,
minimum-resource/cost-state dominance, capped-empty and whole-original
lowers, exact output/ratio, bit/work/replay and all changed opening/output/
scope/prior claims. The complete two-row padding, all-point gap and
original-relative deterministic no-FPTAS proof need both reviews as well.
Until both entire reviews and all affected amendments reconcile, every
new claim remains CANDIDATE. No earlier vote, scout, parent author check
or pending result is used as an accepted premise.

## 11. One arbitrary weighted upper row, and its two-row boundary (TR-U/TR-B)

This section is a **proposed AUTHOR amendment, candidate 0/2**. It adds a
separate upper-row theorem and a narrow two-row limitation. Sections 1–10
retain their unit-row upper/equality theorem. All new deductions, source
comparisons and interfaces require both later independent full reviews;
the frozen author scouts are inputs, never accepted premises or votes.

### 11.1. Weighted native input, output and automatic condition

**Theorem TR-U (candidate).** Retain the complete original objective, native
off0/on[1,2] domains, objective graph, supplied decomposition and rational
data of TR1, but replace its resource constraint by exactly ONE row

```
sum_i d_i x_i<=b,       d_i>0 rational for every i.       (TR-U1)
```

There are no other rows, predicates or private variables. Input length I_U
includes all d_i and b encodings as well as the earlier input/tolerance.
There is a deterministic algorithm with the original output guarantee TR2,
exact original weighted feasibility, rational output and whole-original
lower replay. At fixed objective bag cardinality p, production, output and
replay are polynomial in I_U, numerical `1/epsilon` and actual
`kappa_2(K)`. The more explicit bound is TR-U9 below. No weighted equality
or second weighted resource is included.

The objective matrix remains `K=diag(a)+L_w`. Do NOT change variables to
`d_i x_i`: that would alter the common native bands and condition claim.
Use TR4 unchanged to compute rational L, mu and kappa by exact inverse/row
norms. Its proof gives `0<mu I<=K<=L I` and
`kappa<=n kappa_2(K)` in polynomial bit work. A supplied checked pair may
instead be used, with its numerical ratio paid. The inverse remains only
a bound producer and creates no objective factors or resource states.

For n=0 check `0<=b`; the empty point costs zero. For n>=1 original
feasibility is exactly `b>=0`, with all-off feasible. If b<0, nonnegativity
of d and x certifies infeasibility. If b=0, positivity of d forces all-off;
return its exact original value C0. For b>0, C0=0 again gives the exact
zero optimum. Otherwise set

```
LB=min(C0,cmin)>0, UB=C0,
tau_U=epsilon/8,
M_U=ceil(20n kappa(4+Delta)/tau_U), A_Umenu=M_U+2.        (TR-U2)
```

The positive-fee argument of TR3 gives `LB<=OPT<=UB`. Double U from LB
through the first guess at least UB. The number J_U of guesses satisfies
the same evaluated-height bound as Section 2 and one guess lies in
`[OPT,2OPT]`. Here and below tau_U and M_U are local to TR-U; TR5 and
the unit-equality tau/mesh remain unchanged.

### 11.2. Filters and the weighted unique-support branch

For each U, perform EXACTLY the unary and strict-heavy-edge label tests
TR6–TR7, with U unchanged. Those tests and the ambiguous-component
Rayleigh bound use only original nonnegative objective costs, not resource
coefficients. In a conflict use lower U. Propagate labels only; all physical
coordinates and original tracking/pair terms stay separate.

If exactly one support T survives, its original upper-row feasibility is

```
D_T:=sum_(i in T)d_i<=b.                                (TR-U3)
```

Necessity follows from on outputs at least one. Sufficiency is its
incidence point. An empty support is feasible because b>=0. For feasible
nonempty T solve TR8 with the ORIGINAL weighted row `d_T^T y<=b`,
retaining every original tracking constant, off-incident diagonal penalty
and fee. The compact rational SPD QP producer/KKT argument in Section 4
applies with this actual row in A and its actual coefficients in TR9.
Its polynomial bit work pays I_U, not unit-coefficient arithmetic.
The same quadratic KKT identity proves a lower for every feasible point
of that support. Empty T returns C0 directly.

If `b<D_T`, multiply each native lower row `-y_i<=-1` by its positive
d_i and add the weighted resource row. The explicit Farkas contradiction is
`0<=b-D_T<0`. This is restricted-support infeasibility; all-off remains
original-feasible. No equality Farkas rule or test `|T|<=b` is substituted.
Use `beta_U=min(U,v)` for a feasible exact support value v and lower U
for an infeasible support. Every cost<=U original point has support T;
higher-cost points are covered by U. Save every feasible QP output.

### 11.3. A nearby physical grid point without resource rescaling

In an ambiguous conflict-free probe, TR7 gives
`L<=C_U:=kappa(4+Delta)U` and the all-node partial-derivative bound
`10C_U` on `[0,2]^n`. This holds also at forced vertices and arbitrary
rational targets. For EVERY original point of cost<=U keep its support
and round each on output down to `q_i=floor(M_U x_i)/M_U`; off stays zero.
Then

```
q has the same native labels, 0<=q_i<=x_i,
sum_i d_i q_i<=sum_i d_i x_i<=b,
||q-x||_1<n/M_U,
G(q,z)<=G(x,z)+tau_U U.                                (TR-U4)
```

Native endpoints one/two are grid points. Positive d gives the ORIGINAL
upper inequality, and the unchanged-support gradient bound gives the cost
loss. Heavy-edge label predicates remain satisfied. Menus are only off
zero or ordinary on `j/M_U`, `M_U<=j<=2M_U`; no shifted equality phase
or exceptional-vertex enumeration occurs. Arbitrary d denominators do
not change the physical mesh.

### 11.4. Round nonnegative costs, retain exact resource minima

Write the original objective as the sum of m=n+|E| nonnegative factors:
each unary is `a_i(q_i-t_i)^2+c_i z_i`, and each positive edge has its
original pair cost. For n>=1 define

```
sigma_U=tau_U U/m,
k_f=ceil(f/sigma_U), C(q)=sum_f k_f,
Cmax=ceil((1+2tau_U)U/sigma_U)
    =ceil((1+2tau_U)m/tau_U).                           (TR-U5)
```

Factor ceilings are exact rational/integer operations. For every grid tuple

```
G(q,z)<=sigma_U C(q)<G(q,z)+m sigma_U
                         =G(q,z)+tau_U U.              (TR-U6)
```

Every original point of cost<=U therefore has a filtered, exactly weighted-
feasible grid image with `sigma_U C(q)<=G(x,z)+2tau_U U` and
`C(q)<=Cmax`. All cost indices are nonnegative. Discarding indices above
Cmax cannot remove such a tuple or any prefix that leads to it.

Use the nice decomposition and forgotten sets `F_t=V_t\B_t` of Section 6.
At node t and physical bag assignment alpha, the table `R_t(alpha,c)`
is the MINIMUM exact original resource `sum_(i in F_t)d_i q_i` among
partial assignments satisfying filters, with rounded cost index c for
all unaries on F_t and all pair factors having at least one endpoint
in F_t. Bag–bag factors and bag resources are uncharged. Retain precisely
`0<=c<=Cmax`; tag absent entries infinity and store a witness/predecessor
for each finite minimum. Ties use fixed input-index order.

- **Empty leaf:** resource zero at cost zero; other entries infinity.
- **Introduce v:** copy the child resource at the same cost for each
  allowed physical extension. Add no cost/resource. The same edge-coverage
  argument in Section 6 excludes a missed edge to a forgotten vertex.
- **Forget v:** for each allowed child value q_v, add its unary ceiling
  and the ceilings of edges vu to vertices u still in the parent bag;
  reject failed heavy-edge label predicates. If this local cost sum is h,
  use child index `c-h` and add ORIGINAL resource `d_v q_v` exactly once.
  Minimize resource over these transitions. Previously forgotten neighbors
  already charged their edge; there is no neighbor outside this subtree.
- **Join:** for the same alpha and `c1+c2=c`, minimize
  `R_left(alpha,c1)+R_right(alpha,c2)`. The forgotten sets are disjoint
  and no edge joins them; bag costs/resources have not been charged.

Induction proves this invariant. For a fixed alpha and c, smaller forgotten
resource dominates larger resource: every future assignment has identical
remaining scopes/cost contributions and adds the same remaining resource.
Only one upper inequality is being tested. Introductions may be duplicated
below joins, but the unique highest forget charges each resource/unary once;
every pair is charged at its first forgotten endpoint.

At the empty root R(c) is the minimum exact resource among ALL filtered
grid assignments of rounded cost c within cap. Choose the least feasible
index c* with `R(c*)<=b`; reconstruct its original point and evaluate
its actual original value u. Then `u<=sigma_U c*`. An upper surrogate
is not substituted for this actual value. Save COMPLETE capped tables,
including every infinity and root comparison, for replay; a single winning
witness is insufficient for the later lower.

### 11.5. Whole-original lower, empty cap and the relative ratio

For an ambiguous probe with such a root point set

```
beta_U=min(U,sigma_U c*-2tau_U U);                      (TR-U7)
```

if no capped root index is feasible, set `beta_U=U`. These lower bounds
cover EVERY original feasible point. Points of cost>U are covered by U.
For any point of cost<=U, TR-U4–TR-U6 produce an allowed root completion
within cap, and root minimality gives
`sigma_U c*<=G(x,z)+2tau_U U`. In particular a capped-empty table implies
absence of cost<=U points, not original infeasibility or an infeasible
weighted physical model. The conflict/unique-support branches were proved
at the same whole-original scope above.

Return the least ACTUAL original value Uhat among all-off and every QP/grid
witness, and `beta=max(0,beta_U over all probes)`. These are valid global
bounds independently of the good-guess argument. For
`OPT<=U<=2OPT`, a conflict is impossible; a unique support gives OPT
exactly. In the ambiguous branch, TR-U6 and an original optimizer give

```
OPT<=u<=sigma_U c*<=OPT+2tau_U U,
beta_U>=(1-4tau_U)OPT>0,
u-beta_U<=2tau_U U<=4tau_U OPT,
(u-beta_U)/beta_U<=4tau_U/(1-4tau_U)<=epsilon.           (TR-U8)
```

For the middle inequality, if the min in TR-U7 selects U then
`sigma_U c*-U<=2tau_U U` follows from `OPT<=U`; otherwise the
surrogate gap is exactly `2tau_U U`. Also `sigma_U c*>=u>=OPT`,
which proves the lower estimate on beta_U. Aggregation only improves
the ratio, proving TR2 on the unchanged original objective. Its original
nonnegative constant is never subtracted. Zero and infeasible cases were
handled before probing.

### 11.6. Rational bits, total work, output and replay

Every ordinary menu coordinate has denominator dividing M_U. A positive
integer Q clearing all expanded ORIGINAL objective coefficients/constants
therefore gives common cost denominator `Q M_U^2`. Its bit height is
polynomial in I_U+log(M_U+1). Local factor ceilings relative to sigma_U
have polynomial height; cap indices cost `O(log(Cmax+1))` bits. A ceiling
larger than Cmax can be tagged excessive without creating that many states.
All original tracking constants and fees remain in the exact value checks.

If `d_i=A_i/D_i` in lowest terms, every partial resource denominator
divides `M_U product_i D_i`. Its BIT length is at most
`log M_U+sum_i log D_i`; numerators pay actual A_i heights and log n.
Finite sums, minima, root comparisons with b and predecessor witnesses
thus have polynomial height. The numerical value of this common
denominator is NEVER a counter range, iteration bound or mesh multiplier.
Objective guesses, norms, inverse entries, tau_U and all final lower/upper
values have the polynomial-height bounds already proved in TR3–TR4 and
Section 8, with actual d_i/b bits included. Maximizing lowers does not
sum independent probe denominators. Unique-support QP/KKT/Farkas has its
separate ordinary polynomial-in-I_U height and production bound.

For a fixed probe there are at most `N' A_Umenu^p(Cmax+1)` resource
entries. Forget transitions and join cost convolutions, original factor
evaluation/ceilings, resource arithmetic and deterministic recovery fit
the same conservative count as TR15 with S replaced by Cmax. There is
ONE ordinary-menu case per probe. For an absolute fixed polynomial P,
production, output and full replay have a safe bound

```
[1+J_U(p+1)(n+|E|+N'+1)
          (M_U+2)^(p+1)(Cmax+1)^2]
              P(I_U+log(M_U+1)).                       (TR-U9)
```

This includes polynomial inverse/input/decomposition preprocessing and
at most J_U exact original QP/multiplier-LP calls. Table/certificate size
is bounded by its explicit construction. TR4's
`kappa<=n kappa_2(K)`, Delta<=n-1 and the evaluated-height guess bound
give the claimed FPTAS for fixed p and bounded ACTUAL condition. No
polynomial logarithmic-condition, condition-free, strong-polynomial or
free nonlinear-oracle conclusion follows.

The checker verifies the original signs/domains, d_i>0, weighted resource
row and every actual output; graph/nice decompositions; inverse identity
and row norms; initialization, positive LB, doubling schedule, tau_U/M_U;
each filter/component case; weighted support comparison/QP/KKT/Farkas;
every menu and factor ceiling against the ORIGINAL nonnegative cost;
all capped table transitions, infinity tags and exact minimum resources;
every root feasibility comparison and least index; actual witness
objective, all beta_U rules, global aggregation and the final TR2 ratio.
Replay scans all alternatives at each recurrence, with the TR-U9 bound.
The analytic same-support/filter lemmas prove coverage of all original
points; no real conditional-value profile or trusted approximate DP is
assumed. These proofs still require the two later full reviews.

### 11.7. Equality limitation and source/evidence scope

Do not replace TR-U1 by equality. Minimum resource at a rounded-cost
state can discard the resource sum needed for an exact balance. The
two-item example `G=x_1^2+x_2^2+z_1+z_2`, `d=(1,2)`, `b=2`, with
native off0/on[1,2], has exact-balance optimum `(0,1)` of value two.
At integer mesh/cost scale one, `(1,0)` has the same cost but smaller
resource and would replace it; equality on those compressed records
instead gives `(2,0)` of cost five. Both-on is equality-infeasible and
the singleton equalities fix their amplitudes, so this reference covers
the full continuous native problem. It excludes this dominance rule,
not all possible weighted-equality algorithms. The unit-equality phase
proof in Sections 5–6 remains separate and unchanged.

The [weighted-source audit](../checks/weighted_resource_prior/scout.md)
credits exact-capacity cost/Pareto scaling and one-exact dominance, not
merely approximate-row schemes. The proposed increment is the cost-filtered
native continuous production and its paid original-relative/feasible
replay interface. The [amendment evidence](../checks/tracking_resource_weighted_amendment/README.md)
preserves immutable weighted-DP and two-row diagnostics with their actual
receipts, plus the distinct new weighted-support QP/KKT/Farkas check.
Historical programs were not rerun against this proposal. Finite checks
are not a universal proof or either independent review vote.

### 11.8. Two weighted upper rows already obstruct an FPTAS (TR-B)

**Corollary TR-B (candidate scope boundary).** A deterministic exactly
original-feasible relative minimization FPTAS for TWO strictly positive rational
weighted upper rows would imply P=NP, even with K=I, objective bag
cardinality one and all tracking targets/scales fixed at one and fees
fixed at 1/2. This is a native realization of classical multidimensional
packing arithmetic, not a new general hardness principle.

Use ordinary SUBSET SUM on m>=1 positive integers v_1,...,v_m and positive
target B. The source NP-completeness for these exact signs is explicitly
stated in [Levi–Perakis–Romero](../../literature/papers/levi2014-a-continuous-knapsack-problem-with/original.pdf),
Proposition 1, physical p.2/printed p.368, citing Karp. Its own convex-
utility maximization construction is not imported. Cases B>sum_i v_i
are answered directly; target zero, if allowed, is direct as well.
Thus assume `1<=B<=sum_i v_i`. Set N=2m, k=m, append m distinct
zero entries `v_(m+i)=0`, and let `C=max_(i<=m)v_i>=1`.
There is an original subset summing to B iff exactly k indexed padded
entries sum to B: fill any successful subset with distinct zero entries;
conversely delete the selected zeros. This exact-cardinality padding is
already used in the [older diagonal resource scout](../checks/diagonal_resource_frontier/scout.md)
and is credited rather than claimed new.

Use ORIGINAL off0/on[1,2] domains and the unshifted objective/rows

```
G(x,z)=sum_(i=1)^N (x_i-1)^2+(1/2)sum_i z_i,
d1_i=1+v_i,       b1=k+B,
d2_i=1+C-v_i,     b2=k(1+C)-B,
sum_i d1_i x_i<=b1,   sum_i d2_i x_i<=b2.              (TR-B1)
```

Every coefficient is an integer in [1,C+1]. Both capacities are positive,
since `B<=sum_(i<=m)v_i<=kC` gives b2>=k, and b1>=k.
All-off is original-feasible of value N for EVERY source instance.
Every functional term is nonnegative and every fee is strictly positive;
off coordinates retain tracking loss one. K=I has physical Hessian 2I
and actual condition one. There are no objective edges; singleton bags
give objective maximum cardinality one. Both physical rows have full
support, so this is not bounded full-constraint-primal width.

For EVERY native point with support S of size s,

```
G=N-s/2+sum_(i in S)(x_i-1)^2>=N-s/2.                 (TR-B2)
```

Lowering on outputs to one preserves both positive upper rows and weakly
reduces G, strictly if an on output changed. A fixed support is feasible
iff its incidence dispatch is. Adding the two ORIGINAL physical rows
gives `(C+2)sum_i x_i<=k(C+2)`, hence `s<=sum_i x_i<=k`.
If s=k, every on output equals one. The separate rows now say
`sum_(i in S)v_i<=B` and `sum_(i in S)v_i>=B`. Thus a k-support exists
iff the original SUBSET SUM answer is YES. With theta=N-k/2=3N/4,

```
YES: OPT=theta,       NO: every feasible point costs>=theta+1/2. (TR-B3)
```

These are all-original-point bounds, including arbitrary real dispatch;
an optimal rational incidence witness exists. Set epsilon=1/(4N).
An exactly feasible `(1+epsilon)` minimization output in a YES instance
would have value at most `theta+3/16<theta+1/2`; no NO output can do so.
Exact rational evaluation decides the source instance in polynomial time
if an FPTAS exists, since `1/epsilon=4N`. The stronger lower/upper ratio
TR2 also meets this feasible approximation convention. No original cost
constant was subtracted; OPT lies between 3N/4 and N.

Construction writes 2m unary records and two length-2m integer rows.
Weight bits are `O(log(C+2))`; capacity bits are
`O(log(m+2)+log(C+2))`; objective coefficients are fixed rationals of
denominator at most two. Full construction/input/output size is polynomial
in the original binary encoding. All-off and YES incidence witnesses
have O(N) native bits. Numerically large capacities are charged by their
binary lengths; a capacity-indexed pseudopolynomial DP is not excluded.

This proves no strong-NP, W[1]/ETH, fixed-k, PTAS-impossibility, native-speed
or solver lower bound. Two UNIT upper rows, or proportional positive rows,
collapse to one and are not this construction. A positive source entry
and a padded zero give coefficient-column determinant `v_i(C+2)>0`, so
the displayed complementary rows are genuinely nonproportional. TR-B
does not contradict the one-row theorem or approximate-row/full-width
frameworks. Its complete padding, arithmetic, all-point gap, bit and
relative-ratio proof, together with all TR-U claims and affected scope
paragraphs, must be covered by BOTH later nonauthor full reviewers before
any adoption. No scout or root/author check supplies acceptance.
