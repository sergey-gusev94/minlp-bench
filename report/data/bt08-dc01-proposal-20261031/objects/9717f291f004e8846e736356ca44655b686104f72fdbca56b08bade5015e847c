# Stop directional OBBT when its remaining accuracy has no required use

Date: 2026-10-26. Status: revised package through two fresh independent
mathematical reviews; scoped coverage is in `../../reviews/ACCEPTED.md`.
Work is confined to this
directory. Only local repository sources were consulted. No solver integration,
network access, project-wide verification, or CI inspection was performed.
Local comparison does not establish publication priority.

The strongest candidate is a certificate for the **objective bound lost by
ending one frozen OBBT round early**. It uses directional primal/dual brackets
and a point feasible in the relaxation rebuilt on an optimistic box. A verified
interior anchor gives a computable version with endpoint weights, without
assuming a support-map contraction, covering optimal bases, or knowing optimal
multipliers. Those weights permit a conditional work comparison with fixed
precision. A separate result resolves exact integer-rounded directional bounds,
including integer-boundary optima, without requiring a matching primal/dual
optimum.

## Result status

| ID | Statement | Status and contribution boundary |
| --- | --- | --- |
| P1 | An optimistic rebuilt feasible point and an outer lower certificate bound the downstream loss of stopping a frozen round. | Proved here; candidate OBBT stopping contract. Primal/dual brackets, monotonicity, and weak duality are inherited tools. |
| P2 | Segment repair and a uniformly strict anchor yield computable endpoint weights for downstream value loss, including changing McCormick coefficients. | Proved here under checkable anchor, derivative, and nesting premises. The interpolation argument is classical; the candidate is its finite OBBT precision certificate. |
| P3 | Weighted dyadic precision allocation costs at most one extra refinement block per active direction beyond the continuous optimum. | Proved here under an explicit geometric-gap/work contract. Convex resource allocation is classical; no claim of a new general allocation theorem. |
| P4 | Integer-rounded supports can be certified from positive-width brackets; a determinant bound resolves exact integer boundaries in finite precision. | Proved here for rational compact LPs. Cramer's rule, rational separation, and safe integer rounding are classical. The candidate is the output-specific OBBT stopping rule and its boundary/work analysis. |
| N1 | Fixed relative gap, arbitrary absolute accuracy, and current outer multipliers cannot alone bound downstream loss. | Exact counterexamples below. |
| N2 | Small endpoint errors cannot guarantee identical integer inference, future iterated-OBBT behavior, or search time. | Exact examples and scope restrictions below. |

These are modest candidate combinations, not an established publication claim.
They are stronger than “a safe dual bound permits interruption”: they certify
what specified outputs would be lost by interrupting. Independent proof and
prior-art limits remain explicit; the parent has reconciled both fresh r2
mathematical reviews. Practical advantage and publication novelty are open.

## Closest local sources and differences

The following files were read before formulating contribution claims. Locators
are repository-relative and identify named results rather than mutable line
numbers.

