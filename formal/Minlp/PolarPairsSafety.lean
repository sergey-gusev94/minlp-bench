module

public import Minlp.PolarPairs

@[expose] public section

/-!
# Accepted polar points and first-order degeneracy

See the allowances appendix and constraint qualification proposition of
`polar-pair-cones`. Allowances refer to original variables at accepted points.
-/

noncomputable section
open Real

namespace Minlp.PolarPairs

variable {p q a b c t : ℝ}

/-- Two-dimensional supports are the same norm calculation with a zero
third coordinate. -/
theorem disk_supports (ht : 0 ≤ t) :
    p^2+q^2 ≤ t^2 ↔ ∀ a b : ℝ, a^2+b^2 ≤ 1 → a*p+b*q ≤ t := by
  constructor
  · intro h a b hd
    simpa using direction_le (a := a) (b := b) (c := 0) (x := p) (y := q) (z := 0)
      (by simpa [UnitBall] using hd) ht (by simpa using h)
  · intro h
    suffices p^2+q^2+(0:ℝ)^2 ≤ t^2 by simpa
    rw [norm_iff ht]
    intro a b c d
    unfold UnitBall at d
    simpa using h a b (by nlinarith [sq_nonneg c])

/-- The normalized direction attains the largest row residual. Its sign is
an exact separation test when the two diagonal columns are nonnegative. -/
theorem separate (p q : ℝ) {u v : ℝ} (hu : 0 ≤ u) (hv : 0 ≤ v) :
    let n := √((2*p)^2 + (2*q)^2 + (u-v)^2)
    let a := (2*p)/n
    let b := (2*q)/n
    let c := (u-v)/n
    UnitBall a b c ∧ row a b c p q u v = n-(u+v) ∧
      (0 < row a b c p q u v ↔ ¬ Cone p q u v) ∧
      ∀ i j k, UnitBall i j k → row i j k p q u v ≤ row a b c p q u v := by
  intro n a b c
  obtain ⟨hd, he, hm⟩ := best_direction (2*p) (2*q) (u-v)
  change a*(2*p) + b*(2*q) + c*(u-v) = n at he
  have hr : row a b c p q u v = n-(u+v) := by unfold row; linarith only [he]
  refine ⟨hd,hr,?_,?_⟩
  · rw [hr, sub_pos, rotated hu hv, not_le]
  · intro i j k d
    have hx : i*(2*p) + j*(2*q) + k*(u-v) ≤ n := hm i j k d
    rw [hr]
    unfold row
    linarith only [hx]

/-- With a known sign the one-factor graph is on the boundary of the
disk cone. This includes a zero factor and arbitrary real angles. -/
theorem signed_disk {s x : ℝ} (hs : s = 1 ∨ s = -1) (hx : 0 ≤ s*x) (φ : ℝ) :
    √((x*cos φ)^2 + (x*sin φ)^2) = s*x := by
  rw [radius, sqrt_sq_eq_abs, ← abs_of_nonneg hx]
  rcases hs with rfl | rfl <;> simp

