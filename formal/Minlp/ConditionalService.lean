module

public import Minlp.StationPatterns

@[expose] public section

/-!
# Conditional shared-service rows

Supplement A, `shared-service-conditional`. We distinguish the two selector
positions even off the binary set. With off links, the exact binary block
in all four encodings is the same union of single-mode sets.
-/

namespace Minlp.ConditionalService
open Finset StationPatterns

variable {α c s t y M : ℝ}

theorem positive_scaling {q x : ℝ} (hq : 0 < q) : q * x ≤ 0 ↔ x ≤ 0 := by
  simpa using (mul_le_mul_iff_right₀ hq : q*x ≤ q*0 ↔ x ≤ 0)

/-- Division by the remaining capacity is sound even at zero load. -/
theorem active_iff (form : Form) (hα : 0 < α) (hc : 0 < c) (hs : 0 ≤ s) :
    capacity form α c s t 1 ↔ t < α ∧ c*t/(α-t) ≤ s := by
  rw [active form hc hs]
  constructor
  · intro h
    have hp : t < α := by
      by_contra! he
      have hct := mul_pos hc (hα.trans_le he)
      nlinarith only [h, hct, mul_le_mul_of_nonneg_left he hs]
    exact ⟨hp, (div_le_iff₀ (sub_pos.mpr hp)).mpr (by nlinarith only [h])⟩
  · rintro ⟨hp,h⟩
    nlinarith only [(div_le_iff₀ (sub_pos.mpr hp)).mp h]

theorem off_switched (hs : 0 ≤ s) (ht : 0 ≤ t) (hc : 0 < c) :
    capacity .switched α c s t 0 ↔ t = 0 := by
  simp only [capacity, mul_zero, sub_zero, ← add_mul]
  rw [positive_scaling (add_pos_of_nonneg_of_pos hs hc)]
  exact ⟨fun h => h.antisymm ht, fun h => h.le⟩

theorem off_perspective :
    capacity .perspective α c s t 0 ↔ s*t ≤ 0 := by
  simp [capacity]

/-- The off link is indispensable at zero service. With an allowance it
can admit a positive load even though the exact conic sign test fails. -/
theorem off_leak {δ : ℝ} (ht : 0 < t) (hδ : t ≤ δ) :
    capacity .perspective α c 0 t 0 ∧ t ≤ M*0 + δ ∧ α*0-t < 0 := by
  simp [off_perspective, hδ, ht]

/-- At a positive selector, even for fractional values, the second
conditional row is exactly the scaled perspective inequality. -/
theorem perspective_iff (hα : 0 < α) (hc : 0 < c) (hs : 0 ≤ s)
    (hy : 0 < y) : capacity .perspective α c s t y ↔
      t < α*y ∧ y * (c*(t/y)/(α-t/y)) ≤ s := by
  have h : capacity .perspective α c s t y ↔ capacity .plain (α*y) (c*y) s t 1 := by
    simp only [capacity, mul_right_comm c t y, mul_right_comm α s y]
  rw [h, active_iff .plain (mul_pos hα hy) (mul_pos hc hy) hs]
  refine and_congr_right fun hp => ?_
  have hf : 0 < α-t/y := sub_pos.mpr ((div_lt_iff₀ hy).mpr hp)
  have hg := sub_pos.mpr hp
  rw [show y * (c*(t/y)/(α-t/y)) = c*y*t/(α*y-t) by field_simp]

/-- The first conditional row dominates the second between 0 and 1. -/
theorem switched_implies (hc : 0 < c) (ht : 0 ≤ t) (hy : y ≤ 1)
    (h : capacity .switched α c s t y) : capacity .perspective α c s t y := by
  simp only [capacity] at h ⊢
  linarith only [h, mul_le_mul_of_nonneg_left hy (mul_nonneg hc.le ht)]

/-- The midpoint of the off state and a tight active state is feasible
for the second row and violates the first, for any positive active load. -/
theorem switched_midpoint (hc : 0 < c) (ht : 0 < t) (hp : t < α) :
    let v := c*t/(α-t)
    capacity .switched α c 0 0 0 ∧ capacity .switched α c v t 1 ∧
    capacity .perspective α c (v/2) (t/2) (1/2) ∧
    ¬ capacity .switched α c (v/2) (t/2) (1/2) := by
  let v := c*t/(α-t)
  have hv : v*(α-t) = c*t := div_mul_cancel₀ _ (sub_pos.mpr hp).ne'
  change capacity .switched α c 0 0 0 ∧ capacity .switched α c v t 1 ∧
    capacity .perspective α c (v/2) (t/2) (1/2) ∧
    ¬ capacity .switched α c (v/2) (t/2) (1/2)
  simp only [capacity]
  refine ⟨by simp, ?_, ?_, ?_⟩ <;> nlinarith only [hv, mul_pos hc ht]

