module

public import Minlp.LeafDefs
public import Minlp.SignedGraph
public import Mathlib.LinearAlgebra.Matrix.PosDef

@[expose] public section

/-!
# A joint moment matrix with an exact leaf law

The rows represent the constant, the center, and each leaf in that order.
The unobserved leaf products come from a single law on the leaf cube.
-/

noncomputable section
namespace Minlp.Leaf

variable {m : ℕ}

abbrev Axis (m : ℕ) := Option (Option (Fin m))

def joint (z : Data m) (u : SignedGraph.Point (Fin m)) : Matrix (Axis m) (Axis m) ℝ :=
  Matrix.of fun i j => match i, j with
  | none, none => c z
  | none, some none | some none, none => b z
  | some none, some none => a z
  | none, some (some i) | some (some i), none => l z i
  | some none, some (some i) | some (some i), some none => k z i
  | some (some i), some (some j) => u.2.1 i j

def jointLinear : Data m × SignedGraph.Point (Fin m) →ₗ[ℝ] Matrix (Axis m) (Axis m) ℝ where
  toFun w := joint w.1 w.2
  map_add' x y := by
    ext (_|(_|i)) (_|(_|j)) <;> rfl
  map_smul' a x := by
    ext (_|(_|i)) (_|(_|j)) <;> rfl

def relax : Set (Data m) := {z | Rows z ∧ ∃ u ∈ SignedGraph.moments (Fin m),
  u.1 = l z ∧ u.2.2 = d z ∧ (joint z u).PosSemidef}

end Minlp.Leaf
