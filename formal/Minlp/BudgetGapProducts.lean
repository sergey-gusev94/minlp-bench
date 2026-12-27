module

public import Minlp.BudgetGapWitness

@[expose] public section

/-!
# Products of all valid affine inequalities

For a symmetric moment matrix annihilating the budget, the products of
the box bounds already imply the products of every valid affine pair.
The argument applies a valid inequality first to scaled coordinate
rows and their complements, then to the vector obtained by multiplying
the matrix by that inequality. Zero scaling is handled separately.
-/

noncomputable section
namespace Minlp.BudgetGap
open Matrix

/-- Homogeneous box and balance constraints. -/
def Scaled (w : Form) :=
  (∀ i, 0 ≤ w i ∧ w i ≤ w none) ∧ budget ⬝ᵥ w = 0

theorem valid_scaled {w a : Form} (hw : Scaled w) (ha : valid a) : 0 ≤ a ⬝ᵥ w := by
  rcases (hw.1 none).1.eq_or_lt with e|h
  · have he : w = 0 := funext fun i =>
      ((hw.1 i).2.trans e.ge).antisymm (hw.1 i).1
    rw [he,dotProduct_zero]
  let z : Point := fun i => w (some i) / w none
  have eq : w = w none • hom z := by
    ext i
    rcases i with _|i
    · simp [hom]
    · exact (mul_div_cancel₀ (w (some i)) h.ne').symm
  have hf : feasible z := by
    refine ⟨fun i => ⟨div_nonneg (hw.1 _).1 h.le,(div_le_one h).mpr (hw.1 _).2⟩,?_⟩
    have hb := hw.2
    conv_lhs at hb => rhs; rw [eq]
    rw [dotProduct_smul,smul_eq_mul,budget_value] at hb
    exact sub_eq_zero.mp ((mul_eq_zero.mp hb).resolve_left h.ne')
  rw [eq,dotProduct_smul,smul_eq_mul]
  exact mul_nonneg h.le (ha z hf)

/-- Each coordinate row and its complement satisfy the homogeneous
box constraints precisely when the corresponding literal products
are nonnegative. -/
def LiteralProducts (R : Moments) :=
  ∀ i j, (0 ≤ R i j ∧ R i j ≤ R i none) ∧
    0 ≤ R none j - R i j ∧ R none j - R i j ≤ R none none - R i none

theorem products_of_literals {R : Moments} (sym : R.IsSymm) (lit : LiteralProducts R)
    (ker : R *ᵥ budget = 0) (a b : Form) (ha : valid a) (hb : valid b) :
    0 ≤ a ⬝ᵥ R *ᵥ b := by
  have hrow (i : H) : budget ⬝ᵥ R i = 0 := by
    rw [dotProduct_comm]
    exact congrFun ker i
  apply valid_scaled _ ha
  constructor
  · intro i
    have hi : Scaled (R i) := ⟨fun j => (lit i j).1,hrow i⟩
    have hc : Scaled (R none - R i) :=
      ⟨fun j => (lit i j).2,by rw [dotProduct_sub,hrow,hrow,sub_self]⟩
    have h := valid_scaled hc hb
    rw [dotProduct_sub,dotProduct_comm b (R none),dotProduct_comm b (R i)] at h
    exact ⟨show 0 ≤ R i ⬝ᵥ b by rw [dotProduct_comm]; exact valid_scaled hi hb,sub_nonneg.mp h⟩
  · rw [sym.dotProduct_mulVec_comm,ker,dotProduct_zero]

theorem witness_literals : LiteralProducts witness := by
  intro i j
  rcases i with (_|_|_|i) <;> rcases j with (_|_|_|j) <;>
    norm_num [entry,mean,coeff,deviation]
  split <;> norm_num

theorem all_products (a b : Form) (ha : valid a) (hb : valid b) :
    0 ≤ a ⬝ᵥ witness *ᵥ b :=
  products_of_literals witness_psd.isHermitian.isSymm witness_literals budget_kernel a b ha hb

end Minlp.BudgetGap
