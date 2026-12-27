module

public import Minlp.Matern
public import Minlp.LowBoxRadial
public import Mathlib.Analysis.InnerProductSpace.ProdL2

@[expose] public section

/-!
# Signed Matérn sums over affine maps

The proof covers singular maps and nonnegative constant offsets inside the
square root by lifting each map into one additional dimension.
-/

noncomputable section
open Real InnerProductSpace Minlp.RadialKernels
open scoped RealInnerProductSpace

namespace Minlp.Matern

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
variable {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V] {ι : Type*}
  {s : Finset ι} {A B σ : ι → ℝ} {W : ι → V →L[ℝ] E}

/-- Here `σ i` can be the spectral norm of the linear part itself or a
certified upper bound. The shift lives in the target space. -/
def M₃ (s : Finset ι) (w A B σ : ι → ℝ) : ℝ :=
  ∑ i ∈ s, |w i| * σ i ^ 3 * L (A i) (B i)

/-- The affine pullback of an inner product functional. -/
private def pull (W : V →L[ℝ] E) : E →L[ℝ] V →L[ℝ] ℝ :=
  (ContinuousLinearMap.precomp ℝ W).comp (innerSL ℝ)

private theorem pull_norm (W : V →L[ℝ] E) : ‖pull W‖ ≤ ‖W‖ := by
  refine ContinuousLinearMap.opNorm_le_bound _ (norm_nonneg _) ?_
  intro u
  change ‖(innerSL ℝ u).comp W‖ ≤ _
  rw [mul_comm, ← innerSL_apply_norm ℝ u]
  exact ContinuousLinearMap.opNorm_comp_le _ _

private theorem first (s : Finset ι) (c : ℝ) (l : V →L[ℝ] ℝ) (w A B : ι → ℝ)
    (W : ι → V →L[ℝ] E) (z : ι → E) (x : V) :
    HasFDerivAt (objective s c l w A B W z)
      (l + ∑ i ∈ s, w i • pull (W i) (gradient (A i) (B i) (W i x + z i))) x := by
  have h (i : ι) (_hi : i ∈ s) :
      HasFDerivAt (fun y => w i * kernel (A i) (B i) (W i y + z i))
        (w i • pull (W i) (gradient (A i) (B i) (W i x + z i))) x :=
    ((kernel_deriv (A i) (B i) (W i x + z i)).comp x
      ((W i).hasFDerivAt.add_const (z i))).const_mul (w i)
  exact (l.hasFDerivAt.const_add c).add (HasFDerivAt.fun_sum h)

private theorem second (s : Finset ι) (c : ℝ) (l : V →L[ℝ] ℝ) (w A B : ι → ℝ)
    (W : ι → V →L[ℝ] E) (z : ι → E) (x : V) :
    HasFDerivAt (fderiv ℝ (objective s c l w A B W z))
      (∑ i ∈ s, w i • (pull (W i)).comp
        ((hessian (A i) (B i) (W i x + z i)).comp (W i))) x := by
  rw [funext (fun y => (first s c l w A B W z y).fderiv)]
  have h (i : ι) (_hi : i ∈ s) :
      HasFDerivAt (fun y => w i • pull (W i) (gradient (A i) (B i) (W i y + z i)))
        (w i • (pull (W i)).comp ((hessian (A i) (B i) (W i x + z i)).comp (W i))) x := by
    have h₁ := (W i).hasFDerivAt (x := x) |>.add_const (z i)
    have h₂ := (gradient_deriv (A i) (B i) (W i x + z i)).comp x h₁
    have h₃ := (pull (W i)).hasFDerivAt.comp x h₂
    simpa only [Function.comp_def, Pi.smul_def] using! h₃.const_smul (w i)
  exact (HasFDerivAt.fun_sum h).const_add l

private theorem weighted_sum {U : Type*} [NormedAddCommGroup U] [NormedSpace ℝ U]
    {u v : ι → U} {r w : ι → ℝ} {d : ℝ} (h : ∀ i ∈ s, ‖u i - v i‖ ≤ r i * d) :
    ‖(∑ i ∈ s, w i • u i) - ∑ i ∈ s, w i • v i‖ ≤ (∑ i ∈ s, |w i| * r i) * d := by
  rw [← Finset.sum_sub_distrib, Finset.sum_mul]
  refine (norm_sum_le _ _).trans (Finset.sum_le_sum ?_)
  intro i hi
  rw [← smul_sub, norm_smul, Real.norm_eq_abs, mul_assoc]
  exact mul_le_mul_of_nonneg_left (h i hi) (abs_nonneg _)

