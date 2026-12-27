module

public import Minlp.LinkingOracle

@[expose] public section

/-!
# Common factor with linking rows

The rational model of `report/theory/common-factor-linking-oracle`. The
original boxes bound each residual before substitution. At any scalar,
including zero, introducing bounded slacks preserves the entire set of
attainable objective values. The original feasible set is compact for
both choices of the scalar domain.
-/

noncomputable section
namespace Minlp.LinkingOracle
open Set Polynomial

/-- J indexes the leaves and I indexes the linking inequalities. -/
structure Model (I J : Type*) where
  a : ℚ
  b : ℚ
  l : J → ℚ
  u : J → ℚ
  p : J → ℚ
  q : J → ℚ
  A : I → J → ℚ
  B : I → J → ℚ
  c : I → ℚ
  d : I → ℚ
  α : ℚ
  β : J → ℚ
  γ : J → ℚ
  ordered : ∀ j, p j ≤ q j

namespace Model
variable {I J : Type*} (m : Model I J)

def allowed (integer : Bool) (x : ℝ) := integer = true → ∃ k : ℤ, (k : ℝ) = x

def leaf (x : ℝ) (y w : J → ℝ) : Prop :=
  ∀ j, y j ∈ Icc (m.l j : ℝ) (m.u j) ∧
    w j ∈ Icc (m.p j : ℝ) (m.q j) ∧ w j = x * y j

variable [Fintype J]

def lhs (y w : J → ℝ) (i : I) : ℝ :=
  ∑ j, ((m.A i j : ℝ) * y j + m.B i j * w j)

def rhs (x : ℝ) (i : I) : ℝ := m.c i + m.d i * x

def obj (x : ℝ) (y w : J → ℝ) : ℝ :=
  m.α * x + ∑ j, ((m.β j : ℝ) * y j + m.γ j * w j)

def fiber (x v : ℝ) : Prop :=
  ∃ y w, m.leaf x y w ∧ (∀ i, m.lhs y w i ≤ m.rhs x i) ∧ m.obj x y w = v

def attained (integer : Bool) : Set (ℝ × ℝ) :=
  {t | t.1 ∈ Icc (m.a : ℝ) m.b ∧ allowed integer t.1 ∧ m.fiber t.1 t.2}

def original (integer : Bool) : Set (ℝ × (J → ℝ) × (J → ℝ)) :=
  {t | t.1 ∈ Icc (m.a : ℝ) m.b ∧ allowed integer t.1 ∧ m.leaf t.1 t.2.1 t.2.2 ∧
    ∀ i, m.lhs t.2.1 t.2.2 i ≤ m.rhs t.1 i}

theorem compact_original (integer : Bool) : IsCompact (m.original integer) := by
  have hi : IsClosed {t : ℝ × (J → ℝ) × (J → ℝ) | allowed integer t.1} := by
    cases integer
    · simp [allowed]
    · simp only [allowed, forall_true_left]
      exact Real.isClosed_range_intCast.preimage continuous_fst
  apply (isCompact_Icc (a := (m.a : ℝ)) (b := m.b)).prod
    ((isCompact_Icc (a := fun j => (m.l j : ℝ)) (b := fun j => (m.u j : ℝ))).prod
      (isCompact_Icc (a := fun j => (m.p j : ℝ)) (b := fun j => (m.q j : ℝ))))
    |>.of_isClosed_subset
  · simp only [original, leaf, ofPred_and, ofPred_forall]
    refine (isClosed_Icc.preimage continuous_fst).inter (hi.inter
      ((isClosed_iInter fun j => ?_).inter (isClosed_iInter fun i => ?_)))
    · exact (isClosed_Icc.preimage (by fun_prop)).inter
        ((isClosed_Icc.preimage (by fun_prop)).inter (isClosed_eq (by fun_prop) (by fun_prop)))
    · exact isClosed_le (by unfold lhs; fun_prop) (by unfold rhs; fun_prop)
  · intro t ht
    exact ⟨ht.1, ⟨fun j => (ht.2.2.1 j).1.1, fun j => (ht.2.2.1 j).1.2⟩,
      fun j => (ht.2.2.1 j).2.1.1, fun j => (ht.2.2.1 j).2.1.2⟩

