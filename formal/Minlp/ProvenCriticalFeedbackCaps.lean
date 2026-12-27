module

public import Minlp.CriticalFeedback
public import Mathlib.Algebra.Field.Subfield.Basic
public import Mathlib.Analysis.Normed.Algebra.Spectrum
public import Mathlib.Analysis.SpecialFunctions.Pow.Asymptotics
public import Mathlib.LinearAlgebra.Eigenspace.Matrix
public import Mathlib.LinearAlgebra.Matrix.BaseChange

@[expose] public section

/-!
# Exact coefficients and sharp exponents in critical feedback

Before taking roots, the bounds use only the input field. For a
homogeneous nonlinearity, allocating the allowances in proportion to
the rows evaluated at the right Perron vector exhibits the exponent
of the bound in any dimension.
-/

noncomputable section
namespace Minlp.CriticalFeedback
open Matrix Finset Filter
open scoped Topology

variable {ι κ : Type*} [Fintype ι] [Fintype κ]

/-- Each term with positive coefficient has degree d. Coefficients equal
to zero may fill unused positions in the array. -/
def Rows.Homogeneous (Q : Rows ι κ) (d : ℕ) : Prop :=
  ∀ i k, 0 < Q.coeff i k → (∑ j, Q.exp i k j) = d

variable {Q : Rows ι κ} {d : ℕ}

/-- Scale all coordinates simultaneously in homogeneous polynomial rows. -/
theorem Rows.Homogeneous.scale (h : Q.Homogeneous d) (s : ℝ) (x : ι → ℝ) :
    Q.eval (s • x) = (s ^ d) • Q.part d x := by
  funext i
  simp only [Rows.eval, Rows.part, Pi.smul_apply, smul_eq_mul, sum_filter, mul_sum]
  refine sum_congr rfl fun k _ => ?_
  rcases (Q.nonneg i k).eq_or_lt with hz | hp
  · simp [← hz]
  · rw [ite_eq_left (h i k hp), ← h i k hp, ← prod_pow_eq_pow_sum, mul_left_comm]
    simp only [mul_pow, prod_mul_distrib]

namespace System
variable (S : System ι)

/-- At any specified total allowance E, the normalized Perron direction
attains the root term exactly for homogeneous rows. -/
theorem perron_witness (hd : d ≠ 0) (hq : Q.Active d) (hh : Q.Homogeneous d)
    {E : ℝ} (he : 0 ≤ E) :
    let η := (E / S.gamma Q d) • Q.part d S.v
    let R := (E / S.gamma Q d) ^ ((d : ℝ)⁻¹)
    0 ≤ η ∧ S.w ⬝ᵥ η = E ∧ S.Feasible Q η (R • S.v) ∧ S.w ⬝ᵥ (R • S.v) = R := by
  intro η R
  have hg := S.gamma_pos Q hq
  have hn := div_nonneg he hg.le
  have hx : 0 ≤ R • S.v := smul_nonneg (Real.rpow_nonneg hn _) (fun i => (S.vpos i).le)
  have hr : R ^ d = E / S.gamma Q d := Real.rpow_inv_natCast_pow hn hd
  have heq : Q.eval (R • S.v) = η := by rw [hh.scale, hr]
  refine ⟨heq ▸ Q.eval_nonneg hx, ?_, ⟨hx, ?_⟩, ?_⟩
  · rw [dotProduct_smul, smul_eq_mul]
    exact div_mul_cancel₀ _ hg.ne'
  · rw [mulVec_smul, S.right, heq, add_sub_cancel_right]
  · rw [dotProduct_smul, S.norm, smul_eq_mul, mul_one]

