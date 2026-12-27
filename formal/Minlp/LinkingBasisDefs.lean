module

public import Minlp.LinkingOracle

@[expose] public section

/-!
# Perturbed reduced cost coefficients

The column indexing is arbitrary. Any fixed bijection to `Fin (card J)`
assigns distinct positive powers to the columns. All determinants use
the same ordering of the chosen basis.
-/

noncomputable section
namespace Minlp.LinkingOracle
open Polynomial Finset

variable {I J : Type*}

def basisMat {R : Type*} (M : I → J → R) (σ : I ↪ J) : Matrix I I R :=
  Matrix.of fun i a => M i (σ a)

variable [Fintype J]

def perturbIndex (j : J) := (Fintype.equivFin J j).val + 1

theorem perturbIndex_pos (j : J) : 0 < perturbIndex j := Nat.succ_pos _

theorem perturbIndex_le (j : J) : perturbIndex j ≤ Fintype.card J :=
  (Fintype.equivFin J j).isLt

theorem perturbIndex_injective : Function.Injective (perturbIndex (J := J)) :=
  fun _ _ h => (Fintype.equivFin J).injective (Fin.ext (Nat.succ.inj h))

variable [Fintype I] [DecidableEq I] (M : I → J → ℝ[X]) (c : J → ℝ[X]) (σ : I ↪ J)

/-- Coefficients of the perturbed cost before eliminating the basic columns. -/
def costCoeff (c : J → ℝ[X]) (j : J) (t : ℕ) : ℝ[X] :=
  (if t = 0 then c j else 0) + (if t = perturbIndex j then 1 else 0)

/-- Coefficient of ε^t after clearing the basis determinant in a reduced cost. -/
def redCoeff (j : J) (t : ℕ) : ℝ[X] :=
  (basisMat M σ).det * costCoeff c j t -
    ∑ a, (basisMat M σ).cramer (fun i => M i j) a * costCoeff c (σ a) t

def redIndices (σ : I ↪ J) (j : J) : Finset ℕ :=
  insert 0 (insert (perturbIndex j) (univ.image fun a => perturbIndex (σ a)))

def redTests : Finset ℝ[X] :=
  insert (basisMat M σ).det (univ.biUnion fun j => (redIndices σ j).image (redCoeff M c σ j))

omit [Fintype J] in
theorem eval_basis_det (x : ℝ) :
    (basisMat M σ).det.eval x = (basisMat (fun i j => (M i j).eval x) σ).det :=
  (evalRingHom x).map_det (basisMat M σ)

theorem redCoeff_j (j : J) (hj : j ∉ Set.range σ) :
    redCoeff M c σ j (perturbIndex j) = (basisMat M σ).det := by
  have h (a : I) : perturbIndex j ≠ perturbIndex (σ a) :=
    fun eq => hj ⟨a, (perturbIndex_injective eq).symm⟩
  simp [redCoeff, costCoeff, (perturbIndex_pos j).ne', h]

theorem mem_redTests (j : J) (t : ℕ) (hne : redCoeff M c σ j t ≠ 0) :
    redCoeff M c σ j t ∈ redTests M c σ := by
  refine mem_insert_of_mem (mem_biUnion.mpr ⟨j, mem_univ _, mem_image_of_mem _ ?_⟩)
  by_contra h
  simp only [redIndices, mem_insert, mem_image, mem_univ, true_and, not_or, not_exists] at h
  have he (a : I) : t ≠ perturbIndex (σ a) := Ne.symm (h.2.2 a)
  exact hne (by simp [redCoeff, costCoeff, h.1, h.2.1, he])

theorem det_mem_redTests : (basisMat M σ).det ∈ redTests M c σ := mem_insert_self _ _

theorem redTests_card :
    (redTests M c σ).card ≤ 1 + Fintype.card J * (Fintype.card I + 2) := by
  rw [add_comm]
  refine (card_insert_le _ _).trans (Nat.add_le_add_right ?_ 1)
  rw [← card_univ (α := J)]
  refine card_biUnion_le_card_mul _ _ _ fun j _ => card_image_le.trans ?_
  exact (card_insert_le _ _).trans (Nat.add_le_add_right ((card_insert_le _ _).trans
    (Nat.add_le_add_right (card_image_le.trans card_univ.le) 1)) 1)

end Minlp.LinkingOracle