| Source locator | Existing result | Boundary for this note |
| --- | --- | --- |
| `paper-adaptive-obbt/sections/algorithms.tex`, “Exact endpoint certificates”, Lemma `lem:lp-certificate`; “Certified closure”, Theorem `thm:closure` | A round commits only after exact primal/dual endpoint agreement; failures are inconclusive. Its square fixture shows rapid denominator growth. | P1 and P4 certify selected consequences with positive directional gaps. They do not reproduce the exact Jacobi trajectory. |
| `paper-adaptive-obbt/appendices/numerical-validation.tex`, `prop:row-correction`, `prop:dual-residual` | Outward row construction and safe bounds from arbitrary approximate multipliers and a bounded variable domain. | These can supply the upper directional certificates and downstream lower bound. Safe residual correction is not new here. |
| `paper-adaptive-obbt/sections/certificates.tex`, `prop:current-round`, `thm:protected`; `research-20261003-adaptive-obbt/theory/remaining-benefit.md`, R2–R4, R6 | Current-round primal filtering; witnesses feasible after rebuilding on their hull protect a box for every future exact round; exact rational driver. | P1 needs one rebuilt feasible point with a suitable objective, not face coverage or a protected/fixed box. Its conclusion concerns one downstream relaxation, not all future tightening. |
| `paper-adaptive-obbt/sections/residual.tex`, `thm:residual`; `research-20261003-adaptive-obbt/theory/remaining-benefit.md`, R5 | A verified uniform comparison matrix bounds the exact residual tail; inaccurate observed displacement is not an exact residual. | P1–P4 use no tail extrapolation. They do not certify the exact limit box. |
| `paper-adaptive-obbt/sections/constraints.tex`, `prop:bracket-con`, `prop:corrected-dual-con`, `thm:cover-con`, `thm:repair-con`; `appendices/parametric-proofs.tex` | Directional brackets; corrected stored duals after coefficient changes; full region covers give uniform support sensitivity; original-feasible repair and growth give width contraction. | P2 repairs an outer **LP point into an optimistic rebuilt LP**, to bound objective loss. It needs no original-feasible repair, growth at an unknown minimizer, or optimal-basis cover. Its interior condition can fail. |
| `research-20261003-adaptive-obbt/theory/constrained-obbt.md`, C1–C5 and §9; `theory/effort-allocation.md`, ledger and independent-baseline sections; `CLOSEOUT.md` | Dual/primal authority distinction; conditional sensitivity/repair; explicit cost ledger; fewer LPs did not establish speedup in the tested cohort. | P3 compares charged precision work in the same fixed collection of directional tasks. It gives no search-runtime comparison. |
| `research-20260922/iterated-obbt/theory.md`, §1, Corollary 9, Lemma 10; `proofs-12-11.md`, composite proof and numerical limits | Exact rebuilt-map contraction, root-gap consequences under local structure, and near-optimal-set limitations. | P1 controls loss relative to **one exact next round**, without local growth or convergence. No limit-gap result is claimed. The later paper's history cautions supersede the older heuristic ratio paragraph. |
| `research-20261008-discopt/inexact-node-lp-convergence-candidate.md`, §§4–7; `inexact-node-lp-theory.tex`; `inexact-node-lp-convergence-independent-review.md` | Coefficient-weighted McCormick defect scales; node-LP interruption tied to original defects and spatial refinement; explicit integrality and terminal-floor caveats. | Merely choosing accuracy proportional to quadratic width is already developed. Here the uncertainty is in *directional OBBT endpoints*, and the target is an actual rebuilt relaxation value or an exact rounded bound. |
| `research-20261026-decomposition/directions/inexact-oracles.md`, §§2–3 | Selective positive-gap recourse refinement and gap-dependent work on a finite master. | P3 is not another min-marginal-gap theorem. Its weights arise from uncertainty in rebuilt OBBT boxes and its comparison is to fixed directional precision. |
| `paper-adaptive-obbt/evidence/literature-audit.md`, “Contribution boundary”, source dispositions, cautions; `research-20261003-adaptive-obbt/literature/source-ledger.md`, BBM2003 and computation-selection entries | Credits repeated reduction, filtering, Lagrangian reuse, exact LPs, safe bounds, and classical sensitivity/error-bound tools; records full-text gaps. | The broad ingredients below cannot be claimed as new. No outside search or priority clearance was conducted. |
| `literature/papers/gleixner2017-three-enhancements-for-optimization-based/fulltext.md`, Remark 1, §2, §3 | OBBT may use partially solved subproblems; primal filtering, dual variable bounds and ordering/warm starts. | Neither safe interruption nor useful partial solves are new. The target here is a certified downstream-loss threshold. |
| `literature/papers/applegate2007-exact-solutions-to-linear-programming/fulltext.md`, §2 Algorithm 1; `literature/papers/neumaier2004-safe-bounds-in-linear-and/fulltext.md`, safe preprocessing/postprocessing discussion | Adaptive arithmetic precision for exact LPs, and rigorous LP/MILP bound verification. | P4 is output-specific rational exclusion, not a new exact-LP method or rounding principle. |
| `notes/diagonal-psd-quadratic-precision-novelty.md`, “The trace allocation is classical optimization”; `notes/quadratic-weighted-precision-algorithm-novelty.md`, assessment | Logarithmic resource allocation and anisotropic precision selection are established tools. | P3's optimizer is explicitly classical. Its role here is a finite work bound for the OBBT output certificate, not a new allocation method. |
| `results/cluster-free-branch-and-bound-constrained-minima.md`, §3b Theorem 3 and the affine-equation example | Width-tight domain reduction yields a cluster-free reduced-space bound under the stated local assumptions; exact OBBT recovers ranges in the affine example. | Adding directional errors of order the branched width to that theorem would be a direct inherited corollary, not the new direction pursued here. P1 uses an actual objective-loss certificate and does not assert cluster freedom. |
| `results/fbbt-monotone-system-hardness.md`, main theorem and §3; `results/spatial-bb-exponential-lower-bound.md`, remark 2; `results/spatial-bb-sdp-rlt-exponential-lower-bound.md`, “What this does and does not cover” | Approximation of ultimate bilinear FBBT limits is PosSLP-hard in the stated class; spatial cover lower bounds explicitly account for tightening and discarded slabs. | None of P1–P4 computes an ultimate propagation limit or evades the stated search lower bounds. They concern finite LP output accuracy. |

## 1. A frozen round and its two boxes

Fix a rational, nonempty compact lifted LP relaxation `R0` at the current box
and cutoff. Original variables are `x in R^n`; lifts are included in `z`.
For each signed coordinate direction let

```text
c_i = -e_i                 (i=1,...,n),
c_(n+i) = e_i              (i=1,...,n),
h_j = max { c_j^T z : z in R0 }.
```

Use the consistent endpoint convention `p=(-ell,u)` throughout this note;
`B(p)=product_i [-p_i,p_(n+i)]`. A box exists when each lower
endpoint is at most its upper endpoint. The exact next Jacobi box is `B(h)`.
Suppose certified brackets, including old-box clipping, give

```text
a_j <= h_j <= b_j <= p_j,      d_j := b_j-a_j >= 0.           (1)
```

A feasible directional point provides `a_j`; a valid dual upper certificate
provides `b_j`. Exact directional optimality is unnecessary. Taking coordinate
extrema over the union of retained feasible points improves all `a_j` and
makes `B(a)` their nonempty box hull. Without this pooling, independently
chosen primal values can produce an empty `B(a)`; test that explicitly.

