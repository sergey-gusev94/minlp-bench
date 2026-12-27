module

public import Minlp.MatchingPerm
public import Mathlib.Tactic.Linarith

@[expose] public section

/-!
# Sparse Boolean matrices

The table in `report/topics/matching-certificate/method.tex` holds for every
matrix size. Count excess ones over the order of the matrix. Expanding a
singleton row never increases the excess. Once all degrees are at least
two, a row of degree two must exist, and its two minors lose at least two
units each. A second forced expansion sharpens the determinant estimate
when the excess is five.
-/

namespace Minlp.Matching
open Matrix Finset

variable {n : ℕ}

private abbrev Mat (n : ℕ) := Matrix (Fin n) (Fin n) ℤ
private def binary (A : Mat n) := ∀ i j, A i j = 0 ∨ A i j = 1
private def deg (A : Mat n) (i : Fin n) := ∑ j, A i j
private def excess (A : Mat n) := ∑ i, deg A i - (n : ℤ)
private def rows (A : Mat n) (i : Fin n) := univ.filter fun j => A i j = 1
private abbrev cut (A : Mat (n+1)) (i j : Fin (n+1)) :=
  A.submatrix i.succAbove j.succAbove

private def detLimit (e : ℤ) : ℤ := if e < 0 then 0 else if e ≤ 2 then 1 else if e ≤ 4 then 2 else 3
private def perLimit (e : ℤ) : ℤ := if e < 0 then 0 else if e ≤ 1 then 1 else if e ≤ 3 then 2 else 4

private def good (A : Mat n) :=
  |A.det| ≤ detLimit (excess A) ∧ A.permanent ≤ perLimit (excess A)

private theorem binary.transpose {A : Mat n} (hb : binary A) : binary Aᵀ :=
  fun i j => hb j i

private theorem binary.cut {A : Mat (n+1)} (hb : binary A) (i j : Fin (n+1)) :
    binary (cut A i j) := fun _ _ => hb _ _

private theorem excess_transpose (A : Mat n) : excess Aᵀ = excess A := by
  simp only [excess, deg, transpose_apply]
  rw [sum_comm]

private theorem good_transpose (A : Mat n) : good Aᵀ ↔ good A := by
  simp [good, excess_transpose]

private theorem row_size {A : Mat n} (hb : binary A) (i : Fin n) :
    ((rows A i).card : ℤ) = deg A i := by
  rw [rows, card_filter, Nat.cast_sum, deg]
  refine sum_congr rfl fun j _ => ?_
  rcases hb i j with h|h <;> simp [h]

private theorem row_mem {A : Mat n} {i j : Fin n} :
    j ∈ rows A i ↔ A i j = 1 := by simp [rows]

private theorem row_le {A : Mat n} (hb : binary A) (i : Fin n) : deg A i ≤ n := by
  rw [← row_size hb i]
  exact_mod_cast (card_le_univ (rows A i)).trans_eq (Fintype.card_fin _)

private theorem row_ge {A : Mat n} (hb : binary A) (i j : Fin n) : A i j ≤ deg A i := by
  unfold deg
  exact single_le_sum (f := A i) (fun k _ => by rcases hb i k with h|h <;> simp [h]) (mem_univ j)

private theorem deleted (A : Mat (n+1)) (i j : Fin (n+1)) (k : Fin n) :
    deg (cut A i j) k = deg A (i.succAbove k) - A (i.succAbove k) j := by
  rw [eq_sub_iff_add_eq, add_comm]
  exact (Fin.sum_univ_succAbove (A (i.succAbove k)) j).symm

private theorem delta (A : Mat (n+1)) (i j : Fin (n+1)) :
    excess (cut A i j) = excess A + 1 - deg A i - deg Aᵀ j + A i j := by
  unfold excess
  simp only [deleted, sum_sub_distrib]
  rw [Fin.sum_univ_succAbove (deg A) i]
  have h := Fin.sum_univ_succAbove (fun t => A t j) i
  change deg Aᵀ j = _ at h
  omega

private theorem expand {A : Mat (n+1)} (hb : binary A) (i : Fin (n+1)) :
    |A.det| ≤ ∑ j ∈ rows A i, |(cut A i j).det| ∧
    A.permanent = ∑ j ∈ rows A i, (cut A i j).permanent := by
  rw [Matrix.det_succ_row A i, Matrix.permanent_succ_row A i, rows, sum_filter, sum_filter]
  constructor
  · refine (abs_sum_le_sum_abs _ _).trans_eq (sum_congr rfl fun j _ => ?_)
    rcases hb i j with h|h <;> simp [h, abs_mul, abs_pow]
  · refine sum_congr rfl fun j _ => ?_
    rcases hb i j with h|h <;> simp [h]