private theorem single {a r : ℝ} {T : V →L[ℝ] E} (ha : 0 < a) (hT : ‖T‖ ≤ r)
    (b : ℝ) (z : E) (x y : V) :
    ‖(pull T).comp ((hessian a b (T y + z)).comp T) -
      (pull T).comp ((hessian a b (T x + z)).comp T)‖ ≤ r^3 * L a b * ‖y-x‖ := by
  rw [← ContinuousLinearMap.comp_sub, ← ContinuousLinearMap.sub_comp]
  have hL := nonneg ha b
  have hs := (norm_nonneg _).trans hT
  have hH := hessian_lipschitz ha b (T x + z) (T y + z)
  rw [add_sub_add_right_eq_sub, ← map_sub] at hH
  apply (ContinuousLinearMap.opNorm_comp_le _ _).trans
  calc
    _ ≤ r * (L a b * (r * ‖y-x‖) * r) := by
      refine mul_le_mul ((pull_norm _).trans hT) ?_ (norm_nonneg _) hs
      apply (ContinuousLinearMap.opNorm_comp_le _ _).trans
      refine mul_le_mul (hH.trans ?_) hT (norm_nonneg _) (by positivity)
      exact mul_le_mul_of_nonneg_left
        ((T.le_opNorm _).trans (mul_le_mul_of_nonneg_right hT (norm_nonneg _))) hL
    _ = _ := by ring

/-- Hessian Lipschitz bound for the actual second Fréchet derivative of
a signed sum of affine images. No restriction on rank is required. -/
theorem objective_hessian (ha : ∀ i ∈ s, 0 < A i) (hσ : ∀ i ∈ s, ‖W i‖ ≤ σ i)
    (c : ℝ) (l : V →L[ℝ] ℝ) (w B : ι → ℝ) (z : ι → E) (x y : V) :
    let F := objective s c l w A B W z
    ‖fderiv ℝ (fderiv ℝ F) y - fderiv ℝ (fderiv ℝ F) x‖ ≤ M₃ s w A B σ * ‖y-x‖ := by
  dsimp only
  rw [(second s c l w A B W z y).fderiv, (second s c l w A B W z x).fderiv]
  unfold M₃
  simp only [mul_assoc]
  let C (t : V) (i : ι) := (pull (W i)).comp
    ((hessian (A i) (B i) (W i t + z i)).comp (W i))
  have h := weighted_sum (s := s) (U := V →L[ℝ] V →L[ℝ] ℝ) (u := C y) (v := C x)
    (w := w) (d := ‖y-x‖) (r := fun i => σ i ^ 3 * L (A i) (B i))
    (fun i hi => single (ha i hi) (hσ i hi) (B i) (z i) x y)
  exact h

/-- Cubic remainder for the signed Taylor polynomial, valid for arbitrary
displacements including those that cross a kernel centre. -/
theorem signed_remainder (ha : ∀ i ∈ s, 0 < A i) (hσ : ∀ i ∈ s, ‖W i‖ ≤ σ i)
    (c : ℝ) (l : V →L[ℝ] ℝ) (w B : ι → ℝ) (z : ι → E) (m d : V) :
    |objective s c l w A B W z (m+d) - model s c l w A B W z m d| ≤
      M₃ s w A B σ * ‖d‖^3 / 6 :=
  signed_taylor_of_bound (L := fun i => L (A i) (B i))
    (fun i hi => nonneg (ha i hi) _) (fun i hi => hessian_lipschitz (ha i hi) _)
    hσ c l w z m d

