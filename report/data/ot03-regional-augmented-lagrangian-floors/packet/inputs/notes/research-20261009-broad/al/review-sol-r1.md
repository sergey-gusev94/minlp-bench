# Adversarial mathematical review of `theory.md`

Review date: 9 October 2026. I reviewed the stated mathematical claims, the [prior-art survey](../literature-dual-bound-survey.md), the cited local papers, and the lifted kernel's documented term structure. I did not edit the draft or code.

## Verdicts at a glance

| Claim | Verdict | Main issue |
| --- | --- | --- |
| Lemma 1 | **CORRECT** | The PHR scalar facts hold. |
| Corollary 2 | **CORRECT** | Includes infeasible nodes with the usual `inf ∅ = +∞` convention. |
| Lemma 3 | **CORRECT WITH FIXES** | The lemma holds; the following assertion that a “better” anchor always tightens the tangent is false. |
| Lemma 4 | **CORRECT WITH FIXES** | The result holds, but Rademacher's theorem in the ambient space does not justify its stated line-segment proof. |
| §3 interval/Cholesky certificate | **CORRECT WITH FIXES** | The Loewner and row-sum tests are sound with rigorous enclosures; the stated floating-point Cholesky step is not a certificate as written. |
| Theorem 5 | **FALSE** | No positive radius can keep the Hessian defined and positive definite for *every* sufficiently large `ρ`. A fixed-radius value-exactness statement can be recovered. |
| Corollary 6 | **CORRECT WITH FIXES** | It needs precise convergence and branching assumptions, an exact incumbent and multipliers, and exact or certified node bounds. It does not follow for arbitrary tangent anchors. |
| Proposition 7 | **FALSE** | The `1/ρ` dual-gradient Lipschitz constant and resulting loss bound fail under the theorem's assumptions. |
| §6 LP multiplier construction | **CORRECT WITH FIXES** for validity; **FALSE** for unconditional convergence | LP duals are admissible candidate multipliers. Their convergence to root KKT multipliers and the claimed stationarity match need extra hypotheses and full chain derivatives. |

## Lemma 1 — **CORRECT**

For `s ≤ 0`, both PHR regimes give `ψρ(s;λ) ≤ 0`. Its derivative is `(λ+ρs)_+`, which is continuous and nondecreasing, so `ψρ` is `C¹`, convex, and nondecreasing. The proof's composition sentence should say that squaring is nondecreasing **on the nonnegative range** of the positive-part map; the displayed derivative already proves the result directly. Equality penalties vanish at feasible points.

## Corollary 2 — **CORRECT**

Every row and applicable box-bound PHR term is nonpositive at a feasible point, and each equality term is zero. Thus `Φ(z) ≤ cᵀz` there, and `inf_B Φ ≤ v(B)`. A root-box bound is a valid constraint at every descendant `B ⊆ X`. If `P(B)` is infeasible, the inequality holds with `v(B)=+∞`. The box needs to be nonempty, as throughout the draft.

## Lemma 3 — **CORRECT WITH FIXES**

The tangent formula and its equality at a box minimizer are correct. The sentence after the proof, “A better `y` only makes it tighter,” is not generally true if “better” means a smaller `Φ(y)` or a point closer to the minimizer. For example, on `[-1,1]²`, take `Φ(x_1,x_2)=x_1²+100x_2²`. At `y=(1,0)`, `Φ(y)=1` and `T(y;B)=-3`; at `y=(0,0.08)`, `Φ(y)=0.64` but `T(y;B)=-16.64`. Remove that monotonicity assertion. A box minimizer is an optimal anchor, but improvement at arbitrary trial points must be measured by `T` itself.

Also, Corollary 6 uses `min_B Φ`, whereas the proposed inexpensive node procedure uses `T(y;B)`. These differ in the crucial zero-gap case. For `Φ(x)=x²`, `B=[-a,a]`, and `y=a`, one gets `min_B Φ=0` but `T(y;B)=-3a²<0` for every `a>0`. An arbitrary in-box tangent cannot give the claimed exact endgame. A tangent at the *exact stationary point* `z*` gives the constant `cᵀz*` throughout a known convex neighborhood, even for a node `B` that excludes `z*`, because the supporting-plane inequality holds on the neighborhood. Alternatively, minimizing `Φ` over each box makes the tangent exact but is a different, more expensive operation.

