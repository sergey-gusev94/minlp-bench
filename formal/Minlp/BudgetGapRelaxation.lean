module

public import Minlp.BudgetGapProducts
public import Minlp.BudgetGapLaw
public import Minlp.BudgetGapVertices

@[expose] public section

/-!
# Strict gap after the budget-square inequality

The same matrix meets all the stated relaxation conditions at once.
The support inequality of the exact oracle excludes it even after
projecting onto the moments present in the objective.
-/

noncomputable section
namespace Minlp.BudgetGap

theorem witness_relaxed : Relaxed witness :=
  ⟨first_moment none,witness_psd,all_products,equality,small_projections,square_zero.ge⟩

theorem relaxed_min : IsLeast (value '' {X | Relaxed X}) 0 := by
  refine ⟨⟨witness,witness_relaxed,value_zero⟩,?_⟩
  rintro _ ⟨X,hX,rfl⟩
  exact relaxed_lower hX

theorem separated : witness ∉ convexHull ℝ (lift '' {z | feasible z}) := by
  intro h
  have he := hull_lower h
  rw [value_zero] at he
  norm_num at he

/-- An explicit rational matrix realizes the relaxed minimum. The
inequality cutting it off is already valid on the joint star moments. -/
theorem gap :
    IsLeast (q '' {z | feasible z}) (1/160) ∧
    IsLeast (value '' {X | Relaxed X}) 0 ∧
    Relaxed witness ∧ value witness = 0 ∧
    (∀ i j, ∃ a : ℚ, (a : ℝ) = witness i j) ∧
    witness ∉ convexHull ℝ (lift '' {z | feasible z}) ∧
    IsLeast (cut '' starModel.momentHull) (1/160) ∧
    cut (joint witness) = 0 ∧ joint witness ∉ starModel.momentHull :=
  ⟨exact_min,relaxed_min,witness_relaxed,value_zero,rational_entries,separated,joint_support⟩

end Minlp.BudgetGap
