---
title: "IM09: bounded affine-norm signed-cycle value certificate"
date: "31 October 2026"
---

# Decision and scope

IM09 remains conditional for Discopt and SCIP. This packet supplies a self-contained original-model theorem, a sharper bounded-budget certificate and a new exact checker for tiny complete synthetic models. It does not reconstruct Addendum46, qualify a native source adapter or establish solver speed. The status is `ready_for_code=false`, `report_integration_pending=true`, `native_speed_established=false`.

The useful change is small: a convexity argument in the count reduces minimum-count certification to one comparison with the next reachable count. For bounded budgets this comparison can succeed when the historical all-budget decreasing-norm predicate fails. It needs neither a count DP nor algebraic breakpoint ordering. Failure of this certificate means refusal of the shortcut, not infeasibility of the model.

The task was verified before work: IM09-TASK.md has SHA256 `cdb1aad0f05397ba9ebc80a58155b5325b8dd4bd4cf4eb1338ed19070bbdcbb8`. The assigned output directory did not exist. All writes are confined to this packet. Notes and the shared report are read only; solver source reads use only immutable Git objects at Discopt `8740242d1688072bd9b444cc106a5b2370ccad86` and SCIP `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf`. No mutable solver checkout was read. The published report conflict screen uses only three selected files at `31ac5a4d6a1e1a15b22e210476ae07dd898a74ca`; it is not a whole-report review. Two scoped preparatory reviews informed the work; two independent final reviews bind the content manifest. No registry, report metadata, tag, default or baseline is changed.

# Complete model and source contract

Let $x\in\{0,1\}^n$, $n\geq3$, be all binary coordinates of one connected simple cycle. Edge $e=ij$ has preference $s_e\in\{0,1\}$, meaning that satisfaction is $x_i\mathbin{\mathrm{xor}}x_j=s_e$. Define violation $v_e=x_i\mathbin{\mathrm{xor}}x_j\mathbin{\mathrm{xor}}s_e$ and $V(x)=\sum_e v_e$. All binaries are unfixed. The active continuous variables $y\in\mathbb R^m$ are free. The complete original problem, after an authenticated exact coordinate map if any, is minimization of

$$q(x)+\sum_{t=1}^m c_t(x)y_t$$

subject to the sole energy row

$$\eta+p(x)+\sum_{t=1}^m\bigl(d_ty_t^2+A_t(x)y_t\bigr)\leq\theta,\qquad d_t>0.$$

All coefficients and budgets are rational. Put $\beta=\theta-\eta$. The functions in $x$ are polynomials on the binary cube. Canonical reduction uses $x_i^j=x_i$ for every positive integer $j$, collects every monomial and compares all coefficients exactly. Checking selected coefficients or evaluating samples does not certify an identity.

The three required identities are

$$p-\sum_t\frac{A_t^2}{4d_t}=gV,\quad
H=q-\sum_t\frac{c_tA_t}{2d_t}=a+bV,\quad
N=\sum_t\frac{c_t^2}{d_t}=\alpha+\sigma V,\qquad g>0.$$

Here $b$ is a scalar center-objective slope; it is not a binary vector. This notation stays fixed throughout. Require $N_k=\alpha+\sigma k\geq0$ on every reachable count, including counts above any query ceiling. Nonnegativity also follows from a correctly proved sum-of-squares identity, but checking it exposes inconsistent supplied parameters. A negative claimed norm refuses; no tolerance or truncation to zero is allowed. For maximization first negate the entire objective, including its constant and every mixed term, and apply the minimization theorem. The original maximum is the negative normalized minimum.

A source admission must bind original file/input identity, every variable, type, bound, fixed value, row, row sense and constant, objective sense/constant, all coefficients, the chosen energy row and budget offset. If equalities were eliminated, it must retain the exact substitution $z=T(x,y)+t$ and prove both directions: every original feasible point maps into the reduced domain, and every admitted reduced point lifts to an original point satisfying every equality, bound and remaining row. A parametrization that merely satisfies the equalities proves only one direction. Any nontrivial domain left on $y$, hidden epigraph row or omitted objective term invalidates unrestricted attainment. Polynomial equality on the binary cube alone says nothing about fractional relaxations.

