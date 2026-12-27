module

public import Minlp.RationalEliminationBounds

@[expose] public section

/-!
# Solving rational systems and finding null vectors

Elimination on the augmented table preserves two descriptions of each
top entry. Its row is a combination of the initial rows, and its column
differs from the corresponding data column by an image under A. These
descriptions give both outputs of the alternative for a linear system.
-/

noncomputable section
namespace Minlp.RationalElimination

open Matrix Finset BorderedZ

variable {V : Type*} [Fintype V]

private def live (M : Table V) : Finset V :=
  univ.filter fun i => ∃ j, residual M (i,j) ≠ 0

private theorem drop_row {M : Table V} {p : V × V} (hp : residual M p ≠ 0) :
    (live (update M (.inl p.1) (.inl p.2))).card < (live M).card := by
  have nz : M (.inl p.1) (.inl p.2) ≠ 0 := hp
  apply card_lt_card
  constructor
  · intro i hi
    obtain ⟨_,j,hj⟩ := mem_filter.mp hi
    refine mem_filter.mpr ⟨mem_univ i, ?_⟩
    by_contra! h
    apply hj
    simp only [residual, update_apply] at *
    rw [h j, h p.2, zero_mul, zero_div, sub_zero]
  · intro sub
    obtain ⟨_,j,hj⟩ := mem_filter.mp (sub
      (mem_filter.mpr ⟨mem_univ p.1, p.2, hp⟩))
    apply hj
    rw [residual, update_apply, mul_div_cancel_left₀ _ nz, sub_self]

private theorem finished (M : Table V) (fuel : ℕ) (enough : (live M).card ≤ fuel) :
    ∀ p, residual (eliminate fuel M).result p = 0 := by
  induction fuel generalizing M with
  | zero =>
    intro p
    by_contra h
    have := drop_row (M := M) (p := p) h
    omega
  | succ fuel ih =>
    simp only [eliminate]
    cases h : (scan (residual M)).result with
    | none => exact scan_none h
    | some p =>
      exact ih _ (Nat.le_of_lt_succ ((drop_row (scan_some h)).trans_le enough))

variable [DecidableEq V] {A : Matrix V V ℚ} {b : V → ℚ}

private def offset (A : Matrix V V ℚ) (b : V → ℚ) (i : V) : V ⊕ Option V → ℚ
  | .inl _ => 0
  | .inr c => original A b i (.inr c)

private structure Invariant (A : Matrix V V ℚ) (b : V → ℚ) (M : Table V) : Prop where
  row : ∀ i c, M (.inl i) c = left M i ⬝ᵥ fun j => original A b j c
  col : ∀ i c, M (.inl i) c = offset A b i c + (A *ᵥ bottom M c) i
  ker : ∀ x, A *ᵥ x = 0 → ∀ i,
    (fun j => M i (.inl j)) ⬝ᵥ x = Sum.elim (fun _ => 0) x i

private theorem initial_inv (A : Matrix V V ℚ) (b : V → ℚ) :
    Invariant A b (initial A b) := by
  have top (i : V) : left (initial A b) i = Pi.single i 1 := by
    ext k
    simp [left, initial, original, Pi.single_apply, eq_comm]
  have bot (j : V) : bottom (initial A b) (.inl j) = Pi.single j 1 := by
    ext i
    simp [bottom, initial, Pi.single_apply]
  constructor
  · intro i c
    rw [top, single_one_dotProduct]
    rfl
  · rintro i (j|c)
    · rw [bot, mulVec_single_one, col_apply, offset, zero_add]
      rfl
    · have zero : bottom (initial A b) (.inr c) = 0 := rfl
      rw [zero, mulVec_zero, Pi.zero_apply, add_zero]
      rfl
  · rintro x hx (i|i)
    · exact congrFun hx i
    · have eq : (fun j => initial A b (.inr i) (.inl j)) = Pi.single i 1 := by
        ext j
        simp [initial, Pi.single_apply, eq_comm]
      rw [eq, single_one_dotProduct]
      rfl

