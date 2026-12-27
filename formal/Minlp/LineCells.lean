module

public import Mathlib.Data.Finset.Powerset
public import Mathlib.Algebra.Order.Archimedean.Real.Basic

@[expose] public section

/-!
# Closed cells of a planar line arrangement

For the budget star, the two coordinates are the center and the resource
multiplier. We assign ties to the nonnegative side when enumerating labels,
then retain weak inequalities on both sides when optimizing on a cell.
-/

noncomputable section
namespace Minlp.LineCells

variable {I : Type*} (a b c : I → ℝ)

def eval (i : I) (p : ℝ × ℝ) := a i * p.1 + b i * p.2 + c i

def pattern (s : Finset I) (p : ℝ × ℝ) := s.filter fun i => 0 ≤ eval a b c i p

open scoped Classical in
def patterns (s : Finset I) : Finset (Finset I) :=
  s.powerset.filter fun u => ∃ p, pattern a b c s p = u

theorem pattern_subset (s : Finset I) (p : ℝ × ℝ) : pattern a b c s p ⊆ s :=
  Finset.filter_subset _ _

variable [DecidableEq I]

def Cell (s u : Finset I) (p : ℝ × ℝ) :=
  ∀ i ∈ s, if i ∈ u then 0 ≤ eval a b c i p else eval a b c i p ≤ 0

omit [DecidableEq I] in
theorem mem_patterns {s u : Finset I} :
    u ∈ patterns a b c s ↔ ∃ p, pattern a b c s p = u := by
  classical
  rw [patterns, Finset.mem_filter]
  refine and_iff_right_of_imp ?_
  rintro ⟨p,rfl⟩
  exact Finset.mem_powerset.mpr (pattern_subset a b c s p)

theorem cover (s : Finset I) (p : ℝ × ℝ) :
    ∃ u ∈ patterns a b c s, Cell a b c s u p := by
  refine ⟨_, (mem_patterns a b c).mpr ⟨p,rfl⟩, fun i hi => ?_⟩
  simp only [pattern, Finset.mem_filter, hi, true_and]
  split
  · assumption
  · exact le_of_not_ge ‹_›

end Minlp.LineCells
