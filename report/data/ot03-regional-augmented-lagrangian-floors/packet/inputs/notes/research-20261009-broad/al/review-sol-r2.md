# Second-round adversarial review of the AL theory and implementation

Review date: 9 October 2026. Theory: `theory.md`, revision 2. Implementation reviewed on `discopt-al` branch `perf/al-bound` at `7bb6b08e`. I did not edit the theory or implementation.

## Main findings

Revision 2 repairs the two false round-1 results. The fixed-`ρ` neighbourhood in Theorem 5 is valid, and Proposition 7 now has the right strong-convexity loss coefficient. The tangent-anchor, factorable-chain, LP-dual-convergence, and nonsmooth-switch objections are also addressed in the mathematical text.

The implementation is **not yet a certified lower-bound path**. I reproduced a public-model input for which `al_bound` returns `Certified` and a bound above the exact feasible objective. Independently, the claimed rounding radius for Hessian entries fails after an intermediate product becomes subnormal. A two-by-two reproduction of the accumulator and PD test accepts an indefinite exact matrix. These findings concern soundness, not just bound quality; the tree uses the AL result to fathom nodes.

## 1. Mathematical verdicts

| Statement | Verdict | Reason or required fix |
| --- | --- | --- |
| Lemma 1 | **CORRECT** | The derivative is `(λ+ρs)_+`; the PHR function is `C¹`, convex, nondecreasing, and nonpositive for `s≤0`. |
| Corollary 2 | **CORRECT** | Every inequality and root-bound term is nonpositive at a feasible point; equality terms vanish. The infeasible-node case uses `v(B)=+∞`. |
| Lemma 3 and the exclusion-region formula | **CORRECT** | Convexity on the whole certified box `N` supports a tangent from an anchor in `N` on every subbox `B⊆N`, even when the anchor is outside `B`. An approximate minimizer does not by itself quantify the tangent loss; use the computed `E(B)` for that. |
| Lemma 4 | **CORRECT** | Local Lipschitz continuity of the gradient makes the almost-everywhere PSD Hessian argument valid by mollification. This fixes the round-1 line-segment gap. |
| §3 mathematical certificate | **CORRECT**, conditional on the stated rigorous enclosures | Omitted PHR row/bound Hessians are PSD where present; the symmetric entrywise error has spectral norm at most its maximum absolute row sum. The residual-Cholesky route proves `λ_min(H_c)≥τ` if its residual and singular-value bounds are rigorous. This is a statement about an exact certificate; the code does not meet it for all finite inputs, as shown below. |
| Theorem 5, including (3) and the uniform *value* radius | **CORRECT** | Strict complementarity fixes each regime for each fixed `ρ`; LICQ and SOSC give positive curvature on `ker J`, and a sufficiently large fixed penalty supplies curvature transverse to it. At `z*`, stationarity makes `g=0`, so `E(B)=Φ(z*)=cᵀz*` for **every** `B⊆N_ρ`. This does not say `E(B)=min_B Φ` when `B` excludes `z*`. Every PHR term is nondecreasing in `ρ` at fixed `z,θ*`, so the strict value inequality on `N_{\barρ}` persists for larger `ρ`; the convexity/regime radius need not persist. |
| Corollary 6 | **CORRECT WITH FIXES** | The infinite-path contradiction and König's lemma prove a finite `ε=0` tree. State explicitly that each node has the same children and lower-bound evaluation for every `ε`, with only the pruning threshold changing; then every `ε>0` tree is a subtree of the finite `ε=0` tree. Also assume finite work per processed node. A branching rule merely described as “independent of `ε`” should be read in this pathwise sense. The result remains an exact-arithmetic idealization, not a theorem about the current approximate anchors. |
| Proposition 7 | **CORRECT** | Under the fixed-regime assumption, perturbing active multipliers adds `Δ_AᵀG(z)`, while each inactive PHR term is the constant `-λ_I²/(2ρ)`. Strong convexity gives `(m/2)‖z-z*‖²`; `‖G(z)‖≤M‖z-z*‖`; minimizing the resulting quadratic gives precisely `M²‖Δ_A‖²/(2m)`. For a useful finite estimate, say `M<∞` explicitly. The constant-regime assumption is essential to the displayed identity. |
| §7 LP multipliers | **CORRECT** as candidate construction | Under `[A\ I](z,s)=b`, reduced costs are `c-Aᵀy`, so `λ=max(0,-y)` and `ν⁻=max(0,rc)`, `ν⁺=max(0,-rc)` have the stated signs. Owned envelope rows provide only a candidate `μ_t`; downstream terms must contribute through the full lifted KKT derivative. The section correctly withdraws unconditional convergence of LP duals to KKT multipliers. |

