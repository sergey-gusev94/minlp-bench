module

public import Minlp.HubCertificateData
public import Minlp.BoxRationalExistence

@[expose] public section

/-!
# Exact two-hub branch values from box certificates

Both the optimizer and its indicator vector are explicit. A Boolean
indicator can be true even when the corresponding continuous coordinate
is zero. The box test covers zero-width and singular problems.
-/

namespace Minlp.TwoHub.Data

open Sum Finset
open Set (Icc)
variable {ι : Type*} [Fintype ι] (D : Data ι) (δ : Bool × Bool)

/-- Actual upper bounds after fixing all the indicators. -/
def limit (a : ι → Bool) : (Bool ⊕ ι) → ℚ
  | inl false => if δ.1 then D.u (inl false) else 0
  | inl true => if δ.2 then D.u (inl true) else 0
  | inr i => if a i then D.u (inr i) else 0

omit [Fintype ι] in
theorem limit_nonneg (a : ι → Bool) : 0 ≤ D.limit δ a := by
  rintro (h | i)
  · cases h <;> simp only [Pi.zero_apply,limit] <;> split
    all_goals first | exact D.nonneg _ | exact le_rfl
  simp only [Pi.zero_apply,limit]
  split
  · exact D.nonneg _
  exact le_rfl

def charge (a : ι → Bool) : ℚ :=
  (if δ.1 then D.c (inl false) else 0) + (if δ.2 then D.c (inl true) else 0) +
    ∑ i, if a i then D.c (inr i) else 0

def total (a : ι → Bool) (x : (Bool ⊕ ι) → ℚ) : ℚ :=
  D.charge δ a + BoxRational.value D.Q D.b x

noncomputable section
open scoped Classical

def fee (A : Set ι) : ℝ := D.charge δ (fun i => decide (i ∈ A))

theorem fee_active (a : ι → Bool) : D.fee δ {i | a i} = (D.charge δ a : ℝ) := by
  simp [fee]

theorem modular (A B : Set ι) :
    D.fee δ (A ∩ B) + D.fee δ (A ∪ B) = D.fee δ A + D.fee δ B := by
  unfold fee charge
  rw [← Rat.cast_add, ← Rat.cast_add, Rat.cast_inj, add_add_add_comm]
  conv_rhs => rw [add_add_add_comm]
  congr 1
  rw [← sum_add_distrib, ← sum_add_distrib]
  refine sum_congr rfl fun i _ => ?_
  by_cases hi : i ∈ A <;> by_cases hj : i ∈ B <;> simp [hi,hj]

def branch (A : Set ι) : ℝ := (D.problem.activate δ).branch (D.fee δ) A

theorem branch_submodular (sub : D.problem.Submodular) (A B : Set ι) :
    D.branch δ (A ∩ B) + D.branch δ (A ∪ B) ≤ D.branch δ A + D.branch δ B :=
  D.problem.four_branches D.width sub D.fee D.modular δ A B

def join (x : Vec ι) (h k : ℝ) : (Bool ⊕ ι) → ℝ
  | inl false => h
  | inl true => k
  | inr i => x i

theorem feasible_iff (a : ι → Bool) (x : Vec ι) (h k : ℝ) :
    join x h k ∈ Icc 0 (fun i => (D.limit δ a i : ℝ)) ↔
      (D.problem.activate δ).Admits {i | a i} x ∧
      h ∈ Icc 0 (D.problem.activate δ).hub.u ∧ k ∈ Icc 0 (D.problem.activate δ).hub.v := by
  have hu : (D.problem.activate δ).hub.u = (D.limit δ a (inl false) : ℝ) := by
    simp [Problem.activate, problem, limit, apply_ite Rat.cast]
  have hv : (D.problem.activate δ).hub.v = (D.limit δ a (inl true) : ℝ) := by
    simp [Problem.activate, problem, limit, apply_ite Rat.cast]
  rw [hu,hv]
  constructor
  · rintro ⟨l,u⟩
    refine ⟨⟨⟨fun i => l (inr i),fun i => ?_⟩,?_⟩,⟨l (inl false),u (inl false)⟩,
      l (inl true),u (inl true)⟩
    · have b := u (inr i)
      change x i ≤ (D.u (inr i) : ℝ)
      cases hi : a i
      · exact le_trans (by simpa [limit,hi,join] using b : x i ≤ 0) (D.width i)
      simpa [limit,hi,join] using b
    intro i hi
    have hn : a i ≠ true := hi
    exact le_antisymm (by simpa [limit,hn,join] using u (inr i)) (l (inr i))
  rintro ⟨⟨⟨l,u⟩,z⟩,⟨lh,uh⟩,lk,uk⟩
  constructor
  · rintro (b | i)
    · cases b
      · exact lh
      exact lk
    exact l i
  rintro (b | i)
  · cases b
    · exact uh
    exact uk
  cases hi : a i
  · simp [join,limit,hi,z i (by simp [hi])]
  simpa [join,limit,hi] using (show x i ≤ (D.u (inr i) : ℝ) from u i)

