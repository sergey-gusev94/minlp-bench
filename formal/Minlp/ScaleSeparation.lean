module

public import Minlp.CompactHull
public import Mathlib.Analysis.LocallyConvex.Separation
public import Mathlib.Analysis.Normed.Module.FiniteDimension
public import Mathlib.Analysis.SpecialFunctions.Pow.Real

@[expose] public section

/-!
# Separating a function from sums of squares in a finite-dimensional space

Normalize the coefficient vectors before squaring. Their squares lie in
the finite-dimensional span of pairwise products. Adding the negative
target and taking the compact convex hull gives a set that misses zero
when the target has no such sum of squares and the generators
are independent. Strict separation works even on an infinite input set.
-/

noncomputable section
namespace Minlp.Scale
open Set

variable {I X : Type} [Fintype I] (v : I → X → ℝ) (h : X → ℝ)

private def square (c : I → ℝ) (x : X) : ℝ := (∑ i, c i * v i x)^2

private theorem square_scale (a : ℝ) (c : I → ℝ) :
    square v (a • c) = a^2 • square v c := by
  ext x
  simp only [square, Pi.smul_apply, smul_eq_mul, mul_assoc, ← Finset.mul_sum, mul_pow]

private def generators : Set (X → ℝ) :=
  insert (-h) (square v '' Metric.sphere 0 1)

private theorem compact_generators : IsCompact (convexHull ℝ (generators v h)) := by
  let Q : (ℝ × (I → I → ℝ)) →ₗ[ℝ] (X → ℝ) := {
    toFun p x := p.1 * h x + ∑ i, ∑ j, p.2 i j * (v i x * v j x)
    map_add' := by
      intro p q
      ext x
      simp only [Prod.fst_add, Prod.snd_add, Pi.add_apply, add_mul, Finset.sum_add_distrib]
      abel
    map_smul' := by
      intro a p
      ext x
      simp only [Prod.smul_fst, Prod.smul_snd, Pi.smul_apply, smul_eq_mul,
        RingHom.id_apply, mul_add, Finset.mul_sum, mul_assoc] }
  let rankOne : (I → ℝ) → ℝ × (I → I → ℝ) := fun c => (0,fun i j => c i * c j)
  have eval : Q ∘ rankOne = square v := by
    ext c x
    simp only [Q, rankOne, Function.comp_apply, LinearMap.coe_mk, AddHom.coe_mk, zero_mul,
      zero_add, square, sq, Finset.sum_mul, Finset.mul_sum]
    exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring
  let S := insert ((-1 : ℝ), (0 : I → I → ℝ)) (rankOne '' Metric.sphere 0 1)
  have eq : Q '' S = generators v h := by
    have neg : Q (-1,0) = -h := by ext x; simp [Q]
    unfold S
    rw [image_insert_eq, neg, image_image, ← Function.comp_def, eval]
    rfl
  have compact : IsCompact S :=
    ((isCompact_sphere (0 : I → ℝ) 1).image (show Continuous rankOne by unfold rankOne; fun_prop)).insert _
  rw [← eq, ← Q.image_convexHull]
  exact (Minlp.isCompact_convexHull compact).image Q.continuous_of_finiteDimensional