theorem compact (integer : Bool) : IsCompact (m.attained integer) := by
  let f := fun t : ℝ × (J → ℝ) × (J → ℝ) => (t.1, m.obj t.1 t.2.1 t.2.2)
  have he : m.attained integer = f '' m.original integer := by
    ext t
    constructor
    · rintro ⟨hx,hi,y,w,hl,hr,he⟩
      exact ⟨(t.1,y,w), ⟨hx,hi,hl,hr⟩, Prod.ext rfl he⟩
    · rintro ⟨⟨x,y,w⟩,⟨hx,hi,hl,hr⟩,rfl⟩
      exact ⟨hx,hi,y,w,hl,hr,rfl⟩
  rw [he]
  exact (m.compact_original integer).image (by unfold f obj; fun_prop)

/-- One unit beyond the triangle inequality bound, computed on the input boxes. -/
def cap (i : I) : ℚ :=
  |m.c i| + |m.d i| * max |m.a| |m.b| +
    (∑ j, (|m.A i j| * max |m.l j| |m.u j| + |m.B i j| * max |m.p j| |m.q j|)) + 1

theorem residual_bound {x : ℝ} (hx : x ∈ Icc (m.a : ℝ) m.b) {y w : J → ℝ}
    (hl : m.leaf x y w) (i : I) : |m.rhs x i - m.lhs y w i| < (m.cap i : ℝ) := by
  simp only [cap, Rat.cast_add, Rat.cast_one, Rat.cast_sum, Rat.cast_mul,
    Rat.cast_max, Rat.cast_abs]
  refine lt_of_le_of_lt ((abs_sub _ _).trans (add_le_add ?_ ?_)) (lt_add_one _)
  · refine (abs_add_le _ _).trans (add_le_add le_rfl ?_)
    rw [abs_mul]
    exact mul_le_mul_of_nonneg_left (abs_le_max_abs_abs hx.1 hx.2) (abs_nonneg _)
  · refine (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum fun j _ => ?_)
    refine (abs_add_le _ _).trans ?_
    rw [abs_mul, abs_mul]
    exact add_le_add
      (mul_le_mul_of_nonneg_left (abs_le_max_abs_abs (hl j).1.1 (hl j).1.2) (abs_nonneg _))
      (mul_le_mul_of_nonneg_left (abs_le_max_abs_abs (hl j).2.1.1 (hl j).2.1.2) (abs_nonneg _))

theorem cap_pos (i : I) : 0 < (m.cap i : ℝ) := by
  have h : 0 < m.cap i := by
    unfold cap
    positivity
  exact_mod_cast h

/-- Use rational parameters for all the affine polynomials. -/
def affine (r s : ℚ) : ℝ[X] := C (r : ℝ) + C (s : ℝ) * X

@[simp] theorem eval_affine (r s : ℚ) (x : ℝ) :
    (affine r s).eval x = r + (s : ℝ)*x := by simp [affine]

theorem degree_affine (r s : ℚ) : (affine r s).natDegree ≤ 1 :=
  (natDegree_add_le _ _).trans (max_le (by simp) ((natDegree_C_mul_le _ _).trans natDegree_X_le))

def lower (x : ℝ) (j : J) : ℝ :=
  if x = 0 then m.l j else max (m.l j) (min ((m.p j : ℝ)/x) ((m.q j : ℝ)/x))

def upper (x : ℝ) (j : J) : ℝ :=
  if x = 0 then m.u j else min (m.u j) (max ((m.p j : ℝ)/x) ((m.q j : ℝ)/x))

def lo (x : ℝ) : J ⊕ I → ℝ := Sum.elim (m.lower x) (fun _ => 0)
def hi (x : ℝ) : J ⊕ I → ℝ := Sum.elim (m.upper x) (fun i => (m.cap i : ℝ))

def h (i : I) := affine (m.c i) (m.d i)
def cost : J ⊕ I → ℝ[X] := Sum.elim (fun j => affine (m.β j) (m.γ j)) (fun _ => 0)
def offset := affine 0 m.α

