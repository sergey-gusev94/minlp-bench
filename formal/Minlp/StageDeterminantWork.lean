module

public import Minlp.AllocationWorkModel
public import Minlp.ProvenAllRootStageBounds
public import Minlp.RationalElimination

@[expose] public section

/-!
# Computing a rational determinant by a chain of linear solves

For a singular matrix the kernel test returns zero determinant. Otherwise
solve A z = e₀ and choose any i with zᵢ ≠ 0. The cofactor obtained by
deleting row 0 and column i is det(A) zᵢ. A single recursive call thus
suffices at each order. This works at singular interpolation nodes as well.

All rational operations are charged by their operand widths, including
the linear solves and scans. Submatrices are indexed views. The minor
bound is applied to the intermediate answers to control their widths.
-/

noncomputable section
namespace Minlp.StageBounds.Work
open Matrix RationalElimination BorderedZ
open AllocationWork (Budget Sized read mul div)

variable {n m N L H : ℕ} {s : List ℕ}

theorem ofTrace (h : TraceBound s n H) : Budget n H s := ⟨h.1,h.2⟩

theorem small_unit (L : ℕ) (j i : Fin n) : Small L ((Pi.single j 1 : Fin n → ℚ) i) := by
  by_cases h : i = j
  · simpa [h] using Small.one L
  · simpa [h] using Small.zero L

theorem solve_eq_inv (A : QMat n) (u : Fin n → ℚ) (ha : A.det ≠ 0) :
    solve A u = A⁻¹ *ᵥ u := by
  have eq : A *ᵥ A⁻¹ *ᵥ u = u := by
    rw [mulVec_mulVec,mul_nonsing_inv A (isUnit_iff_ne_zero.mpr ha),one_mulVec]
  apply mulVec_injective_of_isUnit (A := A) (by rwa [isUnit_iff_isUnit_det,isUnit_iff_ne_zero])
  exact (solve_consistent A u ⟨_,eq⟩).trans eq.symm

/-- A nonzero kernel vector is detected by a scan of its entries. -/
def test (A : QMat n) := (scan (kernel A)).prepend (kernelRun A).trace

theorem test_none (A : QMat n) : (test A).result = none ↔ A.det ≠ 0 := by
  change (scan (kernel A)).result = none ↔ _
  rw [← not_iff_not,ne_eq,not_not,← kernel_ne_zero_iff]
  constructor
  · intro hn he
    apply hn
    cases h : (scan (kernel A)).result with
    | none => rfl
    | some i => exact (scan_some h (by rw [he]; rfl)).elim
  · intro hn he
    exact hn (funext (scan_none he))

def vector (A : QMat (n+1)) := solve A (Pi.single 0 1)

def pick (A : QMat (n+1)) :=
  (scan (vector A)).prepend (solveRun A (Pi.single 0 1)).trace

def index (A : QMat (n+1)) := (pick A).result.getD 0

theorem vector_spec (A : QMat (n+1)) (ha : A.det ≠ 0) :
    A *ᵥ vector A = Pi.single 0 1 := by
  rw [vector,solve_eq_inv A _ ha,mulVec_mulVec,mul_nonsing_inv A (isUnit_iff_ne_zero.mpr ha),
    one_mulVec]

theorem index_ne (A : QMat (n+1)) (ha : A.det ≠ 0) : vector A (index A) ≠ 0 := by
  change vector A ((scan (vector A)).result.getD 0) ≠ 0
  cases h : (scan (vector A)).result with
  | some i => exact scan_some h
  | none =>
    have he : vector A = 0 := funext (scan_none h)
    have hv := vector_spec A ha
    rw [he,mulVec_zero] at hv
    simpa using congrFun hv 0

def deleted (A : QMat (n+1)) :=
  A.submatrix (0 : Fin (n+1)).succAbove (index A).succAbove

theorem signed_minor (A : QMat (n+1)) (ha : A.det ≠ 0) :
    (-1 : ℚ) ^ (index A).val * (deleted A).det = A.det * vector A (index A) := by
  have hv : A.adjugate *ᵥ Pi.single 0 1 = A.det • vector A := by
    rw [← vector_spec A ha,mulVec_mulVec,adjugate_mul,smul_mulVec,one_mulVec]
  rw [mulVec_single_one] at hv
  have h : A.adjugate (index A) 0 = A.det * vector A (index A) := congrFun hv (index A)
  rw [adjugate_fin_succ_eq_det_submatrix,Fin.val_zero,zero_add] at h
  exact h

