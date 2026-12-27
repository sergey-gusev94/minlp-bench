module

public import Minlp.ScaleBasisDefs
public import Mathlib.LinearAlgebra.Matrix.PosDef
public import Mathlib.Analysis.Normed.Module.FiniteDimension
public import Mathlib.Tactic.FieldSimp

@[expose] public section

/-!
# Uniform positivity of the rescaled Gram forms

On the unit sphere the limiting quadratic form is strictly positive.
Compactness gives uniform positivity for every sufficiently close array.
Undoing the diagonal rescaling gives positivity on squares throughout
the original subspace, even when some members vanish along the ultrafilter.
-/

noncomputable section
namespace Minlp.Scale
open Filter Topology Matrix Finset

variable {I : Type} [Fintype I]

private def quad (A : I → I → ℝ) (c : I → ℝ) :=
  ∑ i, c i * ∑ j, A i j * c j

private theorem quad_pos (A : Matrix I I ℝ) (ha : A.PosDef) :
    ∀ᶠ B : I → I → ℝ in 𝓝 (fun i j => A i j), ∀ c ≠ 0, 0 < quad B c := by
  have uniform : ∀ᶠ B : I → I → ℝ in 𝓝 (fun i j => A i j),
      ∀ c ∈ Metric.sphere (0 : I → ℝ) 1, 0 < quad B c := by
    apply (isCompact_sphere _ _).eventually_forall_of_forall_eventually
    intro c hc
    have hpos := ha.dotProduct_mulVec_pos (Metric.ne_of_mem_sphere hc one_ne_zero)
    rw [star_trivial] at hpos
    have cont : Continuous fun x : (I → I → ℝ) × (I → ℝ) => quad x.1 x.2 := by
      unfold quad
      fun_prop
    exact cont.continuousAt.eventually (lt_mem_nhds hpos)
  filter_upwards [uniform] with B hB c hc
  have hn : ‖c‖ ≠ 0 := norm_ne_zero_iff.mpr hc
  have he := hB (‖c‖⁻¹ • c) (by
    rw [mem_sphere_zero_iff_norm, norm_smul, norm_inv, norm_norm, inv_mul_cancel₀ hn])
  change 0 < (‖c‖⁻¹ • c) ⬝ᵥ (of B *ᵥ (‖c‖⁻¹ • c)) at he
  rw [mulVec_smul, smul_dotProduct, dotProduct_smul, smul_eq_mul, smul_eq_mul] at he
  have hp : 0 ≤ ‖c‖⁻¹ := inv_nonneg.mpr (norm_nonneg c)
  exact pos_of_mul_pos_right (pos_of_mul_pos_right he hp) hp

/-- Entrywise convergence to a positive definite matrix suffices. The
basis may represent the space only up to eventual equality. -/
theorem Adapted.eventually_nonneg {V : Submodule ℝ Seq} (b : Adapted V I)
    (F : ℕ → Seq →ₗ[ℝ] ℝ) (kill : ∀ n f, f =ᶠ[U] 0 → F n f = 0)
    (A : Matrix I I ℝ) (ha : A.PosDef)
    (lim : ∀ i j, Tendsto (fun n => F n (b.v i * b.v j) / (b.v i * b.v j) n)
      U (𝓝 (A i j))) :
    ∀ᶠ n in U, ∀ f ∈ V, 0 ≤ F n (f * f) := by
  let B := fun n i j => F n (b.v i * b.v j) / (b.v i * b.v j) n
  have hB : Tendsto B U (𝓝 fun i j => A i j) :=
    tendsto_pi_nhds.mpr fun i => tendsto_pi_nhds.mpr (lim i)
  have nonzero : ∀ᶠ n in U, ∀ i, b.v i n ≠ 0 := eventually_all.mpr b.nz
  filter_upwards [hB.eventually (quad_pos A ha), nonzero] with n hpos hn f hf
  let c := b.coeff f
  let g := ∑ i, c i • b.v i
  have fg : f =ᶠ[U] g := b.repr f hf
  have he := kill n (f * f - g * g) (by
    filter_upwards [fg] with k hk
    simp [hk])
  rw [map_sub, sub_eq_zero] at he
  rw [he]
  let w := fun i => c i * b.v i n
  have eq : F n (g * g) = quad (B n) w := by
    simp only [quad, g, sum_mul, mul_sum, smul_mul_assoc, mul_smul_comm, map_sum, map_smul,
      smul_eq_mul, w, B, Pi.mul_apply]
    refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
    field_simp [hn i, hn j]
    rw [mul_comm (b.v j) (b.v i)]
  rw [eq]
  by_cases hw : w = 0
  · simp [hw,quad]
  · exact (hpos w hw).le

end Minlp.Scale