The new fixture schema contains all original variables, complete binary and continuous domains, a full original polynomial energy row with its RHS and sense, the full original polynomial objective and sense, all signed edges, the offset and proposed scalar identities. There are no implicit source rows or coordinates. Its map to original variables is the identity. Unknown top-level fields and extra rows refuse; its checker implements no elimination or native parser. A native transformed/epigraph model would need its own complete map and cannot be admitted through these fixtures.

# Count parity, witnesses and multiplicity

Let $r=\bigoplus_e s_e\in\{0,1\}$. XOR of the violations around the cycle is $r$, since each vertex bit occurs twice. Conversely, choose any edge-violation vector with parity $r$, choose one root bit, and propagate $x_j=x_i\mathbin{\mathrm{xor}}s_e\mathbin{\mathrm{xor}}v_e$. The closing edge holds precisely because of that parity condition. Thus the reachable counts are exactly

$$\mathcal K=\{r,r+2,\ldots,k_{\max}\},\qquad k_{\max}\leq n,$$

with no missing parity-compatible count. Every violation set determines exactly two complementary binary assignments. Count $k$ has $2\binom nk$ binary branches. The smallest count has two branches if $r=0$, and $2n$ if $r=1$. A minimum-count witness is found in $O(n)$ work: satisfy the propagation edges and, for inconsistent parity, violate the closing edge. Fixed binaries, missing edges, duplicate edges, parallel edges, disconnected cycles and noncycle graphs do not satisfy this contract. The checker authenticates degree two, connectedness, unique undirected edges and full coordinate coverage, rather than relying on a filename.

# Schur completion, exact value and attainment

Define the center $z_t(x)=-A_t(x)/(2d_t)$ and $u_t=y_t-z_t(x)$. Completing each square gives energy

$$\eta+gV(x)+\sum_t d_tu_t^2,$$

and objective $H(x)+\sum_t c_t(x)u_t$. For count $k$, the fiber is nonempty exactly when $T=\beta-gk\geq0$. Weighted Cauchy--Schwarz gives

$$\left|\sum_t c_tu_t\right|^2
\leq\left(\sum_t d_tu_t^2\right)\left(\sum_t c_t^2/d_t\right)\leq TN_k.$$

If $T>0$ and $N_k>0$, equality at the minimum is attained by

$$y_t=z_t-\sqrt{T/N_k}\,c_t/d_t.$$

If $T=0$, use the center. If $N_k=0$, every $c_t(x)$ is zero on that binary branch, so the objective is constant on the feasible fiber and the center attains it. There is no division by zero. Therefore the exact source optimum is

$$\min_{\substack{k\in\mathcal K\\gk\leq\beta}}F_k(\beta),\qquad
F_k(\beta)=a+bk-\sqrt{(\beta-gk)(\alpha+\sigma k)}.$$

If $\beta<gr$ there is no feasible source point. This conclusion needs the energy/domain map, but does not need an objective or a primal exporter. At $\beta=gr$, the center is feasible. When the active Hessian is positive definite and $T,N_k>0$, the support point is unique on a fixed binary branch. At zero norm a continuum of fiber points can be optimal; at zero slack the active center is unique. Choosing the smallest tied count and one propagated binary branch preserves the optimal value and one analytic witness, not the full set of optimal solutions.

For a rational constant positive semidefinite continuous matrix, an exact rational congruence/rank decomposition can reduce the active subspace to positive diagonal form. It is sufficient that both the energy-linear and objective-linear coefficients vanish identically on its nullspace. Free null coordinates are then inert; choose zero for a witness. If the energy term vanishes on a null direction but the objective coefficient is nonzero at a feasible branch, that branch has unbounded objective in one direction. If the energy-linear term is nonzero on a null direction, the ellipsoid theorem refuses: a halfspace direction can have finite or unbounded behavior, so unboundedness is not automatic. Indefinite curvature also refuses. Zero rank with all continuous terms inert is a pure count problem. The checker covers diagonal positive/inert-zero coordinates and zero rank, and declines a cross-continuous term; it does not implement a general rank decomposition.

