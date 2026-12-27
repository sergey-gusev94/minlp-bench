module

public import Minlp.ScaleDefs
public import Minlp.AllocationPath

@[expose] public section

/-!
# A family of valid inequalities indexed by positive rescalings

The obstruction records points in the proposed projection and affine
functionals nonnegative on the entire projection. Their pairings recover
a fixed quadratic form with independently rescaled coordinates.
-/

namespace Minlp.Scale

variable {D E : Type} [Fintype D] [DecidableEq D] [AddCommGroup E] [Module ℝ E]

structure Obstruction (A : D → D → ℝ) (b : D) (S : Set E) where
  x : D → Seq
  scales : Scales b x
  z : ℕ → E
  mem : ∀ n, z n ∈ S
  rows : ∀ c : D → ℝ, (∀ i, 0 < c i) → ∃ g : E →ᵃ[ℝ] ℝ, (∀ y ∈ S, 0 ≤ g y) ∧
    ∀ n, g (z n) = form A (fun i => c i * x i n)

end Minlp.Scale
