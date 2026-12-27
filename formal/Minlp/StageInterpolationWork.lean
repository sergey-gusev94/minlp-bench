module

public import Minlp.StageDeterminantWork

@[expose] public section

/-!
# Bit bounds for interpolation of determinant and adjugate entries

Evaluate each determinant or cofactor at the integers 0 through n and
recover its coefficients by solving the Vandermonde system. The computed
answers agree with the Lagrange polynomials in ProvenAllRootStageBounds.
For an upper bound one may recompute the evaluations and solve for each
requested coefficient. The bounds charge that recomputation.
-/

noncomputable section
namespace Minlp.StageBounds.Work
open Matrix Polynomial Finset RationalElimination BorderedZ
open AllocationWork (Budget Sized read add mul)

variable {m n L H k : ℕ}

/-- A common bound on the operation count and all widths, including
the width of the answer. The per-operation charge is cubic in this bound. -/
abbrev Cost (L : ℕ) (r : Run ℚ) := Sized 0 L r

theorem atCost {r : Run ℚ} (h : Cost L r) : Small L r.result ∧ Budget L L r.trace := by
  simpa only [zero_add,one_mul] using And.intro h.small h.paid

theorem input {q : ℚ} (h : Small L q) : Cost (L+1) (read q) := by
  have hh := h.mono (Nat.le_succ L)
  refine ⟨by simpa using hh,?_⟩
  simpa only [zero_add,one_mul] using
    (show Budget (L+1) (L+1) (read q).trace from
      ⟨Nat.succ_pos _,by simpa [AllocationWork.read] using width_le hh⟩)

theorem constant {q : ℚ} (h : Small 0 q) : Cost 1 (read q) := Sized.input h

theorem cost_prepend {s : List ℕ} {r : Run ℚ} {N : ℕ}
    (hs : Budget m L s) (hr : Budget n H r.trace) (hv : Small H r.result)
    (count : m+n ≤ N) (left : L ≤ N) (right : H ≤ N) :
    Cost N (r.prepend s) := by
  refine ⟨by simpa [Run.prepend] using hv.mono right,?_⟩
  simpa only [zero_add,one_mul,Run.prepend] using
    ((hs.mono le_rfl left).append (hr.mono le_rfl right)).mono count le_rfl

/-- An entry may itself be a computed expression. -/
abbrev Grid (n : ℕ) := Fin n → Fin n → Run ℚ

def values (A : Grid n) : QMat n := Matrix.of fun i j => (A i j).result

def gather (A : Grid n) := visits fun i => visits fun j => (A i j).trace

theorem gather_budget {A : Grid n} (h : ∀ i j, Cost L (A i j)) :
    Budget (n*(n*L)) L (gather A) := by
  simpa only [Fintype.card_fin,gather] using
    Budget.copies _ fun i => Budget.copies _ fun j => (atCost (h i j)).2

theorem values_small {A : Grid n} (h : ∀ i j, Cost L (A i j)) :
    ∀ i j, Small L (values A i j) := fun i j => (atCost (h i j)).1

/-- The solve computes the entire vector. Select one coordinate. -/
def solveAt (A : Grid n) (u : Fin n → Run ℚ) (i : Fin n) : Run ℚ :=
  let t := solveRun (values A) (fun j => (u j).result)
  ⟨t.result i,(gather A ++ visits fun j => (u j).trace) ++ t.trace⟩

def solveScale (n L : ℕ) := n*(n*L)+n*L+operationBound n+L+detWidth n L

theorem solve_cost {A : Grid n} {u : Fin n → Run ℚ}
    (ha : ∀ i j, Cost L (A i j)) (hu : ∀ j, Cost L (u j)) (i : Fin n) :
    Cost (solveScale n L) (solveAt A u i) := by
  have au := values_small ha
  have bu : ∀ j, Small L (u j).result := fun j => (atCost (hu j)).1
  have rhs := Budget.copies _ fun j => (atCost (hu j)).2
  have paid := ofTrace (solve_trace au bu)
  have hv := solve_small au bu i
  rw [Fintype.card_fin] at rhs paid hv
  let r : Run ℚ := ⟨solve (values A) (fun j => (u j).result) i,
    (solveRun (values A) (fun j => (u j).result)).trace⟩
  apply cost_prepend (r := r) ((gather_budget ha).append rhs) paid
  · exact hv.mono (by omega)
  · unfold solveScale; omega
  · unfold solveScale; omega
  · unfold solveScale detWidth; omega