# A one-comparison bounded theorem

At a fixed feasible $\beta$, extend the radical to real $k$ between the smallest and largest feasible counts. Both factors are nonnegative on that interval because they are affine and nonnegative at its endpoints. Where the radical $R(k)$ is positive,

$$R''(k)=-\frac{(\sigma\beta+g\alpha)^2}{4R(k)^3}\leq0.$$

Continuity extends concavity to zero endpoints. If a factor vanishes identically, the radical is identically zero and remains concave. Hence $F(k)=a+bk-R(k)$ is convex. Consecutive parity-step differences are nondecreasing. If $j=r+2$ is feasible, then

$$r\text{ minimizes all feasible counts}\quad\Longleftrightarrow\quad
D(\beta):=F_j(\beta)-F_r(\beta)\geq0.$$

Necessity compares to $j$. Sufficiency sums the later nonnegative differences. If $j$ is unavailable, $r$ is the only feasible count and no slope predicate is needed. This proves minimum-count optimality, not a general envelope constructor, and works for decreasing, constant or increasing norms.

Now bind a rational ceiling $B\geq0$ to the family and permit only $\beta\leq B$. If $B<gr$ all allowed queries are infeasible. If $B<gj$ no comparison is needed. Otherwise the minimum of $D$ on $[gj,B]$ is attained at

$$\beta_*=
\begin{cases}
\min(B,-g\alpha/\sigma),&\sigma<0,\\
B,&\sigma\geq0.
\end{cases}$$

To prove this, on positive interiors differentiate the two radicals. The derivative sign is the sign of

$$-(j-r)(\sigma\beta+g\alpha).$$

For $\sigma<0$, nonnegative $N_j$ implies the common turn $\beta_0=-g\alpha/\sigma\geq gj$; the difference decreases to the turn and increases afterward. For $\sigma>0$, nonnegative $N_r$ puts the turn at or below $gr$ and the difference is nonincreasing on the comparison interval. For $\sigma=0$ the same follows directly. Zero norms follow by continuous limits or direct constant formulas; when $N_j=0$ and $\sigma<0$, the turn is the activation endpoint. Thus the exact bounded certificate is the single rational-radical comparison $D(\beta_*)\geq0$. It is necessary and sufficient for the smallest count to minimize at every allowed feasible budget. A failed uniform certificate can still permit individual queries whose own next-count comparison succeeds.

For decreasing norms and at least two reachable counts, taking an unbounded budget range recovers

$$b\geq-\sqrt{-g\sigma}.$$

At the common turn the difference for any $i<k$ equals $(k-i)(b+\sqrt{-g\sigma})$. A rational acceptance test is $b\geq0$, or $b<0$ and $b^2\leq-g\sigma$. The sign guard is essential. At equality and the common turn every reachable count ties. Constant norms have all-budget minimum-count condition $b\geq0$. With strictly increasing norms and at least two counts, no finite slope can keep the smallest count optimal at arbitrarily large budgets.

# Exact examples and failure boundaries

A complete source-realizable family uses a cycle with $d_e=1$, energy

$$\sum_e(\tfrac54\Delta_e^2+y_e^2+\Delta_e y_e)\leq\beta,$$

where $\Delta_e=x_i-x_j$ for equality preferences and $\Delta_e=x_i+x_j-1$ for inequality preferences. Let $c_e=1-x_i-x_j$ on equality edges and $c_e=x_i-x_j$ on inequality edges. Then $\Delta_e^2=v_e$, $c_e\Delta_e=0$ and $c_e^2=1-v_e$. With $q=a+bV$, exact completion has $g=1$, $H=a+bV$, $N=n-V$. The fixture file retains all expanded original terms, including binary powers and duplicates, before canonical comparison.