Two small checks clarify the corrected claims. For `Φ(x)=x²`, anchor `z*=0`, and `B=[0.1,0.2]`, Theorem 5(3) gives `E(B)=0` although `min_B Φ=0.01`: its equality is an exact incumbent-level bound, not an exact subbox minimum. For the round-1 nonlinear example, `min x-w` subject to `-x≤0`, `w=x²`, `ρ=4`, and active multiplier perturbation `Δ=0.01`, minimization on `[-0.02,0.02]²` gives `-2.5×10⁻⁵` at approximately `(x,w)=(0.005,0.000025)`. The old `1/(2ρ)` bound would assert `≥-1.25×10⁻⁵` and is false. On this box, Gershgorin gives `m≥1.68`, while `M²<1.041`, so the corrected Proposition 7 allows a loss of about `3.10×10⁻⁵` and holds. SciPy differential evolution reproduced the analytic minimum.

## 2. Implementation soundness

### 2.1 A certified bound above a feasible objective: inexact form merging

[`Form::new`](../../discopt-al/crates/discopt-core/src/bnb/al_bound.rs) merges repeated column coefficients with ordinary binary64 addition (`al_bound.rs:109–118`). This can change the real affine form. The PyO3 univariate-term decoder checks index ranges and array lengths but does not reject repeated indices (`spatial_bindings.rs:87–114`); the public Rust `SpatialKernelSpec` permits them as well.

Concrete singleton node: `x=w=1`, objective `0`, and the lifted equality

`w = (10¹⁶x + x − 10¹⁶x)²`.

The exact argument is `x`, so this node is feasible and its minimum is `0`. Give the univariate square term `cols=[0,0,0]`, `coeffs=[1e16,1,-1e16]`, and candidate term multiplier `μ=1`. Sequential binary64 merging in `Form::new` makes the coefficient **zero**, so the AL evaluator sees `h=w−0=1` instead of the true `h=0`. A temporary Rust program using the public `AlModel::new` and `al_bound` APIs returned `status=Certified`, `bound=1.00000014999999998`, above the exact feasible objective `0`. With all columns fixed, `certify_pd` correctly treats convexity on that singleton as vacuous; the failure is the changed equality, not the PD test.

The ordinary Python producer emits BLF and univariate forms from dictionaries, so it appears to give unique term indices on its usual path. That narrows this witness's reach; it does not repair the public native/PyO3 contract, and fixed rows arrive through CSR data without a duplicate-index check in the AL model. The smallest sound fix is to **decline AL model construction when any affine form has duplicate columns or mismatched column/coefficient lengths**. Exact coalescing with a certified coefficient enclosure is another option. A regression test should assert `bound≤0` or refusal on the singleton above.

### 2.2 The matrix rounding radius is false after subnormal intermediate products

The Loewner formulas for univariate and product terms in `assemble` are algebraically sound, including shared auxiliary operands (`al_bound.rs:1572–1628`). The defect is in [`SymAcc::rank1`, `SymAcc::sym`, and `SymAcc::radius`](../../discopt-al/crates/discopt-core/src/bnb/al_bound.rs) (`al_bound.rs:592–630`). They form `cv=coef*vp`, then `cv*vq`, and bound the error by a relative `γ`-style radius plus `2⁻¹⁰⁰⁰`. That relative bound needs normal intermediate products. A subnormal `cv` can lose significant digits, which the later multiplication by a large `vq` amplifies; the absolute floor is then far too small.

