module

public import Minlp.ChordalShor
public import Mathlib.Analysis.CStarAlgebra.Matrix

@[expose] public section

/-!
# Reading a Hermitian matrix at another precision

The maximum row mass controls the Euclidean operator norm of the exact
matrix difference. The diagonal certificate transfers directly, even with
a different allowance at each bus. The other certificate data still need
to be checked on the second reading.
-/

noncomputable section
namespace Minlp.ChordalShor.Error
open Matrix Finset
open scoped Classical ComplexOrder Matrix.Norms.L2Operator

variable {I : Type*} [Fintype I] {R H : Mat I} {η : ℝ}

private theorem column_bound (hr : R.IsHermitian) (bound : ∀ i, rowMass R i ≤ η)
    (j : I) : ∑ i, mass (R i j) ≤ η := by
  refine le_trans (b := rowMass R j) ?_ (bound j)
  unfold rowMass
  apply le_of_eq
  refine sum_congr rfl fun i _ => ?_
  rw [← hr.apply i j]
  simp [mass]

private theorem image_square (bound : ∀ i, rowMass R i ≤ η)
    (x : I → ℂ) (i : I) :
    ‖(R *ᵥ x) i‖^2 ≤ η * ∑ j, mass (R i j) * ‖x j‖^2 := by
  have t (j : I) : 0 ≤ mass (R i j) * ‖x j‖^2 :=
    mul_nonneg (mass_nonneg _) (sq_nonneg _)
  have upper : ‖(R *ᵥ x) i‖ ≤ ∑ j, mass (R i j) * ‖x j‖ := by
    change ‖∑ j, R i j * x j‖ ≤ _
    refine (norm_sum_le _ _).trans (sum_le_sum fun j _ => ?_)
    rw [norm_mul]
    exact mul_le_mul_of_nonneg_right (Complex.norm_le_abs_re_add_abs_im _) (norm_nonneg _)
  refine (pow_le_pow_left₀ (norm_nonneg _) upper 2).trans ?_
  refine le_trans ?_ (mul_le_mul_of_nonneg_right (bound i) (sum_nonneg fun j _ => t j))
  unfold rowMass
  exact sum_sq_le_sum_mul_sum_of_sq_le_mul _ (fun j _ => mass_nonneg _)
    (fun j _ => t j) fun j _ => by apply le_of_eq; ring

/-- The spectral norm needs just one maximum since the two matrix
orientations have equal row masses. -/
theorem operator_bound (hr : R.IsHermitian) (positive : 0 ≤ η)
    (bound : ∀ i, rowMass R i ≤ η) : ‖R‖ ≤ η := by
  rw [← l2_opNorm_toEuclideanCLM]
  refine ContinuousLinearMap.opNorm_le_bound _ positive fun x => ?_
  refine (sq_le_sq₀ (norm_nonneg _) (mul_nonneg positive (norm_nonneg _))).mp ?_
  simp only [EuclideanSpace.norm_sq_eq, ofLp_toEuclideanCLM, mul_pow]
  refine (sum_le_sum (fun i _ => image_square bound (WithLp.ofLp x) i)).trans ?_
  rw [← mul_sum, sum_comm, sq η, mul_assoc]
  apply mul_le_mul_of_nonneg_left _ positive
  rw [mul_sum]
  exact sum_le_sum fun j _ => by
    rw [← sum_mul]
    exact mul_le_mul_of_nonneg_right (column_bound hr bound j) (sq_nonneg _)

/-- Both the original diagonal and its loss may be nonuniform. Taking
constant diagonals gives the scalar lower eigenvalue estimate. -/
theorem transfer_diagonal {d loss : I → ℝ}
    (h : (H-diagR d).PosSemidef) (hr : R.IsHermitian)
    (bound : ∀ i, rowMass R i ≤ loss i) :
    (H+R-diagR (d-loss)).PosSemidef := by
  have gap : (diagR (loss-rowMass R)).PosSemidef := by
    apply PosSemidef.diagonal
    intro i
    exact Complex.nonneg_iff.mpr ⟨sub_nonneg.mpr (bound i), by simp⟩
  convert (h.add (residual_psd hr)).add gap using 1
  ext i j
  by_cases e : i = j <;> simp [diagR,e]
  ring

end Minlp.ChordalShor.Error