On an inconsistent four-cycle, $r=1$, counts are 1 and 3 and the turn is 4. Slope $b=-1$ meets the all-budget boundary; $b=2$ also accepts without an inappropriate squared rejection. Slope $b=-9/8$ fails the all-budget rule. With $a=9/8$, the winning counts at budgets 3, 4 and 8 are respectively 1, 3 and 1. At budget 3 the difference is $\sqrt6-9/4>0$, since $6>81/16$. At 4 it is $-1/4$. At 8 it is $\sqrt{21}-\sqrt5-9/4>0$: after sign-guarded squaring, $175/16>0$ and $(175/16)^2>4(81/16)5$. With ceiling $B=3$, however, the bounded predicate accepts $b=-9/8$: its minimum difference in the allowed comparison range is the positive activation difference. If $B<3$, no larger count is even active, and any slope is allowed. This is a strict useful extension, with no breakpoint construction.

A consistent four-cycle with $H=-2V$, $N=4-V$ at budget 4 has winning count 4 and zero norm, attaining value $-8$ at its center. The minimum-count shortcut correctly refuses. Zero norm must not be discarded from a general count calculation.

Ignoring extra rows can destroy attainment. In the inconsistent four-cycle with $H=0$, add original row $V\geq3$ and set budget 3. The permitted count 3 has a feasible center and value 0, while the unrestricted count-1 value is $-\sqrt6$. The latter is a lower bound, not the restricted optimum. A failed count-1 witness check does not justify discarding count 3. Binary fixings have the same admission problem.

There is a separate safe bound route: if an explicit authenticated containment map drops restrictions while preserving the objective, the enlarged free-cycle model gives a minimization lower bound (or maximization upper bound) on the restricted model. That route needs no primal attainment consumer. This checker deliberately refuses extra rows/fixings and does not implement such a relaxation adapter. Reusing the same root bound under child restrictions remains valid but usually adds no new node-specific strength. It must never be relabeled exact restricted value or attainment.

# Arithmetic, query identity, export and refusal

For nonnegative rationals $u,v$, the checker determines the sign of $x+\sqrt u-\sqrt v$ without floating arithmetic. If $x<0$, swap $u,v$ and negate the result for $-x$. If $x=0$, compare $u,v$. For $x>0$, put $t=v-x^2-u$. If $t<0$ the sign is positive; if $t=0$ it is zero exactly when $u=0$, otherwise positive. If $t>0$, compare $4x^2u$ with $t^2$. This follows by squaring only quantities whose signs are known. All equality and zero cases are included.

An exact value tuple binds the family hash, selected count, rational $h=a+br$, nonnegative rational $s=(\beta-gr)N_r$ and support sign. The normalized minimum is $h-\sqrt s$; the original maximum is $-h+\sqrt s$. For integer $D>0$, take $k=\operatorname{isqrt}(\lfloor sD^2\rfloor)$, $L=k/D$, and $U=L$ if $L^2=s$, otherwise $(k+1)/D$. Verify $L^2\leq s\leq U^2$. The original minimum interval is $[h-U,h-L]$, and the original maximum interval is $[-h+L,-h+U]$. Increasing the bracket precision may strengthen a pruning decision; a wider safe bracket cannot justify stronger pruning. Rational interval comparisons can also certify an exact cutoff directly without constructing a native vector.

A native minimization lower bound must round downward; a maximization upper bound must round upward. An exactly representable safe rational endpoint can be used directly; a rounded conversion requires a separately verified directed endpoint, finite-range handling and the solver's sense/offset map. A finite lower bound is not infeasibility and does not alone prove an optimal result. It can prune against an existing checked incumbent, or close a gap against that separate incumbent; a result API requiring a vector still needs that verified vector. No arbitrary tolerance may be inserted into an exact comparison without the solver's existing bound contract.

