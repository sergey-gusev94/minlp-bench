module

public import Minlp.DNNBasic
public import Minlp.BorderedZ

@[expose] public section

/-!
# Complete positivity of a bipartite doubly nonnegative matrix

Switching the signs of one color gives a positive semidefinite Z-matrix.
Its positive scaling makes the original matrix diagonally dominant after
diagonal congruence. Each edge then contributes an outer product of a
nonnegative vector with two nonzero coordinates. Loops represent the
remaining nonnegative diagonal, including isolated vertices.
-/

noncomputable section
namespace Minlp.DNN
open Matrix Finset

variable {I : Type*} [Fintype I]

section Pairs
variable [DecidableEq I]

private def ends (i j k : I) : ℝ := (if i = k then 1 else 0) + if j = k then 1 else 0

/-- Half the sum over ordered pairs counts every undirected edge once.
A loop of weight w contributes 2w to its diagonal entry. -/
private theorem pair_factor (w : I → I → ℝ) (hs : ∀ i j, w i j = w j i)
    (hn : ∀ i j, 0 ≤ w i j) :
    CP (of fun k l => w k l + if k = l then ∑ j, w k j else 0) := by
  let C := ∑ i, ∑ j, w i j • vecMulVec (ends i j) (ends i j)
  have hc : CP C := CP.sum univ fun i _ => CP.sum univ fun j _ =>
    (CP.rankOne (v := ends i j) fun _ => by unfold ends; split_ifs <;> norm_num).smul (hn i j)
  suffices he : (of fun k l => w k l + if k = l then ∑ j, w k j else 0) =
      (1/2 : ℝ) • C by rw [he]; exact hc.smul (by norm_num)
  ext k l
  have e (i j : I) :
      w i j * (ends i j k * ends i j l) =
        (if i=k then w i j * ends i j l else 0) +
        (if j=k then w i j * ends i j l else 0) := by
    unfold ends
    split_ifs <;> ring
  have row : (∑ j, w k j * ends k j l) = w k l + if k=l then ∑ j, w k j else 0 := by
    by_cases h : k = l <;> simp [ends, h, mul_add, mul_ite, sum_add_distrib, add_comm]
  have col : (∑ i, w i k * ends i k l) = ∑ j, w k j * ends k j l := by
    refine sum_congr rfl fun i _ => ?_
    rw [hs i k]
    simp only [ends, add_comm]
  simp only [of_apply, C, Matrix.smul_apply, smul_eq_mul, Matrix.sum_apply,
    vecMulVec_apply, e, sum_add_distrib]
  rw [Finset.sum_comm (f := fun i j => if i=k then w i j * ends i j l else 0)]
  simp only [sum_ite_eq', mem_univ, ite_true, col, row]
  ring

end Pairs

variable {A : Matrix I I ℝ}

/-- A positive scaling that bounds every off-diagonal row sum by the
corresponding diagonal certifies complete positivity. -/
private theorem scaled_factor [DecidableEq I] (hs : A.IsSymm)
    (hn : ∀ i j, 0 ≤ A i j) (t : I → ℝ) (ht : ∀ i, 0 < t i) (B : Matrix I I ℝ)
    (hb : ∀ i j, B i j = if i = j then A i i else -A i j)
    (hd : 0 ≤ B *ᵥ t) : CP A := by
  let w (i j : I) := if i = j then t i * (B *ᵥ t) i / 2 else A i j * t i * t j
  have hw (i j : I) : w i j = w j i := by
    by_cases h : i = j
    · rw [h]
    simp only [w, ite_eq_right h, ite_eq_right (Ne.symm h), hs.apply i j]
    ring
  have nn (i j : I) : 0 ≤ w i j := by
    unfold w
    split
    · exact div_nonneg (mul_nonneg (ht i).le (hd i)) zero_le_two
    exact mul_nonneg (mul_nonneg (hn i j) (ht i).le) (ht j).le
  have eq (i j : I) : w i j + (if i = j then ∑ k, w i k else 0) = A i j * t i * t j := by
    by_cases h : i = j
    · subst j
      have item (k : I) : w i k + t i * (B i k * t k) =
          if i = k then w i i + A i i * t i * t i else 0 := by
        rw [hb]
        by_cases hk : i = k
        · subst k
          simp only [ite_true]
          ring
        rw [ite_eq_right hk, ite_eq_right hk]
        simp only [w, ite_eq_right hk]
        ring
      have hsum := sum_congr (s₁ := univ) rfl (fun k _ => item k)
      rw [sum_add_distrib, ← mul_sum, sum_ite_eq, ite_eq_left (mem_univ _)] at hsum
      have loop : 2 * w i i = t i * (∑ k, B i k * t k) := by
        simp only [w, ite_true, mulVec, dotProduct]
        ring
      rw [ite_eq_left rfl]
      linarith only [hsum, loop]
    simp [w, h]
  obtain ⟨n, v, hv, hfactor⟩ := pair_factor w hw nn
  refine ⟨n, fun r i => v r i / t i, fun r i => div_nonneg (hv r i) (ht i).le, ?_⟩
  intro i j
  have h := hfactor i j
  rw [of_apply, eq] at h
  simp_rw [div_mul_div_comm, div_eq_mul_inv]
  rw [← sum_mul, ← h]
  rw [mul_assoc (A i j), mul_inv_cancel_right₀ (mul_ne_zero (ht i).ne' (ht j).ne')]

/-- Bipartite support is needed only on the strictly positive
off-diagonal entries. No rank or nonsingularity assumption is used. -/
theorem bipartite_cp (hp : A.PosSemidef) (hn : ∀ i j, 0 ≤ A i j)
    (hb : ∃ c : I → Bool, ∀ i j, i ≠ j → 0 < A i j → c i ≠ c j) : CP A := by
  classical
  obtain ⟨c, hc⟩ := hb
  let s (i : I) := if c i then (1 : ℝ) else -1
  let B := diagonal s * A * diagonal s
  have pos : B.PosSemidef := by
    simpa [B] using hp.conjTranspose_mul_mul_same (diagonal s)
  have entry (i j : I) : B i j = if i = j then A i i else -A i j := by
    simp only [B, Matrix.mul_diagonal, diagonal_mul]
    by_cases h : i = j
    · subst j
      cases hi : c i <;> simp [s, hi]
    rw [ite_eq_right h]
    rcases (hn i j).eq_or_lt with e|e
    · simp [← e]
    have hne := hc i j h e
    cases hi : c i <;> cases hj : c j <;> simp [s, hi, hj] at hne ⊢
  have off (i j : I) (h : i ≠ j) : B i j ≤ 0 := by
    rw [entry, ite_eq_right h]
    exact neg_nonpos.mpr (hn i j)
  obtain ⟨t, ht, hd⟩ := BorderedZ.positive_scaling pos off
  exact scaled_factor hp.isHermitian.isSymm hn t ht B entry hd

end Minlp.DNN