private theorem zero_outside
    (hi : ∀ c : I → ℝ, (∀ x, ∑ i, c i * v i x = 0) → c = 0)
    (hs : ∀ {J : Type} [Fintype J] (c : J → I → ℝ),
      (∀ x, ∑ j, (∑ i, c j i * v i x)^2 = h x) → False) :
    (0 : X → ℝ) ∉ convexHull ℝ (generators v h) := by
  intro hz
  obtain ⟨J, inst, z, w, hmem, _, hw, mass, eq⟩ :=
    eq_pos_convex_span_of_mem_convexHull hz
  have split (j : J) : ∃ (c : I → ℝ) (a : ℝ),
      0 ≤ a ∧ (c ≠ 0 ∨ 0 < a) ∧ w j • z j = square v c - a • h := by
    rcases mem_insert_iff.mp (hmem ⟨j,rfl⟩) with hj|⟨c,hc,hj⟩
    · refine ⟨0,w j,(hw j).le,Or.inr (hw j),?_⟩
      ext x
      simp [square,hj]
    · have hn : c ≠ 0 := fun e => by simp [e] at hc
      refine ⟨√(w j) • c, 0, le_rfl, Or.inl (smul_ne_zero
        (Real.sqrt_pos.mpr (hw j)).ne' hn), ?_⟩
      rw [← hj, square_scale, Real.sq_sqrt (hw j).le, zero_smul, sub_zero]
  choose c a ha hne term using split
  have eqn (x : X) : ∑ j, square v (c j) x = (∑ j, a j) * h x := by
    simp_rw [term] at eq
    rw [Finset.sum_sub_distrib, ← Finset.sum_smul, sub_eq_zero] at eq
    simpa only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul] using congrFun eq x
  have pos : 0 < ∑ j, a j := by
    refine (Finset.sum_nonneg (fun j _ => ha j)).lt_of_ne ?_
    intro e
    obtain ⟨j,hj⟩ := Finset.nonempty_of_sum_ne_zero (mass.trans_ne one_ne_zero)
    have hj0 := (Finset.sum_eq_zero_iff_of_nonneg (fun i _ => ha i)).mp e.symm j hj
    refine (hne j).elim (fun hne' => hne' (hi _ ?_)) (fun hp => hp.ne hj0.symm)
    intro x
    have h0 := eqn x
    rw [← e, zero_mul] at h0
    have hzj := (Finset.sum_eq_zero_iff_of_nonneg
      (f := fun i => square v (c i) x) (fun i _ => sq_nonneg _)).mp h0 j hj
    exact sq_eq_zero_iff.mp hzj
  apply hs (fun j => √((∑ k, a k)⁻¹) • c j)
  intro x
  change ∑ j, square v (√((∑ k, a k)⁻¹) • c j) x = _
  simp_rw [square_scale, Pi.smul_apply, smul_eq_mul]
  rw [← Finset.mul_sum, Real.sq_sqrt (inv_nonneg.mpr pos.le), eqn, inv_mul_cancel_left₀ pos.ne']

/-- A strict separating functional for a finite-dimensional sum of squares problem. -/
theorem separate_squares
    (hi : ∀ c : I → ℝ, (∀ x, ∑ i, c i * v i x = 0) → c = 0)
    (hs : ∀ {J : Type} [Fintype J] (c : J → I → ℝ),
      (∀ x, ∑ j, (∑ i, c j i * v i x)^2 = h x) → False) :
    ∃ L : (X → ℝ) →ₗ[ℝ] ℝ, L h < 0 ∧ ∀ c : I → ℝ, c ≠ 0 →
      0 < L (fun x => (∑ i, c i * v i x)^2) := by
  obtain ⟨f,u,hu,hsep⟩ := geometric_hahn_banach_point_closed
    (convex_convexHull _ _) (compact_generators v h).isClosed (zero_outside v h hi hs)
  rw [map_zero] at hu
  have pos {z} (hz : z ∈ generators v h) : 0 < f z :=
    hu.trans (hsep z (subset_convexHull ℝ _ hz))
  refine ⟨f.toLinearMap, ?_, ?_⟩
  · simpa using pos (z := -h) (mem_insert _ _)
  intro c hc
  have hn : ‖c‖⁻¹ • c ∈ Metric.sphere (0 : I → ℝ) 1 := by
    rw [Metric.mem_sphere,dist_zero_right,norm_smul,norm_inv,norm_norm,
      inv_mul_cancel₀ (norm_ne_zero_iff.mpr hc)]
  have hp := pos (z := square v (‖c‖⁻¹ • c)) (mem_insert_of_mem _ (mem_image_of_mem _ hn))
  rw [square_scale, map_smul, smul_eq_mul] at hp
  exact pos_of_mul_pos_right hp (sq_nonneg _)

end Minlp.Scale