Assume a specified downstream rebuilt relaxation family `R(q)` on the same
lifts with fixed affine objective `c^T z+c0` and the same cutoff/model identity.
Every downstream set used here is compact, possibly empty, for example a
closed subset of a fixed finite box of original and lifted variables.
For the claims that use nesting, require **lifted nesting**:

```text
q <= r  ==>  R(q) subset R(r),                         (2)
```

for the nonempty boxes in the comparison range. This must hold for the
actual family used; projection nesting alone does not imply same-lift
feasibility. Direct one-layer McCormick polytopes with consistent lift bounds,
fixed rows, and retained valid cuts satisfy it. Arbitrarily dropping useful
cuts, changing lifts, or changing coefficient guards need separate treatment.
Write `v(q)=min_{z in R(q)} (c^T z+c0)` when the set is nonempty compact.
Then

```text
B(a) subset B(h) subset B(b),
v(b) <= v(h) <= v(a)                                  (3)
```

when all three sets are nonempty. `B(a)` is an optimistic diagnostic domain;
it is generally unsafe to install as the node box. `B(b)` is the valid
inexact OBBT output: every original point covered by `R0` survives it.

## 2. P1: certify the actual downstream objective loss

**Proposition P1 (optimistic rebuilt witness).** In (1)–(2), suppose
`L <= v(b)` is a certified downstream lower bound and a supplied `z+` satisfies

```text
z+ in R(a),         c^T z+ + c0 <= V.                  (4)
```

Then the sets defining `v(h)` and `v(b)` are nonempty and

```text
0 <= v(h)-v(b) <= v(h)-L <= V-L.                       (5)
```

Consequently `V-L <= epsilon` authorizes ending the directional solves and
using `B(b)` and `L`: compared with rebuilding after an exact frozen round,
the reported objective floor loses at most `epsilon`. If `V=L`, the reported
floor equals the exact-round downstream optimum even with positive `d_j`.

*Proof.* By (2), the witness in (4) belongs to `R(h)` and `R(b)`. Nesting and
minimization give `L<=v(b)<=v(h)<=c^Tz++c0<=V`. Subtract. Compactness gives
attainment where used. The original cutoff points survive `B(b)` by (1), so
the output box remains valid. No claim makes `B(a)` valid for those points. ∎

This also charges any unfinished solve of the downstream outer relaxation:
`v(h)-L` includes its certification error. It does not require a separate
accurate solve of `R(a)`: any point passing (4) suffices. It may be obtained
from a cached downstream point, a convex combination, or a small feasibility
proposal, with full row revalidation. The witness is not an original feasible
incumbent and `V` is not a valid original upper bound in general.

P1 differs from protected boxes: one witness and its objective can settle this
value question while the box still contracts in later rounds. It differs from
ordinary directional filtering: rebuilt rows, not just `R0`, are checked.

### A realized zero-loss example with unfinished directions

On `x in [0,2]`, lift `y=x^2` by endpoint tangents and the secant, and impose
`y<=1`. Thus `R0` has `y>=0`, `y>=4x-4`, `y<=2x`, `y<=1`. Its exact upper
support is `h=5/4`, attained at `(5/4,1)`; the lower support is zero. Suppose
only `a=1 <= h <= b=3/2` has been certified for that upper direction. Rebuild
on `[0,q]` with objective `min y`, retaining `y<=1`. For every `q>=0`, `(0,0)`
is feasible and `y>=0`, so `v(q)=0`. P1 has `V=L=0` while `d=1/2`.
An exact frozen directional solve would bring no downstream value gain.
At `[0,5/4]`, however, the next upper support is `41/40<5/4`; this is not a
fixed-box or all-future stopping certificate. This is the existing square
family used as a new consequence example, not a new square-map theorem.

## 3. P2: a computable repair certificate without optimal-basis sensitivity

P1's main obstruction is finding a useful rebuilt feasible point. The following
sufficient condition is deliberately elementary and fully checkable.

Write the downstream family as

```text
R(q) = {z in Z : Ez=e, f_j(q,z):=A_j(q)z-r_j(q) <= 0 for all j},
```

where `Z` is a fixed compact polytope, and the objective is fixed. Include
varying variable bounds among the `f_j`; common bounds/equalities can live in
`Z,Ez=e`. All candidates below must belong to `Z` and satisfy the equalities
exactly. Each `f_j` is affine in `z`.

**Proposition P2a (one-segment repair).** Let `y in R(b)`, and suppose
`z0 in R(a)` has certified slacks

```text
f_j(a,z0) <= -sigma_j,       sigma_j >= 0.
```

Put `r_j^+ = max(0,f_j(a,y))`. For violated rows require `sigma_j>0`; set

```text
t = max_j t_j,
t_j = 0                         if r_j^+=0,
t_j = r_j^+/(r_j^+ + sigma_j)   otherwise.             (6)
```

Then `z+=(1-t)y+t z0` belongs to `R(a)`, and

```text
v(h)-L <= c^T y+c0-L + t (c^T z0-c^T y).              (7)
```

A nonpositive right side proves equality at zero by P1. Zero-slack unviolated
rows need no strictness. One may always use `t=1` when a violating row has
zero certified slack, but that gives only the anchor's own objective bound.

