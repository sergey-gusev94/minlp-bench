module

public import Minlp.PedigreeGrid

@[expose] public section

/-!
# Margin for error in the pedigree dual bound

The gap test leaves a calculable reserve if the dual bound on surviving
extensions has to be decreased. The bound on discarded extensions still
uses the original incumbent and cutoff allowance.
-/

noncomputable section
namespace Minlp.Pedigree.ObjectiveGrid

variable {ι : Type*} [Fintype ι] {r m : ι → ℝ} {q : ℕ} {c : ℝ}

/-- The one-percent test leaves at least 99 percent of a grid step for a
correction to the dual bound. The strict test uses the actual reserve. -/
theorem dual_error_margin (P : (ι → ℝ) → Prop) (hr : Binary r)
    {D z E g incumbent h : ℝ} (he : |incumbent-z| ≤ E)
    (search : ∀ x, Binary x → P x → D-h ≤ value c m x ∨
      ∃ C : ℝ, incumbent ≤ C ∧ C-g ≤ value c m x)
    (hq : 0 < q) (hh : 0 ≤ h)
    (margin : value c m r - min D (z-E-g) + delta q m (nearest q m) ≤
      1 / (100 * (q : ℝ)))
    (reserve : h < 1 / (q : ℝ) -
      (value c m r - min D (z-E-g) + delta q m (nearest q m))) :
    99 / (100 * (q : ℝ)) ≤ 1 / (q : ℝ) -
      (value c m r - min D (z-E-g) + delta q m (nearest q m)) ∧
    ∀ x, Binary x → P x → value c m r - delta q m (nearest q m) ≤ value c m x := by
  constructor
  · have split : 99 / (100 * (q : ℝ)) = 1 / (q : ℝ) - 1 / (100 * (q : ℝ)) := by
      ring
    exact split.trans_le (sub_le_sub_left margin _)
  intro x hx px
  have paid : min D (z-E-g) - h ≤ min (D-h) (z-E-g) :=
    le_min (sub_le_sub_right (min_le_left _ _) _)
      ((sub_le_self _ hh).trans (min_le_right _ _))
  exact (certificate hr hx hq (paid.trans (final_check he (search x hx px)))
    (by linarith only [reserve])).2

/-- The absolute remainder error can be attained even with the stricter
one-percent test and a valid lower bound of zero. This holds at every
scale and for arbitrarily small positive costs. -/
theorem tight_remainder {a : ℝ} (hq : 0 < q) (ha : 0 < a)
    (small : 2*a ≤ 1/(100*(q:ℝ))) :
    let cost := fun _ : Unit => a
    let k := nearest q cost
    let r := fun _ : Unit => (1:ℝ)
    let x := fun _ : Unit => (0:ℝ)
    (∀ y, Binary y → 0 ≤ value 0 cost y) ∧
    value 0 cost r + delta q cost k ≤ 1/(100*(q:ℝ)) ∧
    value 0 (coeff k) r = value 0 (coeff k) x ∧
    0 < delta q cost k ∧
    value 0 cost r - value 0 cost x = delta q cost k := by
  intro cost k r x
  have hq' : 0 < (q:ℝ) := by positivity
  have zero : ∀ i, k i = 0 := by
    intro i
    apply round_eq_zero_iff.mpr
    have h := (le_div_iff₀ (by positivity : 0 < 100*(q:ℝ))).mp small
    change (q:ℝ)*a ∈ Set.Ico _ _
    exact ⟨by linarith only [mul_pos hq' ha], by linarith only [h]⟩
  refine ⟨fun y hy => ?_, ?_⟩
  · rcases hy () with h|h <;> simp [value, dotProduct, cost, h, ha.le]
  · simpa [delta, residual, value, dotProduct, coeff, r, x, zero, cost, abs_of_pos ha,
      ha, ← two_mul] using small

end Minlp.Pedigree.ObjectiveGrid