/-- Turn the relative test at a bound into a uniform outward expansion. -/
theorem relative {ε x l : ℝ} (he : 0 ≤ ε) (he' : ε < 1)
    (h : l - x ≤ ε * max (max 1 |l|) |x|) :
    l - x ≤ ε * max 1 |l| / (1-ε) := by
  rcases le_total x l with hxl | hxl
  · have hm : max (max 1 |l|) |x| ≤ max 1 |l| + (l - x) := by
      refine max_le (le_add_of_nonneg_right (sub_nonneg.mpr hxl)) ?_
      calc
        |x| = |l + (x-l)| := by ring_nf
        _ ≤ |l| + |x-l| := abs_add_le _ _
        _ ≤ _ := by
          rw [abs_of_nonpos (sub_nonpos.mpr hxl)]
          linarith [le_max_right (1:ℝ) |l|]
    rw [le_div_iff₀ (sub_pos.mpr he')]
    linarith only [h, mul_le_mul_of_nonneg_left hm he]
  · exact (sub_nonpos.mpr hxl).trans (div_nonneg (mul_nonneg he (by positivity))
      (sub_nonneg.mpr he'.le))

theorem one_scale {s x δ : ℝ} (hs : s = 1 ∨ s = -1)
    (hδ : 0 ≤ δ) (hx : -δ ≤ s*x) (φ : ℝ) (d : a^2+b^2 ≤ 1) :
    a * (x*cos φ) + b * (x*sin φ) - s*x ≤ 2*δ := by
  have h := (disk_supports (p := x*cos φ) (q := x*sin φ) (abs_nonneg x)).mp
    (by rw [radius, sq_abs]) a b d
  have he : |x| = |s*x| := by rcases hs with rfl | rfl <;> simp
  rw [he, abs_eq_max_neg] at h
  rcases max_choice (s*x) (-(s*x)) with hh | hh <;> linarith

theorem secant {x l h : ℝ} (hl : l ≤ x) (hh : x ≤ h) :
    x^2 - (l+h)*x ≤ -l*h ∧ x^2 ≤ max (l^2) (h^2) := by
  constructor
  · nlinarith [mul_nonpos_of_nonneg_of_nonpos (sub_nonneg.mpr hl) (sub_nonpos.mpr hh)]
  rcases le_total x 0 with hx | hx
  · exact le_max_of_le_left (by nlinarith)
  · exact le_max_of_le_right (by nlinarith)

theorem switched_square {x z δ X : ℝ} (hδ : 0 ≤ δ) (hz : -δ ≤ z)
    (hx : |x| ≤ X) : -δ*X^2 ≤ z*x^2 := by
  have h : x^2 ≤ X^2 := by rw [← sq_abs x]; exact pow_le_pow_left₀ (abs_nonneg x) hx _
  exact (mul_le_mul_of_nonpos_left h (neg_nonpos.mpr hδ)).trans
    (mul_le_mul_of_nonneg_right hz (sq_nonneg _))

/-- A switch within tolerance of zero can be negative. Its support needs a
finite bound on both factors in that case. -/
theorem switched_allowance {x y z δ X Y : ℝ} (hδ : 0 ≤ δ) (hz : -δ ≤ z)
    (hx : |x| ≤ X) (hy : |y| ≤ Y) (φ : ℝ) (d : UnitBall a b c) :
    row a b c (z * (x*y*cos φ)) (z * (x*y*sin φ)) (z*x^2) (z*y^2) ≤
      2*δ*(X^2+Y^2) := by
  rcases le_total 0 z with hpos | hneg
  · exact ((supports (mul_nonneg hpos (sq_nonneg x)) (mul_nonneg hpos (sq_nonneg y))).mp
      (switched_graph hpos x y φ) a b c d).trans (by positivity)
  · have hn := (supports (sq_nonneg x) (sq_nonneg y)).mp (graph x y φ)
      (-a) (-b) (-c) (by simpa [UnitBall] using d)
    unfold row at *
    have hn' := mul_le_mul_of_nonneg_left hn (neg_nonneg.mpr hneg)
    linarith only [hn', switched_square hδ hz hx, switched_square hδ hz hy]

/-! ## First-order degeneracy -/

/-- The differential identity holds along every differentiable curve through
the graph. In particular it applies to every straight-line direction, even
at vanishing scale. -/
theorem differential {P Q R F : ℝ → ℝ} {x : ℝ}
    (hp : DifferentiableAt ℝ P x) (hq : DifferentiableAt ℝ Q x)
    (hr : DifferentiableAt ℝ R x) (hf : DifferentiableAt ℝ F x)
    (ep : P x = R x * cos (F x)) (eq : Q x = R x * sin (F x)) :
    P x ^ 2 + Q x ^ 2 - R x ^ 2 = 0 ∧
    deriv (fun t => P t ^ 2 + Q t ^ 2 - R t ^ 2) x =
      2 * P x * deriv (fun t => P t - R t * cos (F t)) x +
      2 * Q x * deriv (fun t => Q t - R t * sin (F t)) x := by
  refine ⟨by rw [ep, eq, radius, sub_self], ?_⟩
  have dg := ((hp.hasDerivAt.fun_pow 2).fun_add (hq.hasDerivAt.fun_pow 2)).fun_sub
    (hr.hasDerivAt.fun_pow 2)
  have dp := hp.hasDerivAt.fun_sub (hr.hasDerivAt.fun_mul hf.hasDerivAt.cos)
  have dq := hq.hasDerivAt.fun_sub (hr.hasDerivAt.fun_mul hf.hasDerivAt.sin)
  rw [dg.deriv, dp.deriv, dq.deriv, ep, eq]
  norm_num
  linear_combination 2 * R x * deriv R x * Real.cos_sq_add_sin_sq (F x)

/-- No tangent to the two definitions can strictly decrease their active
cone constraint. -/
theorem no_descent {P Q R F : ℝ → ℝ} {x : ℝ}
    (hp : DifferentiableAt ℝ P x) (hq : DifferentiableAt ℝ Q x)
    (hr : DifferentiableAt ℝ R x) (hf : DifferentiableAt ℝ F x)
    (ep : P x = R x * cos (F x)) (eq : Q x = R x * sin (F x))
    (tp : deriv (fun t => P t - R t * cos (F t)) x = 0)
    (tq : deriv (fun t => Q t - R t * sin (F t)) x = 0) :
    deriv (fun t => P t ^ 2 + Q t ^ 2 - R t ^ 2) x = 0 := by
  rw [(differential hp hq hr hf ep eq).2, tp, tq]
  ring

end Minlp.PolarPairs