Using binary64 inputs `coef=1e-250`, `vp=1e-70`, `vq=1e100` in a `sym` off-diagonal contribution gives:

| Quantity | Value |
| --- | ---: |
| Computed `(coef*vp)*vq` | `9.99988867182683113e-221` |
| Exact product of the three binary64 inputs | `1.00000000000000007e-220` |
| Absolute error | `1.113281731695288e-225` |
| `SymAcc::radius` for this one contribution | `1.998381194866273e-235` |

Thus the true entry is outside the claimed enclosure by a factor exceeding `5×10⁹`. This is not just a conservative-proof omission. Put that computed contribution, with negative sign, off diagonal in a two-by-two `SymAcc` matrix with diagonal entries `1e-250` and `9.9999e-191`. Its computed determinant is `+1.22655e-445`; the exact matrix defined by the same input factors has determinant about `-1.00000e-445`. A standalone Rust reproduction of the source accumulator and `certify_pd` arithmetic accepted it (`s=6.33159e-14`, residual bound `6.46545e-15`). The exact matrix is indefinite. This reproduces a failure of the claimed **general PD verifier**; I have not constructed this particular two-by-two matrix through an entire `SpatialKernelSpec` and `assemble` call.

Once `SymAcc::radius` fails, `τ` is not an upper bound on the scaled matrix perturbation, so the subsequent Cholesky residual check cannot certify every Hessian in the enclosure. The residual argument itself is valid if the initial entry enclosures are valid. Replace matrix-entry accumulation by directed interval products and sums, or reject every operation with potentially amplifiable subnormal intermediates and prove a bound for the remaining path. Until then, a successful `certify_pd` must not authorize pruning.

There is a second portability precondition: atom enclosures for `exp`, `log`, entropy, and noninteger `powf` use a fixed `LIB_ULPS` widening based on an asserted platform-libm error bound (`directed.rs:370–385`). The source does not establish that bound for every supported platform. I found no failing transcendental value on this machine; this is a separate proof obligation for a portable “rigorously rounded” claim.

### 2.3 Checks that match the soundness argument

- **Active rows and bounds:** `assemble` retains an inequality rank-one Hessian only after a directed lower test proves `λ+ρs>0` over the whole region (`al_bound.rs:1633–1640`). Region-bound terms similarly require a directed proof of `ν−ρ_b width>0` (`al_bound.rs:1645–1666`). Dropping uncertain row curvature is safe.
- **Full lifted derivatives:** `Form` uses structural-column indices, including auxiliary operands. `value_grad`, `anchor`, and the Hessian lower matrices include those operands and the output `w`; the product and chain formulas have the correct signs. The three-pass `lift_point` is only a starting-point heuristic.
- **Tangent evaluation and reuse:** `anchor` encloses `Φ(z̃)` and each gradient component; `AlCert::bound_on` uses directed endpoint differences, interval products, and downward sums (`al_bound.rs:1033–1200`). It checks `B⊆N` for **every structural column**, including auxiliaries. The tree passes `lp.l/u[..n_cols]` to this check (`spatial_tree.rs:1142–1148`). Conditional on sound atom enclosures and a sound convexity certificate, the cache logic is valid even for descendants excluding the anchor.
- **Multipliers:** LP-row, equality-pair, root/region-bound, and term-multiplier signs agree with the stated `[A\ I]` convention (`al_bound.rs:325–389`). Term provenance comes from `term_row_start`; downstream chain effects enter the KKT refit through full gradients (`al_bound.rs:1815–1951`). Numerical multipliers affect tightness only when the model identity and convexity certificate are sound.
- **Relation to the endgame theorem:** Projected Newton supplies an approximate anchor, and the optional `αBB` term lowers `Φ(z*)` at an interior optimum when `σ>0`. Therefore the implementation does not inherit Theorem 5's exact `E(B)=U` or Corollary 6's `ε`-independent node bound. These are explicit ideal assumptions in the revised theory, not a new mathematical contradiction.

