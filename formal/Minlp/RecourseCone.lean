module

public import Minlp.RecourseChart

@[expose] public section

/-!
# Rational coefficients for the reachable recourse cones

A nonnegative rational quadratic form need not have a rational square root.
Diagonalizing over the rationals keeps nonnegative weights outside the squares.
The identity extends to real directions by density. A rational point in each
strict cell then gives rational coefficients for the perspective constraints.
-/

open Set
noncomputable section
namespace Minlp.ReachableCurvature.Model

variable {n : Type*}

private def castVec (x : n → ℚ) : n → ℝ := fun i => x i

private lemma dense_castVec : DenseRange (castVec (n := n)) :=
  DenseRange.piMap (f := fun _ : n => (Rat.cast : ℚ → ℝ)) (fun _ => Rat.denseRange_cast)

private lemma castVec_mem (x : n → ℚ) : ∀ i, castVec x i ∈ rats :=
  fun i => ⟨x i, rfl⟩

private lemma restrict_form (B : LinearMap.BilinForm ℝ (n → ℝ))
    (hB : ∀ x y, (∀ i, x i ∈ rats) → (∀ i, y i ∈ rats) → B x y ∈ rats) :
    ∃ Q : QuadraticForm ℚ (n → ℚ), ∀ x, (Q x : ℝ) = B (castVec x) (castVec x) := by
  have h (x y : n → ℚ) : ∃ a : ℚ, (a : ℝ) = B (castVec x) (castVec y) :=
    hB _ _ (castVec_mem x) (castVec_mem y)
  choose f hf using h
  have add (x y : n → ℚ) : castVec (x + y) = castVec x + castVec y := by
    ext i
    simp [castVec]
  have smul (r : ℚ) (x : n → ℚ) : castVec (r • x) = (r : ℝ) • castVec x := by
    ext i
    simp [castVec]
  have hb : ∃ A : LinearMap.BilinForm ℚ (n → ℚ), ∀ x y, A x y = f x y := by
    refine ⟨LinearMap.mk₂ ℚ f ?_ ?_ ?_ ?_, fun x y => rfl⟩
    all_goals
      intros
      apply Rat.cast_injective (α := ℝ)
      simp only [smul_eq_mul, Rat.cast_mul, Rat.cast_add, hf, add, smul, map_add, map_smul,
        LinearMap.add_apply, LinearMap.smul_apply]
  obtain ⟨A,hA⟩ := hb
  exact ⟨A.toQuadraticMap, fun x => (congrArg Rat.cast (hA x x)).trans (hf x x)⟩

variable [Fintype n]

private lemma extend_axis (a : (n → ℚ) →ₗ[ℚ] ℚ) :
    ∃ f : (n → ℝ) →ₗ[ℝ] ℝ, (∀ x, f (castVec x) = (a x : ℝ)) ∧
      ∀ x, (∀ i, x i ∈ rats) → f x ∈ rats := by
  let b := Pi.basisFun ℚ n
  let f : (n → ℝ) →ₗ[ℝ] ℝ := ∑ i, (a (b i) : ℝ) • LinearMap.proj i
  have h (x : n → ℚ) : f (castVec x) = (a x : ℝ) := by
    have e : ∑ i, x i * a (b i) = a x := by
      simpa only [map_sum, map_smul, smul_eq_mul, b, Pi.basisFun_repr] using
        congrArg a (b.sum_repr x)
    rw [← e]
    simp only [f, LinearMap.sum_apply, LinearMap.smul_apply, LinearMap.proj_apply,
      smul_eq_mul, castVec, Rat.cast_sum, Rat.cast_mul, mul_comm]
  refine ⟨f,h,fun x hx => ?_⟩
  have ex (i) : ∃ q : ℚ, (q : ℝ) = x i := hx i
  choose q hq using ex
  rw [show x = castVec q from funext fun i => (hq i).symm, h]
  exact ⟨_, rfl⟩

