module

public import Minlp.PolarPairsSafety
public import Mathlib.Analysis.Convex.Hull
public import Mathlib.Analysis.SpecialFunctions.Trigonometric.Inverse
public import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds

@[expose] public section

/-!
# Polar hulls with angle intervals

The optional chord in the `polar-pair-cones` appendix has an exact converse.
For every point in the cap, the chord through that point parallel to the
boundary joins two points on the given arc, at the very same radius.
-/

noncomputable section
open Real Set

namespace Minlp.PolarPairs

/-- Coordinates (t, p, q), including the radius as a coordinate. -/
abbrev Polar := ℝ × ℝ × ℝ

def arc (l u m h : ℝ) : Set Polar :=
  {x | x.1 ∈ Icc l u ∧ ∃ φ : ℝ, |φ-m| ≤ h ∧
    x.2.1 = x.1 * cos φ ∧ x.2.2 = x.1 * sin φ}

def cap (l u m h : ℝ) : Set Polar :=
  {x | x.1 ∈ Icc l u ∧ x.2.1^2 + x.2.2^2 ≤ x.1^2 ∧
    x.1 * cos h ≤ cos m * x.2.1 + sin m * x.2.2}

variable {l u m h t x y : ℝ}

theorem convex_cap (hl : 0 ≤ l) : Convex ℝ (cap l u m h) := by
  rintro ⟨t,p,q⟩ ⟨ht,hx,hy⟩ ⟨t',p',q'⟩ ⟨ht',hx',hy'⟩ a b ha hb hab
  have hbnd : a*t+b*t' ∈ Icc l u := convex_Icc l u ht ht' ha hb hab
  refine ⟨hbnd, ?_, ?_⟩
  · apply (disk_supports (hl.trans hbnd.1)).mpr
    intro d e hd
    have h₁ := (disk_supports (hl.trans ht.1)).mp hx d e hd
    have h₂ := (disk_supports (hl.trans ht'.1)).mp hx' d e hd
    change d*(a*p+b*p') + e*(a*q+b*q') ≤ a*t+b*t'
    linear_combination a * h₁ + b * h₂
  · change (a*t+b*t')*cos h ≤ cos m*(a*p+b*p') + sin m*(a*q+b*q')
    linear_combination a * hy + b * hy'

theorem arc_subset_cap (hl : 0 ≤ l) (hh : h ≤ π) : arc l u m h ⊆ cap l u m h := by
  rintro ⟨t,p,q⟩ ⟨ht,φ,hφ,hp,hq⟩
  change p = t * cos φ at hp
  change q = t * sin φ at hq
  subst p q
  refine ⟨ht, (radius t φ).le, ?_⟩
  have hc := cos_le_cos_of_nonneg_of_le_pi (abs_nonneg _) hh hφ
  rw [cos_abs, cos_sub] at hc
  change t * cos h ≤ cos m * (t * cos φ) + sin m * (t * sin φ)
  have ht0 : 0 ≤ t := hl.trans ht.1
  linear_combination t * hc

/-- A vertical slice in coordinates rotated by the centre angle. -/
private theorem slice (ht : 0 ≤ t) (hh : h ∈ Icc (0:ℝ) π)
    (hxy : x^2+y^2 ≤ t^2) (hx : t*cos h ≤ x) :
    ∃ θ ∈ Icc (0:ℝ) h, x = t*cos θ ∧ |y| ≤ t*sin θ := by
  rcases ht.eq_or_lt with hzero | hpos
  · subst t
    have hx0 : x = 0 := by nlinarith [sq_nonneg y]
    have hy0 : y = 0 := by nlinarith [sq_nonneg x]
    exact ⟨0, ⟨le_rfl,hh.1⟩, by simp [hx0], by simp [hy0]⟩
  have hx' := abs_le_of_sq_le_sq' (show x^2 ≤ t^2 by nlinarith [sq_nonneg y]) hpos.le
  have he : x = t*cos (arccos (x/t)) := by
    rw [cos_arccos ((le_div_iff₀ hpos).mpr (by linarith [hx'.1]))
      ((div_le_iff₀ hpos).mpr (by linarith [hx'.2])), mul_div_cancel₀ x hpos.ne']
  have hθ : arccos (x/t) ≤ h := by
    have hc := arccos_le_arccos ((le_div_iff₀ hpos).mpr (show cos h*t ≤ x by linarith))
    rwa [arccos_cos hh.1 hh.2] at hc
  refine ⟨_, ⟨arccos_nonneg _, hθ⟩, he, abs_le_of_sq_le_sq ?_
    (mul_nonneg hpos.le (sin_nonneg_of_nonneg_of_le_pi (arccos_nonneg _) (arccos_le_pi _)))⟩
  have hr := radius t (arccos (x/t))
  rw [← he] at hr
  linarith

/-- The exact scaled arc hull, also for a degenerate interval, a singleton
radius or an interval of angles spanning a full period. -/
theorem arc_hull (hl : 0 ≤ l) (hh : h ∈ Icc (0:ℝ) π) :
    convexHull ℝ (arc l u m h) = cap l u m h := by
  apply Subset.antisymm (convexHull_min (arc_subset_cap hl hh.2) (convex_cap hl))
  rintro ⟨t,p,q⟩ ⟨ht,hpq,hc⟩
  let X := cos m*p + sin m*q
  let Y := cos m*q - sin m*p
  have hr : X^2 + Y^2 ≤ t^2 := by
    unfold X Y
    linear_combination hpq + (p^2+q^2) * Real.cos_sq_add_sin_sq m
  obtain ⟨θ,hθ,hx,hy⟩ := slice (hl.trans ht.1) hh hr hc
  obtain ⟨a,b,ha,hb,hab,hy'⟩ :=
    (Convex.mem_Icc ((abs_le.mp hy).1.trans (abs_le.mp hy).2)).mp (abs_le.mp hy)
  have h₁ : (t,t*cos (m-θ),t*sin (m-θ)) ∈ arc l u m h := by
    refine ⟨ht, m-θ, ?_, rfl, rfl⟩
    rw [show m-θ-m = -θ by ring, abs_neg, abs_of_nonneg hθ.1]
    exact hθ.2
  have h₂ : (t,t*cos (m+θ),t*sin (m+θ)) ∈ arc l u m h := by
    refine ⟨ht, m+θ, ?_, rfl, rfl⟩
    rw [add_sub_cancel_left, abs_of_nonneg hθ.1]
    exact hθ.2
  have hmix : (t,p,q) =
      a • ((t,t*cos (m-θ),t*sin (m-θ)) : Polar) +
      b • ((t,t*cos (m+θ),t*sin (m+θ)) : Polar) := by
    have hp : p = cos m * X - sin m * Y := by
      unfold X Y
      linear_combination -p * Real.cos_sq_add_sin_sq m
    have hq : q = sin m * X + cos m * Y := by
      unfold X Y
      linear_combination -q * Real.cos_sq_add_sin_sq m
    ext <;> simp only [Prod.fst_add, Prod.snd_add, Prod.smul_fst, Prod.smul_snd, smul_eq_mul]
    · linear_combination -t * hab
    · rw [hp, hx, ← hy', cos_sub, cos_add]
      linear_combination -t * cos m * cos θ * hab
    · rw [hq, hx, ← hy', sin_sub, sin_add]
      linear_combination -t * sin m * cos θ * hab
  rw [hmix]
  exact convex_convexHull ℝ _ (subset_convexHull ℝ _ h₁) (subset_convexHull ℝ _ h₂) ha hb hab

/-- For a free angle the chord disappears and the disk gives the entire hull. -/
theorem disk_hull (hl : 0 ≤ l) :
    convexHull ℝ {x : Polar | x.1 ∈ Icc l u ∧ ∃ φ : ℝ,
      x.2.1 = x.1*cos φ ∧ x.2.2 = x.1*sin φ} =
      {x | x.1 ∈ Icc l u ∧ x.2.1^2+x.2.2^2 ≤ x.1^2} := by
  have he : cap l u 0 π = {x | x.1 ∈ Icc l u ∧ x.2.1^2+x.2.2^2 ≤ x.1^2} := by
    ext ⟨t,p,q⟩
    refine ⟨fun h => ⟨h.1,h.2.1⟩, ?_⟩
    rintro ⟨ht,hpq⟩
    refine ⟨ht,hpq,?_⟩
    simp only [cos_zero, sin_zero, cos_pi, mul_neg_one, one_mul, zero_mul, add_zero]
    exact (abs_le_of_sq_le_sq' (show p^2 ≤ t^2 by nlinarith [sq_nonneg q]) (hl.trans ht.1)).1
  rw [← he]
  apply Subset.antisymm
  · apply convexHull_min _ (convex_cap hl)
    rw [he]
    rintro ⟨t,p,q⟩ ⟨ht,φ,hp,hq⟩
    exact ⟨ht,by rw [hp,hq,radius]⟩
  · rw [← arc_hull hl (show π ∈ Icc (0:ℝ) π from ⟨pi_pos.le,le_rfl⟩)]
    apply convexHull_mono
    rintro x ⟨ht,φ,_,hp,hq⟩
    exact ⟨ht,φ,hp,hq⟩

theorem symmetric_chord (hl : 0 ≤ l) (hh : h ≤ π) {k : ℝ}
    (hk : k ≤ 1-h^2/2) {x : Polar} (hx : x ∈ arc l u 0 h) : x.1*k ≤ x.2.1 := by
  obtain ⟨ht,_,hc⟩ := arc_subset_cap hl hh hx
  simp only [cos_zero, sin_zero, one_mul, zero_mul, add_zero] at hc
  exact (mul_le_mul_of_nonneg_left (hk.trans one_sub_sq_div_two_le_cos) (hl.trans ht.1)).trans hc

end Minlp.PolarPairs
