module

public import Minlp.TwoHub
public import Minlp.BoxRational
public import Mathlib.Data.Fintype.Sum

@[expose] public section

/-!
# Rational data for the two-hub indicator model

The two hub coordinates are indexed by `Sum.inl false` and `Sum.inl true`.
Every other coordinate is indexed by `Sum.inr i`. The same matrix defines
the box quadratic, both response rows and the retained bilinear form.
-/

noncomputable section
namespace Minlp.TwoHub

open Sum Finset

/-- Structural hypotheses on the rational coefficients. Positive
semidefiniteness enters separately when certifying global optimality. -/
structure Data (ι : Type*) where
  Q : (Bool ⊕ ι) → (Bool ⊕ ι) → ℚ
  b : (Bool ⊕ ι) → ℚ
  u : (Bool ⊕ ι) → ℚ
  c : (Bool ⊕ ι) → ℚ
  symm : ∀ i j, Q i j = Q j i
  nonneg : 0 ≤ u
  ha : 0 < Q (inl false) (inl false)
  hb : 0 < Q (inl false) (inl true)
  hc : 0 < Q (inl true) (inl true)
  det : 0 < Q (inl false) (inl false) * Q (inl true) (inl true) - Q (inl false) (inl true)^2
  cross : ∀ h i, Q (inl h) (inr i) ≤ 0
  off : ∀ i j, i ≠ j → Q (inr i) (inr j) ≤ 0

namespace Data
variable {ι : Type*} [Fintype ι] (D : Data ι)

def lin (a : ι → ℝ) : Vec ι →ₗ[ℝ] ℝ where
  toFun x := ∑ i, a i * x i
  map_add' x y := by simp [mul_add, sum_add_distrib]
  map_smul' c x := by simp [mul_sum, mul_left_comm]

def block : Vec ι →ₗ[ℝ] Vec ι →ₗ[ℝ] ℝ where
  toFun x := lin (fun j => ∑ i, x i * (D.Q (inr i) (inr j) : ℝ))
  map_add' x y := by
    ext z
    simp [lin, add_mul, sum_add_distrib]
  map_smul' c x := by
    ext z
    simp [lin, mul_assoc, ← mul_sum]

theorem block_eq (x y : Vec ι) :
    D.block x y = ∑ i, x i * ∑ j, (D.Q (inr i) (inr j) : ℝ) * y j := by
  simp only [block, lin, LinearMap.coe_mk, AddHom.coe_mk, sum_mul, mul_sum, mul_assoc]
  exact sum_comm

theorem row_nonneg (h : Bool) (x : Vec ι) (hx : 0 ≤ x) :
    0 ≤ lin (fun i => -(D.Q (inl h) (inr i) : ℝ)) x :=
  sum_nonneg fun i _ => mul_nonneg (neg_nonneg.mpr (Rat.cast_nonpos.mpr (D.cross h i))) (hx i)

/-- Embed the rational matrix in the continuous two-hub reduction. -/
def problem : Problem ι where
  hub := {
    a := D.Q (inl false) (inl false)
    b := D.Q (inl false) (inl true)
    c := D.Q (inl true) (inl true)
    u := D.u (inl false)
    v := D.u (inl true)
    ha := Rat.cast_pos.mpr D.ha
    hb := Rat.cast_pos.mpr D.hb
    hc := Rat.cast_pos.mpr D.hc
    det := by exact_mod_cast D.det
    hu := Rat.cast_nonneg.mpr (D.nonneg _)
    hv := Rat.cast_nonneg.mpr (D.nonneg _) }
  cap i := D.u (inr i)
  d := D.b (inl false)
  e := D.b (inl true)
  P := lin (fun i => -(D.Q (inl false) (inr i) : ℝ))
  Q := lin (fun i => -(D.Q (inl true) (inr i) : ℝ))
  posP := D.row_nonneg false
  posQ := D.row_nonneg true
  R := D.block
  sym x y := by
    rw [block_eq,block_eq]
    simp only [mul_sum]
    rw [sum_comm]
    refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
    rw [D.symm (inr j) (inr i)]
    ring
  off x y sep := by
    rw [block_eq]
    simp only [mul_sum]
    refine sum_nonpos fun i _ => sum_nonpos fun j _ => ?_
    by_cases hij : i = j
    · subst j
      rcases sep.apart i with e | e <;> simp [e]
    exact mul_nonpos_of_nonneg_of_nonpos (sep.left i)
      (mul_nonpos_of_nonpos_of_nonneg (Rat.cast_nonpos.mpr (D.off i j hij)) (sep.right j))
  b := lin (fun i => D.b (inr i))

theorem width : 0 ≤ D.problem.cap := fun i => Rat.cast_nonneg.mpr (D.nonneg (inr i))

end Data
end Minlp.TwoHub