/-- A rational bilinear form with nonnegative diagonal is a nonnegative
rational weighted sum of squares of rational linear forms, over all reals. -/
theorem rational_factors (B : LinearMap.BilinForm ℝ (n → ℝ))
    (hB : ∀ x y, (∀ i, x i ∈ rats) → (∀ i, y i ∈ rats) → B x y ∈ rats)
    (hp : ∀ x, 0 ≤ B x x) :
    ∃ (c : Fin (Module.finrank ℝ (n → ℝ)) → ℝ)
      (a : Fin (Module.finrank ℝ (n → ℝ)) → (n → ℝ) →ₗ[ℝ] ℝ),
      (∀ i, 0 ≤ c i) ∧ (∀ i, c i ∈ rats) ∧ (∀ i x, (∀ j, x j ∈ rats) → a i x ∈ rats) ∧
      ∀ x, B x x = ∑ i, c i * (a i x)^2 := by
  obtain ⟨Q,hQ⟩ := restrict_form B hB
  let _ : Invertible (2:ℚ) := invertibleOfNonzero (by norm_num)
  obtain ⟨b,hb⟩ := LinearMap.BilinForm.exists_orthogonal_basis (B := Q.associated)
    (QuadraticForm.associated_isSymm ℚ Q)
  let e := Q.isometryEquivWeightedSumSquares b hb
  let f (i) := (LinearMap.proj i).comp e.toLinearEquiv.toLinearMap
  have h (x) : Q x = ∑ i, Q (b i) * (f i x)^2 := by
    rw [← e.map_app x, QuadraticMap.weightedSumSquares_apply]
    simp only [sq, smul_eq_mul]
    rfl
  choose a ha ha' using fun i => extend_axis (f i)
  rw [show Module.finrank ℝ (n → ℝ) = Module.finrank ℚ (n → ℚ) by simp]
  refine ⟨fun i => Q (b i), a, fun i => ?_, fun i => ⟨_, rfl⟩, ha', fun x => ?_⟩
  · change 0 ≤ (Q (b i) : ℝ)
    rw [hQ]
    exact hp _
  · refine dense_castVec.induction_on (p := fun z => B z z = ∑ i, (Q (b i) : ℝ) * (a i z)^2) x ?_ ?_
    · apply isClosed_eq
      · let A := LinearMap.toContinuousLinearMap.toLinearMap.comp B
        exact A.continuous_of_finiteDimensional.clm_apply continuous_id
      · apply continuous_finsetSum
        exact fun i _ => continuous_const.mul ((a i).continuous_of_finiteDimensional.pow 2)
    · intro v
      rw [← hQ, h]
      simp only [Rat.cast_sum, Rat.cast_mul, Rat.cast_pow, ha]

variable {ι κ : Type*} [Fintype ι] {M : Model ι (n → ℝ)}
  {m : ι → Mode} {Y : Set (n → ℝ)}

/-- Rationality of linear and bilinear data means rational values on rational
vectors. In particular this gives rational coordinates on the standard basis. -/
structure RationalData (M : Model ι (n → ℝ)) : Prop where
  R : ∀ x y, (∀ i, x i ∈ rats) → (∀ i, y i ∈ rats) → M.R x y ∈ rats
  c : ∀ x, (∀ i, x i ∈ rats) → M.c x ∈ rats
  k : M.k ∈ rats
  b : ∀ i x, (∀ j, x j ∈ rats) → (M.q i).b x ∈ rats
  a : ∀ i, (M.q i).a ∈ rats
  d : ∀ i, (M.q i).d ∈ rats
  lo : ∀ i, (M.q i).lo ∈ rats
  hi : ∀ i, (M.q i).hi ∈ rats

structure Piece.Rational (P : M.Piece Y m) : Prop where
  center : ∀ j, P.center j ∈ rats
  coef : ∀ i, P.coef i ∈ rats
  axis : ∀ i x, (∀ j, x j ∈ rats) → P.axis i x ∈ rats
  value : M.marginal P.center ∈ rats
  slope : ∀ v, (∀ j, v j ∈ rats) → M.slope P.center v ∈ rats

lemma clip_rational {l u a b d : ℝ} (hl : l ∈ rats) (hu : u ∈ rats)
    (ha : a ∈ rats) (hb : b ∈ rats) (hd : d ∈ rats) :
    min u (max l ((b - a) / d)) ∈ rats := by
  rw [min_def]
  split
  · exact hu
  rw [max_def]
  split
  · exact rats.div_mem (rats.sub_mem hb ha) hd
  · exact hl