/-- The sign is read from the low bit of the column index. -/
def sign (i : ℕ) : ℚ := if i % 2 = 0 then 1 else -1

theorem sign_eq (i : ℕ) : sign i = (-1 : ℚ)^i := by
  simp only [sign,neg_one_pow_eq_ite,Nat.even_iff]

def combine (A : QMat (n+1)) (minor : Run ℚ) :=
  (div (mul (read (sign (index A).val)) minor) (read (vector A (index A)))).prepend
    (pick A).trace

def determinant : {n : ℕ} → QMat n → Run ℚ
  | 0,_ => read 1
  | _+1,A =>
    (match (test A).result with
      | some _ => read 0
      | none => combine A (determinant (deleted A))).prepend (test A).trace

theorem determinant_result (A : QMat n) : (determinant A).result = A.det := by
  induction n with
  | zero => simp [determinant]
  | succ n ih =>
    by_cases ha : A.det ≠ 0
    · simp only [determinant,(test_none A).mpr ha,Run.prepend,combine,
        AllocationWork.div_val,AllocationWork.mul_val,AllocationWork.read_val,sign_eq,
        ih,signed_minor A ha,mul_div_cancel_right₀ _ (index_ne A ha)]
    · have hh := mt (test_none A).mp ha
      cases h : (test A).result with
      | none => exact (hh h).elim
      | some i => simp [determinant,h,Run.prepend,not_ne_iff.mp ha]

/-- Replace a column by a unit vector. Cramer's rule gives the required
entry of the adjugate, whether or not A is invertible. -/
def cofactor (A : QMat n) (i j : Fin n) := determinant (A.updateCol i (Pi.single j 1))

theorem cofactor_result (A : QMat n) (i j : Fin n) :
    (cofactor A i j).result = A.adjugate i j := by
  rw [cofactor,determinant_result,← cramer_apply,cramer_eq_adjugate_mulVec,mulVec_single_one]
  rfl

/-- One singularity test and one solve, each followed by a scan.
Two reads, one multiplication and one division complete the step. -/
def detOps (n : ℕ) := n * (2*(operationBound n+n)+4) + 1

def detWidth (n L : ℕ) := 3 * solveBits (n+1) L

theorem operation_mono (h : n ≤ N) : operationBound n ≤ operationBound N := by
  rw [operationBound_eq,operationBound_eq]
  gcongr

theorem solve_mono (h : n ≤ N) (k : L ≤ H) : solveBits n L ≤ solveBits N H := by
  unfold solveBits detBits
  gcongr

theorem det_le_solve (h : n ≤ N) : detBits n L ≤ solveBits (N+1) L := by
  have hh := h.trans (Nat.le_succ N)
  exact (Nat.le_add_right _ _).trans (solve_mono hh le_rfl)

theorem detWidth_mono (h : n ≤ N) (k : L ≤ H) : detWidth n L ≤ detWidth N H :=
  Nat.mul_le_mul_left _ (solve_mono (Nat.succ_le_succ h) k)

theorem det_small {A : QMat n} (ha : ∀ i j, Small L (A i j)) :
    Small (detBits n L) (determinant A).result := by
  rw [determinant_result]
  simpa only [Fintype.card_fin] using Small.det ha

theorem replaced_small {A : QMat n} (ha : ∀ i j, Small L (A i j)) (i j u v : Fin n) :
    Small L ((A.updateCol i (Pi.single j 1)) u v) := by
  rw [updateCol_apply]
  split
  · exact small_unit _ _ _
  · exact ha _ _

theorem cofactor_small {A : QMat n} (ha : ∀ i j, Small L (A i j)) (i j : Fin n) :
    Small (detBits n L) (cofactor A i j).result :=
  det_small (replaced_small ha i j)

theorem test_budget {A : QMat n} (ha : ∀ i j, Small L (A i j)) :
    Budget (operationBound n+n) (detWidth n L) (test A).trace := by
  have hk := ofTrace (kernel_trace ha)
  have hs := ofTrace (scan_bound (kernel_small ha))
  rw [Fintype.card_fin] at hk hs
  exact hk.append (hs.mono le_rfl (by omega))

