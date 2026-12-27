module

public import Minlp.BudgetGapMoments

@[expose] public section

/-!
# A rational moment matrix at zero cost

Only the last seven coordinates have positive variance. Their covariance
is a positive multiple of the Laplacian of the complete graph. The
budget residual and the two affine forms in the squares are in the kernel
of the full moment matrix.
-/

noncomputable section
namespace Minlp.BudgetGap

open Finset Matrix

def mean := coeff 1 (1/2) (3/8) (25/56)

def deviation : H → H → ℝ
  | some (some (some i)),some (some (some j)) => 2/49*((if i=j then 7 else 0)-1)
  | _,_ => 0

def cov : Moments := Matrix.of deviation
def witness : Moments := vecMulVec mean mean + cov

theorem entry (i j : H) : witness i j = mean i * mean j + deviation i j := rfl

theorem first_moment (i : H) : witness i none = mean i := by
  rcases i with (_|_|_|i) <;> simp [entry,mean,coeff,deviation]

theorem diagonal (i : Fin 7) : witness (some (leaf i)) (some (leaf i)) = 199/448 := by
  norm_num [entry,mean,coeff,deviation,leaf]

theorem off_diagonal {i j : Fin 7} (h : i ≠ j) :
    witness (some (leaf i)) (some (leaf j)) = 71/448 := by
  norm_num [entry,mean,coeff,deviation,leaf,h]

theorem rational_entries (i j : H) : ∃ a : ℚ, (a : ℝ) = witness i j := by
  let r : H → ℚ
    | none => 1
    | some none => 1/2
    | some (some none) => 3/8
    | some (some (some _)) => 25/56
  let c : H → H → ℚ
    | some (some (some a)),some (some (some b)) => 2/49*((if a=b then 7 else 0)-1)
    | _,_ => 0
  refine ⟨r i*r j+c i j,?_⟩
  rcases i with (_|_|_|i) <;> rcases j with (_|_|_|j) <;>
    simp [entry,c,r,mean,coeff,deviation]
  split <;> norm_num

private theorem cov_rows (x : Form) (i : Fin 7) :
    (cov *ᵥ x) (some (leaf i)) =
      2/49*(7*x (some (leaf i)) - ∑ j, x (some (leaf j))) := by
  simp [cov,Matrix.mulVec,dotProduct,Fintype.sum_option,deviation,leaf,
    mul_assoc,sub_mul,ite_mul,sum_sub_distrib,← mul_sum]

private theorem cov_zeros (x : Form) :
    (cov *ᵥ x) none = 0 ∧ (cov *ᵥ x) (some center) = 0 ∧
      (cov *ᵥ x) (some special) = 0 := by
  simp [cov,Matrix.mulVec,dotProduct,deviation,center,special]

theorem covariance (x : Form) :
    x ⬝ᵥ cov *ᵥ x = 2/49*(7*(∑ i, x (some (leaf i))^2) - (∑ i, x (some (leaf i)))^2) := by
  obtain ⟨h₀,h₁,h₂⟩ := cov_zeros x
  simp only [dotProduct,Fintype.sum_option]
  unfold center at h₁
  unfold special at h₂
  simp only [h₀,h₁,h₂,mul_zero,zero_add]
  change (∑ i, x (some (leaf i)) * (cov *ᵥ x) (some (leaf i))) = _
  rw [sq,sum_mul,mul_sum,← sum_sub_distrib,mul_sum]
  exact sum_congr rfl fun i _ => by rw [cov_rows]; ring

theorem cov_psd : cov.PosSemidef := by
  have h : cov.IsHermitian := by
    ext i j
    rw [conjTranspose_apply,star_trivial]
    rcases i with (_|_|_|i) <;> rcases j with (_|_|_|j) <;>
      simp [cov,deviation,eq_comm]
  apply PosSemidef.of_dotProduct_mulVec_nonneg h
  intro x
  rw [star_trivial,covariance]
  apply mul_nonneg (by norm_num)
  apply sub_nonneg.mpr
  simpa using sq_sum_le_card_mul_sum_sq (s := univ) (f := fun i => x (some (leaf i)))

theorem witness_psd : witness.PosSemidef := by
  apply PosSemidef.add _ cov_psd
  simpa only [star_trivial] using posSemidef_vecMulVec_self_star mean

private theorem cov_kills (a b c d : ℝ) : cov *ᵥ coeff a b c d = 0 := by
  obtain ⟨h₀,h₁,h₂⟩ := cov_zeros (coeff a b c d)
  ext i
  rcases i with (_|_|_|i)
  · exact h₀
  · exact h₁
  · exact h₂
  · change (cov *ᵥ coeff a b c d) (some (leaf i)) = 0
    rw [cov_rows]
    simp [leaf,coeff]

private theorem witness_kills (a b c d : ℝ)
    (h : a + b/2 + c*(3/8) + d*(25/8) = 0) : witness *ᵥ coeff a b c d = 0 := by
  have he : coeff a b c d ⬝ᵥ mean = 0 := by
    rw [coeff_eval]
    norm_num [mean,center,special,coeff,leaf]
    linarith only [h]
  rw [witness,add_mulVec,cov_kills,vecMulVec_mulVec,dotProduct_comm,he]
  simp

theorem budget_kernel : witness *ᵥ budget = 0 := witness_kills _ _ _ _ (by norm_num)

theorem equality (a : Form) : a ⬝ᵥ witness *ᵥ budget = 0 := by
  rw [budget_kernel,dotProduct_zero]

theorem square_zero : gMoment witness = 0 := by
  simp only [gMoment,diagonal]
  norm_num [entry,mean,center,special,coeff,deviation]

theorem value_zero : value witness = 0 := by
  have h₁ : witness *ᵥ firstSquare = 0 := witness_kills _ _ _ _ (by norm_num)
  have h₂ : witness *ᵥ secondSquare = 0 := witness_kills _ _ _ _ (by norm_num)
  simp [value,square_zero,h₁,h₂]

end Minlp.BudgetGap
