module

public import Minlp.RadialKernels

@[expose] public section

/-!
# Improved radial estimate near the Matérn profile

The low-dimensional box method uses a smaller cubic reserve than the general
composite envelope. We first differentiate the Hessian quadratic form for
`3 b = a²`, including at the centre. Polarization turns its scalar Lipschitz
bound into the operator norm estimate. Affine dependence on `b` then lets us
bound the perturbation with the general estimate from `RadialKernels`.
-/

noncomputable section
open Real Set Filter InnerProductSpace
open NormedSpace (normalize norm_normalize norm_smul_normalize)
open scoped RealInnerProductSpace Topology
open Minlp.RadialKernels

namespace Minlp.Matern

variable {a b : ℝ}

/-- The radial and transverse parts of the third derivative, after
factoring out the positive constant `A = a^3/3`. -/
private theorem rates {x : ℝ} (hx : 0 ≤ x) :
    x * exp (-x) ≤ 1/2 ∧ |(3-x) * (x * exp (-x))| ≤ 1 := by
  have h₂ := Real.sum_le_exp_of_nonneg hx 3
  norm_num [Finset.sum_range_succ] at h₂
  rw [exp_neg, ← div_eq_mul_inv, ← mul_div_assoc, abs_div, abs_of_pos (exp_pos _),
    div_le_iff₀ (exp_pos _), div_le_iff₀ (exp_pos _), one_mul]
  refine ⟨?_, abs_le.mpr ⟨?_, ?_⟩⟩
  · nlinarith only [h₂, sq_nonneg (x-1)]
  · rcases le_total x 3 with h | h
    · exact (neg_nonpos.mpr (exp_pos _).le).trans (mul_nonneg (sub_nonneg.mpr h) hx)
    · have h₃ := Real.sum_le_exp_of_nonneg hx 4
      norm_num [Finset.sum_range_succ] at h₃
      nlinarith only [h₃, hx, mul_le_mul_of_nonneg_right h (sq_nonneg x)]
  · nlinarith only [h₂, sq_nonneg (x-1), sq_nonneg x]