theorem pick_budget {A : QMat (n+1)} (ha : ∀ i j, Small L (A i j)) :
    Budget (operationBound (n+1)+(n+1)) (detWidth (n+1) L) (pick A).trace := by
  have hk := ofTrace (solve_trace ha (small_unit L 0))
  have hs := ofTrace (scan_bound (solve_small ha (small_unit L 0)))
  rw [Fintype.card_fin] at hk hs
  exact hk.append (hs.mono le_rfl (by omega))

theorem combine_budget {A : QMat (n+1)} (ha : ∀ i j, Small L (A i j)) (hn : n+1 ≤ N)
    (ih : Budget m (detWidth N L) (determinant (deleted A)).trace) :
    Budget (operationBound N+N+(m+4)) (detWidth N L)
      (combine A (determinant (deleted A))).trace := by
  have hp := (pick_budget ha).mono (Nat.add_le_add (operation_mono hn) hn)
    (detWidth_mono hn le_rfl)
  have hsmall : ∀ i j, Small L (deleted A i j) := fun _ _ => ha _ _
  have hd := (det_small hsmall).mono (det_le_solve (Nat.le_of_succ_le hn))
  have hv : Small (solveBits (N+1) L) (vector A (index A)) := by
    have hs := solve_small ha (small_unit L 0) (index A)
    rw [Fintype.card_fin] at hs
    exact hs.mono (solve_mono (Nat.succ_le_succ hn) le_rfl)
  have hs : Small 0 (sign (index A).val) := by
    unfold sign
    split
    · exact Small.one _
    · exact (Small.one _).neg
  have hsign : width (sign (index A).val) ≤ detWidth N L :=
    (width_le hs).trans (Nat.zero_le _)
  have hvec : width (vector A (index A)) ≤ detWidth N L :=
    (width_le hv).trans (by unfold detWidth; omega)
  have hdet := (width_le hd).trans (show solveBits (N+1) L ≤ detWidth N L by
    unfold detWidth; omega)
  have hprod := (width_le (hs.mul hd)).trans
    (show 0+solveBits (N+1) L ≤ detWidth N L by unfold detWidth; omega)
  have last : Budget 1 (detWidth N L) (read (vector A (index A))).trace :=
    ⟨le_rfl,by simpa [AllocationWork.read] using hvec⟩
  have pair := (ih.cons hsign).cons (max_le hsign hdet)
  exact hp.append ((pair.append last).cons (max_le hprod hvec))

/-- The entire recursion, including singular samples and all scans. -/
theorem determinant_budget_aux {A : QMat n} (ha : ∀ i j, Small L (A i j)) (hn : n ≤ N) :
    Budget (n*(2*(operationBound N+N)+4)+1) (detWidth N L) (determinant A).trace := by
  induction n with
  | zero =>
    simp only [Nat.zero_mul,Nat.zero_add,determinant]
    exact ⟨le_rfl,by simpa [AllocationWork.read] using width_le (Small.one (detWidth N L))⟩
  | succ n ih =>
    have ht := (test_budget ha).mono (Nat.add_le_add (operation_mono hn) hn)
      (detWidth_mono hn le_rfl)
    rw [determinant,Nat.succ_mul]
    split
    · have zero : Budget 1 (detWidth N L) (read 0).trace :=
        ⟨le_rfl,by simpa [AllocationWork.read] using width_le (Small.zero (detWidth N L))⟩
      exact (ht.append zero).mono (by omega) le_rfl
    · have hd : ∀ i j, Small L (deleted A i j) := fun _ _ => ha _ _
      have h := combine_budget ha hn (ih hd (Nat.le_of_succ_le hn))
      exact (ht.append h).mono (by omega) le_rfl

theorem determinant_budget {A : QMat n} (ha : ∀ i j, Small L (A i j)) :
    Budget (detOps n) (detWidth n L) (determinant A).trace :=
  determinant_budget_aux ha le_rfl

theorem determinant_bits {A : QMat n} (ha : ∀ i j, Small L (A i j)) :
    bitWork (determinant A).trace ≤ detOps n * unitCost (detWidth n L) :=
  (determinant_budget ha).bits

theorem cofactor_budget {A : QMat n} (ha : ∀ i j, Small L (A i j)) (i j : Fin n) :
    Budget (detOps n) (detWidth n L) (cofactor A i j).trace :=
  determinant_budget (replaced_small ha i j)

end Minlp.StageBounds.Work