*Proof.* Common convex constraints and equalities survive interpolation. For
a violated row, affinity gives
`f_j(a,z+) <= (1-t)r_j^+ - t sigma_j <=0` by (6). For an unviolated row both
endpoints satisfy it. The affine objective at `z+` gives (7) through P1. ∎

The following uniform version yields weights before solving directional
subproblems to final accuracy. Let a compact rectangle `Q=[a0,b0]` of signed
endpoints consist of valid boxes. Supply a **common strict anchor** and bounds

```text
z0 in Z,  Ez0=e,
f_j(q,z0) <= -sigma_j < 0        for every q in Q,             (8)
|f_j(q,z)-f_j(r,z)| <= sum_s Gamma_(j,s) |q_s-r_s|
       for every q,r in Q and z in Z with Ez=e,                (9)
C >= max(0, c^T z0 - min_{z in Z,Ez=e} c^T z),                 (10)
Gamma_(j,s) >= 0,   C >= 0.
```

A larger enclosing box for `Z` makes (9)–(10) easier to check. The anchor
must still satisfy its actual constraints. No original minimizer, optimal
basis, or optimal dual multiplier occurs in these premises.

**Proposition P2b (weighted value loss).** For (1) with `a,b in Q`, define

```text
s_s := C max_j Gamma_(j,s)/sigma_j.                    (11)
```

Then

```text
0 <= v(h)-v(b) <= sum_s s_s d_s.                       (12)
```

If `y in R(b)` and `L<=v(b)` additionally satisfy
`c^T y+c0-L <= delta0`, then

```text
0 <= v(h)-L <= delta0 + sum_s s_s d_s.                (13)
```

*Proof.* For `y in R(b)`, (9) gives
`max(0,f_j(a,y)) <= sum_s Gamma_(j,s)d_s =: D_j`.
P2a and (8) repair this point with

```text
t <= max_j D_j/(D_j+sigma_j)
  <= max_j D_j/sigma_j
  <= sum_s [max_j Gamma_(j,s)/sigma_j] d_s.
```

The objective increase along that segment is at most `C t`, by (10).
For (12), choose an attained minimizer of `R(b)` in this argument; no algorithm
has to know it. P1 gives `v(h)<=v(b)+C t`. For (13), use the supplied `y` and
add its certified objective gap. The actual residual formula (6) can be much
sharper than the uniform weights. ∎

### Verifying the premises and counting the work

For direct bilinear McCormick rows, `f_j(q,z)` is multi-affine in two endpoint
parameters and affine in `z`. At a fixed anchor, its maximum on an endpoint
rectangle is attained at one of four corners: fix one parameter, take its
endpoint maximizer, and repeat for the other. Therefore (8) costs at most
four row evaluations per bilinear row. A box row costs one. For a square
endpoint tangent, the same endpoint appears twice: that row is quadratic
in one parameter. Check its derivative-zero point when it lies in the
interval, as well as the two endpoints. The square secant instead depends
multi-affinely on the independently varying lower and upper endpoints;
check all four endpoint-rectangle corners. Testing only corresponding
endpoint pairs is insufficient for the secant.

For (9), bound absolute endpoint partial derivatives over `Q` and a fixed box
enclosing `Z`. Derivatives of bilinear McCormick rows are affine in the other
endpoint and an original coordinate, so their absolute maxima occur at the
corresponding rectangle corners. Square-tangent derivatives are affine too.
Integrating along the segment from `r` to `q` gives (9). Fixed rows have zero
weights. Affine box rows have derivative magnitude one. Objective offsets
cancel in (10); minimizing an affine form over an enclosing variable box gives
a valid cheap lower bound for its minimum over `Z,Ez=e`.

With a fixed number of endpoints per row these checks take
`O(nnz(A)+number of rows+number of variables)` arithmetic operations, plus the
input certificates and common-bound checks. Store `Gamma` sparsely. Generic
high-arity multilinear rows can need exponentially many corners; this linear
count is expressly for direct bilinear/square templates. Factor graphs with
moving propagated lift bounds need those bounds included as parameters with
verified derivatives, or a separately justified fixed enclosure.

All comparisons may use exact rationals or outward enclosures. If input and
certificate rationals have at most `P` bits, the number of operations above
is not a constant-bit runtime bound: dot products can grow to polynomially
many bits in the row lengths and `P`. Standard integer arithmetic implements
these finite rational checks in polynomial bit work in their explicit input
size. This does not bound how hard it is to *find* the anchor or useful weights.

For retained one-layer McCormick envelopes, lifted nesting in (2) follows
from nested rectangles: the convex envelope on the larger rectangle is below
that on the smaller rectangle, and the concave envelope is above it. Bounding
`y` by these envelopes on the smaller box therefore enforces every old row.
The square two-endpoint tangent construction also nests: on `[ell',u']`,
`2 ell' x-ell'^2 >= 2 ell x-ell^2` for `ell'>=ell`, since their difference is
`(ell'-ell)(2x-ell'-ell)>=0`; the upper-endpoint tangent has the symmetric
property. Secants descend because their gap is `(x-ell)(u-x)`, which decreases
when both ends move inward. Fixed rows and consistent lift bounds preserve
inclusion. This verification does not extend to arbitrary regenerated cuts.

