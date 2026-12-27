module

public import Mathlib.Algebra.BigOperators.Ring.Finset
public import Mathlib.Basic.Real.Basic

@[expose] public section

/-!
# Bivariate polynomials of bounded total degree
-/

namespace Minlp.Fan

/-- A polynomial function in two variables with total degree at most d. -/
def Bideg (d : ℕ) (f : ℝ → ℝ → ℝ) : Prop :=
  ∃ a : ℕ → ℕ → ℝ, ∀ t u, f t u = ∑ i ∈ Finset.range (d+1),
    ∑ j ∈ Finset.range (d+1-i), a i j * t^i * u^j

end Minlp.Fan
