module

public import Mathlib.Analysis.InnerProductSpace.Positive
public import Mathlib.Analysis.Matrix.Order
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Interval moments through any odd degree

The higher-power extension in `report/topics/shared-scalar-graphs/details.tex`.
We realize the quotient by the kernel of the moment matrix as the range of
its square root. This also handles moment sequences with fewer atoms than
the order of the matrix. No nonsingularity or sign restriction on the
endpoints is needed.
-/

noncomputable section

namespace Minlp.CubicMoment

open Matrix
open scoped RealInnerProductSpace MatrixOrder

/-- The moment matrix has shift zero and its one-step shift has shift one. -/
def hankel (r : ℕ) (m : ℕ → ℝ) (k : ℕ) : Matrix (Fin (r+1)) (Fin (r+1)) ℝ :=
  Matrix.of fun i j => m (i.val + j.val + k)

private theorem hermitian (r : ℕ) (m : ℕ → ℝ) (k : ℕ) :
    (hankel r m k).IsHermitian := by
  apply Matrix.isHermitian_iff_isSymm.mpr
  ext i j
  simp only [hankel, transpose_apply, of_apply, add_comm j.val i.val]

/-- The two endpoint-localizing matrices. -/
def Localized (r : ℕ) (l u : ℝ) (m : ℕ → ℝ) : Prop :=
  (hankel r m 1 - l • hankel r m 0).PosSemidef ∧
  (u • hankel r m 0 - hankel r m 1).PosSemidef

private abbrev V (r : ℕ) := EuclideanSpace ℝ (Fin (r+1))

variable {r : ℕ} {l u : ℝ} {m : ℕ → ℝ}