The strict anchor condition is useful on a stable, nondegenerate domain;
it can be checked automatically from a proposal. It fails on many cutoff
boundaries, graph equalities, fixed variables, or incompatible optimistic
hulls. Common exact equalities can be treated separately, but a numerical
near-equality is not an equality certificate. On failure, P1 or P2a may still
work; otherwise the conclusion is **unresolved**, not a larger guessed weight.

## 4. P3: allocate positive directional gaps to the required value accuracy

Suppose (12), or another independently verified bound, supplies fixed weights
`s_j>=0` on the entire bracket range. Choose a directional loss budget
`epsilon>0`; reserve a separate downstream gap `delta0` if reporting `L` via
(13). Let `g_j` be the initial bracket widths. A fixed-precision rule asks
every direction for width at most the same `eta`, typically
`eta=epsilon/sum_j s_j`. It spends precision even on directions whose initial
uncertainty already has negligible downstream effect.

Here is an explicit, restricted refinement-cost contract. At level `k`, a
certified engine can return a bracket of width at most `g_j 2^(-k)`. Advancing
one level costs `kappa_j>0` charged work units, including certificate generation,
row scans, failed proposals, and verification. Work is incremental; a restart
that repeats the old work does not satisfy this contract unless charged in
`kappa_j`. Use it on a specified finite precision range `0<=k<=P_j`, with
`kappa_j` fixed for that range. A geometrically convergent primal/dual routine
with verified convergence and bounded per-block cost can instantiate this
contract. Neither a generic simplex method nor a small KKT residual supplies
it automatically. For arbitrary-precision certificates, the cost of operations
at the largest allowed bit length must be included. A finite cap can make the
contract valid but conservative. This note constructs no such solver engine.

Write `r_j=s_j g_j`. Discard directions with `r_j=0` from precision allocation;
they may retain their valid initial outer bounds. If `sum r_j<=epsilon`, stop.
Otherwise let `lambda>0` solve

```text
sum_j min(r_j, lambda kappa_j) = epsilon.              (14)
```

The convex allocation theorem below permits real data with the stated
signs. For the exact rational algorithm and bit-cost claims, require
supplied rational `s_j`, `g_j`, `kappa_j` and `epsilon`; then every `r_j`
and breakpoint ratio is rational. These numerical representations are
additional inputs to that algorithm, not a consequence of positivity.

The left side is continuous and strictly increasing before it reaches
`sum r_j`, so there is a unique such `lambda`. Its breakpoints are the
computable rational ratios `r_j/kappa_j`. Define

```text
y_j = min(r_j, lambda kappa_j),
k_j* = log2(r_j/y_j),
K_j = ceil(k_j*).                                     (15)
```

**Proposition P3 (within one block of continuous allocation).** Assume every
`K_j<=P_j`. Request width at most `g_j2^(-K_j)` for each positive `r_j`. The
resulting downstream value loss is at most `epsilon`. Let `W_int` be the
minimum charged work among integer level vectors `0<=k_j<=P_j` whose
weighted worst-case gaps sum to at most `epsilon`, and put
`A={j:k_j*>0}`. The proposed work `W_alg` satisfies

```text
W_int <= W_alg < W_int + sum_{j in A} kappa_j,          (16)
```

with `<=` replacing the strict inequality when `A` is empty. There is no
optimization-oracle call in the allocation calculation.

*Proof.* First relax the levels to real `k_j>=0`. Substitute
`y_j=r_j2^(-k_j)`, so `0<y_j<=r_j`, and minimize
`sum kappa_j log2(r_j/y_j)` subject to `sum y_j<=epsilon`.
The objective decreases in each `y_j`, hence the budget is tight. It is
strictly convex in positive `y_j`. For a free coordinate, its derivative is
`-kappa_j/(y_j ln 2)`; equality of the budget multiplier gives
`y_j=lambda kappa_j`. Upper-capped coordinates have `y_j=r_j` and satisfy
the complementary inequality precisely when `r_j<=lambda kappa_j`.
These conditions and (14) prove global optimality by convexity, including
capped coordinates. Call this minimum `W_cont<=W_int`.

Rounding each level upward only decreases its gap contribution, so the
integer vector is feasible. For `j in A`, `K_j<k_j*+1`; for every other
coordinate `K_j=k_j*=0`. Therefore
`W_alg < W_cont+sum_A kappa_j <= W_int+sum_A kappa_j`.
Its feasibility gives the lower bound in (16). Apply (12). ∎

The formula is classical capped convex resource allocation. The useful OBBT
connection is the *certified downstream weights*, and the additive rounding
bound makes the precision policy concrete. If only upper bounds on per-block
work are known, (16) compares reserved work budgets, not actual runtimes or
actual-work optima. With variable certified per-block costs, optimize the
appropriate cumulative cost functions instead; (16) cannot be reused unchanged.

No floating logarithm is needed in implementation: after finding the active
set in (14), `lambda` is rational, and `K_j` is the smallest integer with
`r_j <= 2^K_j y_j`. For the reduced positive ratio `N/D=r_j/y_j>=1`,
start with `K=max(0,bitlength(N)-bitlength(D))` and increase K by one
exactly when `N>D*2^K`. This gives the smallest K with one shifted integer
comparison after reading the bit lengths. Repeated doubling is also valid
but uses extra comparisons proportional to K and must be charged separately.
Sorting costs `O(n log n)` comparisons; the remaining allocation costs
`O(n)` rational arithmetic operations plus shifts of the requested lengths.
If some `K_j>P_j`, the claimed finite-range work guarantee is unavailable.