## Lemma 4 — **CORRECT WITH FIXES**

The theorem is true for a `C^{1,1}_{loc}` function on an open convex set: an almost-everywhere positive-semidefinite Hessian implies convexity. The proof has a gap. An ambient null set can contain an entire specified line segment, so Rademacher's theorem in `Rⁿ` does **not** imply that the ambient Hessian exists almost everywhere *along every segment*. A segment can lie in a PHR switching hyperplane.

A short repair is to mollify `Φ` on compact subsets of the open domain. Since its gradient is locally Lipschitz, the distributional Hessian equals its almost-everywhere Hessian. Convolution preserves positive semidefiniteness, so each smooth mollification is convex. The mollifications converge uniformly on compact subsets; hence `Φ` is convex. Equivalently, first prove the line inequality on generic parallel segments and pass to a segment in a switching hyperplane by continuity. `C¹` matching across the hyperplanes is essential; a piecewise `C²` function with a downward jump in its first derivative would not qualify.

For this `Φ`, the row and bound contributions are `ρ 1[q(z)>0]aaᵀ` wherever their Hessians exist. Each is positive semidefinite **when present**, and zero otherwise. Omitting a row whose regime changes over `B` is safe: at every smooth point, the true Hessian minus the retained Hessian is a sum of positive-semidefinite matrices. A retained row must be proved active throughout the box's smooth interior; a strict interval lower bound on `q` is a simple sufficient test. The PHR switch itself contributes no negative curvature or gradient jump. The nonlinear equality Hessians and all cross-column terms must still be enclosed.

## §3 interval and Cholesky certificate — **CORRECT WITH FIXES**

Let `H₀(z)` be the symmetric Hessian after omitting uncertain row and bound rank-one terms, and let `H₀(z)=H_c+E(z)` with rigorous entrywise bounds `|E_ij(z)|≤R_ij` for all smooth `z∈B`. Then the true Hessian satisfies `H(z) ⪰ H₀(z)` and

`λ_min(H(z)) ≥ λ_min(H_c) − ||E(z)||₂ ≥ λ_min(H_c) − max_i Σ_j R_ij`.

The last step follows directly because `E` is symmetric, so `||E||₂≤||E||_∞`. It remains valid even if `R` is not symmetric. The draft's intermediate inequality `||R||₂≤max_i Σ_jR_ij` is false for a nonsymmetric `R`: `R=[[1,0],[1,0]]` has spectral norm `√2` and maximum row sum `1`. Symmetrizing the interval matrix also repairs that intermediate step, but is not needed for the direct argument. The variation of row indicators causes no problem *provided every varying contribution is actually omitted* and `H_c±R` encloses the remaining Hessian, not an assumed fixed-indicator Hessian.

The computational certificate needs three explicit safeguards:

1. Interval evaluation must enclose every entry of the **full lifted-space** equality Hessian with outward rounding, including uncertainty in `ρ`, multipliers, and all auxiliary columns; use an exact symmetric center or a rigorously enclosed one.
2. Establish a rigorous lower bound `α≤λ_min(H_c)` and a rigorous upper bound `q≥max_iΣ_jR_ij`, then accept only when `α≥q`. An ordinary floating-point Cholesky factorization that succeeds is only evidence. “`τ` above Rump's rounding bound” is not a specified theorem or verified residual check and does not by itself prove `λ_min(H_c)≥τ`. One valid route is a verified interval `LDLᵀ` test. Another is to bound the residual `E=H_c−τI−LLᵀ` and prove `σ_min(L)²>||E||₂` with rigorous bounds.
3. The final evaluated `Φ(y)+min gᵀ(z−y)` also needs downward rounding or a certified error bound. Convexity alone does not make an upward-rounded tangent value a valid lower bound.

Thus the mathematical row-sum test is sound, including switching rows, but the floating-point statement is not yet an implementable certificate.