/-- The model used for search really is the Taylor polynomial. -/
theorem model_eq (s : Finset ι) (c : ℝ) (l : V →L[ℝ] ℝ) (w A B : ι → ℝ)
    (W : ι → V →L[ℝ] E) (z : ι → E) (m d : V) :
    let F := objective s c l w A B W z
    model s c l w A B W z m d = F m + fderiv ℝ F m d + fderiv ℝ (fderiv ℝ F) m d d / 2 := by
  dsimp only
  rw [(second s c l w A B W z m).fderiv, (first s c l w A B W z m).fderiv]
  simp only [model, objective, quadratic, map_add, add_apply, _root_.sum_apply, smul_apply,
    smul_eq_mul, pull, ContinuousLinearMap.comp_apply, ContinuousLinearMap.precomp_apply,
    innerSL_apply_apply]
  simp only [mul_add, Finset.sum_add_distrib, mul_div_assoc', Finset.sum_div]
  ring

/-- Add a zero output coordinate to the linear map. -/
def liftMap (T : V →L[ℝ] E) : V →L[ℝ] WithLp 2 (E × ℝ) :=
  (WithLp.prodContinuousLinearEquiv 2 ℝ E ℝ).symm.toContinuousLinearMap.comp
    (T.prod (0 : V →L[ℝ] ℝ))

theorem lift_norm (T : V →L[ℝ] E) : ‖liftMap T‖ = ‖T‖ := by
  have he (x : V) : ‖liftMap T x‖ = ‖T x‖ := by
    change ‖WithLp.toLp 2 (T x, (0 : ℝ))‖ = _
    simp
  apply le_antisymm
  · apply ContinuousLinearMap.opNorm_le_bound _ (norm_nonneg _)
    intro x
    rw [he]
    exact T.le_opNorm _
  · refine T.opNorm_le_bound (norm_nonneg (liftMap T)) ?_
    intro x
    rw [← he]
    exact (liftMap T).le_opNorm _

/-- Any objective with squared radius `‖W x + z‖² + p` and `p ≥ 0`
is exactly a signed sum of the form treated by the preceding theorems. -/
theorem lift_objective (c : ℝ) (l : V →L[ℝ] ℝ) (w A B : ι → ℝ) (z : ι → E)
    {p : ι → ℝ} (hp : ∀ i ∈ s, 0 ≤ p i) :
    (fun x => c + l x + ∑ i ∈ s, w i * profile (A i) (B i) (√(‖W i x + z i‖^2 + p i))) =
      objective s c l w A B (fun i => liftMap (W i))
        (fun i => WithLp.toLp 2 (z i, √(p i))) := by
  funext x
  unfold objective
  congr 1
  refine Finset.sum_congr rfl ?_
  intro i hi
  unfold kernel
  have he : ‖liftMap (W i) x + WithLp.toLp 2 (z i, √(p i))‖^2 = ‖W i x + z i‖^2 + p i := by
    rw [WithLp.prod_norm_sq_eq_of_L2]
    change ‖W i x + z i‖^2 + ‖(0:ℝ) + √(p i)‖^2 = _
    rw [zero_add, Real.norm_eq_abs, sq_abs, Real.sq_sqrt (hp i hi)]
  rw [← he, Real.sqrt_sq (norm_nonneg _)]

theorem M₃_nonneg (ha : ∀ i ∈ s, 0 < A i) (hσ : ∀ i ∈ s, ‖W i‖ ≤ σ i)
    (w B : ι → ℝ) : 0 ≤ M₃ s w A B σ := by
  apply Finset.sum_nonneg
  intro i hi
  have h := (norm_nonneg _).trans (hσ i hi)
  exact mul_nonneg (by positivity) (nonneg (ha i hi) _)

theorem objective_symmetric (s : Finset ι) (c : ℝ) (l : V →L[ℝ] ℝ) (w A B : ι → ℝ)
    (W : ι → V →L[ℝ] E) (z : ι → E) (m u v : V) :
    let F := objective s c l w A B W z
    fderiv ℝ (fderiv ℝ F) m u v = fderiv ℝ (fderiv ℝ F) m v u := by
  dsimp only
  rw [(second s c l w A B W z m).fderiv]
  simp only [_root_.sum_apply, smul_apply, pull, ContinuousLinearMap.comp_apply,
    ContinuousLinearMap.precomp_apply, innerSL_apply_apply]
  refine Finset.sum_congr rfl ?_
  intro i _
  rw [symmetric]

/-- The objective bound on any cell of radius `R`. The derivative and
Hessian are of the whole signed sum. -/
theorem cell_lower (ha : ∀ i ∈ s, 0 < A i) (hσ : ∀ i ∈ s, ‖W i‖ ≤ σ i)
    (c : ℝ) (l : V →L[ℝ] ℝ) (w B : ι → ℝ) (z : ι → E) (m d : V)
    {R : ℝ} (hd : ‖d‖ ≤ R) :
    let F := objective s c l w A B W z
    F m + fderiv ℝ F m d + fderiv ℝ (fderiv ℝ F) m d d / 2 -
      M₃ s w A B σ * R^3 / 6 ≤ F (m+d) := by
  dsimp only
  have hM := M₃_nonneg ha hσ w B
  have h := signed_remainder ha hσ c l w B z m d
  rw [model_eq, abs_sub_comm] at h
  rw [sub_le_comm]
  exact (le_abs_self _).trans (h.trans (by gcongr))

/-- The low-dimensional theorem with nonnegative offsets inside each
square root. Taking `σ i = ‖W i‖` gives the spectral-norm constant. -/
theorem lifted_bound (ha : ∀ i ∈ s, 0 < A i) (hσ : ∀ i ∈ s, ‖W i‖ ≤ σ i)
    {p : ι → ℝ} (hp : ∀ i ∈ s, 0 ≤ p i)
    (c : ℝ) (l : V →L[ℝ] ℝ) (w B : ι → ℝ) (z : ι → E) :
    let F := fun x => c + l x +
      ∑ i ∈ s, w i * profile (A i) (B i) (√(‖W i x + z i‖^2 + p i))
    (∀ x y, ‖fderiv ℝ (fderiv ℝ F) y - fderiv ℝ (fderiv ℝ F) x‖ ≤
      M₃ s w A B σ * ‖y-x‖) ∧
    (∀ m d R, ‖d‖ ≤ R →
      F m + fderiv ℝ F m d + fderiv ℝ (fderiv ℝ F) m d d / 2 -
        M₃ s w A B σ * R^3 / 6 ≤ F (m+d)) := by
  rw [lift_objective (W := W) c l w A B z hp]
  have hT (i : ι) (hi : i ∈ s) : ‖liftMap (W i)‖ ≤ σ i := (lift_norm _).trans_le (hσ i hi)
  exact ⟨objective_hessian ha hT c l w B _,
    fun m d _ hd => cell_lower ha hT c l w B _ m d hd⟩

/-- Direct face-enumeration certificate for the lifted kernel objective.
The cubic coefficient uses the trace of each Gram matrix. The input
enclosures for the gradient and Hessian are needed only at the midpoint. -/
theorem lifted_cell {U κ : Type*} [NormedAddCommGroup U] [InnerProductSpace ℝ U]
    [Fintype κ] [DecidableEq κ] (e : OrthonormalBasis κ ℝ U) {W : ι → U →L[ℝ] E}
    (ha : ∀ i ∈ s, 0 < A i) {p : ι → ℝ} (hp : ∀ i ∈ s, 0 ≤ p i)
    (c : ℝ) (l : U →L[ℝ] ℝ) (w B : ι → ℝ) (z : ι → E) (m : U)
    {Q : QuadraticBox.Model κ} (zero : Q.c = 0)
    {ρ δ : κ → ℝ} {D : κ → κ → ℝ} (hρ : ∀ i, 0 ≤ ρ i)
    (faces : LowBox.FaceBounds Q (-ρ) ρ) {a : ℝ} :
    let F := fun x => c + l x +
      ∑ i ∈ s, w i * profile (A i) (B i) (√(‖W i x + z i‖^2 + p i))
    let σ := fun i => √(∑ j, ⟪W i (e j), W i (e j)⟫)
    (∀ i, |fderiv ℝ F m (e i) - Q.g (Pi.single i 1)| ≤ δ i) →
    (∀ i j, |fderiv ℝ (fderiv ℝ F) m (e i) (e j) -
      Q.H (Pi.single i 1) (Pi.single j 1)| ≤ D i j) →
    a ≤ F m →
    ∃ h : faces.values.Nonempty, ∀ d : U, (∀ i, |⟪e i, d⟫| ≤ ρ i) →
      a + faces.values.min' h - LowBox.reserve ρ δ D -
         M₃ s w A B σ * (√(∑ i, ρ i^2))^3 / 6 ≤ F (m+d) := by
  rw [lift_objective (W := W) c l w A B z hp]
  intro F σ hg hH hm
  let T := fun i => liftMap (W i)
  let y := fun i => WithLp.toLp 2 (z i, √(p i))
  have hT (i : ι) (_hi : i ∈ s) : ‖T i‖ ≤ σ i :=
    (lift_norm _).trans_le (LowBox.trace_bound (W i) e)
  refine LowBox.cubic_cell e (F := F) (m := m) (g := fderiv ℝ F m)
    (H := fderiv ℝ (fderiv ℝ F) m) (objective_symmetric s c l w A B T y m)
    (M₃_nonneg ha hT w B) ?_ zero hρ hg hH faces hm
  intro d
  have h := signed_remainder ha hT c l w B y m d
  rw [model_eq] at h
  exact h

end Minlp.Matern