/-- With `s = ⟪u,v⟫²`, the squared norm splits into the component along
`u` and its orthogonal complement. -/
private theorem angular {α β A s : ℝ} (hα : |α| ≤ A) (hβ : |β| ≤ A / 2)
    (hs : 0 ≤ s) (hs' : s ≤ 1) :
    (β*(1-s) + α*s)^2 + 4*β^2*s*(1-s) ≤ A^2 := by
  have hm := sub_nonneg.mpr hs'
  have hu : |β*(1-s) + α*s| ≤ A / 2 * (1-s) + A*s := by
    refine (abs_add_le _ _).trans ?_
    rw [abs_mul, abs_mul, abs_of_nonneg hs, abs_of_nonneg hm]
    gcongr
  have hx := pow_le_pow_left₀ (abs_nonneg _) hu 2
  have hy := pow_le_pow_left₀ (abs_nonneg _) hβ 2
  rw [sq_abs] at hx hy
  calc
    _ ≤ (A/2*(1-s)+A*s)^2 + 4*(A/2)^2*s*(1-s) := by gcongr
    _ = A^2 - 3*(A*(1-s))^2/4 := by ring
    _ ≤ _ := sub_le_self _ (by positivity)

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

private def third (a : ℝ) (v x : E) : E :=
  let X := a * ‖x‖
  let β := a^3/3 * (X * exp (-X))
  let t := ⟪v, normalize x⟫
  (β * (1-X*t^2)) • normalize x + (2*β*t) • v

private theorem third_bound (ha : 0 < a) {v : E} (hv : ‖v‖ = 1) (x : E) :
    ‖third a v x‖ ≤ a^3/3 := by
  by_cases hx : x = 0
  · subst x
    simp only [third, norm_zero, mul_zero, zero_mul, zero_smul, add_zero]
    positivity
  let X := a * ‖x‖
  let A := a^3/3
  let β := A * (X * exp (-X))
  let t := ⟪v, normalize x⟫
  have hX : 0 ≤ X := by unfold X; positivity
  have hA : 0 ≤ A := by unfold A; positivity
  obtain ⟨h₁,h₂⟩ := rates hX
  have hβ : |β| ≤ A/2 := by
    rw [abs_of_nonneg (show 0 ≤ β by unfold β; positivity)]
    exact (mul_le_mul_of_nonneg_left h₁ hA).trans_eq (by ring)
  have hα : |(3-X)*β| ≤ A := by
    unfold β
    rw [mul_left_comm, abs_mul, abs_of_nonneg hA]
    exact mul_le_of_le_one_right hA h₂
  have hu := norm_normalize hx
  have ht : t^2 ≤ 1 := by
    have h := norm_inner_le_norm (𝕜 := ℝ) v (normalize x)
    rw [Real.norm_eq_abs, hv, hu, one_mul] at h
    simpa using pow_le_pow_left₀ (abs_nonneg _) h 2
  have hsq : ‖third a v x‖ ^ 2 ≤ A^2 := by
    refine le_trans (le_of_eq ?_) (angular hα hβ (sq_nonneg t) ht)
    change ‖(β * (1-X*t^2)) • normalize x + (2*β*t) • v‖^2 = _
    rw [norm_add_sq_real, real_inner_smul_left, real_inner_smul_right,
      real_inner_comm, norm_smul, norm_smul, hu, hv, mul_one, mul_one, Real.norm_eq_abs,
      Real.norm_eq_abs, sq_abs, sq_abs]
    unfold t
    ring
  exact le_of_sq_le_sq hsq hA

private def form (a : ℝ) (v x : E) : ℝ :=
  P a (a^2/3) ‖x‖ + (a^4/3 * exp (-(a*‖x‖))) * ⟪v,x⟫^2

private theorem form_eq (a : ℝ) {v : E} (hv : ‖v‖ = 1) (x : E) :
    ⟪hessian a (a^2/3) x v,v⟫ = form a v x := by
  have h : ‖x‖ * ⟪normalize x,v⟫ = ⟪x,v⟫ := by
    rw [← real_inner_smul_left, norm_smul_normalize]
  simp only [hessian, add_apply, smul_apply, radial,
    rankOne_apply, inner_add_left, real_inner_smul_left, ContinuousLinearMap.id_apply,
    real_inner_self_eq_norm_sq, hv, form, P', real_inner_comm x v]
  linear_combination a^4/3 * exp (-(a*‖x‖)) * ⟪x,v⟫ * h

private theorem form_zero (a : ℝ) (v : E) :
    HasFDerivAt (form a v) (0 : E →L[ℝ] ℝ) 0 := by
  have ht : Tendsto (fun x : E => ‖x‖) (𝓝 0) (𝓝 0) := by
    simpa using (continuous_norm.continuousAt (x := (0 : E))).tendsto
  have hp : HasFDerivAt (fun x : E => P a (a^2/3) ‖x‖) (0 : E →L[ℝ] ℝ) 0 := by
    have h := hasFDerivAt_iff_tendsto.mp (d_P a (a^2/3) 0).hasFDerivAt
    rw [hasFDerivAt_iff_tendsto]
    simpa [Function.comp_def, P', show a^2 - 3*(a^2/3) = 0 by ring] using h.comp ht
  have hq : HasFDerivAt (fun x : E => (a^4/3 * exp (-(a*‖x‖))) * ⟪v,x⟫^2)
      (0 : E →L[ℝ] ℝ) 0 := by
    have h := ((innerSL ℝ v).hasFDerivAt (x := (0 : E))).pow 2
    simp only [innerSL_apply_apply, inner_zero_right, Nat.reduceSub, pow_one, smul_zero,
      zero_smul] at h
    have hc : ContinuousAt (fun x : E => a^4/3 * exp (-(a*‖x‖))) 0 := by fun_prop
    have hq := hc.tendsto.norm.mul (hasFDerivAt_iff_tendsto.mp h)
    rw [hasFDerivAt_iff_tendsto]
    simp only [norm_zero, inner_zero_right, ne_eq, OfNat.ofNat_ne_zero,
      not_false_eq_true, zero_pow, mul_zero, sub_zero, zero_apply,
      norm_mul] at hq ⊢
    simpa only [mul_left_comm] using hq
  simpa only [form, Pi.add_def, add_zero] using! hp.add hq

private theorem form_deriv (a : ℝ) (v x : E) :
    HasFDerivAt (form a v) (innerSL ℝ (third a v x)) x := by
  by_cases hx : x = 0
  · subst x
    simpa [third] using form_zero a v
  have dn := norm_deriv hx
  have hp := (d_P a (a^2/3) ‖x‖).comp_hasFDerivAt x dn
  have he := ((dn.const_mul a).neg.exp).const_mul (a^4/3)
  have hq := ((innerSL ℝ v).hasFDerivAt (x := x)).pow 2
  convert! hp.add (he.mul hq) using 1
  ext w
  have h : ⟪v,x⟫ = ‖x‖ * ⟪v,normalize x⟫ := by
    rw [← real_inner_smul_right, norm_smul_normalize]
  simp [third, P', h]
  ring

private theorem diagonal_bound (ha : 0 < a) (x y v : E) :
    |⟪(hessian a (a^2/3) y - hessian a (a^2/3) x) v, v⟫| ≤
      a^3/3 * ‖y-x‖ * ‖v‖^2 := by
  let T := hessian a (a^2/3) y - hessian a (a^2/3) x
  have hu (u : E) (hu : ‖u‖ = 1) : |⟪T u,u⟫| ≤ a^3/3 * ‖y-x‖ := by
    unfold T
    rw [sub_apply, inner_sub_left, form_eq a hu, form_eq a hu, ← Real.norm_eq_abs]
    apply Convex.norm_image_sub_le_of_norm_hasFDerivWithin_le
      (fun z _ => (form_deriv a u z).hasFDerivWithinAt) _ (convex_univ (𝕜 := ℝ))
      (mem_univ _) (mem_univ _)
    intro z _
    rw [innerSL_apply_norm]
    exact third_bound ha hu z
  by_cases hv : v = 0
  · simp [hv]
  have h := mul_le_mul_of_nonneg_right (hu (normalize v) (norm_normalize hv)) (sq_nonneg ‖v‖)
  calc
    _ = |⟪T (‖v‖ • normalize v), ‖v‖ • normalize v⟫| := by rw [norm_smul_normalize]
    _ = |⟪T (normalize v), normalize v⟫| * ‖v‖^2 := by
      rw [map_smul, real_inner_smul_left, real_inner_smul_right, abs_mul, abs_mul,
        abs_of_nonneg (norm_nonneg _)]
      ring
    _ ≤ _ := h

theorem symmetric (a b : ℝ) (x v w : E) :
    ⟪hessian a b x v,w⟫ = ⟪hessian a b x w,v⟫ := by
  simp only [hessian, add_apply, smul_apply, ContinuousLinearMap.id_apply, radial,
    rankOne_apply, NormedSpace.normalize, inner_add_left, real_inner_smul_left, real_inner_comm v w]
  ring

/-- The exact Matérn case. Symmetry allows polarization without doubling
the constant obtained from the directional curvature. -/
theorem matern_bound (ha : 0 < a) (x y : E) :
    ‖hessian a (a^2/3) y - hessian a (a^2/3) x‖ ≤ a^3/3 * ‖y-x‖ := by
  apply ContinuousLinearMap.opNorm_le_of_re_inner_le (by positivity)
  intro v w hv hw
  let T := hessian a (a^2/3) y - hessian a (a^2/3) x
  change ⟪T v, w⟫ ≤ _
  have ht : ⟪T w,v⟫ = ⟪T v,w⟫ := by
    simp only [T, sub_apply, inner_sub_left, symmetric a (a^2/3) y w v, symmetric a (a^2/3) x w v]
  have hp := (abs_le.mp (diagonal_bound ha x y (v+w))).2
  have hm := (abs_le.mp (diagonal_bound ha x y (v-w))).1
  change ⟪T (v+w), v+w⟫ ≤ _ at hp
  change _ ≤ ⟪T (v-w), v-w⟫ at hm
  rw [map_add, inner_add_left, inner_add_right, inner_add_right, ht, norm_add_sq_real, hv, hw] at hp
  rw [map_sub, inner_sub_left, inner_sub_right, inner_sub_right, ht, norm_sub_sq_real, hv, hw] at hm
  linarith only [hp,hm]

private def perturb (a : ℝ) (x : E) : E →L[ℝ] E := hessian a 1 x - hessian a 0 x

private theorem affine (a b c : ℝ) (x : E) :
    hessian a b x = hessian a c x + (b-c) • perturb a x := by
  unfold perturb hessian P P'
  module

/-- Isolate the coefficient of the perturbation by testing the general
estimate at arbitrary positive scale. The constant term disappears. -/
private theorem perturb_bound (ha : 0 < a) (x y : E) :
    ‖perturb a y - perturb a x‖ ≤ 22*a * ‖y-x‖ := by
  let D := perturb a y - perturb a x
  let H := hessian a 0 y - hessian a 0 x
  have h (t : ℝ) (ht : 0 < t) :
      t * (‖D‖ - 22*a*‖y-x‖) ≤ 5*a^3*‖y-x‖ + ‖H‖ := by
    have he : t • D = (hessian a t y - hessian a t x) - H := by
      rw [affine a t 0 y, affine a t 0 x, sub_zero]
      unfold D H
      module
    have hL : L₃ a t ≤ 5*a^3 + t*22*a := by
      unfold L₃
      have hb : |a^2 - 3*t| ≤ a^2 + 3*t := by
        exact (abs_sub _ _).trans_eq
          (congrArg₂ (· + ·) (abs_of_nonneg (sq_nonneg a)) (abs_of_pos (by positivity)))
      linarith only [mul_le_mul_of_nonneg_left hb ha.le]
    have h₁ := norm_sub_le (hessian a t y - hessian a t x) H
    rw [← he, norm_smul, Real.norm_eq_abs, abs_of_pos ht] at h₁
    linarith only [h₁, hessian_bound ha ht.le x y, mul_le_mul_of_nonneg_right hL (norm_nonneg (y-x))]
  by_contra! hbad
  have hpos : 0 < ‖D‖ - 22*a*‖y-x‖ := sub_pos.mpr hbad
  let m := 5*a^3*‖y-x‖ + ‖H‖
  have hm : 0 ≤ m := by unfold m; positivity
  have h₀ := h ((m+1)/(‖D‖ - 22*a*‖y-x‖)) (by positivity)
  rw [div_mul_cancel₀ _ hpos.ne'] at h₀
  exact (lt_add_one m).not_ge h₀

/-- Global Lipschitz constant used by the low-dimensional search. -/
def L (a b : ℝ) : ℝ := a^3/3 + 22*a*|b-a^2/3|

theorem nonneg (ha : 0 < a) (b : ℝ) : 0 ≤ L a b := by unfold L; positivity

/-- The estimate holds through the centre and even for arbitrary real `b`. -/
theorem hessian_lipschitz (ha : 0 < a) (b : ℝ) (x y : E) :
    ‖hessian a b y - hessian a b x‖ ≤ L a b * ‖y-x‖ := by
  have eq : hessian a b y - hessian a b x = hessian a (a^2/3) y - hessian a (a^2/3) x +
      (b-a^2/3) • (perturb a y - perturb a x) := by
    rw [affine a b (a^2/3) y, affine a b (a^2/3) x, smul_sub]
    abel
  rw [eq]
  refine (norm_add_le _ _).trans ?_
  rw [norm_smul, Real.norm_eq_abs]
  refine (add_le_add (matern_bound ha x y)
    (mul_le_mul_of_nonneg_left (perturb_bound ha x y) (abs_nonneg _))).trans_eq ?_
  unfold L
  ring

end Minlp.Matern
