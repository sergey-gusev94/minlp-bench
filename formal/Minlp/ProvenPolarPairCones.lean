module

public import Minlp.PolarPairsArc

@[expose] public section

/-!
# Polar products in a common model

The same pair serves all occurrences of a key, even with distinct orientations
and coefficients. The cone derivatives are identities of continuous linear maps
on the model space. In a formulation with separate square variables the two
square equalities also enter the derivative identity.
-/

open Real
noncomputable section
namespace Minlp.PolarPairs

/-- At an original point the predicate may impose every model constraint and
a prescribed objective value on the entire family of term values. -/
theorem key_projection {K I : Type*} (r φ : K → ℝ) (key : I → K) (sine : I → Bool)
    (a σ : I → ℝ) (hs : ∀ i, σ i = 1 ∨ σ i = -1) (P : (I → ℝ) → Prop) :
    P (fun i => a i * r (key i) *
        (if sine i then sin (σ i * φ (key i)) else cos (σ i * φ (key i)))) ↔
    ∃! w : K → ℝ × ℝ, (∀ k, (w k).1 = r k * cos (φ k) ∧ (w k).2 = r k * sin (φ k)) ∧
      P (fun i => if sine i then σ i * a i * (w (key i)).2 else a i * (w (key i)).1) := by
  let w (k : K) := (r k * cos (φ k), r k * sin (φ k))
  have he : (fun i => a i * r (key i) *
      (if sine i then sin (σ i * φ (key i)) else cos (σ i * φ (key i)))) =
      fun i => if sine i then σ i * a i * (w (key i)).2 else a i * (w (key i)).1 := by
    funext i
    cases sine i <;> rcases hs i with h | h <;> simp [w,h,mul_assoc]
  have unique (v : K → ℝ × ℝ) (h : ∀ k, (v k).1 = r k * cos (φ k) ∧
      (v k).2 = r k * sin (φ k)) : v = w :=
    funext fun k => Prod.ext (h k).1 (h k).2
  rw [he]
  constructor
  · exact fun hp => ⟨w,⟨fun _ => ⟨rfl,rfl⟩,hp⟩,fun v hv => unique v hv.1⟩
  · rintro ⟨v,⟨hv,hp⟩,_⟩
    rwa [unique v hv] at hp

/-- The axial directions already impose both nonnegative diagonal bounds. -/
theorem all_supports (p q u v : ℝ) :
    Cone p q u v ↔ ∀ a b c, UnitBall a b c → row a b c p q u v ≤ 0 := by
  constructor
  · exact fun h => (supports h.1 h.2.1).mp h
  intro h
  have hu := h 0 0 (-1) (by norm_num [UnitBall])
  have hv := h 0 0 1 (by norm_num [UnitBall])
  unfold row at hu hv
  exact (supports (by linarith) (by linarith)).mpr h

/-- With nonnegative factors, the sign of a cosine lower bound determines
which McCormick planes supply lower supports of the polar coordinate. -/
theorem symmetric_support {x y l m u v h φ k : ℝ}
    (hx : x ∈ Set.Icc l u) (hy : y ∈ Set.Icc m v) (hx' : 0 ≤ x) (hy' : 0 ≤ y)
    (ha : |φ| ≤ h) (hh : h ≤ π) (hk : k ≤ cos h) :
    k * (if 0 ≤ k then max (l*y+m*x-l*m) (u*y+v*x-u*v)
         else min (l*y+v*x-l*v) (u*y+m*x-u*m)) ≤ x*y*cos φ := by
  have hc := cos_le_cos_of_nonneg_of_le_pi (abs_nonneg _) hh ha
  rw [cos_abs] at hc
  refine le_trans (b := k * (x*y)) ?_ ?_
  · split
    · apply mul_le_mul_of_nonneg_left _ (by assumption)
      apply max_le
      · nlinarith [mul_nonneg (sub_nonneg.mpr hx.1) (sub_nonneg.mpr hy.1)]
      · nlinarith [mul_nonneg (sub_nonneg.mpr hx.2) (sub_nonneg.mpr hy.2)]
    · apply mul_le_mul_of_nonpos_left _ (by linarith)
      apply le_min
      · nlinarith [mul_nonneg (sub_nonneg.mpr hx.1) (sub_nonneg.mpr hy.2)]
      · nlinarith [mul_nonneg (sub_nonneg.mpr hx.2) (sub_nonneg.mpr hy.1)]
  · rw [mul_comm k]
    exact mul_le_mul_of_nonneg_left (hk.trans hc) (mul_nonneg hx' hy')