The new exporter is intentionally stricter. It constructs the analytic chosen support vector only if $\sqrt{T/N_r}$ is rational, or uses the center for zero norm/slack. It then demands exact binary64 representability of every coordinate, using an exact rational round trip, and reevaluates the full original row, domains and objective. A nonrepresentable point refuses even if another native feasible point might exist. Rational coordinates are not automatically binary64 values: scaling a continuous source coordinate by 3 preserves the theorem but can make the center contain $1/6$, which refuses. At budget $21/8$ the inconsistent four-cycle's winning root is irrational and remains symbolic. Export refusal does not invalidate the exact value. This exporter supplies neither general algebraic coordinates nor rounded feasible-point repair.

The family identity hashes canonical JSON of the entire original source plus normalized ceiling $B$. It includes the original RHS, row offset, objective sense, domains and complete polynomials. A query changes only the declared energy RHS to $\theta$, with $\beta=\theta-\eta$; it must refuse above $B$ before using an incomplete budget contract. A different $B$ changes the identity. The checker readmits source data and compares the complete regenerated family before a value or uniform query; no trusted Boolean or Python assertion establishes proof validity. Mutating a detached slope or ceiling refuses. Same-process hashes are binding identifiers, not protection against replacing a source and all its proofs together; a real consumer must compare to its own independently owned original input identity.

# Algorithm, ownership and total cost

The smallest coherent later algorithm is: reject unsupported source structure cheaply; authenticate and extract complete coefficients; verify all three polynomial identities; traverse the cycle for parity; bind $B$; evaluate the uniform or actual-budget next-count comparison; return infeasibility or one radical tuple. Propagate one binary branch only when a witness is requested. Admission owns all exact coefficients and maps; the query layer owns only RHS changes within the frozen budget range; the solver owns accepted bound direction, objective scale, local/global validity and incumbent checks.

Any change to a row, variable domain/fixing, objective, substitution/epigraph map, cycle signs/coverage, offset, source identity or ceiling invalidates equality and attainment admission. A separately documented unchanged relaxation bound can persist under restrictions, but must retain its weaker semantics. Native publication must not write into a bound cache belonging to another algorithm or fabricate a conflict explanation. No new public knob, generic proof architecture or inferred historical API is proposed.

After identities are admitted, parity and binary recovery cost $O(n)$, a value query uses a constant number of rational/radical operations, and explicit continuous recovery costs $O(m)$. Identity work is additional: if $S_t$ is the binary support size of $A_t$ or $c_t$, straightforward exact products can use quadratic support-pair work before cancellations. Sparse output support, rational bit growth and source/proof storage must be charged; general coefficient expansion is not proved linear. Arithmetic-operation bounds are not bit-complexity or speed bounds. Bounded queries can amortize source admission only while its owners remain unchanged. Refused/nonmatch paths, allocation, source copying/hashing, exact comparison, bracketing, conversion and consumer publication all enter total cost.

For a nonaffine center objective authenticated as a sum of cycle-edge and vertex-local costs, a direct cycle DP is the simpler fallback to consider before algebraic envelopes: fix the root bit, use previous/current `(last_bit,count)` cost layers, and charge each closing edge once. Under that local-cost contract it uses $O(nK)$ arithmetic and $O(K)$ working state, excluding source storage, bit sizes and witness reconstruction. An arbitrary binary polynomial or supplied count optimum does not establish that source decomposition; nonlocal interactions need a separately proved larger state or another method and are deferred here. This packet implements no such fallback. For the admitted affine-center shortcut it is unnecessary. If the objective is pure count/zero norm, direct parity and endpoint choice is simpler still. A single native convex or quadratic solve may dominate a new recognizer on tiny or infrequent cases. Compare equal requested outputs, including all admission/refusal costs, rather than making a value-only method race a forced full-primal baseline.

# Separate immutable solver dispositions

