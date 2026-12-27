module

public import Minlp.ConditionalServiceBounds

@[expose] public section

/-!
# Conditional service at fractional selectors

Supplement A, `shared-service-conditional`. The two conditional rows impose
different service floors at every positive fractional selector and positive
load below capacity. All real cut parameters give valid inequalities, but
only those at least one give contact on the nonnegative congestion domain.
-/

namespace Minlp.ConditionalService
open StationPatterns

variable {α c s t y k r : ℝ}

/-- The first row applies the congestion law to the normalized load
without scaling the service floor by the selector. -/
theorem switched_iff (hα : 0 < α) (hc : 0 < c) (hs : 0 ≤ s) (hy : 0 < y) :
    capacity .switched α c s t y ↔ t < α*y ∧ c*(t/y)/(α-t/y) ≤ s := by
  have he : capacity .switched α c s t y ↔ capacity .plain (α*y) c s t 1 := by
    simp only [capacity, mul_right_comm α s y]
  rw [he, active_iff .plain (mul_pos hα hy) hc hs]
  refine and_congr_right fun hp => ?_
  have hd := sub_pos.mpr hp
  have hd' := sub_pos.mpr ((div_lt_iff₀ hy).mpr hp)
  rw [show c*(t/y)/(α-t/y) = c*t/(α*y-t) by field_simp]

/-- The lowest service allowed by the second row violates the first at
every strictly fractional selector and every admissible positive load. -/
theorem strict_fractional (hα : 0 < α) (hc : 0 < c) (hy : 0 < y) (hu : y < 1)
    (ht : 0 < t) (hp : t < α*y) :
    let v := y * (c*(t/y)/(α-t/y))
    capacity .perspective α c v t y ∧ ¬ capacity .switched α c v t y := by
  have hf := div_pos (mul_pos hc (div_pos ht hy)) (sub_pos.mpr ((div_lt_iff₀ hy).mpr hp))
  have hv := (mul_pos hy hf).le
  exact ⟨(perspective_iff hα hc hv hy).mpr ⟨hp, le_rfl⟩,
    fun h => (mul_lt_of_lt_one_left hf hu).not_ge ((switched_iff hα hc hv hy).mp h).2⟩

/-- The residual square vanishes at a unique parameter for each load. -/
theorem contact_iff (hα : 0 < α) (hc : 0 < c) (hr : r < α) :
    slope α c k * r - penalty c k = c*r/(α-r) ↔ k = α/(α-r) := by
  have hd := sub_pos.mpr hr
  rw [sub_eq_add_neg, eq_comm, ← sub_eq_zero, residual hα hr,
    div_eq_zero_iff, or_iff_left (mul_pos hα hd).ne', mul_eq_zero,
    or_iff_right hc.ne', sq_eq_zero_iff, sub_eq_zero, eq_div_iff hd.ne', eq_comm]

/-- Contact on the physical domain is equivalent to the tangent parameter
restriction, independently of any tighter link bound. -/
theorem tangent_parameter_iff (hα : 0 < α) (hc : 0 < c) :
    (∃ r : ℝ, 0 ≤ r ∧ r < α ∧ slope α c k * r - penalty c k = c*r/(α-r)) ↔
      1 ≤ k := by
  constructor
  · rintro ⟨r, hz, hr, he⟩
    rw [(contact_iff hα hc hr).mp he]
    exact (tight hα hc hz hr).1
  · intro hk
    have hp := lt_of_lt_of_le zero_lt_one hk
    have hr := sub_lt_self α (div_pos hα hp)
    refine ⟨α - α/k, sub_nonneg.mpr (div_le_self hα.le hk), hr,
      (contact_iff hα hc hr).mpr ?_⟩
    rw [sub_sub_cancel]
    field_simp

end Minlp.ConditionalService
