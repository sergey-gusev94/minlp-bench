module

public import Minlp.AllocationSupport
public import Mathlib.Analysis.Convex.Caratheodory
public import Mathlib.LinearAlgebra.AffineSpace.FiniteDimensional
public import Mathlib.Algebra.Order.Archimedean.Real.Basic

@[expose] public section

/-!
# A finite family of simplices generating an allocation moment hull

A simplex can only use feasible allocations. Their convex combinations
are feasible by convexity. In the reverse direction it suffices to cover
the terminal faces, since splitting preserves the hull of the lifted atoms.
-/

namespace Minlp.AllocationSupport

variable {V L : Type*}

/-- The simplex dimension is at most `r`, with at most `N` blocks. -/
structure SimplexCover (P : (V → ℝ) → Prop) (E : V → V → Prop) (ℓ : L → V) (r N : ℕ) where
  simplices : Finset (Finset (V → ℝ))
  count : simplices.card ≤ N
  size : ∀ s ∈ simplices, s.card ≤ r+1
  indep : ∀ s ∈ simplices, s.Nonempty ∧ AffineIndependent ℝ (fun x : s => x.val)
  conv : Convex ℝ {x | P x}
  valid : ∀ s ∈ simplices, ∀ x ∈ s, P x
  cover : convexHull ℝ (atoms E ℓ P) ⊆ convexHull ℝ (atoms E ℓ
    (fun x => ∃ s ∈ simplices, x ∈ convexHull ℝ (↑s : Set (V → ℝ))))

end Minlp.AllocationSupport
