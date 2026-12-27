module

public import Minlp.FiniteFarkas
public import Mathlib.Analysis.Normed.Module.FiniteDimension

@[expose] public section

/-!
# Rational certificates for convex quadratic box problems

Each fixed activation pattern from
`report/theory/two-hub-indicator-submodularity/method.tex` gives a box.
A rational witness is checked by bounds and coordinate signs alone.
The signs are vacuous at zero-width coordinates. The proof allows any
symmetric positive semidefinite matrix, including a singular one.
-/

namespace Minlp.BoxRational

open Finset Set

variable {I : Type*} [Fintype I] (Q : I → I → ℚ) (b u : I → ℚ)

/-- Positive semidefiniteness of the original homogeneous quadratic. -/
def PSD : Prop := ∀ y : I → ℝ, 0 ≤ ∑ i, y i * ∑ j, (Q i j : ℝ) * y j

noncomputable def cost (y : I → ℝ) : ℝ :=
  ∑ i, y i * ((∑ j, (Q i j : ℝ) * y j) - 2 * (b i : ℝ))

def value (x : I → ℚ) : ℚ :=
  ∑ i, x i * ((∑ j, Q i j * x j) - 2 * b i)

/-- Half the gradient. -/
def slope (x : I → ℚ) (i : I) : ℚ := (∑ j, Q i j * x j) - b i

structure Certificate (x : I → ℚ) : Prop where
  feasible : x ∈ Icc 0 u
  lower : ∀ i, x i < u i → 0 ≤ slope Q b x i
  upper : ∀ i, 0 < x i → slope Q b x i ≤ 0

theorem cost_cast (x : I → ℚ) :
    cost Q b (fun i => (x i : ℝ)) = (value Q b x : ℝ) := by
  simp [cost, value]

/-- Checking the signs and bounds involves only rational comparisons. -/
instance decidableCertificate (x : I → ℚ) : Decidable (Certificate Q b u x) :=
  decidable_of_iff ((∀ i, 0 ≤ x i) ∧ (∀ i, x i ≤ u i) ∧
    (∀ i, x i < u i → 0 ≤ slope Q b x i) ∧ (∀ i, 0 < x i → slope Q b x i ≤ 0))
    ⟨fun h => ⟨⟨h.1,h.2.1⟩,h.2.2.1,h.2.2.2⟩,
     fun h => ⟨h.feasible.1,h.feasible.2,h.lower,h.upper⟩⟩

noncomputable def grad (x : I → ℝ) (i : I) : ℝ := (∑ j, (Q i j : ℝ) * x j) - b i

theorem grad_cast (x : I → ℚ) (i : I) :
    grad Q b (fun j => (x j : ℝ)) i = (slope Q b x i : ℝ) := by
  simp [grad, slope]

private theorem swap (symm : ∀ i j, Q i j = Q j i) (x d : I → ℝ) :
    (∑ i, x i * ∑ j, (Q i j : ℝ) * d j) = ∑ i, d i * ∑ j, (Q i j : ℝ) * x j := by
  simp only [mul_sum]
  rw [sum_comm]
  refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
  rw [symm j i]
  ring

theorem expand (symm : ∀ i j, Q i j = Q j i) (x d : I → ℝ) :
    cost Q b (x + d) = cost Q b x + 2 * (∑ i, d i * grad Q b x i) +
      ∑ i, d i * ∑ j, (Q i j : ℝ) * d j := by
  have eq := swap Q symm x d
  rw [← sub_eq_zero] at eq
  rw [← add_zero (_ + _ + _), ← eq]
  unfold cost grad
  simp only [mul_sum, ← sum_sub_distrib, ← sum_add_distrib]
  refine sum_congr rfl fun i _ => ?_
  simp only [Pi.add_apply, mul_add, sum_add_distrib, sum_sub_distrib, ← mul_sum]
  ring

variable {Q b u} {x : I → ℚ}

theorem Certificate.feasible_cast (h : Certificate Q b u x) :
    (fun i => (x i : ℝ)) ∈ Icc 0 (fun i => (u i : ℝ)) := by
  constructor
  · intro i
    exact Rat.cast_nonneg.mpr (h.feasible.1 i)
  · intro i
    exact Rat.cast_le.mpr (h.feasible.2 i)

/-- Each signed first-order contribution and the quadratic remainder
are nonnegative. In particular no nonsingularity assumption is needed. -/
theorem Certificate.sound (h : Certificate Q b u x) (symm : ∀ i j, Q i j = Q j i)
    (psd : PSD Q) {y : I → ℝ} (hy : y ∈ Icc 0 (fun i => (u i : ℝ))) :
    (value Q b x : ℝ) ≤ cost Q b y := by
  let z := fun i => (x i : ℝ)
  have terms : 0 ≤ ∑ i, (y-z) i * grad Q b z i := by
    refine sum_nonneg fun i _ => ?_
    rw [Pi.sub_apply, show grad Q b z i = _ from grad_cast Q b x i]
    rcases lt_trichotomy (y i) (z i) with a | a | a
    · have hx : (0 : ℝ) < x i := (hy.1 i).trans_lt a
      exact mul_nonneg_of_nonpos_of_nonpos (sub_nonpos.mpr a.le)
        (Rat.cast_nonpos.mpr (h.upper i (Rat.cast_pos.mp hx)))
    · rw [a, sub_self, zero_mul]
    · have hx : (x i : ℝ) < u i := a.trans_le (hy.2 i)
      exact mul_nonneg (sub_nonneg.mpr a.le) (Rat.cast_nonneg.mpr (h.lower i (Rat.cast_lt.mp hx)))
  have eq := expand Q b symm z (y-z)
  rw [add_sub_cancel, show cost Q b z = _ from cost_cast Q b x] at eq
  rw [eq]
  exact le_add_of_le_of_nonneg (le_add_of_nonneg_right (mul_nonneg zero_le_two terms)) (psd _)

end Minlp.BoxRational