/-- No larger residual exponent can control even the Perron component
uniformly near zero. The witnesses have nonnegative row allowances. -/
theorem sharp_exponent (hd : d ≠ 0) (hq : Q.Active d) (hh : Q.Homogeneous d)
    {p : ℝ} (hp : (d : ℝ)⁻¹ < p) (M : ℝ) :
    ∀ᶠ E : ℝ in 𝓝[>] 0, ∃ η z, 0 ≤ η ∧ S.w ⬝ᵥ η = E ∧ S.Feasible Q η z ∧
      M * E ^ p < S.w ⬝ᵥ z := by
  let r := (d : ℝ)⁻¹
  have hg := S.gamma_pos Q hq
  have ht := (tendsto_rpow_neg_nhdsGT_zero (show r - p < 0 from sub_neg.mpr hp)).atTop_div_const
    (Real.rpow_pos_of_pos hg r)
  filter_upwards [ht.eventually (eventually_gt_atTop M), self_mem_nhdsWithin] with E hm he
  have he' : 0 < E := he
  obtain ⟨hn, hE, hf, hz⟩ := S.perron_witness hd hq hh he'.le
  refine ⟨_, _, hn, hE, hf, ?_⟩
  rw [hz, Real.div_rpow he'.le hg.le, ← lt_div_iff₀ (Real.rpow_pos_of_pos he' p)]
  rw [Real.rpow_sub he'] at hm
  exact hm.trans_eq (by ring)

variable [DecidableEq ι] [Nonempty ι]

/-- Over any subfield of the reals, in particular the rationals, all
coefficients for the constant cap and the spread for the affine cap
remain in that field. The inverse is of the original adjusted matrix. -/
theorem constants_mem (L : Subfield ℝ) (hJ : ∀ i j, S.J i j ∈ L)
    (hv : ∀ i, S.v i ∈ L) (hw : ∀ i, S.w i ∈ L)
    {η : ι → ℝ} (hη : ∀ i, η i ∈ L) (hc : ∀ i k, Q.coeff i k ∈ L) (d : ℕ) :
    (∀ i j, S.K i j ∈ L) ∧ S.w ⬝ᵥ η ∈ L ∧ S.gamma Q d ∈ L ∧
      (∀ i, (S.K *ᵥ η) i ∈ L ∧ S.low i ∈ L ∧ S.high i ∈ L) ∧ S.tau η ∈ L ∧ S.spread ∈ L := by
  have hK : ∀ i j, S.K i j ∈ L := by
    refine mem_subfield_of_mul_eq_one_of_mem_subfield_right (Equiv.refl ι) L
      (S.adjusted.mul_nonsing_inv (S.adjusted.isUnit_iff_isUnit_det.mp S.adjusted_unit)) ?_
    intro i j
    have hI : (1 : Matrix ι ι ℝ) i j ∈ L := by rw [one_apply]; split <;> simp
    exact L.add_mem (L.sub_mem hI (hJ i j)) (L.mul_mem (hv i) (hw j))
  have hE : S.w ⬝ᵥ η ∈ L := L.sum_mem fun i _ => L.mul_mem (hw i) (hη i)
  have hr (i : ι) : (S.K *ᵥ η) i ∈ L ∧ S.low i ∈ L ∧ S.high i ∈ L := by
    obtain ⟨j, _, hj⟩ := exists_mem_eq_inf' (univ_nonempty (α := ι)) (fun k => S.K i k / S.w k)
    obtain ⟨k, _, hk⟩ := exists_mem_eq_sup' (univ_nonempty (α := ι)) (fun j => S.K i j / S.w j)
    unfold low high
    rw [hj, hk]
    exact ⟨L.sum_mem fun j _ => L.mul_mem (hK i j) (hη j), L.div_mem (hK i j) (hw j),
      L.div_mem (hK i k) (hw k)⟩
  refine ⟨hK, hE, ?_, hr, ?_, ?_⟩
  · exact L.sum_mem fun i _ => L.mul_mem (hw i) (L.sum_mem fun k _ =>
      L.mul_mem (hc i k) (L.prod_mem fun j _ => L.pow_mem (hv j) _))
  · obtain ⟨i, _, hi⟩ := exists_mem_eq_sup' univ_nonempty (S.radius η)
    obtain ⟨h₁, h₂, h₃⟩ := hr i
    rw [tau, hi, radius]
    apply L.div_mem _ (hv i)
    rcases max_choice ((S.K *ᵥ η) i - (S.w ⬝ᵥ η) * S.low i)
      ((S.w ⬝ᵥ η) * S.high i - (S.K *ᵥ η) i) with h | h <;> rw [h]
    · exact L.sub_mem h₁ (L.mul_mem hE h₂)
    · exact L.sub_mem (L.mul_mem hE h₃) h₁
  · obtain ⟨i, _, hi⟩ := exists_mem_eq_sup' univ_nonempty
      (fun i => (S.high i - S.low i) / S.v i)
    rw [spread, hi]
    exact L.div_mem (L.sub_mem (hr i).2.2 (hr i).2.1) (hv i)

/-- The supplied positive fixed vectors certify criticality. Apply the
left vector to the coordinatewise triangle inequality for each complex
eigenvector, then use the right vector to attain radius one. -/
theorem critical : spectralRadius ℂ (S.J.map Complex.ofRealHom) = 1 := by
  let T := S.J.map Complex.ofRealHom
  rw [spectralRadius_eq_of_unital]
  apply le_antisymm
  · refine iSup₂_le fun μ hμ => ?_
    rw [← Matrix.spectrum_toLin'] at hμ
    obtain ⟨x, hx⟩ := (Module.End.HasEigenvalue.of_mem_spectrum hμ).exists_hasEigenvector
    let y := fun i => ‖x i‖
    have hxy : ‖μ‖ • y ≤ S.J *ᵥ y := by
      intro i
      change ‖μ‖ * ‖x i‖ ≤ _
      rw [← norm_mul]
      change ‖(μ • x) i‖ ≤ _
      rw [← hx.apply_eq_smul, Matrix.toLin'_apply]
      refine (norm_sum_le _ _).trans (sum_le_sum fun j _ => ?_)
      rw [norm_mul]
      change ‖(S.J i j : ℂ)‖ * ‖x j‖ ≤ _
      rw [Complex.norm_real, Real.norm_of_nonneg (S.irreducible.nonneg i j)]
    have h := dotProduct_le_dotProduct_of_nonneg_left hxy
      (show 0 ≤ S.w from fun i => (S.wpos i).le)
    rw [dotProduct_smul, smul_eq_mul, dotProduct_mulVec, S.left] at h
    obtain ⟨i, hi⟩ := Function.ne_iff.mp hx.2
    have hw : 0 < S.w ⬝ᵥ y := sum_pos'
      (fun j _ => mul_nonneg (S.wpos j).le (norm_nonneg _))
      ⟨i, mem_univ _, mul_pos (S.wpos i) (norm_pos_iff.mpr hi)⟩
    rw [← ENNReal.coe_one, ENNReal.coe_le_coe, ← NNReal.coe_le_coe, NNReal.coe_one, coe_nnnorm]
    exact (mul_le_mul_iff_left₀ hw).mp (by rwa [one_mul])
  · have hμ : (1 : ℂ) ∈ spectrum ℂ T := by
      rw [← Matrix.spectrum_toLin', ← Module.End.hasEigenvalue_iff_mem_spectrum]
      apply Module.End.hasEigenvalue_of_hasEigenvector (x := Complex.ofRealHom ∘ S.v)
      refine ⟨Module.End.mem_eigenspace_iff.mpr ?_, ?_⟩
      · rw [one_smul, Matrix.toLin'_apply]
        funext i
        rw [show T = S.J.map Complex.ofRealHom from rfl, ← RingHom.map_mulVec, S.right]
        rfl
      · intro h
        let i := Classical.arbitrary ι
        exact (S.vpos i).ne' (Complex.ofReal_eq_zero.mp (congrFun h i))
    exact le_iSup₂_of_le 1 hμ (by simp)

end System
end Minlp.CriticalFeedback