### A strict improvement over uniform precision, with the cost premise exposed

Take `N>=2`, `g_j=kappa_j=1`, loss budget `epsilon=2^(-K)` with `K>=2`, and

```text
s_1=1,       s_j=epsilon/[4(N-1)]   for j=2,...,N.
```

Uniform `eta=epsilon/(sum s)` requires `K+1` refinement levels for *every*
direction: `2^(-K-1)<eta<2^(-K)`. Its cost is `N(K+1)` blocks. Refining only
direction 1 to level `K+1` leaves total weighted uncertainty
`epsilon/2+epsilon/4=3epsilon/4`, so costs just `K+1` blocks. In fact P3's
continuous solution caps every low-weight direction at its initial gap
(their total contribution is `epsilon/4`) and rounds the first direction to
`K+1`, giving the same policy. The ratio in this contracted work model is
exactly `N`. This is a strict theorem about this refinement engine and
certificate target; it is not a lower bound for all methods of solving those
LPs. Extra discovery/checking work must still be paid.

The weights need not describe an artificial endpoint-value function. For a
concrete one-layer McCormick geometry, take independent blocks with initial
`x_j in [0,2]`, lift `y_j=x_j^2`, impose `y_j<=1`, and use objective
`sum_j (y_j-alpha_j x_j)` with `0<alpha_j<2`. A sufficiently high objective
cutoff is redundant. Each exact frozen upper support is `5/4`, as in §2.
For rebuilt upper endpoints `q_j in [1,2]` and exact lower endpoints zero,

```text
v(q) = -sum_j alpha_j q_j/2.                           (17)
```

Indeed the minimal admissible `y_j` is
`max(0,2q_j x_j-q_j^2)`. Before `x_j=q_j/2`, the objective decreases with
slope `-alpha_j`; afterwards its slope is `2q_j-alpha_j>0`. The point
`(q_j/2,0)` obeys the secant and `y_j<=1`, so attains the minimum. Thus the
value-loss weights are exactly `alpha_j/2` and can differ arbitrarily.
A common positive rescaling realizes any desired ratio of the positive
weights in the preceding comparison. Equation (17) itself already computes
these particular supports/values cheaply: this is evidence of realizable
geometry, **not an LP-runtime experiment or a hard-instance construction**.

The total enhancement ledger is

```text
anchor/weight discovery + initialization + allocated refinement work
+ every stopping check + downstream primal/dual work + final validation.
```

P3 controls only its refinement term. Given known bounds on the other added
costs, the model's net work saving follows only when saved refinement work
exceeds them. Measured certificates and engine costs are needed to establish
that inequality in an implementation. Search can change after applying the
bounds, so even a net enhancement saving does not prove total solver speedup.

## 5. P4: stop when the best integer-rounded directional inference is settled

For an integer variable, every signed direction `c_j^Tz` is integer on original
feasible points. The exact coordinate-wise upper inference from the frozen LP
is `c_j^Tz<=floor(h_j)`. This is rounding the LP support, not computing the
mixed-integer support. For lower directions it means `x_i>=-floor(h_i)`.

A generic positive-width bracket already settles that inference when
`floor(a_j)=floor(b_j)`: no further accuracy can improve this one rounded
bound in this frozen round. This is elementary and useful. It may never
terminate at `h_j` equal to an integer if brackets approach that integer from
both sides. Rational separation supplies a finite certificate for that case.

**Lemma P4a (computable support denominator bound).** Suppose `R0` is a
nonempty bounded rational polyhedron in `d>=1` lifted variables, including
all finite bounds. Clear denominators separately in each constraint row,
including its right-hand side and equality rows represented by two
inequalities. Let the resulting integer coefficient matrix have entries
of magnitude at most `H>=1`. Then each signed coordinate support is rational
with reduced denominator at most

```text
D = d! H^d.                                           (18)
```

A smaller verified bound on absolute nonzero basis determinants also suffices.

*Proof.* A coordinate objective attains an optimum at a vertex of a nonempty
compact polyhedron. At a vertex, active row normals span `R^d`; otherwise
a nonzero vector orthogonal to every active normal could be followed a small
distance in both signs without violating inactive rows, contradicting
extremality. Select `d` independent active rows `I`. Cramer's rule writes each
coordinate as an integer divided by the nonzero integer `det A_I`.
Leibniz's formula bounds its magnitude by `d!H^d`; reducing the fraction
cannot increase its denominator. Negating a coordinate leaves that bound
unchanged. Lower-dimensional compact polyhedra are covered by the same
active-rank argument. ∎

**Proposition P4b (positive-gap exact rounded inference).** Suppose
`a<=h<=b` and `h` has reduced denominator at most `D>=1`. Put `k=floor(b)`.
Each of the following certifies `floor(h)=k`:

```text
(i)  floor(a)=floor(b),
(ii) a > k - 1/D.                                     (19)
```

Moreover every bracket with `b-a<1/D` satisfies at least one test. The
strict comparison in (ii) is necessary.