theorem quadratic (x : Vec ι) (h k : ℝ) :
    (∑ i, join x h k i * ∑ j, (D.Q i j : ℝ) * join x h k j) =
    D.problem.R x x + D.problem.hub.obj (D.problem.P x) (D.problem.Q x) h k := by
  have first (i : ι) := D.symm (inr i) (inl false)
  have second (i : ι) := D.symm (inr i) (inl true)
  simp only [Fintype.sum_sum_type, Fintype.sum_bool, join, first, second,
    D.symm (inl true) (inl false), problem, Hub.obj, block_eq, lin, LinearMap.coe_mk,
    AddHom.coe_mk, mul_add, sum_add_distrib, neg_mul, sum_neg_distrib]
  simp only [← mul_assoc, ← sum_mul, mul_comm (x _) (Rat.cast _)]
  ring

theorem convex (psd : BoxRational.PSD D.Q) :
    ConvexOn ℝ Set.univ (D.problem.activate δ).marginal := by
  apply Problem.convex
  intro x h k
  exact (D.quadratic x h k) ▸ psd (join x h k)

theorem cost_eq (x : Vec ι) (h k : ℝ) :
    BoxRational.cost D.Q D.b (join x h k) =
    let m := D.problem.activate δ
    m.reduced x + m.hub.obj (m.d + m.P x) (m.e + m.Q x) h k := by
  simp only [BoxRational.cost, mul_sub, sum_sub_distrib, quadratic]
  simp only [Fintype.sum_sum_type, Fintype.sum_bool, join, Problem.reduced,
    Problem.activate, problem, Hub.obj, lin, LinearMap.coe_mk, AddHom.coe_mk]
  have l : (∑ i, x i * (2 * (D.b (inr i) : ℝ))) = 2 * ∑ i, (D.b (inr i) : ℝ) * x i := by
    rw [mul_sum]
    exact sum_congr rfl fun _ _ => by ring
  rw [l]
  ring

theorem branch_le (a : ι → Bool) (y : (Bool ⊕ ι) → ℝ)
    (hy : y ∈ Icc 0 (fun i => (D.limit δ a i : ℝ))) :
    D.branch δ {i | a i} ≤ (D.charge δ a : ℝ) + BoxRational.cost D.Q D.b y := by
  let m := D.problem.activate δ
  obtain ⟨_,_,e,low⟩ := m.attained D.width (D.fee δ) {i | a i}
  let x : Vec ι := fun i => y (inr i)
  have eq : y = join x (y (inl false)) (y (inl true)) := by
    ext i
    cases i with
    | inl b => cases b <;> rfl
    | inr => rfl
  rw [eq] at hy
  obtain ⟨hx,hh,hk⟩ := (D.feasible_iff δ a _ _ _).mp hy
  unfold branch
  rw [e,fee_active,eq,cost_eq]
  refine add_le_add_right ((low x hx).trans ?_) _
  exact add_le_add_right ((m.hub.optimum _ _).least _ hh _ hk) _

/-- The checked box objective, with its charges, is exactly the set value. -/
theorem certified (psd : BoxRational.PSD D.Q) {a : ι → Bool} {y : (Bool ⊕ ι) → ℚ}
    (c : BoxRational.Certificate D.Q D.b (D.limit δ a) y) :
    D.branch δ {i | a i} = (D.total δ a y : ℝ) := by
  rw [total,Rat.cast_add]
  apply le_antisymm
  · rw [← BoxRational.cost_cast]
    exact D.branch_le δ a _ c.feasible_cast
  let m := D.problem.activate δ
  obtain ⟨x,hx,e,_⟩ := m.attained D.width (D.fee δ) {i | a i}
  have opt := m.hub.optimum (m.d + m.P x) (m.e + m.Q x)
  have fe := (D.feasible_iff δ a x _ _).mpr ⟨hx,opt.hx,opt.hy⟩
  have low := c.sound D.symm psd fe
  rw [cost_eq] at low
  unfold branch
  rw [e,fee_active]
  exact add_le_add_right low _

theorem branch_rational (psd : BoxRational.PSD D.Q) (A : Set ι) :
    ∃ q : ℚ, D.branch δ A = q := by
  let a : ι → Bool := fun i => decide (i ∈ A)
  obtain ⟨y,c⟩ := BoxRational.exists_certificate D.Q D.b _ D.symm (D.limit_nonneg δ a)
  have h := D.certified δ psd c
  rw [show {i | a i} = A by ext; simp [a]] at h
  exact ⟨_,h⟩

end
end Minlp.TwoHub.Data
