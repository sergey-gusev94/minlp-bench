module

public import Minlp.ContrastEnclosure

@[expose] public section

/-!
# Rational spacing certificates for the centered stencil

The two tests of the `radial-contrast-bounds` appendix use the squared
distance directly or compare an upper bound for g(d) with g(0). For a
strict spacing inequality the latter succeeds at all sufficiently fine
positive rational tolerances.
-/

namespace Minlp.ContrastEnclosure
open Real Set RadialContrast RadialKernels Filter Topology

variable {a b s δ : ℚ} {d : ℝ}

/-- A sufficient lower bound on the squared distance, clipped before squaring. -/
def spacingThreshold (a b : ℚ) : ℚ := (max 0 (2*(3*b-a^2)/(a*(a^2-2*b))))^2

theorem spacing_squared (h : Parameters a b) (hd : 0 ≤ d) (hs : d^2 = s)
    (test : spacingThreshold a b ≤ s) : P a b 0 ≤ P a b d := by
  rcases hd.eq_or_lt with rfl|hd
  · exact le_rfl
  have ht := (Rat.cast_le (K := ℝ)).mpr test
  unfold spacingThreshold at ht
  push_cast at ht
  rw [← hs, sq_le_sq₀ (le_max_left _ _) hd.le] at ht
  exact spacing h hd ((le_max_right _ _).trans ht)

/-- Evaluate the linear factor at the right endpoint and the monotone
exponential factor at the nonnegative left endpoint. -/
def gUpper (a b s δ : ℚ) : ℚ :=
  let r := root s δ
  (a^2 - 2*b + a*b*(r+δ)) * (decay (a * max 0 (r-δ)) δ + δ)

private theorem neg_P (a b d : ℝ) :
    -P a b d = (a^2 - 2*b + a*b*d) * exp (-(a*d)) := by unfold P; ring

theorem gUpper_bound (h : Parameters a b) (hd : 0 ≤ d) (hs : d^2 = s) (hδ : 0 < δ) :
    -P a b d ≤ gUpper a b s δ := by
  have hs' : 0 ≤ s := by exact_mod_cast hs ▸ sq_nonneg d
  have ha : 0 < a := by exact_mod_cast h.ha
  have hr := abs_le.mp (root_spec hs' hδ).2
  rw [← hs, Real.sqrt_sq hd] at hr
  have he := (abs_le.mp
    (decay_spec (show 0 ≤ a * max 0 (root s δ-δ) by positivity) hδ)).1
  push_cast at he
  have hlo : max 0 ((root s δ : ℝ) - δ) ≤ d := max_le hd (by linarith only [hr])
  have hhi : d ≤ (root s δ : ℝ) + δ := by linarith only [hr]
  rw [neg_P, gUpper]
  push_cast
  refine mul_le_mul (add_le_add_right (mul_le_mul_of_nonneg_left hhi
    (mul_pos h.ha h.hb).le) _) ?_ (exp_pos _).le
    (add_nonneg h.hA.le (mul_nonneg (mul_pos h.ha h.hb).le (hd.trans hhi)))
  exact (exp_le_exp.mpr (neg_le_neg (mul_le_mul_of_nonneg_left hlo h.ha.le))).trans
    (by linarith only [he])

theorem spacing_direct (h : Parameters a b) (hd : 0 ≤ d) (hs : d^2 = s) (hδ : 0 < δ)
    (test : gUpper a b s δ ≤ a^2-2*b) : P a b 0 ≤ P a b d := by
  have ht := (Rat.cast_le (K := ℝ)).mpr test
  push_cast at ht
  have hbound := (gUpper_bound h hd hs hδ).trans ht
  rw [← neg_le_neg_iff, neg_P a b 0]
  simpa using hbound

private theorem cast_limit : Tendsto (fun t : ℚ => (t : ℝ)) (𝓝[>] 0) (𝓝 0) := by
  simpa using tendsto_nhdsWithin_of_tendsto_nhds (s := Ioi (0 : ℚ))
    (Rat.continuous_coe_real.tendsto 0)

private theorem refine_limit {f g : ℚ → ℝ} {x : ℝ} (hg : Tendsto g (𝓝[>] 0) (𝓝 x))
    (h : ∀ t : ℚ, 0 < t → |f t - g t| ≤ t) :
    Tendsto f (𝓝[>] 0) (𝓝 x) := by
  have hp : ∀ᶠ t : ℚ in 𝓝[>] 0, 0 < t := self_mem_nhdsWithin
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le'
    (by simpa only [sub_zero] using hg.sub cast_limit : Tendsto (fun t => g t - t) _ _)
    (by simpa only [add_zero] using hg.add cast_limit : Tendsto (fun t => g t + t) _ _) ?_ ?_
  · filter_upwards [hp] with t ht'
    linarith only [(abs_le.mp (h t ht')).1]
  filter_upwards [hp] with t ht'
  linarith only [(abs_le.mp (h t ht')).2]

theorem gUpper_tendsto (h : Parameters a b) (hd : 0 ≤ d) (hs : d^2 = s) :
    Tendsto (fun t => (gUpper a b s t : ℝ)) (𝓝[>] 0) (𝓝 (-P a b d)) := by
  have hs' : 0 ≤ s := by exact_mod_cast hs ▸ sq_nonneg d
  have ha : 0 < a := by exact_mod_cast h.ha
  have hr : Tendsto (fun t => (root s t : ℝ)) (𝓝[>] 0) (𝓝 d) := by
    refine refine_limit (g := fun _ => d) tendsto_const_nhds (fun t ht' => ?_)
    simpa only [← hs, sqrt_sq hd] using (root_spec hs' ht').2
  have hlo := (tendsto_const_nhds (x := (0 : ℝ))).max (hr.sub cast_limit)
  simp only [sub_zero, max_eq_right hd] at hlo
  have hx := (tendsto_const_nhds (x := (a:ℝ))).mul hlo
  have he : Tendsto (fun t => (decay (a * max 0 (root s t - t)) t : ℝ))
      (𝓝[>] 0) (𝓝 (exp (-(a*d)))) := by
    refine refine_limit hx.neg.rexp (fun t ht' => ?_)
    simpa using decay_spec (show 0 ≤ a * max 0 (root s t - t) by positivity) ht'
  rw [neg_P]
  have hp := tendsto_const_nhds (x := (a:ℝ)^2 - 2*b)
    |>.add ((tendsto_const_nhds (x := (a:ℝ)*b)).mul (hr.add cast_limit))
  simpa [gUpper] using hp.mul (he.add cast_limit)

theorem spacing_strict (h : Parameters a b) (hd : 0 ≤ d) (hs : d^2 = s)
    (strict : P a b 0 < P a b d) : ∀ᶠ t : ℚ in 𝓝[>] 0, gUpper a b s t < a^2-2*b := by
  have hlt : -P a b d < ((a^2-2*b : ℚ) : ℝ) := by
    simpa [neg_P a b 0] using neg_lt_neg strict
  filter_upwards [(gUpper_tendsto h hd hs).eventually_lt_const hlt] with t ht
  exact_mod_cast ht

end Minlp.ContrastEnclosure