*Proof.* Test (i) follows from monotonicity of the floor function. For (ii),
`h<=b<k+1`. If `h<k`, rational separation gives
`k-h >=1/D`: write `h=p/q` with `q<=D` and note that the positive integer
`kq-p` is at least one. This would imply `h<=k-1/D<a`, a contradiction.
Thus `k<=h<k+1`.

If `floor(a)=floor(b)`, test (i) holds. Otherwise set `k=floor(b)`. Since
`b-a<1/D<=1`, the interval crosses at most one integer and `a<k<=b`.
Then `a>b-1/D>=k-1/D`, giving test (ii). At equality
`a=k-1/D`, both `h=a` (for integer `D`) and `h=k` can be consistent with
the bracket `[k-1/D,k]`, and their floors differ. ∎

The test certifies the *best rounded inference from the exact frozen LP*,
not just a safe weaker inference. Safe `floor(b)` could have been applied at
any earlier time. If the resulting rounded interval is empty, it certifies
absence of integer original points covered by `R0`; it need not make `R0`
LP-infeasible. Continuous-variable directions still need their own target.

There is a useful combined policy. Once (19) settles all signed integer
directions, replace their entries in both comparison boxes by these exact
rounded values. If the resulting outer box is nonempty, it encloses every
covered original point; the benchmark is now the **integer-rounded exact
frozen box**. The two comparison boxes differ only in unresolved continuous
directions, so P1 applies to that benchmark subject to its rebuilt-witness
premises, and P2 may omit the
settled integer directions from its precision budget. Recheck its anchor,
nesting range and constants on the rounded domain first: integer rounding
can remove the old optimistic anchor. This conclusion follows by the same
endpoint ordering as (3), and claims no additional mixed-integer hull closure.
In the square example, declaring `x` integer makes `[a,b]=[1,3/2]` sufficient:
both floors are one, so the integer-rounded exact upper bound is already
known although the continuous support gap is `1/2`.

### Accuracy depends on distance to an integer threshold

Write `h=k+f`, `f in [0,1)`, and define an analysis margin

```text
gamma(h) = min(f,1-f)    if 0<f<1,
gamma(h) = 1/D           if f=0.                       (20)
```

For a noninteger `h`, a bracket of width less than `gamma(h)` places both
ends in `[k,k+1)`, so test (i) succeeds. At an integer `h`, width less than
`1/D` suffices by P4b. The policy does not need to know `h` or `gamma`: it
checks (19) after each certified refinement and stops each direction when
its rounded output is known. With initial width `g>0`, the number of required
dyadic refinements is at most

```text
max(0, ceil(log2(g/gamma(h))) + 1).                    (21)
```

A zero-width initial bracket needs no refinement. Since noninteger rational
supports also have `min(f,1-f)>=1/D`, replacing `gamma` by `1/D` gives a
uniform finite bound, including boundary supports. With the finite-range
block contract of §4, the termination/work conclusion requires enough
levels to reach a passing test. A computable sufficient condition for
every unresolved positive-width integer direction is
`P_j>=max(0,ceil(log2(g_j*D_j))+1)`. Under that condition sum `kappa_j`
times (21), and add the denominator calculation, all failed tests,
initialization and verification. Exhausting a smaller cap without a passing
test leaves exact rounded inference unresolved; its valid outer rounded
bound remains safe. Directions
far from integer thresholds can stop at coarse precision; they need not
match the worst denominator-dependent precision used at boundaries.

Clearing a row's denominators requires only local gcd/lcm arithmetic on its
explicit rational data. The bit length of `D` is
`O(d log d+d log H)`; forming and comparing it does not require writing `D`
in unary or enumerating bases. Row clearing can make `log H` as large as
the sum of input denominator lengths in a row. Thus the bound can demand
many precision bits and be useless in practice despite being polynomial in
input bit length. It is an available exact boundary fallback, not a claim
that boundary cases are cheap. It applies to the actual certified rational
LP, including all guards; an ideal symbolic LP's denominator bound need not
hold for an unrelated numerically perturbed LP.

Ordinary rational reconstruction distinguishes two arbitrary fractions with
denominators at most `D` at a scale of order `1/D^2`. P4 only distinguishes
a rational support from an **integer threshold**, so separation `1/D`
suffices. This arithmetic observation is classical; its role here is to
avoid demanding the entire exact LP optimum merely to obtain an exact
rounded OBBT bound.
Indeed distinct reduced fractions `p/q` and `r/s` differ by
`abs(ps-rq)/(qs)>=1/D^2`, whereas comparison with an integer has only one
denominator. No reconstruction algorithm or exact optimal basis is needed
by (19).

## 6. Failed routes and exact counterexamples

**A fixed absolute directional gap has no unit-free downstream meaning.**
The square family (17) has loss `alpha(b-h)/2` for an unfinished upper support.
Multiplying the complete original objective by `M>0` and scaling a redundant
cutoff accordingly leaves the feasible directional subproblems and their
endpoint gaps unchanged, while multiplying downstream objective loss by `M`.
No bound depending only on the directional gap is valid across objective
scalings. Weights or a direct objective certificate are essential.

