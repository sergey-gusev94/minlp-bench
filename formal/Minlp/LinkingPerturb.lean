module

public import Minlp.LinkingPerturbSign
public import Minlp.LinkingBasisDefs

@[expose] public section

/-!
# Lexicographic nonbasic bound choice

After clearing the denominator in a reduced cost, multiply by the
determinant once more to preserve the reduced-cost sign, even for a
negative determinant. No choice of a numerical perturbation is needed
when selecting a bound or subdividing the scalar interval.
-/

noncomputable section
namespace Minlp.LinkingOracle

open Polynomial Set Filter Topology

variable {I J : Type*} [Fintype I] [DecidableEq I] [Fintype J]
    (M : I → J → ℝ[X]) (c : J → ℝ[X]) (σ : I ↪ J)

/-- On a nonsingular basis, the determinant times the cleared coefficient
is a coefficient of the reduced cost scaled by the squared determinant. -/
def signs (x : ℝ) (j : J) (t : ℕ) :=
  (basisMat M σ).det.eval x * (redCoeff M c σ j t).eval x

def chooseLower (x : ℝ) (j : J) : Prop :=
  FirstPositive (Fintype.card J) (signs M c σ x j)

theorem chooseLower_iff {l u x y : ℝ}
    (free : ∀ z ∈ Ioo l u, z ∉ events (redTests M c σ))
    (hx : x ∈ Ioo l u) (hy : y ∈ Ioo l u) (j : J) :
    chooseLower M c σ x j ↔ chooseLower M c σ y j := by
  have step (t : ℕ) :
      (0 < signs M c σ x j t ↔ 0 < signs M c σ y j t) ∧
      (signs M c σ x j t = 0 ↔ signs M c σ y j t = 0) := by
    by_cases h : redCoeff M c σ j t = 0
    · simp [signs, h]
    obtain ⟨hp, hn⟩ := event_sign free hx hy (mem_redTests M c σ j t h)
    obtain ⟨dp, dn⟩ := event_sign free hx hy (det_mem_redTests M c σ)
    unfold signs
    constructor
    · rw [mul_pos_iff, mul_pos_iff]
      simp only [← not_le, hp, hn, dp, dn]
    · rw [mul_eq_zero, mul_eq_zero]
      simp only [le_antisymm_iff, hp, hn, dp, dn]
  unfold chooseLower FirstPositive
  simp only [fun t => (step t).1, fun t => (step t).2]

end Minlp.LinkingOracle