/-- At zero the product boxes must allow zero. -/
def zeroOK (x : ℝ) := x = 0 → ∀ j, (0 : ℝ) ∈ Icc (m.p j : ℝ) (m.q j)

omit [Fintype J] in
theorem leaves {x : ℝ} {y : J → ℝ} :
    m.leaf x y (fun j => x * y j) ↔
      m.zeroOK x ∧ ∀ j, y j ∈ Icc (m.lower x j) (m.upper x j) := by
  have hp (j : J) : (m.p j : ℝ) ≤ m.q j := by exact_mod_cast m.ordered j
  simp only [leaf, and_true, leaf_bounds (hp _), zeroOK, lower, upper]
  by_cases hx : x = 0
  · simp [hx, forall_and, and_comm]
  simp [hx]

variable [Fintype I] [DecidableEq I]

def M (i : I) : J ⊕ I → ℝ[X] :=
  Sum.elim (fun j => affine (m.A i j) (m.B i j)) (fun k => if i = k then 1 else 0)

omit [Fintype J] in
theorem rank (x : ℝ) (d : I → ℝ)
    (hz : ∀ j, ∑ i, d i * (m.M i j).eval x = 0) : d = 0 := by
  ext k
  simpa [M, apply_ite, mul_ite] using hz (.inr k)

theorem row_value (x : ℝ) (z : J ⊕ I → ℝ) (i : I) :
    ∑ j, (m.M i j).eval x * z j =
      m.lhs (fun j => z (.inl j)) (fun j => x * z (.inl j)) i + z (.inr i) := by
  simp only [Fintype.sum_sum_type, M, Sum.elim_inl, Sum.elim_inr, eval_affine, lhs]
  congr 1
  · exact Finset.sum_congr rfl fun j _ => by ring
  · simp [apply_ite, ite_mul]

omit [DecidableEq I] in
theorem obj_value (x : ℝ) (z : J ⊕ I → ℝ) :
    m.offset.eval x + ∑ j, (m.cost j).eval x * z j =
      m.obj x (fun j => z (.inl j)) (fun j => x * z (.inl j)) := by
  simp [Fintype.sum_sum_type, cost, offset, obj]
  exact Finset.sum_congr rfl fun j _ => by ring

def LP (x v : ℝ) : Prop :=
  ∃ z : J ⊕ I → ℝ, (∀ i, ∑ j, (m.M i j).eval x * z j = (m.h i).eval x) ∧
    (∀ j, z j ∈ Icc (m.lo x j) (m.hi x j)) ∧
    m.offset.eval x + ∑ j, (m.cost j).eval x * z j = v

/-- Both directions of the reduction, valid at endpoints and degeneracies. -/
theorem conditional {x : ℝ} (hx : x ∈ Icc (m.a : ℝ) m.b) (v : ℝ) :
    m.fiber x v ↔ m.zeroOK x ∧ m.LP x v := by
  constructor
  · rintro ⟨y,w,hl,hr,hv⟩
    have ew : w = fun j => x * y j := funext fun j => (hl j).2.2
    subst w
    obtain ⟨hz,hb⟩ := m.leaves.mp hl
    let z := Sum.elim y (fun i => m.rhs x i - m.lhs y (fun j => x * y j) i)
    refine ⟨hz,z,fun i => ?_,?_,?_⟩
    · rw [row_value, h, eval_affine]
      exact add_sub_cancel _ _
    · rintro (j|i)
      · exact hb j
      · exact ⟨sub_nonneg.mpr (hr i),
          (le_abs_self _).trans (m.residual_bound hx hl i).le⟩
    · rw [obj_value]
      exact hv
  · rintro ⟨hz,z,hr,hb,hv⟩
    refine ⟨fun j => z (.inl j), fun j => x * z (.inl j), m.leaves.mpr
      ⟨hz,fun j => hb (.inl j)⟩, fun i => ?_, (m.obj_value x z).symm.trans hv⟩
    have eq := hr i
    rw [row_value, h, eval_affine] at eq
    exact (le_add_of_nonneg_right (show 0 ≤ z (.inr i) from (hb (.inr i)).1)).trans_eq eq

end Model
end Minlp.LinkingOracle
