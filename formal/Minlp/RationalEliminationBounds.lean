module

public import Minlp.RationalEliminationMinors

@[expose] public section

/-!
# Operation and bit bounds for the elimination trace

The minor identity bounds the reduced fractions stored between pivots.
Inside one update, multiplying two of them and dividing by a third gives
an exponent at most three times the bound for a table entry. The trace
also records every pivot test, input copy and output coordinate.
-/

noncomputable section
namespace Minlp.RationalElimination

open Matrix Finset BorderedZ

variable {I J V : Type*} {k n m H L : ℕ}

/-- At most n primitive operations, all on reduced fractions of width
at most H. -/
def TraceBound (t : List ℕ) (n H : ℕ) : Prop :=
  t.length ≤ n ∧ ∀ w ∈ t, w ≤ H

namespace TraceBound
variable {s t : List ℕ}

theorem widen (hs : TraceBound s n H) (h : n ≤ m) (hw : H ≤ L) :
    TraceBound s m L :=
  ⟨hs.1.trans h, fun w mem => (hs.2 w mem).trans hw⟩

theorem append (hs : TraceBound s n H) (ht : TraceBound t m H) :
    TraceBound (s ++ t) (n+m) H := by
  refine ⟨by rw [List.length_append]; exact Nat.add_le_add hs.1 ht.1, fun w mem => ?_⟩
  exact (List.mem_append.mp mem).elim (hs.2 w) (ht.2 w)

theorem visits_bound [Fintype I] {f : I → List ℕ}
    (hf : ∀ i, TraceBound (f i) n H) : TraceBound (visits f) (Fintype.card I * n) H := by
  have aux (l : List I) : TraceBound (l.flatMap f) (l.length * n) H := by
    induction l with
    | nil => simp [TraceBound]
    | cons i l ih =>
      rw [List.flatMap_cons, List.length_cons, Nat.succ_mul, Nat.add_comm]
      exact (hf i).append ih
  simpa [visits] using aux univ.toList

theorem bit_work (ht : TraceBound t n H) : bitWork t ≤ n * unitCost H := by
  have aux (l : List ℕ) (ok : ∀ i ∈ l, i ≤ H) : bitWork l ≤ l.length * unitCost H := by
    induction l with
    | nil => simp [bitWork]
    | cons a l ih =>
      rw [List.length_cons, Nat.succ_mul, Nat.add_comm]
      simp only [bitWork, List.map_cons, List.sum_cons]
      exact Nat.add_le_add (unitCost_mono (ok a (by simp))) (ih fun i hi => ok i (by simp [hi]))
  exact (aux t ht.2).trans (Nat.mul_le_mul_right _ ht.1)

end TraceBound

theorem scan_bound [Fintype I] {f : I → ℚ} (h : ∀ i, Small H (f i)) :
    TraceBound (scan f).trace (Fintype.card I) H := by
  have aux (l : List I) : TraceBound (scanList f l).trace l.length H := by
    induction l with
    | nil => simp [TraceBound, scanList]
    | cons i l ih =>
      simp only [scanList, TraceBound, List.length_cons, List.mem_cons]
      exact ⟨Nat.succ_le_succ ih.1, fun w mem =>
        mem.elim (fun eq => eq.symm ▸ width_le (h i)) (ih.2 w)⟩
  simpa [scan] using aux univ.toList

private theorem triple (H : ℕ) : H ≤ 3*H := by omega

theorem cell_bound {a l r p : ℚ}
    (ha : Small H a) (hl : Small H l) (hr : Small H r) (hp : Small H p) :
    TraceBound (cell a l r p).trace 3 (3*H) := by
  have product := width_le (hl.mul hr)
  have quotient := width_le ((hl.mul hr).div hp)
  simp [cell, TraceBound]
  have := width_le ha
  have := width_le hl
  have := width_le hr
  have := width_le hp
  omega

theorem update_bound [Fintype I] [Fintype J] {M : Matrix I J ℚ}
    (h : ∀ i j, Small H (M i j)) (u : I) (v : J) :
    TraceBound (updateTrace M u v) (3 * (Fintype.card I * Fintype.card J)) (3*H) := by
  rw [Nat.mul_comm 3, ← Fintype.card_prod]
  exact TraceBound.visits_bound fun p =>
    cell_bound (h p.1 p.2) (h p.1 v) (h u p.2) (h u v)

variable [Fintype V]

private def passOps (n : ℕ) := n*n + 3 * ((n+n)*(n+(n+1)))

private theorem eliminate_bound {T M : Table V} (s : Stage T M k)
    (h : ∀ i j, Small L (T i j)) (fuel : ℕ) (room : k + fuel ≤ Fintype.card V) :
    let n := Fintype.card V
    let H := solveBits (n+1) L
    (∀ i j, Small H ((eliminate fuel M).result i j)) ∧
      TraceBound (eliminate fuel M).trace (fuel * passOps n) (3*H) := by
  induction fuel generalizing k M with
  | zero =>
    exact ⟨s.small h (by omega), by simp [eliminate, TraceBound]⟩
  | succ fuel ih =>
    let n := Fintype.card V
    let H := solveBits (n+1) L
    have cur : ∀ i j, Small H (M i j) := s.small h (by omega)
    have scanCost : TraceBound (scan (residual M)).trace (n*n) (3*H) := by
      rw [← Fintype.card_prod]
      exact scan_bound fun p => (cur _ _).mono (triple H)
    simp only [eliminate]
    cases pick : (scan (residual M)).result with
    | none =>
      refine ⟨cur, scanCost.widen ?_ le_rfl⟩
      rw [Nat.succ_mul, passOps]
      unfold n
      omega
    | some p =>
      have next := s.step (.inl p.1) (.inl p.2) (scan_some (f := residual M) (i := p) pick)
      have updateCost : TraceBound (updateTrace M (.inl p.1) (.inl p.2))
          (3*((n+n)*(n+(n+1)))) (3*H) := by
        simpa only [Fintype.card_sum, Fintype.card_option] using
          update_bound cur (.inl p.1) (.inl p.2)
      obtain ⟨out, tail⟩ := ih next (by omega)
      refine ⟨out, ?_⟩
      rw [Nat.succ_mul, Nat.add_comm]
      exact (scanCost.append updateCost).append tail

