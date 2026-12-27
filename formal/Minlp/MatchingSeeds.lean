module

public import Minlp.MatchingPerm
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Sharp matching bounds

The cycle seeds from `report/topics/matching-certificate/method.tex` fit
in a 4 by 4 block. Appending a matched pair with no other incident edges
preserves both quantities, so they attain the cumulative bounds in every
order at least four. These are extremizers under the upper count bound alone.
-/

namespace Minlp.Matching.Seed
open Matrix

variable {n : ℕ}
abbrev Mat (n : ℕ) := Matrix (Fin n) (Fin n) ℤ

/-- Directed triangles with one common edge. -/
def triangles (a b : ℤ) : Mat 4 :=
  !![1, a, 0, 0; 0, 1, a, b; a, 0, 1, 0; b, 0, 0, 1]

/-- Two disjoint directed pairs. -/
def pairs (a b : ℤ) : Mat 4 :=
  !![1, a, 0, 0; a, 1, 0, 0; 0, 0, 1, b; 0, 0, b, 1]

theorem triangles_det (a b : ℤ) : (triangles a b).det = 1 + a^3 + a*b^2 := by
  simp [triangles, det_succ_row_zero, Fin.sum_univ_succ,
    show (1 : Fin 4).succAbove 2 = 3 by decide]
  ring

private theorem expand (A : Mat (n+1)) :
    A.permanent = ∑ j, A 0 j * (A.submatrix Fin.succ j.succAbove).permanent := by
  simpa using permanent_succ_row A 0

theorem pairs_permanent (a b : ℤ) : (pairs a b).permanent = (1 + a^2)*(1 + b^2) := by
  simp [pairs, expand, Fin.sum_univ_succ,
    show (1 : Fin 4).succAbove 2 = 3 by decide]
  ring

/-- A binary matrix with its diagonal matching and at most `K` ones. -/
def Fits (A : Mat n) (K : ℕ) : Prop :=
  (∀ i j, A i j = 0 ∨ A i j = 1) ∧ (∀ i, A i i = 1) ∧ (∑ i, ∑ j, A i j) ≤ K

def pad (A : Mat n) : Mat (n+1) :=
  of fun i j => Fin.cases (if j = 0 then 1 else 0) (fun r => Fin.cases 0 (fun c => A r c) j) i

theorem pad_fits {A : Mat n} {K : ℕ} (h : Fits A K) : Fits (pad A) (K+1) := by
  refine ⟨?_, ?_, ?_⟩
  · intro i j
    cases i using Fin.cases <;> cases j using Fin.cases <;> simp [pad, h.1]
  · intro i
    cases i using Fin.cases <;> simp [pad, h.2.1]
  · simp [Fin.sum_univ_succ, pad]
    rw [add_comm]
    exact add_le_add_left h.2.2 1

theorem pad_det (A : Mat n) : (pad A).det = A.det := by
  rw [det_succ_row_zero, Fin.sum_univ_succ]
  simp [pad, submatrix]
  rfl

theorem pad_permanent (A : Mat n) : (pad A).permanent = A.permanent := by
  rw [expand, Fin.sum_univ_succ]
  simp [pad, submatrix]
  rfl

theorem base (e : ℕ) (he : e ≤ 5) :
    ∃ T P₀ : Mat 4, Fits T (4+e) ∧ Fits P₀ (4+e) ∧
      T.det = D 4 (4+e) ∧ P₀.permanent = P 4 (4+e) := by
  refine ⟨triangles (if 3 ≤ e then 1 else 0) (if 5 ≤ e then 1 else 0),
    pairs (if 2 ≤ e then 1 else 0) (if 4 ≤ e then 1 else 0), ?_⟩
  rw [triangles_det, pairs_permanent]
  simp [Fits, triangles, pairs, Fin.forall_fin_succ, Fin.sum_univ_succ]
  have H : e = 0 ∨ e = 1 ∨ e = 2 ∨ e = 3 ∨ e = 4 ∨ e = 5 := by omega
  rcases H with rfl | rfl | rfl | rfl | rfl | rfl <;> decide

/-- Both cumulative maxima are attained by diagonal-containing binary matrices for every
order at least four. Other feasibility constraints can still exclude these witnesses. -/
theorem sharp (hn : 4 ≤ n) (e : ℕ) (he : e ≤ 5) :
    ∃ T P₀ : Mat n, Fits T (n+e) ∧ Fits P₀ (n+e) ∧
      T.det = D n (n+e) ∧ P₀.permanent = P n (n+e) := by
  induction n, hn using Nat.le_induction with
  | base => exact base e he
  | succ n _ ih =>
    obtain ⟨T, B, hT, hB, hd, hp⟩ := ih
    rw [show n+1+e = n+e+1 by omega]
    refine ⟨pad T, pad B, pad_fits hT, pad_fits hB, ?_, ?_⟩
    · rw [pad_det, hd]
      unfold D
      split_ifs <;> omega
    · rw [pad_permanent, hp]
      unfold P
      split_ifs <;> omega

/-- The opposite determinant sign is also attainable under the same count bound. -/
theorem negative (hn : 4 ≤ n) (e : ℕ) (he : e ≤ 5) :
    ∃ A : Mat n, (∀ i j, A i j = 0 ∨ A i j = 1) ∧
      (∑ i, ∑ j, A i j) ≤ ↑(n+e : ℕ) ∧ A.det = -D n (n+e) := by
  obtain ⟨T, _, hT, _, hd, _⟩ := sharp hn e he
  let i : Fin n := ⟨0, by omega⟩
  let j : Fin n := ⟨1, by omega⟩
  have h : i ≠ j := by simp [i, j, Fin.ext_iff]
  refine ⟨T.submatrix (Equiv.swap i j) id, fun _ _ => hT.1 _ _, ?_, ?_⟩
  · exact (Equiv.sum_comp (Equiv.swap i j) (fun r => ∑ c, T r c)).le.trans hT.2.2
  · simp [det_permute, Equiv.Perm.sign_swap h, hd]

/-- Every count in the range of the matching certificate can be placed
outside one fixed row. This seed makes every permutation product vanish. -/
theorem zeroRow (hn : 4 ≤ n) (r : Fin n) (ℓ : ℕ) (hℓ : ℓ ≤ n + 5) :
    ∃ A : Mat n, (∀ i j, A i j = 0 ∨ A i j = 1) ∧
      (∑ i, ∑ j, A i j) = ↑ℓ ∧ ∀ j, A r j = 0 := by
  open Finset in
    have h : ℓ ≤ #((univ.erase r) ×ˢ (univ : Finset (Fin n))) := by
      rw [card_product, card_erase_of_mem (mem_univ _), card_univ, Fintype.card_fin]
      exact le_trans (show ℓ ≤ 3*n by omega) (Nat.mul_le_mul_right n (by omega))
  obtain ⟨S, hs, hc⟩ := Finset.exists_subset_card_eq h
  refine ⟨of fun i j => if (i,j) ∈ S then 1 else 0, ?_, ?_, ?_⟩
  · intro i j
    by_cases h : (i,j) ∈ S <;> simp [h]
  · simp only [of_apply]
    rw [← Fintype.sum_prod_type' (fun i j => (if (i,j) ∈ S then (1 : ℤ) else 0))]
    simp [hc]
  · intro j
    have h : (r,j) ∉ S := fun h => (Finset.mem_erase.mp (Finset.mem_product.mp (hs h)).1).1 rfl
    simp [h]

end Minlp.Matching.Seed
