module

public import Minlp.StageBounds
public import Mathlib.LinearAlgebra.Lagrange
public import Mathlib.LinearAlgebra.Matrix.Polynomial

@[expose] public section

/-!
# Rational interpolation for the collocation cutoff box

The cutoff bounds every residual and the total consumption across intervals.
For large decay rates, the scaled readout stays bounded uniformly over roots.
For an interval with m stages, sample the determinant and the adjugate of
I + t A at the integers from 0 to m. The rational interpolants give the
operator bound used by `Mesh.box` at every real rate in the certified interval.
Nonnegative nonconstant determinant coefficients suffice for a lower bound of one.
-/

noncomputable section
open Finset Matrix Polynomial
open scoped Matrix.Norms.Operator

namespace Minlp.StageBounds

variable {m : ℕ}

/-- The complete two-sided observation bound, including observations
other than the two used to cap the rates. -/
theorem cutoff_radius {I : Type*} [Fintype I] {p target weight : I → ℝ} {f ℓ U ε : ℝ}
    (objective : ℓ + ∑ i, weight i * (p i - target i)^2 ≤ f)
    (hw : ∀ i, 0 < weight i) (hf : f ≤ U)
    (i : I) (hε : 0 ≤ ε) (radius : U - ℓ ≤ weight i * ε^2) :
    |p i - target i| ≤ ε := by
  have hs := single_le_sum (s := univ) (f := fun j => weight j * (p j - target j)^2)
    (fun j _ => mul_nonneg (hw j).le (sq_nonneg _)) (mem_univ i)
  exact abs_le_of_sq_le_sq
    (le_of_mul_le_mul_left (by linarith only [objective, hf, hs, radius]) (hw i)) hε