**A fixed relative directional gap is also inappropriate.** Translate a
variable by `T`, leaving box widths, envelope geometry, and meaningful
endpoint error unchanged. Its signed support grows by `T`, so a relative
criterion scaled by `max(1,|h|)` can admit arbitrarily large absolute error.
For a concrete interval-only example, a support `h=T+1/2` and valid bracket
`[T,T+1]` has width one but relative width tending to zero as `T` grows.
Here `T` is a nonnegative integer. The bracket still cannot decide whether
the upper integer inference is `T` or `T+1`.

**The current outer optimal multiplier gives a lower, not upper, marginal
value estimate.** In the fixed-row parametric LP

```text
v(q) = min {t : 0<=x<=q, 0<=t<=2, t>=1-x},
```

one has `v(q)=max(0,1-q)`. At `q=2`, the multiplier on `x<=q` can be zero,
while decreasing `q` to `1/2` raises the optimum by `1/2`. A zero outer
multiplier cannot justify coarse endpoint precision across the switch.
This is the same authority distinction as the existing cutoff-dual result;
using it for a loss ceiling would reverse the useful inequality. P2 pays
for a uniform anchor certificate; P1 checks a primal at the optimistic domain.

**Positive interval accuracy alone cannot settle an integer-boundary
optimum.** For `h=m in Z`, brackets `[m-delta,m+delta]`, however small
`0<delta<1`, have different floor values at their two ends. They are also
consistent with `h'=m-delta/2`, whose floor is `m-1`. An interval-only rule
cannot distinguish the cases. P4 adds a verified rational denominator bound;
it is not merely a smaller floating tolerance.

**The strict rational guard cannot be weakened to non-strict.** With `D=2`,
bracket `[1/2,1]` permits supports `h=1/2` and `h=1`. A test accepting
`a>=floor(b)-1/D` would report the wrong rounded bound for the first.

**Primal filtering in `R0` does not replace rebuilt feasibility.** In the
square family of §2, `(5/4,1)` is feasible in `R0` on `[0,2]`. On its own
hull endpoint `5/4`, the new upper tangent requires
`y>=2(5/4)^2-(5/4)^2=25/16`, so that old point is not feasible. Its objective
cannot be used as a rebuilt upper witness without checking. This is the
existing protected-hull warning applied to P1, not a new counterexample claim.

**Checking just endpoints of a square parameter misses the worst residual.**
A lower tangent at endpoint `q` evaluated at a fixed point `(x,y)=(1/2,0)`
has residual `2qx-q^2=q-q^2`. On `q in [0,1]` both endpoint residuals are
zero, but the interior residual at `q=1/2` is `1/4`. Bilinear multi-affine
corner checking must not be applied to repeated-operand square rows.

**No downstream-value certificate controls future widths.** The zero-loss
example of §2 passes P1 exactly, yet its upper bound continues to shrink after
rebuilding. Repeated precision accumulation, convergence to the exact limit,
and eventual integer decisions after future rounds need a separate error
propagation analysis with an invariant region. Applying the existing exact
residual-tail theorem to an inexact observed displacement is invalid.

**No solver-time conclusion follows.** Equal rebuilt objective bounds can
still lead to different branching, cuts, degeneracy and propagation. The
reference OBBT study's CLOSEOUT records why LP-count savings alone are
insufficient. P1–P4 authorize a precise mathematical output and conditional
auxiliary work savings only.

## 7. Strongest next direction and handoff

The most promising next step is **P1 plus P2a using information already
produced by the native relaxation**, with P4 as a cheap separate integer
exit. Retain a current downstream primal point, its lower certificate, and
one or a few candidate anchors; use actual rebuilt residuals in (6), rather
than the often conservative uniform weights in (11). Check the direct
`V-L` test before requesting another precision block. This can recognize
zero-loss directions and useful objective tolerances without estimating
search time or proving global support-map contraction.

For a research prototype, first select a narrow stable class: direct bounded
quadratic lifts, a fixed cutoff and fixed row family, and verified common
equalities. Measure anchor success, every failed row check, achieved loss
certificates, and charged precision work against a fixed absolute-precision
policy using the same subproblem engine. Separate the cost of discovering
weights from their reuse. If anchors fail often or checks consume the saved
work, the theorem remains valid and the proposed policy is not useful there.
A broader claim requires either cheaper robust anchors or a different
computable upper-sensitivity certificate. Unrestricted support-map rates and
solver speedup are not prerequisites for this focused comparison.

An independent reviewer should challenge: lifted nesting for the emitted
rows; optimistic-box emptiness; equality/slack handling in P2; cost assumptions
behind P3; determinant normalization and the strict inequality in P4; and
whether local/external prior art already gives these output-specific rules.
No independent review was requested by this agent, as instructed.

## 8. Targeted verification record

`check.py` is a standard-library rational-arithmetic checker, not a solver.
It checks exact vertices of the square-envelope examples, the P2 segment
formula and a uniform-anchor instance, the interior-square parameter trap,
P3's rational capped allocation against exhaustive small integer allocations,
and P4 against small rational supports with negative and boundary cases.
It includes deliberately failing variants of strict rounding and original-row
witness reuse. Finite checks supplement the proofs and do not establish the
general statements or a performance claim.

Commands and actual results are recorded in `CHECKS.md`. No broader tests or
CI checks were run.