theorem solve_result (A : Grid n) (u : Fin n → Run ℚ) (i : Fin n) :
    (solveAt A u i).result = solve (values A) (fun j => (u j).result) i := rfl

abbrev Position (n : ℕ) := Option (Fin n × Fin n)

def minorAt (A : Grid n) (p : Position n) : Run ℚ :=
  (match p with
   | none => determinant (values A)
   | some (i,j) => cofactor (values A) i j).prepend (gather A)

def minorScale (n L : ℕ) := n*(n*L)+detOps n+L+detWidth n L

theorem minor_cost {A : Grid n} (ha : ∀ i j, Cost L (A i j)) (p : Position n) :
    Cost (minorScale n L) (minorAt A p) := by
  have hv := values_small ha
  have hd : detBits n L ≤ detWidth n L :=
    (det_le_solve le_rfl).trans (by unfold detWidth; omega)
  have step (r : Run ℚ) (h : Budget (detOps n) (detWidth n L) r.trace)
      (v : Small (detBits n L) r.result) : Cost (minorScale n L) (r.prepend (gather A)) :=
    cost_prepend (gather_budget ha) h (v.mono hd)
      (by unfold minorScale; omega) (by unfold minorScale; omega) (by unfold minorScale; omega)
  match p with
  | none => exact step _ (determinant_budget hv) (det_small hv)
  | some (i,j) => exact step _ (cofactor_budget hv i j) (cofactor_small hv i j)

/-- Repeated multiplication. Only exponents bounded by the stage count
or number of intervals occur in these formulas. -/
def power (x : Run ℚ) : ℕ → Run ℚ
  | 0 => read 1
  | k+1 => mul (power x k) x

@[simp] theorem power_result (x : Run ℚ) (k : ℕ) : (power x k).result = x.result^k := by
  induction k with
  | zero => simp [power]
  | succ k ih => simp [power,ih,pow_succ]

theorem power_cost {x : Run ℚ} (h : Cost L x) (hk : k ≤ m) :
    Cost (m*(L+1)+1) (power x k) := by
  suffices Cost (k*(L+1)+1) (power x k) from
    this.mono (Nat.add_le_add_right (Nat.mul_le_mul_right _ hk) _)
  clear hk
  induction k with
  | zero =>
    rw [Nat.zero_mul]
    exact constant (Small.one _)
  | succ k ih =>
    rw [power,Nat.succ_mul]
    exact (ih.times h).mono (by omega)

theorem small_node (i : Fin (n+1)) : Small n (i.val : ℚ) := by
  apply width_iff.mp
  apply Nat.clog_le_of_le_pow
  have h := (Nat.le_of_lt_succ i.isLt).trans n.lt_two_pow_self.le
  have h1 : 1 ≤ 2^n := one_le_pow₀ (by decide)
  simpa using max_le h h1

def nodes (n : ℕ) : Grid (n+1) :=
  fun i j => power (read (i.val : ℚ)) j.val

theorem nodes_cost (i j : Fin (n+1)) : Cost (n*(n+2)+1) (nodes n i j) :=
  power_cost (input (small_node i)) (Nat.le_of_lt_succ j.isLt)

theorem nodes_values (n : ℕ) :
    values (nodes n) = vandermonde (fun i : Fin (n+1) => (i.val : ℚ)) := by
  ext i j
  simp [values,nodes,vandermonde_apply]

theorem nodes_injective (n : ℕ) : Function.Injective (values (nodes n)).mulVec := by
  rw [mulVec_injective_iff_isUnit,isUnit_iff_isUnit_det,isUnit_iff_ne_zero,nodes_values,
    det_vandermonde_ne_zero_iff]
  intro i j hij
  exact Fin.ext (Nat.cast_injective (R := ℚ) hij)

def interpolate (f : ℚ → Run ℚ) (i : Fin (n+1)) :=
  solveAt (nodes n) (fun j => f j.val) i