/-- The mesh identity retains the total budget across all intervals. -/
theorem Mesh.total_consumption (M : Mesh) {L : ℝ} (hL : L ≤ M.a M.N) :
    (∑ n ∈ range M.N, (M.stage n).w ⬝ᵥ M.r n) = M.a 0 - M.a M.N ∧
    M.a 0 - M.a M.N ≤ M.a 0 - L := by
  refine ⟨?_, sub_le_sub_left hL _⟩
  rw [← sum_range_sub' M.a M.N]
  refine sum_congr rfl fun n hn => ?_
  rw [(M.rows n (mem_range.mp hn)).stepA]
  exact (sub_sub_cancel _ _).symm

/-- The large-rate decay estimate holds uniformly before imposing a
lower bound on the observed prediction or a determinant floor. -/
theorem Mesh.uniform_readout (M : Mesh) {L d W Γ : ℝ} (hL : L ≤ M.a M.N)
    (hd : 0 < d) (floor : ∀ j < M.N, ∀ i, d ≤ (M.stage j).w i)
    {q : ℕ} (hq : q < M.N) (v : Vec (M.size q))
    (hW : 0 ≤ W) (weights : ∀ j < M.N, rowNorm (M.stage j).w ≤ W)
    (hΓ : 0 ≤ Γ) (inv : ∀ j < M.N, ∃ R : Mat (M.size j),
      R * (M.stage j).A = 1 ∧ ‖R‖ ≤ Γ)
    (large : 2 * Γ ≤ M.β) :
    let G := (M.a 0 - L) / d
    let T := rowNorm v
    M.β * |M.b q + v ⬝ᵥ (M.stage q).u| ≤
      (1 + T * (2 * Γ)) * envelope W (2 * Γ) 1 G q + T * (2 * Γ) * G := by
  intro G T
  have hT : 0 ≤ T := sum_nonneg fun _ _ => abs_nonneg _
  have est : M.Estimate M.β (2 * Γ) 1 G := by
    intro j hj
    obtain ⟨R, hR, hr⟩ := inv j hj
    rw [one_mul]
    exact (M.rows j hj).large_rate M.hβ large (M.derivative_budget hL hj hd (floor j hj)).2
      R hR hr
  have bound := M.propagate hq.le M.hβ hW (by positivity) zero_le_one weights est
  have read := M.readout hq v M.hβ le_rfl hT est
  rw [mul_one] at read
  exact read.trans (add_le_add_left (mul_le_mul_of_nonneg_left bound (by positivity)) _)

abbrev QMat (m : ℕ) := Matrix (Fin m) (Fin m) ℚ

/-- The matrix with the decay rate as a formal variable. -/
def pencil (A : QMat m) := (X : ℚ[X]) • A.map C + (1 : QMat m).map C

private theorem pencil_eval (A : QMat m) {R : Type*} [CommRing R] [Algebra ℚ R] (t : R) :
    (aeval t).mapMatrix (pencil A) = 1 + t • A.map (algebraMap ℚ R) := by
  ext i j
  simp [pencil, Matrix.one_apply, apply_ite, add_comm]
  exact mul_comm _ _

private theorem det_degree (A : QMat m) : (pencil A).det.natDegree ≤ m := by
  simpa only [Fintype.card_fin] using! natDegree_det_X_add_C_le A 1

private theorem adj_degree (A : QMat m) (i j : Fin m) :
    ((pencil A).adjugate i j).natDegree < m := by
  cases m with
  | zero => exact Fin.elim0 i
  | succ m =>
    rw [adjugate_fin_succ_eq_det_submatrix]
    refine Nat.lt_succ_of_le (natDegree_mul_le.trans ?_)
    rw [natDegree_pow, natDegree_neg, natDegree_one, mul_zero, zero_add]
    simpa only [Fintype.card_fin] using!
      natDegree_det_X_add_C_le (A.submatrix j.succAbove i.succAbove)
        ((1 : QMat (m+1)).submatrix j.succAbove i.succAbove)

/-- Interpolate at the m + 1 prescribed rational nodes. -/
def samples (m : ℕ) (f : ℚ → ℚ) :=
  Lagrange.interpolate (range (m+1)) (fun n : ℕ => (n : ℚ)) (fun n => f n)

private theorem recover (p : ℚ[X]) (f : ℚ → ℚ) (degree : p.natDegree ≤ m)
    (values : ∀ t : ℚ, aeval t p = f t) : samples m f = p := by
  symm
  apply Lagrange.eq_interpolate_of_eval_eq _ (Nat.cast_injective (R := ℚ)).injOn
  · rw [card_range]
    exact degree_le_natDegree.trans_lt (by exact_mod_cast Nat.lt_succ_of_le degree)
  · intro n _
    exact values n

/-- The determinant recovered from rational evaluations. -/
def detSamples (A : QMat m) := samples m fun t => (1 + t • A).det

/-- The entries of the adjugate recovered from rational evaluations. -/
def adjSamples (A : QMat m) (i j : Fin m) :=
  samples m fun t => (1 + t • A).adjugate i j

theorem det_samples (A : QMat m) : detSamples A = (pencil A).det := by
  apply recover _ _ (det_degree A)
  intro t
  rw [AlgHom.map_det, pencil_eval]
  rfl

theorem adj_samples (A : QMat m) (i j : Fin m) :
    adjSamples A i j = (pencil A).adjugate i j := by
  apply recover _ _ (adj_degree A i j).le
  intro t
  change (aeval t).mapMatrix (pencil A).adjugate i j = _
  rw [AlgHom.map_adjugate, pencil_eval]
  rfl

/-- The coefficient of degree k in the interpolated adjugate, viewed over the reals. -/
def adjCoeff (A : QMat m) (k : ℕ) : Mat m :=
  Matrix.of fun i j => ((adjSamples A i j).coeff k : ℝ)

theorem adjugate_expansion (A : QMat m) (t : ℝ) :
    adjugate (1 + t • A.map (algebraMap ℚ ℝ)) =
      ∑ k ∈ range m, t^k • adjCoeff A k := by
  rw [← pencil_eval, ← AlgHom.map_adjugate]
  ext i j
  change aeval t ((pencil A).adjugate i j) = _
  rw [aeval_eq_sum_range' (adj_degree A i j), Matrix.sum_apply]
  simp only [Matrix.smul_apply, smul_eq_mul, adjCoeff, Matrix.of_apply, adj_samples,
    Rat.smul_def, mul_comm]

/-- A finite sign test certifies the entire nonnegative half-line. -/
theorem determinant_floor (A : QMat m)
    (signs : ∀ k ∈ range (m+1), 0 < k → 0 ≤ (detSamples A).coeff k)
    {t : ℝ} (ht : 0 ≤ t) :
    1 ≤ (1 + t • A.map (algebraMap ℚ ℝ)).det := by
  have h0 : (detSamples A).coeff 0 = 1 := by
    rw [det_samples, pencil, coeff_det_X_add_C_zero, det_one]
  have hd : (detSamples A).natDegree ≤ m := by rw [det_samples]; exact det_degree A
  rw [← pencil_eval, ← AlgHom.map_det, ← det_samples,
    aeval_eq_sum_range' (Nat.lt_succ_of_le hd)]
  have nonneg (k : ℕ) (hk : k ∈ range (m+1)) : 0 ≤ (detSamples A).coeff k • t^k := by
    rcases k.eq_zero_or_pos with rfl | h
    · simp [h0]
    · exact smul_nonneg (signs k hk h) (pow_nonneg ht k)
  simpa [h0] using single_le_sum nonneg (mem_range.mpr (Nat.succ_pos m))

/-- The interpolated coefficients and any positive determinant floor yield
the interval's contribution to the common bound B in the cutoff box. -/
theorem sampled_resolvent (A : QMat m) {K B μ : ℝ} (hK : 0 ≤ K) (hμ : 0 < μ)
    (floor : ∀ t : ℝ, 0 ≤ t → t ≤ K → μ ≤ (1 + t • A.map (algebraMap ℚ ℝ)).det)
    (major : (∑ k ∈ range m, ‖adjCoeff A k‖ * K^k) / μ ≤ B) :
    Resolvent (A.map (algebraMap ℚ ℝ)) K B := by
  have hB : 0 ≤ B := le_trans (div_nonneg (sum_nonneg fun _ _ => by positivity) hμ.le) major
  exact adjugate_bound (adjCoeff A) hμ hB floor
    (fun t _ _ => adjugate_expansion A t) ((div_le_iff₀ hμ).mp major)

/-- Maximum absolute row sum, computed in the rationals. -/
def qNorm [NeZero m] (A : QMat m) :=
  univ.sup' univ_nonempty (fun i => ∑ j, |A i j|)

theorem qNorm_eq [NeZero m] (A : QMat m) :
    (qNorm A : ℝ) = ‖A.map (algebraMap ℚ ℝ)‖ := by
  have h : (univ : Finset (Fin m)).Nonempty := univ_nonempty
  rw [qNorm, linfty_opNorm_def, ← sup'_eq_sup h,
    apply_sup'_eq_sup'_comp h ((↑) : ℚ → ℝ) Rat.cast_max,
    apply_sup'_eq_sup'_comp h ((↑) : NNReal → ℝ) NNReal.coe_max]
  simp [Function.comp_def, NNReal.coe_sum, -Rat.norm_cast_real, Real.norm_eq_abs]

/-- The rational bound contributed by one interval, including the
determinant floor μ. -/
def intervalBound [NeZero m] (A : QMat m) (K μ : ℚ) :=
  (∑ k ∈ range m, qNorm (Matrix.of fun i j => (adjSamples A i j).coeff k) * K^k) / μ

theorem intervalBound_eq [NeZero m] (A : QMat m) (K μ : ℚ) :
    (intervalBound A K μ : ℝ) = (∑ k ∈ range m, ‖adjCoeff A k‖ * (K : ℝ)^k) / μ := by
  simp only [intervalBound, Rat.cast_div, Rat.cast_sum, Rat.cast_mul, Rat.cast_pow, qNorm_eq]
  rfl

/-- A finite sign test suffices for the rational bound at every real
decay rate between zero and K. -/
theorem sign_test [NeZero m] (A : QMat m) {K : ℚ} (hK : 0 ≤ K)
    (signs : ∀ k ∈ range (m+1), 0 < k → 0 ≤ (detSamples A).coeff k) :
    Resolvent (A.map (algebraMap ℚ ℝ)) K (intervalBound A K 1) := by
  rw [intervalBound_eq, Rat.cast_one]
  exact sampled_resolvent A (Rat.cast_nonneg.mpr hK) zero_lt_one
    (fun _ ht _ => determinant_floor A signs ht) le_rfl

end Minlp.StageBounds