## Theorem 5 — **FALSE as stated; fixed-`ρ` and uniform-value repairs**

The LICQ, strict-complementarity, and SOSC argument at `z*` is sound for a *fixed* sufficiently large `ρ`. With `J` stacking all equalities and active rows/root bounds, strict complementarity reduces the critical cone to `ker J`. SOSC gives `dᵀ∇²L(z*)d>0` on its nonzero vectors. The standard Finsler argument then gives `∇²L(z*)+ρJᵀJ ≻0` for all large `ρ`. Stationarity and `Φρ(z*)=cᵀz*` follow as claimed.

The quantifiers in (1) fail. Consider `min x` subject to `−x≤0`, with root box `X=[−1,1]`. At `x*=0`, the unique active-row multiplier is `λ*=1`; LICQ and strict complementarity hold, and SOSC on the zero-dimensional critical cone holds. The PHR switch is at `x=1/ρ`. For any fixed `r>0` and all sufficiently large `ρ`, this switch lies in `[-r,r]`; the Hessian is undefined there and equals zero immediately to its right. Thus no fixed `r` makes (1) true for every `ρ≥ρ̄`.

The failure is not only a PHR-switch artifact. For `min w` subject to `h(x,w)=w−x²=0` on a root box around `(0,0)`, `z*=(0,0)` satisfies LICQ and has positive reduced Lagrangian Hessian. With `μ*=-1`, `Φρ=x²+(ρ/2)(w−x²)²`. At `(x,w)=(0,t)`, its `xx` Hessian entry is `2−2ρt`. For every fixed neighborhood radius, take `t>0` inside it and sufficiently large `ρ`; the Hessian is indefinite there. Smooth equality penalties alone preclude the claimed uniform Hessian neighborhood.

**Corrected statement.** There exist `ρ̄>0` and `r>0` such that, for each **fixed** `ρ≥ρ̄`, some `r_ρ>0` gives a constant PHR regime and `∇²Φρ≻0` on the closed cube of radius `r_ρ`. Moreover, one may choose a **single** smaller `r>0` for the *value* claim: for every `ρ≥ρ̄`, `Φρ(z*)=cᵀz*` and `Φρ(z)>cᵀz*` for every `z∈N\{z*}`. Hence, for every nonempty closed box `B⊆N`, `min_B Φρ≥cᵀz*`, with equality exactly when `z*∈B`.

Proof of the uniform value claim: choose one large `ρ̄` and a small `N` on which `Φ_{ρ̄}` is strictly convex and stationary at `z*`. For fixed residual and multiplier, each PHR term is nondecreasing in `ρ`: its derivative is `s²/2` in the active regime and `λ²/(2ρ²)` in the inactive regime. Equality penalties are also nondecreasing. Thus `Φρ(z)≥Φ_{ρ̄}(z)` pointwise for all `ρ≥ρ̄`, while equality holds at `z*`. This argument does **not** give convexity of `Φρ` on the same `N` for every `ρ`.

Root-box bound terms are compatible with minimizing over a node box: they are penalties for valid root constraints. If the **same exact root multipliers** are instead attached to node bounds, then for `z∈B⊆X` each node-bound PHR term is at least its root-bound counterpart, since `ψ` is nondecreasing in its residual. Thus the repaired value inequality also survives that replacement; equality at `z*∈B` is preserved. It does not survive arbitrary replacement of the KKT multipliers by node reduced costs.

## Corollary 6 — **CORRECT WITH FIXES**

The proposed conclusion is mathematically plausible for the **exact** node quantity `min_B Φρ*`, with one fixed `ρ` and the repaired fixed neighborhood above. The statement should make the following assumptions explicit:

