module

public import Minlp.AnchorEnvelope
public import Minlp.DoubleAnchorConvex

@[expose] public section

/-! # Joint square and reciprocal anchors with a shared block of leaves -/

namespace Minlp.DoubleAnchor
open AnchorEnvelope
noncomputable section

/-- Coordinates are the scalar, square, reciprocal, leaves and products. -/
abbrev Point (n : ℕ) := ℝ × ℝ × ℝ × (Fin n → ℝ) × (Fin n → ℝ)

def graph (n : ℕ) (a b : ℝ) : Set (Point n) :=
  {z | z.1 ∈ Set.Icc a b ∧ z.2.1 = z.1^2 ∧ z.2.2.1 = 1/z.1 ∧
    ∀ j, z.2.2.2.1 j ∈ Set.Icc 0 1 ∧ z.2.2.2.2 j = z.1*z.2.2.2.1 j}

/-- The two families of mixed inequalities evaluated under the least law. -/
def Tests (a b v t : ℝ) (μ : Law) : Prop :=
  ∀ z ∈ Set.Icc a b, μ.expect (A a z) ≤ v - a*z^2*t ∧
    μ.expect (B b z) ≤ -v + b*z^2*t

end
end Minlp.DoubleAnchor
