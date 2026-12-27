module

public import Minlp.LinkingPerturbFixed
public import Mathlib.Data.Fintype.CardEmbedding

@[expose] public section

/-!
# Fixed-scalar candidates at partition endpoints

The bounds and right-hand side are evaluated data. Cramer's rule only
divides by a basis determinant, so the same solve applies at zero and
at roots where other bases become singular.
-/

noncomputable section
namespace Minlp.LinkingOracle

open Matrix Polynomial Set
open scoped Classical

variable {I J : Type*} [Fintype I] [DecidableEq I] [Fintype J]
    (M : I → J → ℝ[X]) (c : J → ℝ[X]) (x : ℝ)
    (b : I → ℝ) (l u : J → ℝ)

/-- Fill the chosen nonbasic bounds and leave zeros in the basic slots. -/
def fixedBounds (σ : I ↪ J) (j : J) : ℝ :=
  if j ∈ range σ then 0 else if chooseLower M c σ x j then l j else u j

def fixedPoint (σ : I ↪ J) : J → ℝ :=
  let B := basisMat (fun i j => (M i j).eval x) σ
  let v := fixedBounds M c x l u σ
  let rhs := fun i => b i - ∑ j, (M i j).eval x * v j
  Function.extend σ (fun a => B.cramer rhs a / B.det) v

/-- Every nonsingular basis has at most one solution respecting its
chosen nonbasic values. -/
theorem fixedPoint_eq (σ : I ↪ J) (z : J → ℝ)
    (hn : (basisMat M σ).det.eval x ≠ 0)
    (hrow : ∀ i, ∑ j, (M i j).eval x * z j = b i)
    (hsel : ∀ j, j ∉ range σ → z j = if chooseLower M c σ x j then l j else u j) :
    fixedPoint M c x b l u σ = z := by
  let B := basisMat (fun i j => (M i j).eval x) σ
  let v := fixedBounds M c x l u σ
  let rhs := fun i => b i - ∑ j, (M i j).eval x * v j
  have hd : B.det ≠ 0 := by rwa [eval_basis_det] at hn
  have base (i : I) : v (σ i) = 0 := by simp [v, fixedBounds]
  have other (j : J) (hj : j ∉ range σ) : v j = z j := by
    rw [hsel j hj]
    simp [v, fixedBounds, hj]
  have he : B *ᵥ (z ∘ σ) = rhs := by
    ext i
    change (∑ a, (M i (σ a)).eval x * z (σ a)) = b i - ∑ j, (M i j).eval x * v j
    rw [← hrow i, ← Finset.sum_sub_distrib]
    apply Fintype.sum_of_injective σ σ.injective
    · intro j hj
      rw [other j hj, sub_self]
    · intro a
      rw [base a, mul_zero, sub_zero]
  have hcr : B.cramer rhs = B.det • (z ∘ σ) := by
    rw [cramer_eq_adjugate_mulVec, ← he, mulVec_mulVec, adjugate_mul, smul_mulVec, one_mulVec]
  ext j
  change Function.extend σ (fun a => B.cramer rhs a / B.det) v j = z j
  by_cases hj : j ∈ range σ
  · obtain ⟨a, rfl⟩ := hj
    rw [σ.injective.extend_apply, hcr, Pi.smul_apply, smul_eq_mul, mul_div_cancel_left₀ _ hd]
    rfl
  · rw [Function.extend_apply' _ _ _ hj, other j hj]

/-- Discard singular bases and infeasible Cramer solutions. -/
def candidates : Finset (J → ℝ) :=
  (Finset.univ.filter fun σ : I ↪ J => (basisMat M σ).det.eval x ≠ 0 ∧
    feasible M x b l u (fixedPoint M c x b l u σ)).image (fixedPoint M c x b l u)

/-- Fixed-scalar enumeration detects infeasibility exactly. Every returned
point minimizes the unperturbed objective over the full conditional LP. -/
theorem candidates_spec
    (rank : ∀ d : I → ℝ, (∀ j, ∑ i, d i * (M i j).eval x = 0) → d = 0) :
    let S := candidates M c x b l u
    S.card ≤ Fintype.card J ^ Fintype.card I ∧
      (S.Nonempty ↔ ∃ z, feasible M x b l u z) ∧
      ∀ z ∈ S, feasible M x b l u z ∧ ∀ y, feasible M x b l u y →
        ∑ j, (c j).eval x * z j ≤ ∑ j, (c j).eval x * y j := by
  intro S
  have valid (z : J → ℝ) (hz : z ∈ S) : feasible M x b l u z ∧
      ∀ y, feasible M x b l u y → ∑ j, (c j).eval x * z j ≤ ∑ j, (c j).eval x * y j := by
    obtain ⟨σ, hs, rfl⟩ := Finset.mem_image.mp hz
    obtain ⟨_, hn, hf⟩ := Finset.mem_filter.mp hs
    refine ⟨hf, fun y hy => lex_optimal M c x b l u σ _ y hn hf ?_ hy⟩
    intro j hj
    unfold fixedPoint
    rw [Function.extend_apply' _ _ _ hj, fixedBounds, ite_eq_right hj]
  refine ⟨?_, ⟨fun ⟨z,hz⟩ => ⟨z, (valid z hz).1⟩, ?_⟩, valid⟩
  · have hb := Fintype.card_le_of_injective (fun σ : I ↪ J => (σ : I → J))
      (fun _ _ h => Function.Embedding.ext (congrFun h))
    rw [Fintype.card_fun] at hb
    exact Finset.card_image_le.trans ((Finset.card_filter_le _ _).trans
      (Finset.card_univ.le.trans hb))
  · intro hf
    obtain ⟨σ, z, hn, hz, hsel⟩ := lex_complete M c x b l u rank hf
    have he := fixedPoint_eq M c x b l u σ z hn hz.1 hsel
    exact ⟨z, Finset.mem_image.mpr ⟨σ, Finset.mem_filter.mpr
      ⟨Finset.mem_univ _, hn, he.symm ▸ hz⟩, he⟩⟩

end Minlp.LinkingOracle
