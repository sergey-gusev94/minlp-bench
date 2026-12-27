module

public import Minlp.RationalEliminationCore

@[expose] public section

/-!
# The minor identity throughout pivoting

After k pivots each residual row equals its original row plus a combination
of the original pivot rows, and vanishes in the k pivot columns. Bordering
the pivot submatrix by any row and column therefore gives the residual
entry times the pivot determinant. This applies to every entry, including
the extra identity blocks and the right-hand side.
-/

noncomputable section
namespace Minlp.RationalElimination

open Matrix Finset BorderedZ

variable {I J : Type*} {A M : Matrix I J ℚ} {k n L : ℕ}

/-- The invariant uses pivot rows and columns in reverse order of selection. -/
structure Stage (A M : Matrix I J ℚ) (k : ℕ) where
  rows : Fin k → I
  cols : Fin k → J
  nonsingular : (A.submatrix rows cols).det ≠ 0
  clear : ∀ i t, M i (cols t) = 0
  combination : ∀ i, ∃ c : Fin k → ℚ, ∀ j, M i j = A i j + ∑ t, c t * A (rows t) j

def start (A : Matrix I J ℚ) : Stage A A 0 where
  rows := Fin.elim0
  cols := Fin.elim0
  nonsingular := by rw [det_fin_zero]; exact one_ne_zero
  clear _ t := Fin.elim0 t
  combination i := ⟨0, by simp⟩

namespace Stage
variable (s : Stage A M k)

/-- A Laplace expansion after eliminating the border row. -/
theorem bordered (i : I) (j : J) :
    (A.submatrix (Fin.cons i s.rows) (Fin.cons j s.cols)).det =
      M i j * (A.submatrix s.rows s.cols).det := by
  obtain ⟨c,hc⟩ := s.combination i
  let F := A.submatrix (Fin.cons i s.rows) (Fin.cons j s.cols)
  let d : Fin (k+1) → ℚ := Fin.cons 1 c
  let G := F.updateRow 0 (∑ t, d t • F t)
  have preserved : G.det = F.det := by
    rw [show G = _ from rfl, det_updateRow_sum]
    simp [d]
  have first (v : Fin (k+1)) : G 0 v = M i ((Fin.cons j s.cols : Fin (k+1) → J) v) := by
    rw [hc]
    simp [G, Fin.sum_univ_succ, d, F, Finset.sum_apply]
  have zero (t : Fin k) : G 0 t.succ = 0 := by
    rw [first, Fin.cons_succ, s.clear]
  have sub : G.submatrix Fin.succ (0 : Fin (k+1)).succAbove = A.submatrix s.rows s.cols := by
    ext a b
    simp [G, F]
  change F.det = _
  rw [← preserved, det_succ_row_zero, Fin.sum_univ_succ, sub]
  simp only [zero, mul_zero, zero_mul, sum_const_zero, add_zero, Fin.val_zero, pow_zero,
    one_mul, first, Fin.cons_zero]

/-- Every nonzero pivot produces another nonsingular minor. -/
def step (u : I) (v : J) (nz : M u v ≠ 0) : Stage A (update M u v) (k+1) where
  rows := Fin.cons u s.rows
  cols := Fin.cons v s.cols
  nonsingular := by rw [s.bordered]; exact mul_ne_zero nz s.nonsingular
  clear i t := by
    cases t using Fin.cases with
    | zero =>
      rw [Fin.cons_zero, update_apply, mul_div_cancel_right₀ _ nz, sub_self]
    | succ l =>
      rw [Fin.cons_succ, update_apply, s.clear, s.clear, mul_zero, zero_div, sub_zero]
  combination i := by
    obtain ⟨a,ha⟩ := s.combination i
    obtain ⟨b,hb⟩ := s.combination u
    let q := M i v / M u v
    refine ⟨Fin.cons (-q) (fun t => a t - q * b t), fun j => ?_⟩
    have h : update M u v i j = M i j - q * M u j := by
      rw [update_apply]
      unfold q
      ring
    rw [h, ha j, hb j, Fin.sum_univ_succ]
    simp only [Fin.cons_zero, Fin.cons_succ, sub_mul, mul_assoc, sum_sub_distrib, ← mul_sum]
    ring

/-- The ratio used in the size bound, without any restriction on the
pivot strategy other than selecting nonzero entries. -/
theorem minor_ratio (i : I) (j : J) :
    M i j = (A.submatrix (Fin.cons i s.rows) (Fin.cons j s.cols)).det /
      (A.submatrix s.rows s.cols).det := by
  rw [s.bordered, mul_div_cancel_right₀ _ s.nonsingular]

private theorem detBits_mono {a b : ℕ} (h : a ≤ b) : detBits a L ≤ detBits b L := by
  unfold detBits
  gcongr

include s in
theorem small (hA : ∀ i j, Small L (A i j)) (hk : k ≤ n) (i : I) (j : J) :
    Small (solveBits (n+1) L) (M i j) := by
  have minor {l : ℕ} (r : Fin l → I) (c : Fin l → J) (hl : l ≤ n+1) :
      Small (detBits (n+1) L) (A.submatrix r c).det := by
    refine (Small.det (A := A.submatrix r c) (fun i j => hA (r i) (c j))).mono ?_
    rw [Fintype.card_fin]
    exact detBits_mono hl
  rw [s.minor_ratio i j]
  exact (minor _ _ (Nat.succ_le_succ hk)).div (minor _ _ (hk.trans (Nat.le_succ _)))

/-- A zero residual certifies that the pivot submatrix has maximal
order. Its rows span all remaining rows. -/
theorem rank_eq [Fintype J] (t : Stage A 0 k) : A.rank = k := by
  apply le_antisymm
  · choose c hc using t.combination
    let C : Matrix I (Fin k) ℚ := Matrix.of fun i u => -c i u
    have fac : A = C * A.submatrix t.rows id := by
      ext i j
      simp only [mul_apply, C, of_apply, neg_mul, sum_neg_distrib, submatrix_apply, id_eq]
      exact eq_neg_of_add_eq_zero_left (hc i j).symm
    calc
      A.rank = (C * A.submatrix t.rows id).rank := congrArg Matrix.rank fac
      _ ≤ C.rank := rank_mul_le_left _ _
      _ ≤ Fintype.card (Fin k) := rank_le_card_width C
      _ = k := Fintype.card_fin k
  · have sub := A.rank_submatrix_le t.rows t.cols
    rw [rank_of_det_ne_zero t.nonsingular, Fintype.card_fin] at sub
    exact sub

end Stage

theorem initial_small {V : Type*} [DecidableEq V] {A : Matrix V V ℚ} {b : V → ℚ}
    (ha : ∀ i j, Small L (A i j)) (hb : ∀ i, Small L (b i)) :
    ∀ i j, Small L (initial A b i j) := by
  rintro (i|i) (j|(_|j)) <;> simp only [initial, of_apply, original]
  all_goals first
    | exact ha _ _
    | exact hb _
    | exact Small.zero _
    | split <;> first | exact Small.zero _ | exact Small.one _

end Minlp.RationalElimination