private theorem lower (A : Mat n) {m : ℤ} (h : ∀ i, m ≤ deg A i) :
    (n : ℤ)*m ≤ excess A + n := by
  have hs := sum_le_sum (s := univ) (fun i _ => h i)
  simpa [excess, nsmul_eq_mul] using hs

private def smaller (N : ℕ) := ∀ {m : ℕ}, m < N → ∀ A : Mat m, binary A →
  excess A ≤ 5 → good A

private theorem singleton {N : ℕ} (ih : smaller N) (hn : n < N) {A : Mat (n+1)}
    (hb : binary A) (i : Fin (n+1)) (hi : deg A i ≤ 1)
    {e : ℤ} (he : e ≤ 5) (hd : ∀ j ∈ rows A i, excess (cut A i j) ≤ e) :
    |A.det| ≤ detLimit e ∧ A.permanent ≤ perLimit e := by
  obtain ⟨d,p⟩ := expand hb i
  have B (j) (hj : j ∈ rows A i) := ih hn _ (hb.cut i j) ((hd j hj).trans he)
  have sz := row_size hb i
  rcases Nat.eq_zero_or_pos (rows A i).card with hz|hp
  · rw [card_eq_zero.mp hz, sum_empty] at d p
    unfold detLimit perLimit
    omega
  obtain ⟨j, hj⟩ := card_eq_one.mp (show (rows A i).card = 1 by omega)
  rw [hj, sum_singleton] at d p
  have hj' : j ∈ rows A i := by simp [hj]
  have hd' := hd j hj'
  obtain ⟨d', p'⟩ := B j hj'
  unfold detLimit at d' ⊢
  unfold perLimit at p' ⊢
  omega

private theorem sparse {A : Mat (n+1)} (ih : smaller (n+1)) (hb : binary A)
    (he : excess A ≤ 5) (i : Fin (n+1)) (hi : deg A i ≤ 1) : good A := by
  apply singleton ih (Nat.lt_succ_self n) hb i hi he
  intro j hj
  rw [delta]
  have hc : A i j ≤ deg Aᵀ j := row_ge hb.transpose j i
  have hr := row_ge hb i j
  have hv := row_mem.mp hj
  omega

private theorem rows_eq {A : Mat n} (hb : binary A) {i r : Fin n}
    (eq : rows A i = rows A r) : A i = A r := by
  funext j
  have iff : (A i j = 1) ↔ (A r j = 1) := by rw [← row_mem, eq, row_mem]
  rcases hb i j with h|h <;> rcases hb r j with g|g <;> omega

/-- An excess of two with no singleton forces the all-ones two by two matrix. -/
private theorem small_dense {A : Mat (n+1)} (hb : binary A) (hr : ∀ i, 2 ≤ deg A i)
    (he : excess A ≤ 2) : A.det = 0 := by
  have h := lower A hr
  have hn : 2 ≤ n + 1 := by have := row_le hb 0; have := hr 0; omega
  have all (i) : rows A i = univ := by
    apply eq_of_subset_of_card_le (subset_univ _)
    rw [card_univ, Fintype.card_fin]
    have := row_size hb i
    have := hr i
    omega
  let u : Fin (n+1) := ⟨1, by omega⟩
  have ne : (0 : Fin (n+1)) ≠ u := by intro e; simpa [u] using congrArg Fin.val e
  exact det_zero_of_row_eq ne (rows_eq hb ((all 0).trans (all u).symm))

/-- The column at j has degree two. After removing row i and its other
neighbor k, that column forces a single choice. Unless two rows of A
coincide, this choice removes at least one more unit of excess. -/
private theorem forced {A : Mat (n+2)} (ih : smaller (n+2)) (hb : binary A)
    (hr : ∀ i, 2 ≤ deg A i) (nd : A.det ≠ 0)
    {i j k : Fin (n+2)} (hjk : j ≠ k) (pair : rows A i = {j,k})
    (hj : deg Aᵀ j = 2) (hd : excess (cut A i k) ≤ 3) :
    |(cut A i k).det| ≤ 1 := by
  let B := cut A i k
  have hB : binary B := hb.cut i k
  obtain ⟨v, hv⟩ := Fin.exists_succAbove_eq hjk
  have hij : A i j = 1 := row_mem.mp (by simp [pair])
  have hv1 : deg Bᵀ v = 1 := by
    change deg (cut Aᵀ k i) v = 1
    rw [deleted, hv, hj, transpose_apply, hij]
    decide
  rw [← det_transpose]
  suffices |Bᵀ.det| ≤ detLimit 2 from this
  apply (singleton ih (by omega) hB.transpose v hv1.le (show (2 : ℤ) ≤ 5 by decide) _).1
  intro t ht
  have htj : A (i.succAbove t) j = 1 := by
    have he := row_mem.mp ht
    change A (i.succAbove t) (k.succAbove v) = 1 at he
    rwa [hv] at he
  have ht2 : 2 ≤ deg B t := by
    by_contra! small
    rw [show deg B t = _ from deleted A i k t] at small
    have hdeg := hr (i.succAbove t)
    have hbit := hb (i.succAbove t) k
    have htk : A (i.succAbove t) k = 1 := by omega
    apply nd
    apply det_zero_of_row_eq (Fin.succAbove_ne i t).symm
    apply rows_eq hb
    rw [pair]
    apply eq_of_subset_of_card_le
    · simp [insert_subset_iff, row_mem, htj, htk]
    · rw [card_insert_of_notMem (by simpa), card_singleton]
      have := row_size hb (i.succAbove t)
      omega
  rw [delta, transpose_transpose, excess_transpose, row_mem.mp ht, hv1]
  change excess B ≤ 3 at hd
  omega