theorem rotated_cone (hα : 0 < α) (hc : 0 < c) (hs : 0 ≤ s)
    (hy : 0 ≤ y) (link : t ≤ M*y) :
    capacity .perspective α c s t y ↔
      c*α*y^2 ≤ (α*y-t)*(s+c*y) ∧ 0 ≤ α*y-t ∧ 0 ≤ s+c*y := by
  constructor
  · intro h
    have hsign : t ≤ α*y := by
      rcases hy.eq_or_lt with rfl | hp
      · simpa using link
      · exact ((perspective_iff hα hc hs hp).mp h).1.le
    refine ⟨?_, sub_nonneg.mpr hsign, by positivity⟩
    simp only [capacity] at h
    linarith only [h]
  · rintro ⟨h,-,-⟩
    simp only [capacity]
    linarith only [h]

variable {J : Type*} [Fintype J]

/-- An integral selector vector of mass strictly below two is zero
or has just one unit coordinate. This threshold also covers packing
constraints with an acceptance margin. -/
theorem one_or_none [DecidableEq J] {z : J → ℝ} (hz : ∀ i, z i = 0 ∨ z i = 1)
    (hsum : ∑ i, z i < 2) : z = 0 ∨ ∃ i, z = Pi.single i 1 := by
  by_cases h : ∃ i, z i = 1
  · obtain ⟨i,hi⟩ := h
    right
    refine ⟨i, funext fun j => ?_⟩
    by_cases he : j = i
    · subst j
      simp [hi]
    rw [Pi.single_eq_of_ne he]
    rcases hz j with hj|hj
    · exact hj
    have hp : z j + z i ≤ ∑ k, z k := by
      rw [← sum_pair he]
      refine sum_le_sum_of_subset_of_nonneg (subset_univ _) ?_
      intro k _ _
      rcases hz k with hk | hk <;> simp [hk]
    linarith only [hp, hsum, hj, hi]
  · left
    exact funext fun i => (hz i).resolve_right (fun he => h ⟨i,he⟩)

/-- The model with checked links and all four forms reduces exactly to
the off atom and the single-mode atoms used in the disjunctive hull.
Extra packing columns are immaterial once the group packing is derived. -/
theorem block_iff [DecidableEq J] (form : J → Form) {A C L t y : J → ℝ}
    (hA : ∀ j, 0 < A j) (hC : ∀ j, 0 < C j) :
    (0 ≤ s ∧ ∑ j, y j ≤ 1 ∧ ∀ j, (y j = 0 ∨ y j = 1) ∧ 0 ≤ t j ∧ t j ≤ L j*y j ∧
       capacity (form j) (A j) (C j) s (t j) (y j)) ↔
    (0 ≤ s ∧ t = 0 ∧ y = 0) ∨
      (∃ j r, (0 ≤ r ∧ r ≤ L j ∧ r < A j) ∧ C j*r/(A j-r) ≤ s ∧
        t = Pi.single j r ∧ y = Pi.single j (1 : ℝ)) := by
  have hzero (j : J) (hs : 0 ≤ s) :
      capacity (form j) (A j) (C j) s 0 0 :=
    (inactive (form j) (hA j) (hC j) hs le_rfl
      (show (0 : ℝ) ≤ L j*0 by simp)).2
  constructor
  · rintro ⟨hs,hpack,h⟩
    have hoff (j : J) (hj : y j = 0) : t j = 0 :=
      (h j).2.1.antisymm' (by simpa [hj] using (h j).2.2.1)
    rcases one_or_none (fun j => (h j).1) (lt_of_le_of_lt hpack one_lt_two) with he | ⟨j,he⟩
    · exact .inl ⟨hs, funext fun i => hoff i (by simp [he]), he⟩
    have hy : y j = 1 := by simp [he]
    have ha := (active_iff (form j) (hA j) (hC j) hs).mp
      (by simpa [hy] using (h j).2.2.2 : capacity (form j) (A j) (C j) s (t j) 1)
    refine .inr ⟨j, t j, ⟨(h j).2.1, by simpa [hy] using (h j).2.2.1, ha.1⟩, ha.2, ?_, he⟩
    ext i
    by_cases hij : i = j
    · simp [hij]
    · rw [Pi.single_eq_of_ne hij]
      exact hoff i (by rw [he,Pi.single_eq_of_ne hij])
  · rintro (⟨hs,rfl,rfl⟩ | ⟨j,r,⟨hr,hl,hp⟩,hf,rfl,rfl⟩)
    · exact ⟨hs,by simp, fun i => by simp [hzero i hs]⟩
    have hs : 0 ≤ s :=
      le_trans (div_nonneg (mul_nonneg (hC j).le hr) (sub_nonneg.mpr hp.le)) hf
    refine ⟨hs, by simp [Pi.single_apply], fun i => ?_⟩
    by_cases he : i = j
    · subst i
      simp [hr, hl, active_iff (form j) (hA j) (hC j) hs, hp, hf]
    · simp [Pi.single_eq_of_ne he, hzero i hs]

end Minlp.ConditionalService