private theorem update_inv {M : Table V} (h : Invariant A b M) (u v : V) :
    Invariant A b (update M (.inl u) (.inl v)) := by
  let N := update M (.inl u) (.inl v)
  let rowFactor := fun i => M i (.inl v) / M (.inl u) (.inl v)
  let colFactor := fun c => M (.inl u) c / M (.inl u) (.inl v)
  have rowEq (i c) : N i c = M i c - rowFactor i * M (.inl u) c := by
    simp only [N, update_apply, rowFactor]
    ring
  have colEq (i c) : N i c = M i c - colFactor c * M i (.inl v) := by
    simp only [N, update_apply, colFactor]
    ring
  change Invariant A b N
  constructor
  · intro i c
    have e : left N i = left M i - rowFactor (.inl i) • left M u :=
      funext fun _ => rowEq _ _
    rw [rowEq, e, sub_dotProduct, smul_dotProduct, smul_eq_mul, ← h.row, ← h.row]
  · intro i c
    have e : bottom N c = bottom M c - colFactor c • bottom M (.inl v) :=
      funext fun _ => colEq _ _
    rw [colEq, e, mulVec_sub, mulVec_smul, Pi.sub_apply, Pi.smul_apply, smul_eq_mul,
      h.col i c, h.col i (.inl v), offset, zero_add, add_sub_assoc]
  · intro x hx i
    have e : (fun j => N i (.inl j)) =
        (fun j => M i (.inl j)) - rowFactor i • (fun j => M (.inl u) (.inl j)) :=
      funext fun _ => rowEq _ _
    rw [e, sub_dotProduct, smul_dotProduct, h.ker x hx, h.ker x hx, Sum.elim_inl,
      smul_zero, sub_zero]

private theorem eliminate_inv {M : Table V} (h : Invariant A b M) (fuel : ℕ) :
    Invariant A b (eliminate fuel M).result := by
  induction fuel generalizing M with
  | zero => exact h
  | succ n ih =>
    simp only [eliminate]
    cases (scan (residual M)).result with
    | none => exact h
    | some p => exact ih (update_inv h p.1 p.2)

private theorem reduce_spec (A : Matrix V V ℚ) (b : V → ℚ) :
    Invariant A b (reduce A b).result ∧ ∀ p, residual (reduce A b).result p = 0 :=
  ⟨eliminate_inv (initial_inv A b) _, finished _ _ (card_le_univ _)⟩

/-- The returned vector either solves the system or certifies inconsistency. -/
theorem solve_spec (A : Matrix V V ℚ) (b : V → ℚ) :
    A *ᵥ solve A b = b ∨
      Aᵀ *ᵥ solve A b = 0 ∧ solve A b ⬝ᵥ b ≠ 0 := by
  let M := (reduce A b).result
  obtain ⟨h,zero⟩ := reduce_spec A b
  change Invariant A b M at h
  change ∀ p, residual M p = 0 at zero
  change A *ᵥ (extract M).result = _ ∨
    Aᵀ *ᵥ (extract M).result = _ ∧ (extract M).result ⬝ᵥ b ≠ 0
  simp only [extract]
  cases pick : (scan (rhs M)).result with
  | none =>
    left
    change A *ᵥ -bottom M (.inr none) = _
    rw [mulVec_neg]
    ext i
    have eq : rhs M i = b i + (A *ᵥ bottom M (.inr none)) i := h.col i (.inr none)
    rw [Pi.neg_apply]
    linarith only [eq, scan_none pick i]
  | some i =>
    right
    change Aᵀ *ᵥ left M i = 0 ∧ left M i ⬝ᵥ b ≠ 0
    constructor
    · ext j
      rw [mulVec, dotProduct_comm]
      exact (h.row i (.inl j)).symm.trans (zero (i,j))
    · intro bad
      exact scan_some pick ((h.row i (.inr none)).trans bad)

theorem solve_consistent (A : Matrix V V ℚ) (b : V → ℚ)
    (ok : ∃ x, A *ᵥ x = b) : A *ᵥ solve A b = b := by
  rcases solve_spec A b with h | ⟨hz,hb⟩
  · exact h
  obtain ⟨x,hx⟩ := ok
  subst b
  apply (hb _).elim
  rw [dotProduct_mulVec, ← mulVec_transpose, hz, zero_dotProduct]

/-- A singular matrix produces a nonzero right kernel vector. -/
theorem kernel_spec (A : Matrix V V ℚ) :
    A *ᵥ kernel A = 0 ∧ ((∃ x, A *ᵥ x = 0 ∧ x ≠ 0) → kernel A ≠ 0) := by
  let M := (reduce A 0).result
  obtain ⟨h,zero⟩ := reduce_spec A 0
  change Invariant A 0 M at h
  change ∀ p, residual M p = 0 at zero
  change A *ᵥ (extractKernel M).result = _ ∧ (_ → (extractKernel M).result ≠ 0)
  simp only [extractKernel]
  cases pick : (scan (fun p : V × V => bottom M (.inl p.2) p.1)).result with
  | none =>
    refine ⟨mulVec_zero _, ?_⟩
    rintro ⟨x,hx,ne⟩
    apply (ne _).elim
    ext i
    have z : (fun j => M (.inr i) (.inl j)) = 0 := funext fun j => scan_none pick (i,j)
    have eq := h.ker x hx (.inr i)
    rw [z, zero_dotProduct, Sum.elim_inr] at eq
    exact eq.symm
  | some p =>
    change A *ᵥ bottom M (.inl p.2) = 0 ∧ (_ → bottom M (.inl p.2) ≠ 0)
    refine ⟨?_, fun _ bad => scan_some pick (congrFun bad p.1)⟩
    ext i
    have eq := h.col i (.inl p.2)
    rw [offset, zero_add] at eq
    exact eq.symm.trans (zero (i,p.2))

