module

public import Minlp.BoxRational
public import Mathlib.LinearAlgebra.Matrix.PosDef
public import Mathlib.Algebra.Order.Star.Real

@[expose] public section

/-!
# Rational pivot certificates for positive semidefiniteness

See `report/theory/two-hub-indicator-submodularity/details.tex`. A witness
gives a pivot list no longer than the dimension. The checker subtracts a rational
rank-one form for each positive pivot and tests the final residual for
zero. The inverse of zero is zero in Lean, so a zero pivot leaves the
residual unchanged. This handles singular matrices without a special rank
assumption.
-/

namespace Minlp.BoxRational

structure PSDWitness (I : Type*) where
  order : List I

namespace PSDWitness

open Finset Matrix

variable {I : Type*}

/-- For a symmetric PSD matrix this Schur step clears the pivot row and column. -/
def step (Q : I → I → ℚ) (k : I) (i j : I) : ℚ :=
  Q i j - (Q k k)⁻¹ * Q k i * Q k j

variable [Fintype I]

def check (Q : I → I → ℚ) : List I → Bool
  | [] => decide (∀ i j, Q i j = 0)
  | k :: ks => decide (0 ≤ Q k k) && check (step Q k) ks

def Valid (Q : I → I → ℚ) (w : PSDWitness I) : Prop :=
  w.order.length ≤ Fintype.card I ∧ check Q w.order = true

instance (Q : I → I → ℚ) (w : PSDWitness I) : Decidable (Valid Q w) := by
  unfold Valid
  infer_instance

variable (Q : I → I → ℚ)

private theorem step_cost (x : I → ℝ) (k : I) :
    cost (step Q k) 0 x = cost Q 0 x - (Q k k : ℝ)⁻¹ * (grad Q 0 x k)^2 := by
  simp only [cost, grad, step, Pi.zero_apply, Rat.cast_zero, Rat.cast_sub, Rat.cast_mul,
    Rat.cast_inv, mul_zero, sub_zero, sq, sub_mul, sum_sub_distrib, mul_sub]
  congr 1
  simp only [mul_sum, sum_mul]
  refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
  ring

private theorem cost_nonneg : PSD Q ↔ ∀ x, 0 ≤ cost Q 0 x := by
  simp only [PSD, cost, Pi.zero_apply, Rat.cast_zero, mul_zero, sub_zero]

/-- Each step removes a nonnegative multiple of a square. -/
theorem sound (ks : List I) (h : check Q ks = true) : PSD Q := by
  induction ks generalizing Q with
  | nil =>
    simp only [check, decide_eq_true_eq] at h
    intro x
    simp [h]
  | cons k ks ih =>
    simp only [check, Bool.and_eq_true, decide_eq_true_eq] at h
    refine (cost_nonneg Q).mpr fun x => ?_
    have a := (cost_nonneg _).mp (ih _ h.2) x
    rw [step_cost] at a
    exact le_trans (mul_nonneg (inv_nonneg.mpr (Rat.cast_nonneg.mpr h.1)) (sq_nonneg _))
      (sub_nonneg.mp a)

private theorem matrix_psd (symm : ∀ i j, Q i j = Q j i) (h : PSD Q) :
    (Matrix.of fun i j => (Q i j : ℝ)).PosSemidef := by
  apply Matrix.PosSemidef.of_dotProduct_mulVec_nonneg
  · ext i j
    simp [symm j i]
  · intro x
    simpa [dotProduct, mulVec] using h x

private theorem clear (symm : ∀ i j, Q i j = Q j i) (h : PSD Q) (k j : I) :
    step Q k k j = 0 := by
  classical
  unfold step
  by_cases hz : Q k k = 0
  · let M := Matrix.of fun i j => (Q i j : ℝ)
    have hz' : M *ᵥ Pi.single k 1 = 0 := by
      apply (matrix_psd Q symm h).dotProduct_mulVec_zero_iff.mp
      rw [mulVec_single_one]
      simp [dotProduct, Pi.single_apply, ite_mul, hz]
    rw [mulVec_single_one] at hz'
    have hj : (Q j k : ℝ) = 0 := congrFun hz' j
    simp [hz, symm k j, Rat.cast_eq_zero.mp hj]
  · rw [inv_mul_cancel₀ hz, one_mul, sub_self]

private theorem step_psd (symm : ∀ i j, Q i j = Q j i) (h : PSD Q) (k : I) :
    PSD (step Q k) := by
  classical
  refine (cost_nonneg _).mpr fun x => ?_
  rw [step_cost]
  by_cases hz : (Q k k : ℝ) = 0
  · simpa [hz] using (cost_nonneg _).mp h x
  let t := -(Q k k : ℝ)⁻¹ * grad Q 0 x k
  have ht := (cost_nonneg _).mp h (x + Pi.single k t)
  rw [expand Q 0 symm] at ht
  simp only [Pi.single_apply, ite_mul, mul_ite, mul_zero, zero_mul, sum_ite_eq',
    mem_univ, ite_true] at ht
  refine ht.trans_eq ?_
  unfold t
  field_simp
  ring

private theorem complete (ks : List I) (symm : ∀ i j, Q i j = Q j i)
    (h : PSD Q) (support : ∀ i ∉ ks, ∀ j, Q i j = 0) : check Q ks = true := by
  induction ks generalizing Q with
  | nil =>
    simp only [check, decide_eq_true_eq]
    exact fun i => support i (List.not_mem_nil)
  | cons k ks ih =>
    simp only [check, Bool.and_eq_true, decide_eq_true_eq]
    refine ⟨Rat.cast_nonneg.mp ((matrix_psd Q symm h).diag_nonneg (i := k)), ?_⟩
    apply ih _ _ (step_psd Q symm h k)
    · intro i hi j
      by_cases he : i = k
      · subst i
        exact clear Q symm h k j
      · have hz := support i (by simp [he, hi])
        simp [step, symm k i, hz]
    · intro i j
      rw [step, step, symm i j]
      ring

/-- Any enumeration suffices. The checker needs no real arithmetic. -/
theorem check_iff (symm : ∀ i j, Q i j = Q j i) (ks : List I) (all : ∀ i, i ∈ ks) :
    check Q ks = true ↔ PSD Q :=
  ⟨sound Q ks, fun h => complete Q ks symm h fun i hi => (hi (all i)).elim⟩

theorem iff (symm : ∀ i j, Q i j = Q j i) :
    PSD Q ↔ ∃ w : PSDWitness I, Valid Q w := by
  constructor
  · intro h
    refine ⟨⟨Finset.univ.toList⟩, ?_, ?_⟩
    · simp
    · exact (check_iff Q symm _ (by simp)).mpr h
  · rintro ⟨w,hw⟩
    exact sound Q w.order hw.2

end PSDWitness
end Minlp.BoxRational