private lemma rational_bilinear (h : M.RationalData) (m : ι → Mode) :
    ∃ B : LinearMap.BilinForm ℝ (n → ℝ), (∀ x, B x x = M.hessian m x) ∧
      ∀ x y, (∀ i, x i ∈ rats) → (∀ i, y i ∈ rats) → B x y ∈ rats := by
  let B : LinearMap.BilinForm ℝ (n → ℝ) := M.R.toLinearMap₁₂ -
    ∑ i, (if m i = .free then (M.q i).d⁻¹ else (0:ℝ)) •
      (M.q i).b.toLinearMap.smulRight (M.q i).b.toLinearMap
  have e (x y) : B x y = M.R x y - ∑ i, if m i = .free then
      (M.q i).b x * (M.q i).b y / (M.q i).d else 0 := by
    simp only [B, LinearMap.sub_apply, LinearMap.sum_apply, LinearMap.smul_apply,
      LinearMap.smulRight_apply, ContinuousLinearMap.coe_coe, smul_eq_mul]
    refine congrArg (fun a => M.R x y - a) (Finset.sum_congr rfl fun i _ => ?_)
    split <;> ring
  refine ⟨B, fun x => ?_, fun x y hx hy => ?_⟩
  · simp only [e, hessian, Term.loss, sq]
  · rw [e]
    refine rats.sub_mem (h.R x y hx hy) (sum_mem fun i _ => ?_)
    split
    · exact rats.div_mem (rats.mul_mem (h.b i x hx) (h.b i y hy)) (h.d i)
    · exact rats.zero_mem

theorem rational_piece (h : M.RationalData) (hp : M.passes Y) (hm : M.reachable Y m) :
    ∃ P : M.Piece Y m, P.Rational := by
  obtain ⟨B,he,hB⟩ := rational_bilinear h m
  obtain ⟨c,a,hc,hc',ha,hf⟩ := rational_factors B hB (fun x => (he x).symm ▸ hp m hm x)
  obtain ⟨x,hx,hxm⟩ := hm
  have ho : IsOpen {y | ∀ i, (M.q i).strict y (m i)} := by
    rw [ofPred_forall]
    exact isOpen_iInter_of_finite fun i => (M.q i).strict_open (m i)
  obtain ⟨z,hz,hzm⟩ := dense_castVec.exists_mem_open (isOpen_interior.inter ho)
    ⟨x,hx,hxm⟩
  have hr := castVec_mem z
  have hs (i) := clip_rational (h.lo i) (h.hi i) (h.a i) (h.b i _ hr) (h.d i)
  have two : (2:ℝ) ∈ rats := by simp
  refine ⟨⟨castVec z, interior_subset hz, fun i => (M.q i).weaken (hzm i), c, a, hc,
    fun v => (he v).symm.trans (hf v)⟩, hr, hc', ha, ?_, fun v hv => ?_⟩
  · refine rats.add_mem (rats.add_mem (rats.add_mem (rats.div_mem (h.R _ _ hr hr) two)
      (h.c _ hr)) h.k) (sum_mem fun i _ => ?_)
    exact rats.sub_mem (rats.div_mem (rats.mul_mem (h.d i) (rats.pow_mem (hs i) 2)) two)
      (rats.mul_mem (rats.sub_mem (h.b i _ hr) (h.a i)) (hs i))
  · exact rats.sub_mem (rats.add_mem (rats.div_mem
      (rats.add_mem (h.R _ _ hr hv) (h.R _ _ hv hr)) two) (h.c v hv))
      (sum_mem fun i _ => rats.mul_mem (hs i) (h.b i v hv))

open scoped Classical

/-- The exact lift needs only rational cell data in addition to the shared rows. -/
theorem rational_reformulation (h : M.RationalData) (A : Rows κ (n → ℝ))
    (hb : Bornology.IsBounded A.domain) (hfull : (interior A.domain).Nonempty)
    (hp : M.passes A.domain) :
    ∃ P : ∀ m : M.Patterns A.domain, M.Piece A.domain m.val,
      (∀ i, (P i).Rational) ∧
      ∀ y θ, M.conicEpigraph A P y θ ↔ y ∈ A.domain ∧ M.marginal y ≤ θ := by
  choose P hP using fun m : M.Patterns A.domain => rational_piece h hp m.property
  exact ⟨P,hP,M.projection A hb hfull hp P⟩

end Minlp.ReachableCurvature.Model