private theorem copy_bound [Fintype I] {f : I → ℚ} (h : ∀ i, Small H (f i)) :
    TraceBound (visits (fun i => [width (f i)])) (Fintype.card I) H := by
  have single (i : I) : TraceBound [width (f i)] 1 H := by
    simpa [TraceBound] using width_le (h i)
  simpa using TraceBound.visits_bound (f := fun i => [width (f i)]) single

variable [DecidableEq V] {A : Matrix V V ℚ} {b : V → ℚ}

private theorem reduce_bound
    (ha : ∀ i j, Small L (A i j)) (hb : ∀ i, Small L (b i)) :
    let n := Fintype.card V
    let H := solveBits (n+1) L
    (∀ i j, Small H ((reduce A b).result i j)) ∧
      TraceBound (reduce A b).trace ((n+n)*(n+(n+1)) + n * passOps n) (3*H) := by
  let T := initial A b
  let n := Fintype.card V
  let H := solveBits (n+1) L
  have input := initial_small ha hb
  have cur : ∀ i j, Small H (T i j) := (start T).small input (Nat.zero_le _)
  have load : TraceBound (visits (fun p : (V ⊕ V) × (V ⊕ Option V) =>
      [width (T p.1 p.2)])) ((n+n)*(n+(n+1))) (3*H) := by
    simpa only [Fintype.card_prod, Fintype.card_sum, Fintype.card_option] using
      copy_bound (f := fun p : (V ⊕ V) × (V ⊕ Option V) => T p.1 p.2)
        (fun p => (cur _ _).mono (triple H))
  obtain ⟨out,steps⟩ := eliminate_bound (start T) input n (by simp [n])
  exact ⟨out, load.append steps⟩

theorem solve_small (ha : ∀ i j, Small L (A i j)) (hb : ∀ i, Small L (b i)) (i : V) :
    Small (solveBits (Fintype.card V + 1) L) (solve A b i) := by
  have out := (reduce_bound ha hb).1
  change Small _ ((extract (reduce A b).result).result i)
  simp only [extract]
  cases (scan (rhs (reduce A b).result)).result with
  | none => exact (out (.inr i) (.inr none)).neg
  | some j => exact out (.inl j) (.inr (some i))

theorem kernel_small (ha : ∀ i j, Small L (A i j)) (i : V) :
    Small (solveBits (Fintype.card V + 1) L) (kernel A i) := by
  have out := (reduce_bound (b := 0) ha (fun _ => Small.zero _)).1
  change Small _ ((extractKernel (reduce A 0).result).result i)
  simp only [extractKernel]
  cases (scan (fun p : V × V => bottom (reduce A 0).result (.inl p.2) p.1)).result with
  | none => exact Small.zero _
  | some p => exact out (.inr i) (.inl p.2)

theorem solve_trace (ha : ∀ i j, Small L (A i j)) (hb : ∀ i, Small L (b i)) :
    TraceBound (solveRun A b).trace (operationBound (Fintype.card V))
      (3 * solveBits (Fintype.card V + 1) L) := by
  obtain ⟨out,steps⟩ := reduce_bound ha hb
  have check := scan_bound (f := rhs (reduce A b).result) (fun i => out (.inl i) (.inr none))
  have output := copy_bound (solve_small ha hb)
  refine (steps.append ((check.append output).widen le_rfl (triple _))).widen ?_ le_rfl
  simp only [operationBound, passOps]
  omega

theorem kernel_trace (ha : ∀ i j, Small L (A i j)) :
    TraceBound (kernelRun A).trace (operationBound (Fintype.card V))
      (3 * solveBits (Fintype.card V + 1) L) := by
  obtain ⟨out,steps⟩ := reduce_bound (b := 0) ha (fun _ => Small.zero _)
  have check := scan_bound (f := fun p : V × V => bottom (reduce A 0).result (.inl p.2) p.1)
    (fun p => out (.inr p.1) (.inl p.2))
  have output := copy_bound (kernel_small ha)
  refine (steps.append ((check.append output).widen le_rfl (triple _))).widen ?_ le_rfl
  rw [Fintype.card_prod]
  simp only [operationBound, passOps]
  omega

theorem cost_le (ha : ∀ i j, Small L (A i j)) (hb : ∀ i, Small L (b i)) :
    cost A b ≤ work (Fintype.card V) L :=
  (solve_trace ha hb).bit_work

theorem kernelCost_le (ha : ∀ i j, Small L (A i j)) :
    kernelCost A ≤ work (Fintype.card V) L :=
  (kernel_trace ha).bit_work

end Minlp.RationalElimination