private theorem degree_two {A : Mat (n+1)} (hb : binary A)
    (hr : ∀ i, 2 ≤ deg A i) (he : excess A ≤ 5) :
    ∃ i, deg A i = 2 := by
  by_contra! h
  have hg (i) : 3 ≤ deg A i := by have := hr i; have := h i; omega
  have := lower A hg
  have := row_le hb 0
  have := hg 0
  omega

private theorem dense {A : Mat (n+1)} (ih : smaller (n+1)) (hb : binary A)
    (he : excess A ≤ 5) (hr : ∀ i, 2 ≤ deg A i) (hc : ∀ j, 2 ≤ deg Aᵀ j) :
    good A := by
  obtain ⟨i, hi⟩ := degree_two hb hr he
  obtain ⟨j,k,hjk,pair⟩ := card_eq_two.mp (show (rows A i).card = 2 by
    have := row_size hb i
    omega)
  obtain ⟨d,p⟩ := expand hb i
  rw [pair, sum_pair hjk] at d p
  have h2 : 2 ≤ excess A := by
    have := lower A hr
    have := row_le hb i
    omega
  have hij : A i j = 1 := row_mem.mp (by simp [pair])
  have hik : A i k = 1 := row_mem.mp (by simp [pair])
  have hj := delta A i j
  have hk := delta A i k
  have cj := hc j
  have ck := hc k
  have ej : excess (cut A i j) ≤ excess A - 2 := by omega
  have ek : excess (cut A i k) ≤ excess A - 2 := by omega
  obtain ⟨dj,pj⟩ := ih (Nat.lt_succ_self n) _ (hb.cut i j) (by omega)
  obtain ⟨dk,pk⟩ := ih (Nat.lt_succ_self n) _ (hb.cut i k) (by omega)
  constructor
  · have nd : A.det ≠ 0 ∨ A.det = 0 := ne_or_eq _ _
    rcases nd with nd|z
    · have h3 : 3 ≤ excess A := by
        by_contra! h
        exact nd (small_dense hb hr (by omega))
      unfold detLimit at dj dk ⊢
      by_cases heavy : 3 ≤ deg Aᵀ j
      · omega
      cases n with
      | zero => exact (hjk (by omega)).elim
      | succ m =>
        have := forced ih hb hr nd hjk pair (by omega) (by omega)
        omega
    · rw [z,abs_zero]
      unfold detLimit
      omega
  · unfold perLimit at pj pk ⊢
    omega

private theorem limits {n : ℕ} (A : Mat n) (hb : binary A) (he : excess A ≤ 5) :
    good A := by
  induction n using Nat.strong_induction_on with
  | h n ih =>
    cases n with
    | zero =>
      simp [good, det_fin_zero, Matrix.permanent_isEmpty, excess, detLimit, perLimit]
    | succ n =>
      by_cases hr : ∀ i, 2 ≤ deg A i
      · by_cases hc : ∀ j, 2 ≤ deg Aᵀ j
        · exact dense (fun h => ih _ h) hb he hr hc
        · push Not at hc
          obtain ⟨j, hj⟩ := hc
          exact (good_transpose A).mp (sparse (fun h => ih _ h) hb.transpose
            (by rwa [excess_transpose]) j (by omega))
      · push Not at hr
        obtain ⟨i, hi⟩ := hr
        exact sparse (fun h => ih _ h) hb he i (by omega)

/-- The determinant and permanent bounds hold with at most five excess
ones, in particular for each order from four to six. -/
theorem table {n K : ℕ} (Y : Matrix (Fin n) (Fin n) ℤ) (hb : ∀ i j, Y i j = 0 ∨ Y i j = 1)
    (hc : (∑ i, ∑ j, Y i j) ≤ (K:ℤ)) (hk : K ≤ n+5) :
    |Y.det| ≤ D n K ∧ Y.permanent ≤ P n K := by
  have he : excess Y ≤ (K:ℤ) - n := sub_le_sub_right hc _
  obtain ⟨d,p⟩ := limits Y hb (by omega)
  constructor
  · unfold detLimit at d
    unfold D
    omega
  · unfold perLimit at p
    unfold P
    omega

end Minlp.Matching