- `X` and its feasible set are compact; `z*` is the unique global minimizer; the incumbent is the **exact feasible value** `U=cᵀz*`; and the augmented Lagrangian uses the **exact root KKT multipliers**.
- Every processed box obtains a mathematically valid lower bound. For the zero-gap theorem, compute `min_B Φρ*` exactly or obtain a certified lower bound **at least** `U` on all sufficiently local boxes. Merely certifying convexity and taking an arbitrary tangent does not do this, as the `x²` example above shows.
- Branching has finite fanout and shrinks the maximum box width to zero along every infinite branch, with a box-dependent split rule independent of `ε` (or a uniform finite depth to reach each prescribed width). The LP relaxation is sequentially consistent: shrinking node boxes with LP lower bounds below `U` cannot converge to an infeasible point or a feasible point of objective greater than `U`. Uniform envelope convergence and detection of violated constraints are sufficient versions of this requirement.

Under these assumptions, the `ε=0` tree is finite. Otherwise an infinite unpruned path would have boxes shrinking to a point `z`. If `z=z*`, the boxes eventually lie in the exactness neighborhood and are pruned by `min_B Φρ*≥U`. If `z≠z*`, uniqueness, compactness, and relaxation consistency force the LP bound above `U` or detect infeasibility, again a contradiction. Pruning at `U−ε` for `ε≥0` cannot require more work under the same branching policy. This gives a bound on the processed-node count independent of `ε`; it is an exact-arithmetic conditional result, not a guarantee for an arbitrary implementation.

If `U>cᵀz*`, a node containing `z*` has lower bound at most `cᵀz*`, so this argument fails whenever `ε<U−cᵀz*`. Floating-point rounding can likewise turn an exact bound `U` into a certified lower bound just below `U`, defeating `ε=0` pruning. Multiple global minimizers need a separate local-exactness cover of **all** of them, or another global argument; uniqueness cannot simply be dropped. LP-derived multipliers are generally inexact, so §6 does not supply the exact multipliers required here. The draft's cluster contrast should remain a worst-case statement: [Wechsung et al.](../../literature/papers/wechsung2014-the-cluster-problem-revisited/fulltext.md) and [Kannan et al.](../../literature/papers/kannan2017-the-cluster-problem-in-constrained/fulltext.md) also give conditions under which first- or second-order bounds avoid clustering.

## Proposition 7 — **FALSE; explicit lifted counterexample and a valid replacement**

Use lifted variables `(x,w)`, root box `X=[-1/4,1/4]×[-1,1]`, objective `cᵀz=x−w`, one row `−x≤0`, and the allowed square term `h(x,w)=w−x²=0`. The feasible objective is `x−x²` for `0≤x≤1/4`, so `z*=(0,0)` is its unique global minimizer with value zero. The exact multipliers are `λ*=1`, `μ*=1`. The active gradients `(-1,0)` and `(0,1)` are independent, `λ*>0`, and SOSC holds on the zero-dimensional critical cone. With `ρ=4`, `N=[-0.1,0.1]²` lies in a constant active PHR regime and `∇²Φ(z*;λ*,μ*)=diag(2,4)≻0`. In fact, `Φ(z;λ*,μ*)=x²+2(w−x²)²` on `N`, whose Hessian has entries `H_xx=2−8w+24x²`, `H_xw=−8x`, `H_ww=4`; its Schur complement is at least `1.04`, so the Hessian stays positive definite on `N`. If a nonzero SOSC tangent space is desired, add `v−y²=0` and `+v` to the objective; the new free tangent direction `y` has positive reduced curvature, while the counterexample below is unchanged.

For `λ=1+Δ`, `μ=1`, and `0<Δ≤0.1`, the minimizer on `N` is `x=Δ/(ρ−2)`, `w=x²`, and direct substitution gives

`d(1+Δ,1)=−Δ²/[2(ρ−2)]`.

At `ρ=4`, `Δ=0.1`, the actual minimum is `−0.0025`, whereas the proposed lower bound is `−Δ²/(2ρ)=−0.00125`. Hence the claimed inequality is reversed. A SciPy `L-BFGS-B` check over `N` returned `(x,w)=(0.05,0.0025)` and `d=-0.0025`; at `Δ=0.02` it returned `d=-0.0001` versus the claimed lower value `-0.00005`.