theorem cosine_bound {h d : ℝ} (hh : 0 ≤ h) (hd : h ≤ d) :
    1 - d^2/2 ≤ cos h ∧ (0 ≤ 1 - d^2/2 ↔ d^2 ≤ 2) := by
  exact ⟨le_trans (by linarith [pow_le_pow_left₀ hh hd 2])
    one_sub_sq_div_two_le_cos, by constructor <;> intro _ <;> linarith⟩

section Derivatives

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
  {P Q R F X Y U V : E → ℝ} {x : E}

/-- The gradient relation in dual form, valid also at zero radius. -/
theorem cone_derivative (hp : DifferentiableAt ℝ P x) (hq : DifferentiableAt ℝ Q x)
    (hr : DifferentiableAt ℝ R x) (hf : DifferentiableAt ℝ F x)
    (ep : P x = R x * cos (F x)) (eq : Q x = R x * sin (F x)) :
    fderiv ℝ (fun t => P t ^ 2 + Q t ^ 2 - R t ^ 2) x =
      (2*P x) • fderiv ℝ (fun t => P t - R t * cos (F t)) x +
      (2*Q x) • fderiv ℝ (fun t => Q t - R t * sin (F t)) x := by
  have dg := ((hp.hasFDerivAt.pow 2).fun_add (hq.hasFDerivAt.pow 2)).fun_sub
    (hr.hasFDerivAt.pow 2)
  have dp := hp.hasFDerivAt.fun_sub (hr.hasFDerivAt.fun_mul hf.hasFDerivAt.cos)
  have dq := hq.hasFDerivAt.fun_sub (hr.hasFDerivAt.fun_mul hf.hasFDerivAt.sin)
  rw [dg.fderiv, dp.fderiv, dq.fderiv, ep, eq]
  ext v
  norm_num
  linear_combination 2 * R x * fderiv ℝ R x v * Real.cos_sq_add_sin_sq (F x)

/-- The lifted inequality has two more defining equations when the factor
squares are separate variables. Their first-order residuals have multipliers
equal to the negatives of the opposite diagonals. -/
theorem square_derivative (hp : DifferentiableAt ℝ P x) (hq : DifferentiableAt ℝ Q x)
    (hx : DifferentiableAt ℝ X x) (hy : DifferentiableAt ℝ Y x)
    (hu : DifferentiableAt ℝ U x) (hv : DifferentiableAt ℝ V x)
    (hf : DifferentiableAt ℝ F x) (ep : P x = X x * Y x * cos (F x))
    (eq : Q x = X x * Y x * sin (F x)) (eu : U x = X x ^ 2) (ev : V x = Y x ^ 2) :
    fderiv ℝ (fun t => P t ^ 2 + Q t ^ 2 - U t * V t) x =
      (2*P x) • fderiv ℝ (fun t => P t - X t * Y t * cos (F t)) x +
      (2*Q x) • fderiv ℝ (fun t => Q t - X t * Y t * sin (F t)) x -
      V x • fderiv ℝ (fun t => U t - X t ^ 2) x -
      U x • fderiv ℝ (fun t => V t - Y t ^ 2) x := by
  rw [← cone_derivative hp hq (hx.fun_mul hy) hf ep eq]
  have d := (hp.hasFDerivAt.pow 2).fun_add (hq.hasFDerivAt.pow 2)
  have dg := d.fun_sub (hu.hasFDerivAt.fun_mul hv.hasFDerivAt)
  have dr := d.fun_sub ((hx.hasFDerivAt.fun_mul hy.hasFDerivAt).pow 2)
  have du := hu.hasFDerivAt.fun_sub (hx.hasFDerivAt.pow 2)
  have dv := hv.hasFDerivAt.fun_sub (hy.hasFDerivAt.pow 2)
  rw [dg.fderiv, dr.fderiv, du.fderiv, dv.fderiv,eu,ev]
  ext v
  norm_num
  ring

end Derivatives
end Minlp.PolarPairs