private theorem kernel {M : Matrix (Fin (r+1)) (Fin (r+1)) ℝ} (h : M.PosSemidef)
    {x : V r} (hx : ⟪x, M.toEuclideanLin x⟫ = 0) : M.toEuclideanLin x = 0 := by
  rw [EuclideanSpace.inner_eq_star_dotProduct, ofLp_toLpLin, toLin'_apply,
    dotProduct_comm, h.dotProduct_mulVec_zero_iff] at hx
  rwa [← WithLp.ofLp_eq_zero 2, ofLp_toLpLin, toLin'_apply]

private theorem bounds (h : Localized r l u m) (x : V r) :
    l * ⟪x, (hankel r m 0).toEuclideanLin x⟫ ≤
      ⟪x, (hankel r m 1).toEuclideanLin x⟫ ∧
    ⟪x, (hankel r m 1).toEuclideanLin x⟫ ≤
      u * ⟪x, (hankel r m 0).toEuclideanLin x⟫ := by
  have h₁ := (Matrix.isPositive_toEuclideanLin_iff.mpr h.1).inner_nonneg_right x
  have h₂ := (Matrix.isPositive_toEuclideanLin_iff.mpr h.2).inner_nonneg_right x
  simpa only [map_sub, map_smul, LinearMap.sub_apply, LinearMap.smul_apply,
    inner_sub_right, real_inner_smul_right, sub_nonneg] using And.intro h₁ h₂

/-- Compression of the shifted matrix to the Gram space of the moment matrix.
The second equality holds independently of which linear section is chosen. -/
private theorem compress (hlt : l < u) (h : Localized r l u m) :
    ∃ (S : Submodule ℝ (V r)) (L : V r →ₗ[ℝ] S) (T : S →ₗ[ℝ] S),
      Function.Surjective L ∧ T.IsSymmetric ∧
      (∀ x y, ⟪L x, L y⟫ = ⟪x, (hankel r m 0).toEuclideanLin y⟫) ∧
      ∀ x y, ⟪L x, T (L y)⟫ = ⟪x, (hankel r m 1).toEuclideanLin y⟫ := by
  let H := hankel r m 0
  let K := hankel r m 1
  have hH : H.PosSemidef := by
    apply Matrix.isPositive_toEuclideanLin_iff.mp
    refine ⟨Matrix.isSymmetric_toEuclideanLin_iff.mpr (hermitian _ _ _), fun x => ?_⟩
    have hb := (bounds h x).1.trans (bounds h x).2
    have hz := nonneg_of_mul_nonneg_right
      (show 0 ≤ (u-l) * ⟪x, H.toEuclideanLin x⟫ by
        rw [sub_mul, sub_nonneg]; exact hb) (sub_pos.mpr hlt)
    simpa [real_inner_comm x] using hz
  let C := (CFC.sqrt H).toEuclideanLin
  have gram (x y : V r) : ⟪C x, C y⟫ = ⟪x, H.toEuclideanLin y⟫ := by
    have hs := (CFC.sqrt_nonneg H).posSemidef.isHermitian
    rw [Matrix.isSymmetric_toEuclideanLin_iff.mpr hs x (C y)]
    have sq : C ∘ₗ C = H.toEuclideanLin := by
      change (toLpLin 2 2 (CFC.sqrt H)) ∘ₗ toLpLin 2 2 (CFC.sqrt H) = toLpLin 2 2 H
      rw [← Matrix.toLpLin_mul 2 2 2, CFC.sqrt_mul_sqrt_self _ hH.nonneg]
    exact congrArg (inner ℝ x) (LinearMap.congr_fun sq y)
  have null (x : V r) (hx : C x = 0) : K.toEuclideanLin x = 0 := by
    have hzero : ⟪x, H.toEuclideanLin x⟫ = 0 := by rw [← gram, hx, inner_zero_right]
    have hz := (bounds h x)
    change l * ⟪x, H.toEuclideanLin x⟫ ≤ ⟪x, K.toEuclideanLin x⟫ ∧
      ⟪x, K.toEuclideanLin x⟫ ≤ u * ⟪x, H.toEuclideanLin x⟫ at hz
    rw [hzero, mul_zero, mul_zero] at hz
    have hn := kernel (x := x) h.1 (by
      rw [map_sub, map_smul, LinearMap.sub_apply, LinearMap.smul_apply, inner_sub_right,
        real_inner_smul_right, hzero, hz.2.antisymm hz.1, mul_zero, sub_zero])
    rw [map_sub, map_smul, LinearMap.sub_apply, LinearMap.smul_apply,
      kernel hH hzero, smul_zero, sub_zero] at hn
    exact hn
  let L := C.rangeRestrict
  obtain ⟨D, hD⟩ := L.exists_rightInverse_of_surjective C.range_rangeRestrict
  have sym := Matrix.isSymmetric_toEuclideanLin_iff.mpr (hermitian r m 1)
  refine ⟨C.range, L, D.adjoint ∘ₗ K.toEuclideanLin ∘ₗ D,
    LinearMap.range_eq_top.mp C.range_rangeRestrict, sym.adjoint_conj D, gram, ?_⟩
  have hKD (z : V r) : K.toEuclideanLin (D (L z)) = K.toEuclideanLin z := by
    rw [← sub_eq_zero, ← map_sub]
    apply null
    rw [map_sub, sub_eq_zero]
    exact congrArg Subtype.val (LinearMap.congr_fun hD (L z))
  intro x y
  rw [LinearMap.comp_apply, LinearMap.comp_apply, LinearMap.adjoint_inner_right, hKD,
    ← sym, hKD, sym]

private def e (i : Fin (r+1)) : V r := WithLp.toLp 2 (Pi.single i 1)

private theorem entry (i j : Fin (r+1)) (k : ℕ) :
    ⟪e i, (hankel r m k).toEuclideanLin (e j)⟫ = m (i.val + j.val + k) := by
  rw [EuclideanSpace.inner_eq_star_dotProduct, ofLp_toLpLin, toLin'_apply]
  simp only [e, WithLp.ofLp_toLp, star_trivial, mulVec_single_one, dotProduct_single,
    mul_one, col_apply, hankel, of_apply]

private theorem shift (j : Fin r) :
    (hankel r m 1).toEuclideanLin (e j.castSucc) =
      (hankel r m 0).toEuclideanLin (e j.succ) := by
  apply WithLp.ofLp_injective 2
  rw [ofLp_toLpLin, toLin'_apply, ofLp_toLpLin, toLin'_apply]
  simp only [e, WithLp.ofLp_toLp, mulVec_single_one]
  funext i
  simp [hankel, ← add_assoc]

/-- The compressed shift acts as multiplication by the atom on each
spectral coordinate. This gives all moments, including the last odd one. -/
private theorem spectral (h : Localized r l u m) (S : Submodule ℝ (V r))
    (L : V r →ₗ[ℝ] S) (T : S →ₗ[ℝ] S) (onto : Function.Surjective L) (sym : T.IsSymmetric)
    (gram : ∀ x y, ⟪L x, L y⟫ = ⟪x, (hankel r m 0).toEuclideanLin y⟫)
    (form : ∀ x y, ⟪L x, T (L y)⟫ = ⟪x, (hankel r m 1).toEuclideanLin y⟫) :
    ∃ (s w : Fin (Module.finrank ℝ S) → ℝ), (∀ i, s i ∈ Set.Icc l u) ∧
      (∀ i, 0 ≤ w i) ∧ ∀ k ≤ 2*r+1, m k = ∑ i, w i * s i ^ k := by
  let d := Module.finrank ℝ S
  let b : OrthonormalBasis (Fin d) ℝ S := sym.eigenvectorBasis rfl
  let s : Fin d → ℝ := sym.eigenvalues rfl
  let w (i : Fin d) := ⟪b i, L (e 0)⟫^2
  have ev (i : Fin d) : T (b i) = s i • b i := sym.apply_eigenvectorBasis rfl i
  have eval (i : Fin d) (v : S) : ⟪b i, T v⟫ = s i * ⟪b i, v⟫ := by
    rw [← sym, ev]
    exact real_inner_smul_left (b i) v (s i)
  refine ⟨s, w, ?_, fun _ => sq_nonneg _, ?_⟩
  · intro i
    obtain ⟨x,hx⟩ := onto (b i)
    have hb := bounds h x
    rw [← gram, ← form, hx, eval, real_inner_self_eq_norm_sq,
      b.orthonormal.norm_eq_one, one_pow, mul_one, mul_one, mul_one] at hb
    exact hb
  have act (j : Fin r) : T (L (e j.castSucc)) = L (e j.succ) := by
    apply ext_inner_left ℝ
    intro v
    obtain ⟨x, rfl⟩ := onto v
    rw [form, gram, shift]
  have coeff (i : Fin d) (j : Fin (r+1)) :
      ⟪b i, L (e j)⟫ = ⟪b i, L (e 0)⟫ * s i ^ j.val := by
    induction j using Fin.induction with
    | zero => simp
    | succ j ih =>
      rw [← act, eval, ih, Fin.val_succ, Fin.val_castSucc, pow_succ]
      ring
  have even (i j : Fin (r+1)) : m (i.val + j.val) = ∑ k, w k * s k ^ (i.val+j.val) := by
    rw [← Nat.add_zero (i.val+j.val), ← entry (m := m) i j 0, ← gram,
      ← b.sum_inner_mul_inner (L (e i)) (L (e j))]
    apply Finset.sum_congr rfl
    intro k _
    rw [real_inner_comm (b k), coeff k i, coeff k j, Nat.add_zero (i.val+j.val), pow_add]
    unfold w
    ring
  intro k hk
  by_cases hk' : k ≤ 2*r
  · let i : Fin (r+1) := ⟨min r k, by omega⟩
    let j : Fin (r+1) := ⟨k-r, by omega⟩
    have eq : k = i.val+j.val := by simp only [i,j]; omega
    rw [eq]
    exact even i j
  · let j := Fin.last r
    have eq : k = j.val+j.val+1 := by simp only [j, Fin.val_last]; omega
    rw [eq, ← entry (m := m) j j 1, ← form, ← b.sum_inner_mul_inner]
    apply Finset.sum_congr rfl
    intro i _
    rw [real_inner_comm (b i), eval, coeff i j, pow_succ, pow_add]
    unfold w
    ring

/-- Truncated Hausdorff moment theorem with an explicit support bound.
This covers the singular case and permits negative endpoints. -/
theorem atoms (hlt : l < u) (h₀ : m 0 = 1) (h : Localized r l u m) :
    ∃ d ≤ r+1, ∃ (s w : Fin d → ℝ), (∀ i, s i ∈ Set.Icc l u) ∧
      (∀ i, 0 ≤ w i) ∧ (∑ i, w i) = 1 ∧ ∀ k ≤ 2*r+1, m k = ∑ i, w i * s i ^ k := by
  obtain ⟨S,L,T,hL,hT,hH,hK⟩ := compress hlt h
  obtain ⟨s,w,hs,hw,hm⟩ := spectral h S L T hL hT hH hK
  refine ⟨Module.finrank ℝ S, S.finrank_le.trans_eq finrank_euclideanSpace_fin,
    s,w,hs,hw,?_,hm⟩
  simpa [h₀] using (hm 0 (Nat.zero_le _)).symm

end Minlp.CubicMoment