The error in the intended proof is specific. For a fixed `z`, an active PHR term is affine in its multiplier, but an **inactive** term is `−λ_i²/(2ρ)`, not affine. The pointwise minimum is concave because it is the minimum of concave multiplier functions. Local differentiability follows when the inner minimizer is unique, but its gradient need not be `1/ρ`-Lipschitz. At the exact multipliers, the active-multiplier part of the dual Hessian is `−J_p H^{-1}J_pᵀ`, where `H=∇²_zΦρ(z*)` and `J_p` contains the perturbed active residual gradients. SOSC makes `H` positive definite after augmentation but allows negative ordinary-Lagrangian curvature in constraint-normal directions. In the example, the dual curvature is `−1/(ρ−2)`, whose magnitude exceeds `1/ρ`.

**A correct local quadratic-loss statement.** Fix `ρ` and a closed convex neighborhood `N` on which `z*` is stationary and `Φρ(·;θ*)` is `m`-strongly convex, `m>0`. Shrink the multiplier neighborhood so active and inactive inequality regimes are constant throughout `N`. Let `θ_A` contain perturbed multipliers of active rows and equalities, let `G(z)` contain their residuals, and set `M=sup_{z∈N}||DG(z)||₂`. Let `λ_I` be the perturbed multipliers of rows inactive at `z*` (their exact values are zero). Then

`d(θ) ≥ cᵀz* − [M²/(2m)]||θ_A−θ_A*||² − [1/(2ρ)]||λ_I||²`.

Indeed, fixed regimes give `Φρ(z;θ)=Φρ(z;θ*)+(θ_A−θ_A*)ᵀG(z)−||λ_I||²/(2ρ)`. Strong convexity and stationarity give `Φρ(z;θ*)≥cᵀz*+(m/2)||z−z*||²`; also `G(z*)=0` and `||G(z)||≤M||z−z*||`. Complete the square and minimize over the distance. This proof does not require differentiability of `d`. Active root-bound multiplier errors can be included in `θ_A` and inactive ones in the quadratic term.

The sharper coefficient `1/(2ρ)` is valid under the **additional** condition that the ordinary Lagrangian at the exact multipliers has `z*` as a minimum throughout `N`. In fixed PHR regimes, write `Φρ=L(·;θ*)+(ρ/2)||G_all(·)||²+Δ_AᵀG(·)−||λ_I||²/(2ρ)` and complete the square. A positive-semidefinite ordinary-Lagrangian Hessian on `N`, together with stationarity, is a sufficient condition. The theorem's SOSC does not imply it. Therefore the draft's precise tolerance `||e||≤√(2ρε)` is false. A local `O(||e||²)` loss remains valid, with a conditioning-dependent coefficient.

## §6 LP-derived multipliers — **valid candidates, unjustified convergence**

The core validity claim is **CORRECT**: after a certified convexity check, **any** `λ≥0`, `μ∈R^T`, and nonnegative box multipliers yield a valid node bound. LP dual feasibility and KKT proximity are not needed for that fact. With the kernel's convention `Az+s=b`, `s≥0`, minimizing the LP gives row marginals `y≤0` for active `≤` rows; `λ=max(0,−y)` has the right sign if the returned duals use that convention, original row scaling, and unmodified orientation. The implementation must verify those mappings; clipping numerical signs changes the estimate but does not invalidate the subsequent AL bound.

Aggregating envelope multipliers as `μ_t=Σ_{r∈env(t)}λ_r A_{r,w_t}` is a plausible estimate of the multiplier on `h_t=w_t−f_t`. A lower envelope `f^{lin}_t−w_t≤0` has output coefficient `−1`, for example. But the stationarity claim in the draft omits downstream lifted terms. In a factorable chain, `f_u` may use `w_t` as an operand. The true lifted KKT equation for `w_t` is

`0=c_{w_t}+Σ_{r∈R}λ_r a_{r,w_t}+μ_t−Σ_{u≠t}μ_u ∂f_u/∂w_t−ν^-_{w_t}+ν^+_{w_t}`.