The complete selected source blobs, recursive Git trees, commit bodies, SHA256 values and recomputed Git blob IDs are retained under inputs/source and inputs/source-index.json. Both reviewers' source observations refer to these exact commits. Complete-file authenticity is separate from semantic review of affected functions and from native-model authenticity. The bounded literal screen retains its zero counts; it cannot prove global absence or source validity. The failed immutable lookup for `python/discopt/solvers/nlpbb.py` is retained with Git exit 128 and its stderr, without substituting another file.

## Discopt

Existing coefficient support offers a smaller starting point than a new parser. `python/discopt/_relax/quadratic_form.py::extract_quadratic_support` (lines 122--203) recognizes degree-at-most-two support and symmetric mixed terms, while `polynomial_degree_bound` (209--284) is a conservative prescreen. The coefficient extractor returns float64 data; its recognition contract does not establish exact rational polynomial identities. `ConvexReformPass.run` in `_relax/presolve/convex_reform.py` (74--115) classifies row curvature and sense, but does not prove cycle coverage or source completion.

The existing `_convex_kernel.py::_build` (563--585) requires a proven globally affine objective. The nonconstant gradients in the present family produce mixed binary/continuous terms, so convex energy alone does not qualify that route. Its constant-gradient globally affine subcase should first be compared with the existing convex solve. `_attempt_convex_solve` (1482--1558) accepts an optimal result only with a native incumbent, maps it back and checks the pristine model (1518--1524), and verifies the original-scale gap (1530--1548). An analytic radical cannot populate its required vector.

A scalar bound can nevertheless save work. Rust `bnb/convex_kernel.rs::solve_tree` has parent-bound fathoming (1331--1338), node-bound fathoming (1500--1507), and a gap check accounting for all subtrees (1296--1315). Its `uncertified_drop` state (1276--1284) prevents an unproved dropped subtree from becoming a global certificate. These paths sit downstream of the affine-objective convex gate, so they do not establish a consumer for the variable-gradient class. Python `last_declined_bound` (1306--1340) belongs to a particular convex-tree attempt and accepts strict bound/status conditions; it is not a generic IM09 publication slot.

Discopt gate 1 remains open: no authenticated complete native cycle input and original coordinate/row/objective map was established. Gate 2 remains open: source shows useful bound consumption, but no demonstrated accepting consumer for this new tuple. Gate 3 remains unknown: no inclusive cost comparison is allowed or supplied. A later opportunity is one complete source model and a root-bound-only consumer, compared with direct parity/support and the existing convex/quadratic routes. The reserved mutable checkout is untouched. This is a bounded source conclusion, not a claim that no other useful route exists.

## SCIP

`cons_nonlinear.c::presolveBinaryProducts` (4706--4777) and `getBinaryProductExprDo` (4269--4398) already transform binary products using linear/varbound or AND constraints. The source specifically preserves a clique inequality when using it to simplify a product (4683--4688). This illustrates why cube identities cannot silently erase original constraints or presolve maps. Boolean handling is a simpler baseline when the continuous objective becomes trivial.

`nlhdlr_quadratic.c::nlhdlrDetectQuadratic` (3907 onward) recognizes quadratic expressions; its comments (3887) leave simple convex quadratics to default handling. Its enforcement (4245--4290), interval evaluation (4501 onward) and reverse propagation (4763 onward) already exploit quadratic structure and activity tags. `nlhdlr_soc.c::detectSOC` (2348--2392) tries norm and quadratic cone recognition, and `nlhdlrDetectSoc` (2435 onward) uses row sides or auxiliary bounds to choose a handled side. `nlhdlr_convex.c::nlhdlrDetectConvex` (1848--1933) retains a copied-to-original expression map. These are concrete convex/quadratic/SOC baselines; none establishes all IM09 source identities from recognition of one row.