theorem samples_solution (f : ℚ → ℚ) :
    values (nodes n) *ᵥ (fun k => (samples n f).coeff k.val) = fun j => f j.val := by
  have hd : (samples n f).natDegree < n+1 := by
    by_cases hz : samples n f = 0
    · simp [hz]
    rw [natDegree_lt_iff_degree_lt hz]
    simpa only [card_range,samples] using Lagrange.degree_interpolate_lt (s := range (n+1))
      (fun j : ℕ => f j) (Nat.cast_injective (R := ℚ)).injOn
  ext i
  have he : (samples n f).eval (i.val : ℚ) = f i.val :=
    Lagrange.eval_interpolate_at_node (fun j : ℕ => f j)
      (Nat.cast_injective (R := ℚ)).injOn (mem_range.mpr i.isLt)
  rw [eval_eq_sum_range' hd,← Fin.sum_univ_eq_sum_range] at he
  rw [nodes_values,mulVec,dotProduct]
  simpa only [vandermonde_apply,mul_comm] using he

theorem interpolate_result (f : ℚ → Run ℚ) (i : Fin (n+1)) :
    (interpolate f i).result = (samples n (fun q => (f q).result)).coeff i.val := by
  let v := fun q => (f q).result
  have he := samples_solution (n := n) v
  have hu := solve_consistent (values (nodes n)) _ ⟨_,he⟩
  exact congrFun (nodes_injective n (hu.trans he.symm)) i

def interpolationScale (n L : ℕ) := solveScale (n+1) (n*(n+2)+1+L)

theorem interpolate_cost {f : ℚ → Run ℚ} (h : ∀ j : Fin (n+1), Cost L (f j.val))
    (i : Fin (n+1)) : Cost (interpolationScale n L) (interpolate f i) :=
  solve_cost (fun j k => (nodes_cost j k).mono (Nat.le_add_right ..))
    (fun j => (h j).mono (Nat.le_add_left ..)) i


def pencilAt (A : Grid n) (q : ℚ) : Grid n :=
  fun i j => add (read ((1 : QMat n) i j)) (mul (read q) (A i j))

theorem pencil_values (A : Grid n) (q : ℚ) :
    values (pencilAt A q) = 1 + q • values A := by
  ext i j
  rfl

theorem pencil_cost {A : Grid n} (ha : ∀ i j, Cost L (A i j)) (k : Fin (n+1)) (i j : Fin n) :
    Cost (n+L+4) (pencilAt A k.val i j) := by
  have h1 : Small 0 ((1 : QMat n) i j) := by
    rw [Matrix.one_apply]
    split
    · exact Small.one _
    · exact Small.zero _
  exact ((constant h1).plus ((input (small_node k)).times (ha i j))).mono (by omega)

/-- Position none refers to the determinant. Position (i,j) refers to
entry (i,j) of the adjugate. -/
def coefficient (A : Grid n) (p : Position n) (k : Fin (n+1)) :=
  interpolate (fun q => minorAt (pencilAt A q) p) k

theorem determinant_coefficient (A : Grid n) (k : Fin (n+1)) :
    (coefficient A none k).result = (detSamples (values A)).coeff k.val := by
  simp only [coefficient,interpolate_result,minorAt,Run.prepend,determinant_result,
    pencil_values,detSamples]

theorem cofactor_coefficient (A : Grid n) (i j : Fin n) (k : Fin (n+1)) :
    (coefficient A (some (i,j)) k).result = (adjSamples (values A) i j).coeff k.val := by
  simp only [coefficient,interpolate_result,minorAt,Run.prepend,cofactor_result,
    pencil_values,adjSamples]

def coefficientScale (n L : ℕ) := interpolationScale n (minorScale n (n+L+4))

theorem coefficient_cost {A : Grid n} (ha : ∀ i j, Cost L (A i j))
    (p : Position n) (k : Fin (n+1)) :
    Cost (coefficientScale n L) (coefficient A p k) :=
  interpolate_cost (fun v => minor_cost (pencil_cost ha v) p) k

/-- Trace for all coefficients of the determinant and all cofactors. -/
def coefficients (A : Grid n) :=
  visits fun p => visits fun k => (coefficient A p k).trace

theorem coefficients_bits {A : Grid n} (ha : ∀ i j, Cost L (A i j)) :
    bitWork (coefficients A) ≤
      (n*n+1)*((n+1)*coefficientScale n L) * unitCost (coefficientScale n L) := by
  have h := Budget.copies _ fun p => Budget.copies _ fun k =>
    (atCost (coefficient_cost ha p k)).2
  simpa only [Fintype.card_option,Fintype.card_prod,Fintype.card_fin,coefficients,Position]
    using h.bits

end Minlp.StageBounds.Work
