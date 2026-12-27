module

public import Mathlib.Algebra.BigOperators.Ring.Finset
public import Mathlib.Basic.Real.Basic

@[expose] public section

/-!
# Ternary polynomials for the four-leaf star
-/

namespace Minlp.StarForm

/-- A polynomial function in three variables with total degree at most d. -/
def Trideg (d : ℕ) (f : ℝ → ℝ → ℝ → ℝ) : Prop :=
  ∃ a : ℕ → ℕ → ℕ → ℝ, ∀ t u v, f t u v = ∑ i ∈ Finset.range (d+1),
    ∑ j ∈ Finset.range (d+1-i), ∑ k ∈ Finset.range (d+1-i-j),
      a i j k * t^i * u^j * v^k

end Minlp.StarForm