`prop_pseudoobj.c::propagateCutoffbound` (2766--2877) consumes native pseudo-objective activity and an incumbent cutoff, with conflict reasons on suitable cutoff paths (2842--2860). It demonstrates the usefulness of scalar bounds but owns different activity/explanation semantics. Injecting an arbitrary radical value there is not justified. `propagateLowerbound` (3231--3422) consumes a global lower bound, but this does not establish the transformation and publication contract for this new model certificate. `SCIPtrySol` (4017--4079), `SCIPcheckSol` (4317--4366) and `SCIPcheckSolOrig` (4385 onward) separately check native candidates, integrality, original/transformed bounds and constraints. Exact-mode branches do not manufacture irrational coordinates or replace a complete map.

SCIP gate 1 remains open: no native complete original/transformed input map was admitted. Gate 2 remains open: no authenticated callback accepting this family bound was demonstrated. Gate 3 remains unknown: no native costs were measured. A later candidate is a single original-model root bound with exact objective scaling, compared against existing nonlinear, quadratic, SOC and Boolean handling, before new general infrastructure. Both prospective production comparison holds remain in force.

# Historical reconciliation

The frozen handoff reports missing Addendum46 owners, including BudgetFamily, uniform_cycle_dp, envelope, source factories, Schur/source verification and independent radical/point checkers. Its scoped prior local indexes and filename/AST scans did not recover them; that is not global absence. We neither rerun those archives nor substitute this new code for historical APIs or saved tests. The two frozen affine-norm notes match their historical stated hashes. The local source-dispositions chapter distinguishes the current reduced-value kernel from an original-source bridge. Reconstructed mathematics is new evidence only.

The historical pairwise derivative identity and guarded quadratic crossing equation remain valid context. For arbitrary centers $h_k$, squared crossing candidates still need activation, sign, zero-norm and original unsquared-equality checks. The common turn supports a two-phase structural bound of at most $2m-1$ pieces for $m$ counts; it does not implement algebraic breakpoint ordering. This packet avoids that work only for its stated affine-center minimum-count certificate. General two-phase construction stays deferred.

The reachable bounded-family comparison has one declared n64/q1 workload, three arms and 18 workers over six arm permutations. The frozen RESULT-v1.md and analysis-v1.json report lower bounded-arm medians but two paired memory losses against each comparator; bounded observations are reused across two comparisons. Retain those losses and order/noise limitations. They are saved historical claims, not newly verified raw measurements. The raw supplement and full source/checker closure are absent from this packet; its Drive identifier and claimed hash do not recreate its bytes. No raw recomputation, native comparison, causal explanation, no-regression guarantee or whole-corpus result follows. Rolling-DP memory savings remain theoretical and exclude source, proofs and witness recovery; prior witness-carrying runs cannot be relabeled value-only. A failed attempt to read `RESULTS.md` is retained in the capture index; the actual `RESULT-v1.md` was then captured without deleting the failure.

\newpage

# Improvement dispositions

| Identified improvement | Disposition and reason |
|:--|:--|
| Cheap exact minimum-count value/pruning certificate | Developed and checked from full synthetic originals; parity plus one support value replaces count DP within the admitted family. |
| Bounded first-neighbor comparison | Implemented in the new checker for actual queries and a uniform ceiling; strictly stronger than the all-budget negative-slope predicate on bounded ranges. |
| Constant/increasing-norm bounded extension | Included in the same convex-count proof and exact comparator; tested as full tiny sources and reduced arithmetic, without extra public interfaces. |
| Zero slack/norm, inert flat directions and zero rank | Implemented in diagonal checker and strict exporter; no divide-by-zero branch. Noninert or indefinite cases refuse. |
| General PSD rank/coordinate conversion | Proved as a conditional exact reduction; implementation declined because the current native source gate is missing and diagonal fixtures suffice for the target. |
| Symbolic radical value and rational bracket | Implemented; separate from finite native point export and outward native bound publication. |
| Native directed export or rounded feasible repair | Contract specified; production code declined until a concrete consumer and source map exist. Strict exact-representability point export is checked now. |
| Relaxation bound under extra rows/fixings | Proved with explicit containment requirements; checker declines those sources rather than inventing a native relaxation map. |
| All-budget prefix-score dominance for arbitrary centers | Historical score $h_k+k\sqrt{-g\sigma}$ can remove later non-prefix-minima after count optima exist. Deferred: it still needs count optimization and is unnecessary for this affine-center shortcut; it preserves values, not all tied solutions. |
| Rolling count DP / witness recovery | Kept as the simpler general fallback and honestly charged working-state bound; not implemented because the shortcut avoids it and the historical base is missing. |
| Full two-phase breakpoint constructor | Deferred: guarded algebraic ordering and total cost are unresolved; the one-comparison theorem already addresses the useful narrow certificate. |
| Reuse native convex/Boolean/quadratic structure | Required baseline comparison, independently for each solver; current source findings do not establish source admission or payoff. |
| Generic infrastructure, new knobs or archive reconstruction | Declined: no demonstrated need, native source or consumer; recovered bytes would not become authentic historical evidence. |