theorem kernel_ne_zero_iff (A : Matrix V V ℚ) : kernel A ≠ 0 ↔ A.det = 0 := by
  rw [← Matrix.exists_mulVec_eq_zero_iff]
  constructor
  · exact fun h => ⟨_, h, (kernel_spec A).1⟩
  · rintro ⟨x,hx,eq⟩
    exact (kernel_spec A).2 ⟨x,eq,hx⟩

/-! ## Exact operation counts as a function of rank -/

private def topLeft (M : Table V) : Matrix V V ℚ :=
  M.submatrix Sum.inl Sum.inl

def pivotOps (n fuel r : ℕ) :=
  min fuel (r+1) * (n*n) + r * (3 * ((n+n)*(n+(n+1))))

omit [DecidableEq V] in
private theorem update_length (M : Table V) (i j : V) :
    let n := Fintype.card V
    (updateTrace M (.inl i) (.inl j)).length = 3 * ((n+n)*(n+(n+1))) := by
  unfold updateTrace
  rw [visits_length (k := 3) (fun _ => rfl)]
  simp only [Fintype.card_prod, Fintype.card_sum, Fintype.card_option, Nat.mul_comm 3]

omit [DecidableEq V] in
private theorem pivot_steps {M : Table V} {k : ℕ} (s : Stage A (topLeft M) k) (fuel : ℕ) :
    ∃ r, Nonempty (Stage A (topLeft (eliminate fuel M).result) (k+r)) ∧
      (eliminate fuel M).trace.length = pivotOps (Fintype.card V) fuel r := by
  induction fuel generalizing k M with
  | zero => exact ⟨0, ⟨s⟩, by simp [eliminate, pivotOps]⟩
  | succ fuel ih =>
    simp only [eliminate]
    cases pick : (scan (residual M)).result with
    | none =>
      refine ⟨0, ⟨s⟩, ?_⟩
      simp [scan_length, pivotOps]
    | some p =>
      have t : Stage A (topLeft (update M (.inl p.1) (.inl p.2))) (k+1) :=
        s.step p.1 p.2 (scan_some (f := residual M) (i := p) pick)
      obtain ⟨r,⟨u⟩,h⟩ := ih t
      refine ⟨r+1, ⟨?_⟩, ?_⟩
      · rw [show k+(r+1) = k+1+r by omega]
        exact u
      · simp only [Run.prepend, List.length_append, h, scan_length, Fintype.card_prod,
          update_length, pivotOps]
        rw [show min (fuel+1) (r+1+1) = min fuel (r+1) + 1 by omega]
        ring

private theorem singleton_length {I : Type*} [Fintype I] (f : I → ℕ) :
    (visits fun i => [f i]).length = Fintype.card I := by
  simpa using visits_length (f := fun i => [f i]) (k := 1) (fun _ => rfl)

/-- Initialization, r pivots and one extra scan if the residual vanishes
before all n pivot slots have been used. -/
def reductionOps (n r : ℕ) :=
  (n+n)*(n+(n+1)) + pivotOps n n r

/-- Each pivot enlarges the nonsingular submatrix by one. The order of
the last pivot submatrix equals the rank of the input. -/
theorem pivot_count (A : Matrix V V ℚ) (b : V → ℚ) :
    Nonempty (Stage A 0 A.rank) ∧
      (reduce A b).trace.length = reductionOps (Fintype.card V) A.rank := by
  obtain ⟨r,⟨s⟩,count⟩ := pivot_steps (M := initial A b) (start A) (Fintype.card V)
  have zero : topLeft (eliminate (Fintype.card V) (initial A b)).result = 0 := by
    ext i j
    exact (reduce_spec A b).2 (i,j)
  rw [zero, zero_add] at s
  rw [s.rank_eq]
  refine ⟨⟨s⟩, ?_⟩
  simp only [reduce, Run.prepend, List.length_append, count, singleton_length,
    Fintype.card_prod, Fintype.card_sum, Fintype.card_option, reductionOps]

theorem solve_operations (A : Matrix V V ℚ) (b : V → ℚ) :
    let n := Fintype.card V
    (solveRun A b).trace.length = reductionOps n A.rank + (n+n) := by
  simp only [solveRun, Run.prepend, List.length_append, (pivot_count A b).2, extract,
    scan_length, singleton_length]

theorem kernel_operations (A : Matrix V V ℚ) :
    let n := Fintype.card V
    (kernelRun A).trace.length = reductionOps n A.rank + (n*n+n) := by
  simp only [kernelRun, Run.prepend, List.length_append, (pivot_count A 0).2, extractKernel,
    scan_length, singleton_length, Fintype.card_prod]

end Minlp.RationalElimination
