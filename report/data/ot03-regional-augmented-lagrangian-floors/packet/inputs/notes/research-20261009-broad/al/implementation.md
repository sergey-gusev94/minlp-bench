# Certified augmented-Lagrangian node bound: implementation and measurement

Branch `perf/al-bound` (worktree `discopt-al`), flag `DISCOPT_AL_BOUND` (default
off). Code: `crates/discopt-core/src/bnb/al_bound.rs`, the tree hook in
`spatial_tree.rs`, the row-ownership field in `spatial_kernel.rs`, the binding in
`crates/discopt-python/src/spatial_bindings.rs`, the flag and counters in
`python/discopt/solver.py`.

## Summary

- **Implemented and sound in every measurement.** The bound is certified with
  verified arithmetic and has unit tests for every term family. Across five
  A/B panels (1,924 paired instances) it produced 0 WRONG results and no bound
  above a reference optimum.
- **Neutral at the solver's default tolerance.** The new baseline is
  `perf/broad-20261009` @ `99387699`, whose native gap test is abs 1e-6 OR
  rel 1e-4. On the 180 native models: 146 = 146 solved, 0 flips, nodes on 144
  common solves 38,978 → 38,725 (−0.6%), and time within noise. On panel100 with
  `DISCOPT_NATIVE_EXT=1 DISCOPT_NATIVE_NLP_PRIMAL=1`: 416 → 415 solved. That one
  loss and the other flips are run-to-run variance on instances where the AL
  path did nothing (§4.2).
- **Useful at tight tolerances, where the theory predicts it.** At
  `gap_tolerance=1e-8, abs_gap_tolerance=1e-9` (one run each):
  - hydro goes from time limit to optimal (46,011 → 6,271 nodes, 60.7 s → 10.4 s);
  - ex2_1_9 goes from feasible to optimal in 13.3 s;
  - fuel 249 → 134 nodes, ex4_1_6 167 → 74 nodes.
- **Why the default-tolerance effect is small.** The native kernel's endgame
  nodes are not small in every coordinate. On pooling_adhya1pq, every node that
  reached the AL gate had a largest relative width ≥ 0.05, and most were between
  0.06 and 0.2 (one coordinate is often unbranched). Convexity of the AL cannot
  be certified on such boxes: 15 of 443 attempts certified, and those bounds were
  still about 2e-4 below the target. Exclusion regions around the incumbent do
  certify, and their bound closes the gap, but only at radii 1e-4 to 5e-3 of the
  root widths. The cluster's nodes are wider than that, so they are rarely inside
  a region (1 region fathom in all panels).
- **Decision:** `DISCOPT_AL_BOUND` stays default off, recorded in
  `docs/dev/flag-retirement-audit.md` as a documented opt-out for tight-tolerance
  solves.


## 1. Design

### 1.1 What was implemented, and why this design

The adversarial review (`review-sol-r1.md`) arrived while the first version was
being written. It changed three things:

1. **Anchor.** A tangent at an arbitrary point of the box is not exact (for
   `Φ = x²` on `[-a, a]`, the tangent at `a` gives `-3a²`). Every certificate is
   therefore anchored at an approximate minimizer `z̃ ≈ argmin_N Φ`, found by
   projected Newton on the certified-convex `Φ`.
