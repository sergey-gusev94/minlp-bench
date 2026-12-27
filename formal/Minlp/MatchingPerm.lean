module

public import Minlp.MatchingTableDefs

@[expose] public section

/-!
# Expansion of the permanent

For the matching bounds, partition permutations by the row paired with
a fixed column. The remaining permutations index the corresponding minor.
As in mathlib's `Matrix.det_succ_column_zero`, the cycle on the surviving
indices converts the swap-based enumeration to the order of `succAbove`.
-/

namespace Matrix

variable {R : Type*} [CommSemiring R] {n : ℕ}

private theorem expand_at_zero (A : Matrix (Fin n.succ) (Fin n.succ) R) :
    A.permanent = ∑ i : Fin n.succ, A i 0 * (A.submatrix i.succAbove Fin.succ).permanent := by
  rw [permanent, Finset.univ_perm_fin_succ, ← Finset.univ_product_univ]
  simp only [Finset.sum_map, Equiv.toEmbedding_apply, Finset.sum_product]
  refine Finset.sum_congr rfl fun i _ => Fin.cases ?_ (fun i => ?_) i
  · simp [permanent, Fin.prod_univ_succ, Finset.mul_sum]
  · rw [← permanent_permute_cols i.cycleRange, permanent, Finset.mul_sum]
    refine Finset.sum_congr rfl fun σ _ => ?_
    simp [Fin.prod_univ_succ, Fin.succAbove_cycleRange]

/-- Expansion along an arbitrary column, valid for every commutative semiring. -/
theorem permanent_succ_column (A : Matrix (Fin n.succ) (Fin n.succ) R) (j : Fin n.succ) :
    A.permanent = ∑ i, A i j * (A.submatrix i.succAbove j.succAbove).permanent := by
  rw [← permanent_permute_rows j.cycleRange⁻¹ A, expand_at_zero]
  refine Finset.sum_congr rfl fun i _ => ?_
  simp [submatrix_submatrix, Function.comp_def]

/-- Expansion along an arbitrary row. -/
theorem permanent_succ_row (A : Matrix (Fin n.succ) (Fin n.succ) R) (i : Fin n.succ) :
    A.permanent = ∑ j, A i j * (A.submatrix i.succAbove j.succAbove).permanent := by
  rw [← permanent_transpose A, permanent_succ_column _ i]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [← permanent_transpose, transpose_apply, transpose_submatrix, transpose_transpose]

end Matrix