The tree takes `max(LP bound, AL bound)` and may immediately fathom (`spatial_tree.rs:1131–1268`). The duplicate-form witness is therefore an actual path by which an AL result can exceed the true node minimum; the PD witness removes the claimed universal convexity guarantee as well. The opt-in setting of `DISCOPT_AL_BOUND` limits exposure but does not make an enabled certificate sound.

## 3. Novelty against the cited literature

[Rockafellar (1974)](../../literature/papers/rockafellar1974-augmented-lagrange-multiplier-functions-and/fulltext.md) contains the inequality PHR augmented Lagrangian and cites the strict-complementarity/SOSC local saddle result. [Neumaier (2004), Theorem 15.1](../../literature/papers/neumaier2004-complete-search-in-continuous-global/fulltext.md) already verifies a KKT point by convexity of a generalized AL on a box, recommends interval convexity checks, and describes exclusion boxes near local minima to fight clustering. [Birgin, Floudas, and Martínez (2010)](../../literature/papers/birgin2010-global-minimization-using-an-augmented/fulltext.md) combine AL subproblems with `αBB` convex underestimation and global branch-and-bound. [Du and Kearfott (1994)](../../literature/papers/du1994-the-cluster-problem-in-multivariate/fulltext.md), [Wechsung et al. (2014)](../../literature/papers/wechsung2014-the-cluster-problem-revisited/fulltext.md), and [Kannan et al. (2017)](../../literature/papers/kannan2017-the-cluster-problem-in-constrained/fulltext.md) analyze when ordinary relaxations do or do not create clusters, including cases where sufficiently accurate second-order bounds avoid them.

Theorem 5, Proposition 7, and Corollary 6 are useful explicit consequences of standard local AL theory, strong convexity, and finite-tree reasoning; I would not present them as independently novel theorems. The plausible contribution is an **engineering combination** in this LP-based lifted solver: candidate multipliers from node LPs/KKT fitting, a certified tangent cached over subboxes, and measured impact on MINLPLib. Neumaier's exclusion-region idea and Birgin et al.'s AL/`αBB` pairing substantially narrow any first-use claim. The current `implementation.md` still has a results placeholder, but [`flag-retirement-audit.md`](../../discopt-al/docs/dev/flag-retirement-audit.md) reports a 180-model default-tolerance native panel with 0 flips and 38978 → 38725 nodes on common solves, plus tight-tolerance gains such as hydro's 46011 → 6271 nodes. I did not independently rerun those panels; they support a practical effect in some endgames, not a mathematical priority claim. The “rigorously rounded” part of the contribution cannot be claimed until the two soundness defects above are repaired and retested. I did not survey beyond the specified local corpus, so I make no priority claim over all prior solvers.

## Targeted checks run

- `cargo test --release --lib al_bound::tests` in `discopt-al/crates/discopt-core`: **8 passed**, 914 filtered out. These tests did not cover repeated form indices or amplified subnormal matrix products.
- `python3` with NumPy and SciPy: minimized the Proposition 7 example, checked the Hessian and residual-Jacobian constants, and checked the off-minimizer-box tangent example.
- `python3` with `decimal.Decimal.from_float`: compared the exact product of binary64 inputs with `SymAcc::radius`, and compared the exact and accumulated two-by-two determinants.
- Temporary Rust programs under `/tmp`: one called the public `AlModel::new`/`al_bound` API for the feasible singleton; one reproduced the source accumulator/PD arithmetic for the indefinite two-by-two matrix. No repository code was changed for either probe.
- Read only the named theory, implementation, relevant native/binding/producer code, and specified local papers. No project-wide verification or CI checks were run.