2. **Certificate store (exclusion regions).** Convexity is certified once on a
   region `N`. The certificate stores `N`, `z̃`, an enclosure of `Φ(z̃)` and of
   `∇Φ(z̃)`. For any later node box `B ⊆ N`,
   `Φ(z̃) + Σ_k min(g_k (l_k - z̃_k), g_k (u_k - z̃_k))` (with `B`'s bounds) is a
   valid bound, because `Φ` is convex on `N ⊇ B`. This costs `O(n)` per node and
   needs no new certification. Two kinds of regions are built:
   - an **exclusion region** around the incumbent (or, while the tree holds only
     a seeded incumbent value, around the caller's seed point passed as
     `al_anchor`), tried once per incumbent value at radii
     `r ∈ {1e-2, 5e-3, 2e-3, 1e-3, 5e-4, 2e-4, 1e-4}` times the root widths, with
     auxiliary columns widened to their term images;
   - a **per-node region** `N = B` (the node's assembled box), tried at nodes
     whose LP gap is small. Its certificate is also stored, so descendants reuse it.
   Up to 64 certificates are kept; every node checks all of them (`O(64 n)`).
3. **Verified PD test** instead of a bare floating-point Cholesky (§1.4).

The review's other points were already in the first version: full lifted
coordinates (term operands may be auxiliary columns; tested with a chain
`w0 = sqrt(x0 + x1)`, `w1 = w0 x2`), rows kept only when proven active on the
whole region (strict directed interval test), downward-rounded tangent value,
envelope rows attributed to terms by provenance (§1.2), and one fixed `ρ` per
certificate.

Validity of a stored certificate does not depend on the incumbent: `Φ <= cᵀz` on
the feasible set holds for any multipliers, so certificates stay valid for the
whole solve.

### 1.2 Multipliers and their signs

The node LP is `min cᵀz s.t. [A I](z, s) = b`, `s ∈ [0, cap]` (one slack per `<=`
row). `directed_safe_bound_csc` prices reduced costs as `c - Aᵀy`. A slack has
reduced cost `-y_r`; at an optimum with the slack at its lower bound (row
active), `-y_r >= 0`. The LP Lagrangian is therefore
`cᵀz + Σ_r λ_r (a_rᵀz - b_r)` with **`λ_r = max(0, -y_r)`**. The unit test
`lp_multipliers_have_kkt_signs` solves the node LP of
`min -x0 - x1 s.t. w0 + w1 <= 2, w_i = x_i²` on a small box at `(1, 1)` and
recovers `λ ≈ 1/2`, `μ_t ≈ -1/2` (the KKT values).

- Fixed rows that are exact negations of each other (`aᵀz <= b`, `-aᵀz <= -b`)
  are paired into equalities with `μ_e = λ_pos - λ_neg` and the penalty
  `μ_e h + ρ_e/2 h²`, which always contributes `ρ_e a aᵀ`.
- Term multipliers by provenance: `assemble_node_lp` now records
  `term_row_start` (the row range each lifted term emitted), and
  `μ_t = Σ_{r ∈ rows(t)} λ_r A_{r, w_t}`. Rows owned by downstream terms that use
  `w_t` as an operand are not attributed to `t`.
- Bound multipliers `ν± = max(0, ±(c - Aᵀy)_k)` from the structural reduced costs.
- A second source, **lifted KKT least squares** at the anchor:
  `min ‖c + Σ λ_r a_r + Σ μ_e a_e + Σ μ_t ∇h_t + Σ ν (±e_k)‖²` with `λ, ν >= 0`
  over the active set (rows with `s_r >= -1e-6·scale`, all equalities and terms,
  root bounds within `1e-7` relative). It is solved by Lawson–Hanson NNLS on the
  regularized normal equations, with unsigned variables always passive. A first
  clip-and-resolve version left a stationarity residual of 6.0 on `st_m1`; NNLS
  reduced it to 0.065.
- Inside a region the multipliers are improved by alternating a KKT refit at the
  current minimizer with the first-order method-of-multipliers update
  `λ ← (λ + ρ s)₊`, `μ ← μ + ρ h`, `ν ← (ν + ρ_b r)₊` (fallback when a refit does
  not raise the bound). Each update is re-certified (up to 3 updates per `ρ`).

None of these is trusted: any multipliers give a valid bound once convexity is
certified.

### 1.3 The function and its Hessian lower bound

`Φ(z) = cᵀz + Σ_ineq ψ(a_rᵀz - b_r; λ_r, ρ_r) + Σ_eq (μ_e h_e + ρ_e/2 h_e²)
+ Σ_t (μ_t h_t + ρ_t/2 h_t²) + Σ_bounds ψ(·; ν, ρ_b) + Σ_k σ_k/2 (z_k - l_k)(z_k - u_k)`.

- Per-penalty weights (each `ρ_i > 0` is admissible): `ρ_r = ρ/‖a_r‖²`, and
  `ρ_t = ρ/‖∇h_t(center)‖²`. `ρ = s·{1, 10, 100}`, where `s` is the largest
  Lagrangian-curvature estimate `|μ_t|·|φ''|·‖a‖²` (univariate) or
  `2|μ_t|‖a‖‖b‖` (product), floored at `1e-9·max(1, ‖c‖_∞)`.
- **Bound terms** on the region's own bounds (the theory's optional terms). With
  `ρ_b = min(ρ, ν/(2w))` the term is provably in its active regime on the whole
  region (`ν - ρ_b w > 0`, checked with directed rounding) and adds exactly
  `ρ_b e_k e_kᵀ`. Without them the Hessian is indefinite at vertex optima of the
  concave `st_*` QPs (a `w = x²` term with the objective on `w` gives a 2×2 block
  of determinant `-2ρ` along `(x, w)`).
- **αBB term** `σ_k/2 (z_k - l_k)(z_k - u_k) <= 0` on the region (this is not in
  `theory.md`; it is sound because it is nonpositive on `N`). Each `σ_k` is
  `8L/(k w_k²)`, so its total cost over the region is at most
  `L = 0.25 × (gap allowance)`. It removes singular directions at negligible
  cost.

The Loewner lower bound `M ⪯ ∇²Φ(z)` for all `z ∈ N` (where the Hessian exists),
term by term:

| Piece | Contribution to `M` |
| --- | --- |
| inequality row proven active on `N` | `ρ_r a aᵀ` (otherwise dropped) |
| equality pair | `ρ_e a aᵀ` |
| univariate `f = φ(aᵀz + c)` | `ρ_t(1-ε) g_c g_cᵀ + (s_lo - ρ_t(1/ε - 1)η²) a aᵀ`, with `g_c = e_w - p_c a`, `φ' ∈ [p_c ± η]`, `s_lo <= inf(-(μ + ρ_t h) φ'')` |
| product `f = A·B` | `-K_c(abᵀ + baᵀ) - (K_r + 2ρ_t(1/ε-1)β²) aaᵀ - (K_r + 2ρ_t(1/ε-1)α²) bbᵀ + ρ_t(1-ε) g_c g_cᵀ`, with `μ + ρ_t h ∈ [K_c ± K_r]`, `A ∈ [A_c ± α]`, `B ∈ [B_c ± β]`, `g_c = e_w - B_c a - A_c b` |
| bound term | `ρ_b e_k e_kᵀ` |
| αBB | `diag(σ)` |

The inequalities used are `(g + δ)(g + δ)ᵀ ⪰ (1-ε)ggᵀ + (1-1/ε)δδᵀ` for any
`ε ∈ (0, 1)` (chosen as `clamp(‖δ‖/‖g‖, 1e-4, 0.5)`),
`±(abᵀ + baᵀ) ⪯ aaᵀ + bbᵀ` and `(βa + αb)(βa + αb)ᵀ ⪯ 2(β²aaᵀ + α²bbᵀ)`. All
of these are point matrices, so the only entrywise uncertainty is floating-point
rounding. Unlike an entrywise interval Hessian, this keeps the first-order
gradient variation out of the radius.

Enclosures: `h` over `N` is `[l_w, u_w] - [f]`. `[f]` is `Univariate::image`
(outward-rounded) or the directed interval product. `φ'` and `φ''` use the
directed primitives (`div_down/up`, `sqrt_down/up`, `interval_exp`,
`interval_log`, `interval_pow_int`, and corner `powf` with the `LIB_ULPS`
widening for non-integer exponents, whose exponents `p-1`, `p-2` are themselves
enclosed). A term that is not `C²` on an open set containing `N` declines the
node: `sqrt`/`log`/entropy need argument `> 0`, non-integer powers need `t > 0`,
and negative integer powers must exclude `0`.

### 1.4 Floating-point margins

- **Matrix accumulation.** Every coefficient passed to the accumulator is a
  product of at most three floating-point numbers (no sums), and every matrix
  entry is a sum of products of at most `MAX_FACTORS = 6` floating-point
  numbers. Per entry the code keeps the computed sum, `Σ|terms|` and the term
  count `n_ij`, and uses the radius
  `R_ij = 2·(6 + n_ij + 2)·u·Σ|terms|·(1 + 1e-6) + 2^-1000`, `u = 2^-53`, which is
  twice the `γ_{6+n_ij+1}` bound.
- **Verified PD test** (`certify_pd`). The matrix is scaled to unit diagonal by
  exact powers of two `D`. Then `τ = max_i Σ_j R̂_ij` (rounded up; this bounds
  `‖E‖₂` for every symmetric `|E| <= R̂`) and a shift
  `s = 64(k + 3)·u·max(1, max_i Â_ii)` are subtracted from the diagonal with
  downward rounding, giving `Ã ⪯ Â - (τ + s)I`. A floating-point Cholesky gives
  `L`. The exact residual `F = Ã - LLᵀ` is bounded entrywise by the computed
  residual plus `2(k+3)u(|Ã_ij| + Σ_p |L_ip||L_jp|)(1 + 1e-6) + 2^-1000` (twice
  Higham's Lemma 8.4 bound for `c - Σ a_p b_p`). Acceptance requires
  `s > ‖F‖_∞` (row sums rounded up). Then
  `Â ⪰ (τ + s)I + LLᵀ + F ⪰ (τ + s - ‖F‖_∞)I ≻ τI`, so every matrix in the
  rounding box is positive definite. No backward-error theorem for Cholesky is
  relied on.
- **Tangent value.** `Φ(z̃)` and `∇Φ(z̃)` are evaluated in interval arithmetic at
  the point (degenerate input intervals, directed operations throughout,
  `Univariate::image` for atoms). `bound_on(B)` sums
  `min(lower([g_k]·[l_k - z̃_k]), lower([g_k]·[u_k - z̃_k]))` with `add_down`.
  The returned bound is the lower endpoint of an enclosure of the exact tangent
  value, so no a-priori `n·eps` margin is needed.

### 1.5 Tree integration

After a node LP returns `Bound` and the LP bound does not close the gap, with a
finite incumbent:

1. Every stored certificate whose region contains the assembled box
   (`lp.l/u[..n_cols]`) raises the bound.
2. If the gap is still open and
   `inc - bound <= al_gap_frac·max(1, |inc|)` (`al_gap_frac = 1e-2`,
   `DISCOPT_AL_GAP_FRAC`):
   (a) once per incumbent value, try an exclusion region around the incumbent
   with KKT multipliers;
   (b) try a per-node certificate with node-LP multipliers, then with the
   incumbent's KKT multipliers. This step is throttled: the first 200 eligible
   nodes, then every 32nd, until any per-node certificate succeeds.
3. `bound := max(LP bound, AL bounds)`. If the unchanged `gap_closed` rule holds,
   the node is fathomed. Otherwise the raised bound becomes the children's `pb`.

Work limits: at most 200 non-fixed columns, a KKT problem of at most 400
unknowns, 8 Newton iterations, the tree's live deadline, and at most 64 stored
certificates. A per-node certificate is stored only if it raised that node's
bound. The whole AL path, including the stored-certificate checks, runs only
while its accumulated time is at most 10% of the tree's elapsed time plus
50 ms. The per-node throttle counts raised bounds, not certifications. These
three limits came from the panels (§4.4). The target used to stop early is `inc - allowance`, with the
allowance read from `gap_closed`'s parameters.

Counters in `SpatialTreeResult.al` are exposed as `tree/al_*` in
`solver_stats`: `attempts`, `certified`, `node_attempts`, `node_certified`,
`node_certified_kkt`, `region_attempts`, `region_certified`, `improved`,
`fathoms`, `cache_fathoms`, `declined`, and `time_s`.

## 2. Tests

All runs were targeted; no project-wide suite was run locally.

`cd discopt-al/crates/discopt-core && cargo test --release --lib al_bound`: 14
passed (the 7 AL tests listed below plus 7 unrelated tests whose names contain
`al_bound`).

| Test | What it checks | Executed checks |
| --- | --- | --- |
| `phi_gradient_matches_finite_differences` (a) | `∇Φ` against central differences, and interval enclosures of `Φ` and `∇Φ` containing the floating-point values, over 12 term families with random multipliers, `ρ`, `σ`, regions and points | asserts ≥ 2,000 gradient components (600 trials) |
| `hessian_lower_bound_holds_at_random_points` (b) | `H(z) - M ⪰ 0` (Cholesky of `H - M + 1e-9·max|·|·I`) at 3 random points of each of 1,200 random regions, all 12 families, random multipliers and `ρ` | asserts ≥ 3,000 |
| `pd_certificate_rejects_indefinite_and_singular_matrices` (c) | 1,000 matrices with a negative eigenvalue (relative `-1e-11 … -1e-1`) or an exactly zero one are never accepted; at least 450 of 500 clearly PD ones are accepted | asserts ≥ 1,000 rejections |
| `certified_bound_never_exceeds_feasible_objective_or_phi` (d) | 3,000 random instances (random or KKT multipliers): every certificate's bound over 20 random sub-boxes stays at or below `cᵀz` for feasible points sampled in each sub-box | asserts ≥ 300 certified regions and ≥ 1,000 feasible checks |
| `certified_tangent_underestimates_phi_on_region` (d') | Directly from convexity: the certified tangent at a random anchor stays at or below `Φ(z)` at random `z` of the region | asserts ≥ 300 certified and ≥ 3,000 checks |
| `exact_on_small_boxes_around_a_regular_optimum` (e) | Toy `min -x0 - x1, w0 + w1 <= 2, w_i = x_i²`: the KKT fit recovers `λ = 1/2`, `μ = -1/2`; regions of radius `1e-3`, `1e-2`, `5e-2` certify, and the bound lies in `[-2 - 1e-9, -2]`; a sub-box excluding the optimum stays `>= -2 - 1e-9` | 3 regions |
| `lp_multipliers_have_kkt_signs` | Node-LP multipliers on a small box at the optimum: `λ ≈ 1/2`, `μ_t ≈ -1/2` (checks the sign derivation) | 1 |
| `tree_with_al_bound_fathoms_and_agrees` | Full tree on the toy with the optimal value seeded: the same optimum, bound in `[-2 - 1e-7, -2]`, `al.fathoms > 0`, 9 → 5 nodes | 1 |

The 12 families are `EnvTerm::{Bilinear, Monomial(3), AffineSquare, Sqrt}`,
`BlfTerm`, univariate forms `Square, Exp, Log, Entropy, Pow(2.5), Pow(-1)`, and a
factorable chain (`w0 = sqrt(x0 + x1)`, `w1 = w0·x2`).

**Mutation checks** (to confirm the probes can fail). Removing the `-K_r(aaᵀ + bbᵀ)`
terms made (b) and (d') fail. Making `certify_pd` ignore both the Cholesky failure
and the residual test made (c), (d) and (d') fail. The source was restored after
each check.

Other targeted runs: `cargo test --release --lib spatial` gave 67 passed (the
existing kernel and tree tests). `pytest python/tests/test_al_bound.py` gave 1
passed: the nonconvex toy `min -x - y + 0.5xy, x² + y² <= 2` at
`gap_tolerance=1e-7` reaches the same optimum `-1.5`, has `tree/al_fathoms > 0`,
and uses fewer nodes (295 → 227 in development). After the merge of
`perf/broad-20261009`, `pytest python/tests/test_al_bound.py
python/tests/test_native_probe_first.py` gave 5 passed. `cargo fmt` was applied to
`al_bound.rs`; the existing format differences in `spatial_tree.rs` predate this
branch. `cargo clippy` is not installed on this machine.


## 3. Measurement

All panels: 60 s per instance; `run_panel.py`, each instance in its own process,
with a hard kill at 180 s; 7 workers per arm; both arms launched concurrently
from **one frozen build** each. Each frozen build is a copy of the worktree's
`python/` directory (with the `.so`) under `/home/sgusev/frozen/al-<commit>`,
plus a venv copy whose `discopt.pth` points at it. Every record's
`discopt_file` was checked against the frozen path. The box was shared with
other jobs: load average 20–73 during the runs. Wall-clock ratios are therefore
indicative only. Node counts and statuses are the primary evidence. Analysis:
`al/al_compare.py OFF ON` (classes from `bench/analyze.py`; WRONG means an
`optimal` claim worse than the reference, or a bound above the reference primal
bound).

### 3.1 Primary: new baseline (perf/broad-20261009 @ 99387699 merged), 180 native models

Build `0bd00d17` (the time-budgeted version, `runs/al3-native-{off,on}`). The
pre-budget build `32e3b226` (`runs/al2-native-*`) gave the same picture.

| | OFF | ON |
| --- | --- | --- |
| solved / limit / no incumbent | 146 / 30 / 4 | 146 / 30 / 4 |
| WRONG | 0 | 0 |
| flips | — | none |
| SGM time (shift 1 s), 146 common solves | 1.428 s | 1.458 s (ratio 1.022) |
| nodes, 144 common native solves | 38,978 | 38,725 (fewer on 8, more on 0) |
| al2 build: SGM ratio / nodes | | 1.000 / 38,887 → 38,729 |

Fewer nodes: st_e25 45 → 27, pooling_adhya2tp 286 → 191, ex4_1_6 86 → 68,
mathopt5_8 57 → 49, st_e23 25 → 22, fuel 53 → 47, st_e18 9 → 8, hydro
2,223 → 2,119. The SGM ratio of 1.022 comes almost entirely from
pooling_adhya2tp. Its OFF arm finished inside the native probe phase in 1.7 s;
the al2 OFF arm, running identical OFF code, needed 14.8 s. The AL path spent
0.01 s on that instance in the ON arm. The al2 pair, with the same code apart
from the budget, gave ratio 1.000.

AL counters, 174 ON records that reached the native tree: attempts 6,185
(per-node 5,360, region 825); certified 383 (per-node 207, of which 1 used the
incumbent-KKT multipliers; regions 176); bound raised on 78 nodes; fathoms 36
(hydro 32, fuel 2, st_e25 2); fathoms by a stored certificate alone 0; total AL
time 2.3 s. 63 instances certified at least once without any fathom.

### 3.2 panel100 with `DISCOPT_NATIVE_EXT=1 DISCOPT_NATIVE_NLP_PRIMAL=1` (both arms), new baseline, 692 models

| build | OFF solved | ON solved | WRONG | SGM ratio (common solves) | nodes, common native solves |
| --- | --- | --- | --- | --- | --- |
| `32e3b226` (no budget), `runs/al2-p100ext-*` | 427 | 428 | 0 | 0.997 (427 common) | 223,073 → 222,145 (225 solves) |
| `0bd00d17` (budget), `runs/al3-p100ext-*` | 416 | 415 | 0 | 1.014 (414 common) | 140,528 → 139,645 (223 solves) |

The two OFF arms run the same code but differ by 11 solved instances; that
difference is machine load (the al3 pair ran at load ≈ 50). The flips in the
al3 pair were checked one by one:
- autocorr_bern35-35fix, autocorr_bern40-40, autocorr_bern55-14,
  autocorr_bern60-15 and hadamard_7 (limit/error → no bound): the ON arm made
  0 AL attempts on 1 node. The OFF arm's bound exists only because that process
  overran to 161–172 s (or was killed) while the root fallback ran. This is
  wall-clock variance, not the AL path.
- smallinvDAXr5b150-165, cvxnonsep_pcon30r and edgecross10-050 ran on
  non-native routes (convex MINLP, Python tree, HiGHS MILP), where the flag is
  never read.
- ortez and polygon50 (no incumbent → limit) also made no AL attempts.
- **ex6_2_6** went from limit to solved (51.0 s; 35,737 → 30,361 nodes; 653 AL
  fathoms). It also went from limit to solved in the al2 pair (46,080 → 30,361
  nodes, 40.7 s).

The AL path never caused a lost bound. Fathoms (al3): ex6_2_6 653, ex6_2_8 71
(12,767 → 12,023 nodes), hydro 32, ramsey 6 (147 → 65 nodes), fuel 2, st_e25 2.

### 3.3 Secondary: old baseline (`e749e113`, absolute gap 1e-4), 180 native models

Build `3615da19`, `runs/al-native-{off,on}`. Solved 142 = 142, 0 WRONG, 0 flips,
SGM ratio 0.996. Nodes on 140 common native solves: 47,557 → 41,990 (−11.7%;
fewer on 12, more on 2). Almost all of the reduction is hydro, 10,253 → 4,421
with 444 AL fathoms (16.3 s → 9.4 s), plus fuel 145 → 83. The two increases,
pooling_adhya2tp 461 → 871 and mathopt5_7 44 → 61, are search-order effects: a
raised bound reorders the best-first queue. The absolute 1e-4 gap test is
tighter for large `|U|`, which is why the AL bound mattered more there. The new
abs-OR-rel test already removed most of that endgame (hydro 10,253 → 2,223
nodes without the AL bound).

### 3.4 Endgame-heavy instances, per-instance counters (primary panel, al3 build)

Format: `nodes OFF/ON`; AL `attempts/certified (per-node, region)/fathoms/time s`.

| instance | class | nodes | AL |
| --- | --- | --- | --- |
| pooling_adhya1pq | solved/solved | 1811/1811 | 119/1 (0, 1)/0/0.018 |
| pooling_adhya2pq | solved/solved | 587/587 | 103/1 (0, 1)/0/0.016 |
| pooling_adhya3pq | solved/solved | 365/365 | 72/1 (0, 1)/0/0.028 |
| pooling_adhya2tp | solved/solved | 286/191 | 68/1 (0, 1)/0/0.010 |
| pooling_adhya4tp | solved/solved | 471/471 | 73/1 (0, 1)/0/0.034 |
| st_m1 | solved/solved | 2021/2021 | 227/1 (0, 1)/0/0.036 |
| st_qpc-m3a | solved/solved | 157/157 | 49/1 (0, 1)/0/0.024 |
| st_rv2 / st_rv3 / st_rv7 | solved | 71 / 329 / 337, unchanged | 14 / 35 / 6 attempts, 1 region cert each, 0 fathoms |
| st_rv8 | solved | 268/268 | 0 attempts |
| st_rv9 | solved | 765/765 | 210/1 (0, 1)/0/0.090 |
| st_fp7a–d / st_fp7e | solved | unchanged | ≤ 14 attempts, 0 fathoms / 0 attempts |
| ex2_1_9 | solved/solved | 11581/11581 | 230/1 (0, 1)/0/0.031 |
| nvs17 | limit/limit | 56506/57153 | 264/1 (0, 1)/0/0.069 |
| pooling_adhya1stp | limit/limit | 5036/4993 | 110/1 (0, 1)/0/0.030 |
| pooling_adhya2stp | solved/solved | 841/841 | 194/1 (0, 1)/0/0.050 |
| tanksize | limit/limit | 11955/12467 | 392/0/0/0.098 |
| nous2 | limit/limit | 2683/2681 | 216/1 (0, 1)/0/0.070 |
| hydro | solved/solved | 2223/2119 | 1094/44 (43, 1)/32/0.149 |
| fuel | solved/solved | 53/47 | 23/3 (2, 1)/2/0.002 |

From panel100 with `NATIVE_EXT` (al3): house 159/159 nodes (75 attempts, 3 region
certificates, 0 fathoms); bayes2_20 and bayes2_30 at the time limit with 0
fathoms; ex8_4_4 at the time limit (320 attempts, 1 certificate, 0 fathoms);
ex8_4_5 and ex8_4_6 do not reach the native tree.

### 3.5 Tight tolerance (`gap_tolerance=1e-8, abs_gap_tolerance=1e-9`), one run per arm

Final build `ba3a3450` (frozen as `al-ba3a3450`), default native route, 60 s,
load ≈ 20. Script `/tmp/alw/tight.py` (records checked against the frozen path).

| instance | OFF | ON | AL attempts/certified/fathoms |
| --- | --- | --- | --- |
| hydro | time limit, 46,011 nodes, 60.7 s | **optimal**, 6,271 nodes, 10.4 s | 1899/1126/575 |
| ex2_1_9 | feasible, bound −2.31, 60.3 s | **optimal**, 11,917 nodes, 13.3 s | 374/120/66 |
| fuel | optimal, 249 nodes | optimal, 134 nodes | 90/63/17 |
| ex4_1_6 | optimal, 167 nodes | optimal, 74 nodes | 35/25/1 |
| st_fp7a | optimal, 163 nodes | optimal, 163 nodes | 15/2/1 |
| pooling_adhya1pq | limit, 5,950 nodes | limit, 6,123 nodes | 263/6/2 |
| st_qpc-m3a | limit, 7,272 nodes | limit, 7,247 nodes | 3210/61/27 |
| pooling_adhya2pq / 2tp / 4tp, st_m1, st_rv2/3/9 | unchanged status and nodes | unchanged | 0 fathoms |

All bounds stayed at or below the objectives. This is one replicate on 14
instances, not a panel. A tight-tolerance panel is the measurement that would
decide graduation.

## 4. Failures, limitations and findings

### 4.1 Where certification fails, and why (the main finding)

- **Wide endgame boxes.** See the summary. The AL Hessian bound loses
  `ρ·range(h)` on each product or univariate term, and that range grows with the
  box width. The LP's McCormick error shrinks quadratically with width, so in
  the native kernel the LP usually closes a node at the default tolerance before
  the box is narrow enough to certify. The ε-independent endgame of Corollary 6
  only shows up when the tolerance is tight (§3.5).
- **Concave QPs at vertices (st_rv*, st_m1, st_qpc-m3a).** A `w = x²` term with
  the objective on `w` gives a 2×2 Hessian block of determinant `-2ρ`. Only
  active bounds or rows remove that direction. Bound terms need
  `ρ_b < ν/w_k`, so they work only on narrow boxes. Exclusion regions do certify
  here at radius 1e-4, but nodes never fit inside them.
- **Multiplier accuracy at absolute tolerances.** With the old absolute 1e-4 gap
  on `|U| = 4.6e5` (st_m1), the region bound must be exact to `2e-10` relative.
  Node-LP multipliers left about 7.7 of loss. The NNLS KKT fit reduced that to
  0.058, and method-of-multipliers updates to 0.034, still far above 1e-4.
- **Source comparison.** Node-LP multipliers certified most per-node attempts
  (206 of 207 on the primary native panel). Incumbent-KKT multipliers certified
  333 per-node attempts on panel100, after the node-LP multipliers had failed
  (ex6_2_6 223, mathopt4 69, ex1252 26), and every exclusion region. A KKT refit at the region minimizer helped at large `ρ` (pooling
  reached its target at `ρ = 2.4e3`) and diverged at small `ρ`. The code
  therefore falls back to the first-order update when a refit does not raise the
  bound.

### 4.2 Cost defects found by the panels and fixed

- bayes2_20 (panel100, no budget): 18 s of AL time in a 62 s run, with 352
  certifications and no raised bound, because the throttle counted
  certifications. Fixed by throttling on raised bounds plus the 10% time budget
  (`0bd00d17`); after the fix bayes2_20 used 1.5 s.
- mathopt4 (panel100): 12.2 s of AL time over 286 attempts, because 64 stored
  certificates that never raised a bound were checked at all 100k nodes outside
  the budget. Fixed in `ba3a3450` by storing only per-node certificates that
  raised a bound and budgeting the cache checks. The re-run used 1.0 s. This
  last fix only reduces cost and was not re-run on the full panels: no fathom on
  any panel came from a stored certificate except 1 on the old baseline, so
  bounds and node counts are expected to be unchanged.
- No exception, deadline overrun or lost bound was traced to the AL path.

### 4.3 Other limitations

- Columns with bounds of magnitude ≥ 1e15, regions with more than 200 non-fixed
  columns, and terms that are not `C²` on the box (`sqrt`, `log` or entropy with
  an argument interval reaching 0; non-integer powers at `t <= 0`) are declined.
- The αBB term and the bound terms are extensions beyond `theory.md`. Both are
  ≤ 0 on the region, which the validity tests exercise.
- The incumbent anchor is lifted by recomputing term outputs. Linear-definition
  auxiliary columns keep the current node-LP value, so the KKT fit at a seeded
  anchor can be inexact.
- Timing numbers carry heavy contention. The node counts and statuses are the
  reliable evidence, and §3.5 is a single replicate.

### 4.4 Theory issues (`theory.md` not edited)

The adversarial review already records the false claims: Theorem 5's uniform
radius, Proposition 7, the monotone-anchor remark, and the gap in Lemma 4's
proof. The implementation adds three practical observations:

1. The certificate in §3, "Cholesky of `H_c - τI` with `τ` above Rump's
   bound", is replaced here by an explicit residual-bounded test (§1.4). It is
   sound without any backward-error theorem.
2. Corollary 6's premise that endgame boxes shrink to `z*` in every coordinate
   does not hold in the kernel's actual endgame at practical tolerances (§4.1).
   The cluster is resolved by the LP while some coordinates are still wide.
3. §6's "bound terms from reduced costs" needs `ρ_b < ν/w`, or the bound term
   leaves its active regime inside the box and must be dropped from the
   certificate. Without bound terms, Theorem 5's Hessian (which includes active
   root bounds) is not the Hessian being certified.

## 5. Reproduce

```
# build (worktree discopt-al, branch perf/al-bound)
cd discopt-al && VIRTUAL_ENV=/home/sgusev/venvs/discopt-al PATH=/home/sgusev/venvs/discopt-al/bin:$PATH maturin develop --release
cd crates/discopt-core && cargo test --release --lib al_bound && cargo test --release --lib spatial
/home/sgusev/venvs/discopt-al/bin/python -m pytest python/tests/test_al_bound.py -q
# panels (frozen venv per build)
cd research-20261009-broad/bench
PANEL_PY=/home/sgusev/venvs/frozen-al3/bin/python python3 -u run_panel.py run --list native.txt --out runs/al3-native-on --time-limit 60 --workers 7 --env DISCOPT_AL_BOUND=1   # and =0 for -off
PANEL_PY=... run_panel.py run --list panel100.txt --out runs/al3-p100ext-on ... --env DISCOPT_AL_BOUND=1 DISCOPT_NATIVE_EXT=1 DISCOPT_NATIVE_NLP_PRIMAL=1
python3 ../al/al_compare.py runs/al3-native-off runs/al3-native-on
```

Commits on `perf/al-bound`: `83c918e4` (module, tree hook, tests, flag),
`3615da19` (work caps), `32e3b226` (merge of perf/broad-20261009), `0bd00d17`
(time budget, usefulness throttle), `ba3a3450` (budgeted cache checks), and `7bb6b08e` (flag decision and audit
row).