The LP stationarity equation contains coefficients of **all** envelope rows touching `w_t`, including envelopes owned by downstream `u`. The two equations align only if those downstream envelope slopes and weighted multipliers approximate `−μ_u∂f_u/∂w_t`, with consistent row provenance and signs. The §1 Hessian formula is valid in full `z` if `∇h_t` and `∇²h_t` include other auxiliary columns; an implementation that treats every `f_t` as a function of original variables alone would be wrong. The statement that every envelope lies in `(x,w_t)` should read “in the term's operand columns, which may include earlier auxiliaries, and its output column `w_t`.” The [kernel producer](../../discopt-native/python/discopt/_relax/spatial_producer.py) explicitly describes term rows over `{operands, aux}` and linear definitional rows.

The proposed convergence of node-LP multipliers is **FALSE without extra hypotheses**, even when the LP relaxation is exact. Take `min x` subject to `−x≤0` on root `X=[−1,1]`, with unique regular optimum `x*=0` and root multiplier `λ*=1`. For every node `B=[0,δ]`, the row is redundant with the node lower bound. The exact node LP has an optimal dual with row multiplier `λ_B=0` and node-bound reduced cost `ν^-_B=1`, for every `δ↓0`. Thus one legal sequence of LP duals never approaches the root KKT multiplier. Node-bound reduced costs also need not approach **root-bound** KKT multipliers. Envelope exactness in primal value does not resolve this dual degeneracy. A convergence theorem would need a specified dual selection, boundedness, primal convergence, derivative-consistent envelope slopes, treatment of all chain dependencies, and a condition excluding such competing node-bound multipliers. Even then it would have to prove the claim, not infer it from shrinking envelopes.

## Novelty and scope

The draft correctly labels novelty unestablished. The broad mathematical ingredients are established prior art. [Rockafellar (1974), pp. 2–3](../../literature/papers/rockafellar1974-augmented-lagrange-multiplier-functions-and/fulltext.md) gives the inequality augmented Lagrangian, its dual lower-bound direction, and explicitly cites an earlier local saddle-point theorem under strict complementarity and second-order sufficiency. [Neumaier (2004), Theorem 15.1 and pp. 45–46](../../literature/papers/neumaier2004-complete-search-in-continuous-global/fulltext.md) uses convexity of a generalized augmented Lagrangian certified by interval arithmetic to verify a local KKT point as the unique minimizer on a box and discusses using such tests to avoid clustering. [Birgin, Floudas, and Martínez (2010)](../../literature/papers/birgin2010-global-minimization-using-an-augmented/fulltext.md) globally solve augmented-Lagrangian subproblems with `αBB` branch and bound. [Du and Kearfott](../../literature/papers/du1994-the-cluster-problem-in-multivariate/fulltext.md), [Wechsung et al.](../../literature/papers/wechsung2014-the-cluster-problem-revisited/fulltext.md), and [Kannan et al.](../../literature/papers/kannan2017-the-cluster-problem-in-constrained/fulltext.md) already analyze conditions for finite or growing clusters.

What may remain distinct in this **scoped** literature is a practical, rigorously rounded *node tangent* of the original lifted PHR function, certified by an interval Hessian and integrated with LP-derived multipliers in this LP-based solver. That is an implementation and empirical claim to establish, not a new PHR or local-exactness theorem. The broad `ε`-independent endgame is an exact-arithmetic consequence of old local verification ideas plus explicit B&B assumptions; Proposition 7 cannot support a novelty claim in its present form. The `C²` open-neighborhood assumption also excludes atoms at domain edges such as `sqrt` at zero, and a continuous KKT/SOSC theorem need not apply to a MINLP optimum created solely by integrality. Those limits should be stated wherever solver-wide coverage is claimed.

## Targeted checks run

- `python3` with NumPy/SciPy: evaluated and minimized the Proposition 7 counterexample on `N`; obtained `d=-0.0025` against the claimed `-0.00125` at `ρ=4`, `Δ=0.1`.
- The same script checked PHR switching locations `1/ρ` for increasing `ρ`, the tangent-anchor counterexample, and `T(a;[-a,a])=-3a²` for `Φ(x)=x²`.
- Inspected only the draft, survey, cited local papers, and relevant lifted-term/LP-dual source text. No project-wide verification or CI checks were run.