# New checker and evidence limits

Only new self-contained stdlib programs were run. `checks/exact_check.py` implements sparse exact binary reduction, complete source schema admission, coefficient identities, parity recovery, bounded/query predicates, radical signs/brackets, source-bound readmission and strict rational/native export. `checks/run_checks.py` independently builds original unreduced model terms, enumerates every binary assignment and evaluates original expressions directly. The two complete source senses, offsets, threshold signs, switchback, zero/slack/rank cases and refusal boundaries are exercised. The reference radical comparator uses an equality guard and exact interval refinement, not the production comparator. The fixture file retains complete accepted and rejected originals. It also tests that a larger zero-norm winning count refuses the minimum-count shortcut.

The small checker permits only $3\leq n\leq6$, $0\leq m\leq8$, at most 2048 raw terms per polynomial of degree at most four, 256-bit input rationals and bracket denominators, 4096-bit checked intermediate coefficients and 4096 canonical terms. Each admission has an internal two-million-step work budget and five-second absolute deadline, with explicit checks in arithmetic loops. Value/uniform queries readmit and thus revalidate that bounded source. These are new fixture limits, not recovered historical limits. Tiny fixed surrounding query/export work is bounded by the admitted dimensions and bit sizes; no production end-to-end deadline contract is claimed. Conditions use explicit exceptions and survive optimized Python. The checker does not expose a production parser, LDL factorization, general DP/envelope or solver adapter.

The first normal run failed on the reference comparator's equality guard for $-3+\sqrt{9/4}-\sqrt{9/4}$. Squaring had admitted an extraneous equality because the required nonnegative right-hand side guard was missing. The original checker scripts, empty failed output, full traceback and diagnostic tuple are preserved in history and logs. The guard was fixed to require $u\geq x^2$ when $x<0$. The production sign comparator was unchanged. Later successful evidence does not erase that failure. Both final scoped reviewers independently found that the DP fallback prose needed an edge/vertex-local cost premise; the premise was added, with nonlocal costs explicitly deferred. The prior reviewed candidate and its manifest/rendering remain in history/candidate-r2; the main bounded theorem and checker were unchanged. Preparatory theory checks and scripts are retained separately and do not count as native tests.

Final normal and optimized runs each report 4333 explicit checks. Targeted commands are `python checks/run_checks.py` and `python -O checks/run_checks.py`, with separate stdout/stderr. There are no archive program imports, scientific recovery runs, builds, solver processes, experiments, CI checks or performance claims. Compilation below is ordinary document rendering. The final report text is generated from this development text, compiled standalone, fully extracted, and every rendered page is visually inspected; the retained readback records distinguish that document check from theorem/code review. The initial PDF clipped a long task hash and source-function path; its complete TeX/PDF/text and build logs remain in history/render-r0. Breakable inline identifiers corrected the final rendering. The manifest covers inputs, source blobs, model fixtures, checker code/results, prior candidates, failures, preparatory reviews and rendering. The final seal binds that content manifest plus two independent final scoped reviews and is verified before handoff. ROOT owns integration and any later release.
