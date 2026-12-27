module

public import Minlp.ReachableCurvature
public import Mathlib.Analysis.Normed.Module.FiniteDimension
public import Mathlib.Topology.Instances.Real.Lemmas

@[expose] public section

/-!
# Rational coordinates for a shared polytope

For the affine reduction in `report/theory/reachable-recourse-curvature`,
eliminate a pivot from any nonconstant row that is tight throughout the
domain. If no such row exists, averaging strict witnesses gives an interior
point and density gives a rational one. This also treats singleton domains.
-/

open Set Filter Topology
noncomputable section
universe u
namespace Minlp.ReachableCurvature

def rats : Subfield ℝ := (algebraMap ℚ ℝ).fieldRange

namespace Model.Rows

variable {κ : Type*} {n d : Type u} [Fintype n] [Fintype d]
  (A : Rows κ (n → ℝ))

/-- Rows after the affine substitution x = p + Ty. -/
def pull (p : n → ℝ) (T : (d → ℝ) →L[ℝ] (n → ℝ)) : Rows κ (d → ℝ) :=
  ⟨fun i => (A.lhs i).comp T.toLinearMap, fun i => A.rhs i - A.lhs i p⟩

theorem mem_pull (p : n → ℝ) (T : (d → ℝ) →L[ℝ] (n → ℝ)) (y : d → ℝ) :
    y ∈ (A.pull p T).domain ↔ p + T y ∈ A.domain := by
  change (∀ i, A.lhs i (T y) ≤ A.rhs i - A.lhs i p) ↔ ∀ i, A.lhs i (p + T y) ≤ A.rhs i
  simp only [map_add, le_sub_iff_add_le']

/-- Convexity is equivalent in the original and reduced coordinates. -/
theorem convexOn_iff_pull (f : (n → ℝ) → ℝ) (p : n → ℝ) (T : (d → ℝ) →L[ℝ] (n → ℝ))
    (hs : ∀ w ∈ A.domain, ∃ y, w = p + T y) :
    ConvexOn ℝ A.domain f ↔ ConvexOn ℝ (A.pull p T).domain (fun y => f (p + T y)) := by
  have mix (x y : d → ℝ) {a b : ℝ} (h : a + b = 1) :
      p + T (a • x + b • y) = a • (p + T x) + b • (p + T y) := by
    rw [map_add, map_smul, map_smul, smul_add, smul_add, add_add_add_comm,
      ← add_smul, h, one_smul]
  constructor
  · rintro h
    refine ⟨(A.pull p T).convex, fun x hx y hy a b ha hb hab => ?_⟩
    dsimp only
    rw [mix x y hab]
    exact h.2 ((A.mem_pull p T x).mp hx) ((A.mem_pull p T y).mp hy) ha hb hab
  · rintro h
    refine ⟨A.convex, fun x hx y hy a b ha hb hab => ?_⟩
    obtain ⟨u,rfl⟩ := hs x hx
    obtain ⟨v,rfl⟩ := hs y hy
    rw [← mix u v hab]
    exact h.2 ((A.mem_pull p T u).mpr hx) ((A.mem_pull p T v).mpr hy) ha hb hab

/-- The chart parametrizes precisely the directions of the affine hull.
An open part of the reduced domain supplies all the required differences. -/
theorem chart_direction (p : n → ℝ) (T : (d → ℝ) →L[ℝ] (n → ℝ))
    (hs : ∀ w ∈ A.domain, ∃ y, w = p + T y)
    (hf : (interior (A.pull p T).domain).Nonempty) :
    (affineSpan ℝ A.domain).direction = LinearMap.range T.toLinearMap := by
  rw [direction_affineSpan]
  apply le_antisymm
  · apply Submodule.span_le.mpr
    intro v hv
    obtain ⟨w,hw,z,hz,rfl⟩ := Set.mem_vsub.mp hv
    obtain ⟨x,rfl⟩ := hs w hw
    obtain ⟨y,rfl⟩ := hs z hz
    exact ⟨x - y, by simp [vsub_eq_sub]⟩
  · obtain ⟨x,hx⟩ := hf
    rintro _ ⟨v,rfl⟩
    have lim : Tendsto (fun t : ℝ => x + t • v) (𝓝[>] 0) (𝓝 x) := by
      have hc : Continuous (fun t : ℝ => x + t • v) := by fun_prop
      simpa using hc.continuousWithinAt (x := 0) (s := Ioi 0) |>.tendsto
    obtain ⟨t, ht, hmem⟩ := (Eventually.and (show ∀ᶠ t in 𝓝[>] (0 : ℝ), 0 < t from self_mem_nhdsWithin)
      (lim.eventually (mem_interior_iff_mem_nhds.mp hx))).exists
    apply ((vectorSpan ℝ A.domain).smul_mem_iff ht.ne').mp
    simpa [vsub_eq_sub] using vsub_mem_vectorSpan ℝ ((A.mem_pull p T _).mp hmem)
      ((A.mem_pull p T _).mp (interior_subset hx))

theorem chart_dimension (p : n → ℝ) (T : (d → ℝ) →L[ℝ] (n → ℝ))
    (hi : Function.Injective T) (hs : ∀ w ∈ A.domain, ∃ y, w = p + T y)
    (hf : (interior (A.pull p T).domain).Nonempty) :
    Module.finrank ℝ (affineSpan ℝ A.domain).direction = Fintype.card d := by
  rw [A.chart_direction p T hs hf, LinearMap.finrank_range_of_inj (f := T.toLinearMap) hi,
    Module.finrank_pi]

/-- A score is constant on the shared polytope exactly when its reduced
loading vanishes. In that case its constant value is the score at the origin. -/
theorem constant_iff_pull_zero (b : (n → ℝ) →L[ℝ] ℝ)
    (p : n → ℝ) (T : (d → ℝ) →L[ℝ] (n → ℝ))
    (hs : ∀ w ∈ A.domain, ∃ y, w = p + T y)
    (hf : (interior (A.pull p T).domain).Nonempty) :
    (∀ w ∈ A.domain, b w = b p) ↔ b.comp T = 0 := by
  constructor
  · intro h
    have hk : (affineSpan ℝ A.domain).direction ≤ LinearMap.ker b.toLinearMap := by
      rw [direction_affineSpan]
      apply Submodule.span_le.mpr
      intro v hv
      obtain ⟨w,hw,z,hz,rfl⟩ := Set.mem_vsub.mp hv
      change b (w - z) = 0
      simp [h w hw, h z hz]
    rw [A.chart_direction p T hs hf] at hk
    exact ContinuousLinearMap.ext fun v => hk ⟨v,rfl⟩
  · intro h w hw
    obtain ⟨y,rfl⟩ := hs w hw
    rw [map_add, ← ContinuousLinearMap.comp_apply, h, zero_apply, add_zero]

theorem pull_rational (hr : ∀ i, A.rhs i ∈ rats)
    (hl : ∀ i x, (∀ j, x j ∈ rats) → A.lhs i x ∈ rats)
    {p : n → ℝ} {T : (d → ℝ) →L[ℝ] (n → ℝ)} (hp : ∀ j, p j ∈ rats)
    (hT : ∀ y, (∀ i, y i ∈ rats) → ∀ j, T y j ∈ rats) :
    (∀ i, (A.pull p T).rhs i ∈ rats) ∧
    (∀ i y, (∀ j, y j ∈ rats) → (A.pull p T).lhs i y ∈ rats) :=
  ⟨fun i => rats.sub_mem (hr i) (hl i p hp), fun i y hy => hl i (T y) (hT y hy)⟩

variable [Fintype κ]

private theorem full (hne : A.domain.Nonempty)
    (w : ∀ i, A.lhs i ≠ 0 → ∃ x ∈ A.domain, A.lhs i x < A.rhs i) :
    (interior A.domain).Nonempty := by
  classical
  have aux (s : Finset κ) :
      ∃ x ∈ A.domain, ∀ i ∈ s, A.lhs i ≠ 0 → A.lhs i x < A.rhs i := by
    induction s using Finset.induction_on with
    | empty => exact ⟨hne.choose, hne.choose_spec, by simp⟩
    | @insert i s _ ih =>
      obtain ⟨x,hx,hxs⟩ := ih
      by_cases hi : A.lhs i = 0
      · exact ⟨x,hx,by simpa [hi] using hxs⟩
      obtain ⟨y,hy,hyi⟩ := w i hi
      refine ⟨(1/2 : ℝ) • x + (1/2 : ℝ) • y,
        A.convex hx hy (by norm_num) (by norm_num) (by norm_num), fun j hj hn => ?_⟩
      rw [map_add, map_smul, map_smul, smul_eq_mul, smul_eq_mul]
      rcases Finset.mem_insert.mp hj with rfl | h
      · linarith [hx j]
      · linarith [hy j, hxs j h hn]
  obtain ⟨p,hp,strict⟩ := aux Finset.univ
  refine ⟨p, mem_interior_iff_mem_nhds.mpr ?_⟩
  change ∀ᶠ x in 𝓝 p, ∀ i, A.lhs i x ≤ A.rhs i
  apply eventually_all.mpr
  intro i
  by_cases h : A.lhs i = 0
  · exact Eventually.of_forall fun x => by simpa [h] using hp i
  exact ((A.lhs i).continuous_of_finiteDimensional.continuousAt.eventually
    (gt_mem_nhds (strict i (Finset.mem_univ _) h))).mono fun _ hx => le_of_lt hx

omit [Fintype κ] in
theorem pull_bounded (hb : Bornology.IsBounded A.domain)
    (p : n → ℝ) {T : (d → ℝ) →L[ℝ] (n → ℝ)} (hi : Function.Injective T) :
    Bornology.IsBounded (A.pull p T).domain := by
  have hc : IsClosed A.domain := by
    unfold domain
    rw [ofPred_forall]
    exact isClosed_iInter fun i => isClosed_le (A.lhs i).continuous_of_finiteDimensional
      continuous_const
  have hk := Metric.isCompact_iff_isClosed_bounded.mpr ⟨hc, hb⟩
  have he := LinearMap.isClosedEmbedding_of_injective
    (f := T.toLinearMap) (LinearMap.ker_eq_bot.mpr hi)
  have eq : (A.pull p T).domain = T ⁻¹' ((fun x => -p + x) '' A.domain) := by
    ext y
    simp only [mem_pull, image_add_left, neg_neg, mem_preimage]
  rw [eq]
  exact (he.isCompact_preimage (hk.image (continuous_const.add continuous_id))).isBounded

omit [Fintype κ] in
private theorem pivot (i : κ) (hi : A.lhs i ≠ 0)
    (hr : A.rhs i ∈ rats) (hl : ∀ x, (∀ j, x j ∈ rats) → A.lhs i x ∈ rats) :
    ∃ (s : Type u) (_ : Fintype s) (a : n → ℝ) (U : (s → ℝ) →L[ℝ] (n → ℝ)),
      Fintype.card s < Fintype.card n ∧ (∀ j, a j ∈ rats) ∧ Function.Injective U ∧
      (∀ y, (∀ k, y k ∈ rats) → ∀ j, U y j ∈ rats) ∧
      ∀ x, A.lhs i x = A.rhs i → ∃ y, x = a + U y := by
  classical
  have nz : ∃ j, A.lhs i (Pi.single j 1) ≠ 0 := by
    by_contra! h
    exact hi ((Pi.basisFun ℝ n).ext fun j => by simp [h])
  obtain ⟨j,hj⟩ := nz
  let s := {k : n // k ≠ j}
  let e : n → ℝ := Pi.single j 1
  let c := A.lhs i e
  have he (k : n) : e k ∈ rats := by
    simp only [e, Pi.single_apply]
    split
    · exact rats.one_mem
    · exact rats.zero_mem
  have hc : c ∈ rats := hl e he
  let put : (s → ℝ) →ₗ[ℝ] (n → ℝ) :=
    LinearMap.pi fun k => if h : k ≠ j then LinearMap.proj (⟨k,h⟩ : s) else 0
  have put_eq (y : s → ℝ) (k : n) :
      put y k = if h : k ≠ j then y ⟨k,h⟩ else 0 := by
    by_cases h : k = j <;> simp [put, h]
  let a := (A.rhs i / c) • e
  let U := LinearMap.toContinuousLinearMap
    (put - ((A.lhs i).comp put).smulRight (c⁻¹ • e))
  have formula (y : s → ℝ) : U y = put y - (A.lhs i (put y) / c) • e := by
    change put y - A.lhs i (put y) • c⁻¹ • e = _
    rw [smul_smul, div_eq_mul_inv]
  have rest (y : s → ℝ) (k : s) : U y k = y k := by
    rw [formula, Pi.sub_apply, Pi.smul_apply, put_eq]
    simp [e, k.property]
  refine ⟨s, inferInstance, a, U, Fintype.card_subtype_lt (x := j) (by simp),
    fun k => rats.mul_mem (rats.div_mem hr hc) (he k), ?_, ?_, ?_⟩
  · intro x y h
    funext k
    rw [← rest x k, ← rest y k, h]
  · intro y hy k
    have hp (l) : put y l ∈ rats := by
      rw [put_eq]
      split
      · exact hy _
      · exact rats.zero_mem
    rw [formula]
    exact rats.sub_mem (hp k) (rats.mul_mem (rats.div_mem (hl _ hp) hc) (he k))
  · intro x hx
    let y : s → ℝ := fun k => x k
    refine ⟨y, ?_⟩
    have split : x = put y + x j • e := by
      funext k
      rw [Pi.add_apply, put_eq, Pi.smul_apply]
      by_cases h : k = j
      · subst k; simp [e]
      · simp [h, y, e]
    have eq : A.lhs i (put y) + x j * c = A.rhs i := by
      simpa only [map_add, map_smul, smul_eq_mul] using
        (congrArg (A.lhs i) split.symm).trans hx
    rw [formula]
    have ratio : A.rhs i / c - A.lhs i (put y) / c = x j := by
      rw [← sub_div, div_eq_iff (show c ≠ 0 from hj)]
      linarith
    unfold a
    rw [show A.rhs i / c = x j + A.lhs i (put y) / c from sub_eq_iff_eq_add.mp ratio,
      add_smul]
    exact split.trans (by abel)

/-- Affine reduction of a bounded nonempty rational domain. The map is
injective and covers every feasible point, so integrality of any designated
original coordinates can still be imposed on the lifted point. -/
theorem chart {n : Type u} [Fintype n] (A : Rows κ (n → ℝ)) (hr : ∀ i, A.rhs i ∈ rats)
    (hl : ∀ i x, (∀ j, x j ∈ rats) → A.lhs i x ∈ rats)
    (hne : A.domain.Nonempty) (hb : Bornology.IsBounded A.domain) :
    ∃ (d : Type u) (_ : Fintype d) (p : n → ℝ) (T : (d → ℝ) →L[ℝ] (n → ℝ)),
      p ∈ A.domain ∧ (∀ i, p i ∈ rats) ∧ Function.Injective T ∧
      (∀ x, (∀ i, x i ∈ rats) → ∀ j, T x j ∈ rats) ∧
      (∀ w ∈ A.domain, ∃ y, w = p + T y) ∧
      (interior (A.pull p T).domain).Nonempty ∧ Bornology.IsBounded (A.pull p T).domain := by
  classical
  by_cases hf : (interior A.domain).Nonempty
  · have dense : DenseRange (fun v : n → ℚ => fun j => (v j : ℝ)) :=
      DenseRange.piMap (fun _ => Rat.denseRange_cast)
    obtain ⟨q,hq⟩ := dense.exists_mem_open isOpen_interior hf
    let p : n → ℝ := fun j => q j
    let T := ContinuousLinearMap.id ℝ (n → ℝ)
    have ht : Function.Injective T := fun _ _ h => h
    refine ⟨n, inferInstance, p, T, interior_subset hq, fun i => ⟨q i, by simp [p]⟩,
      ht, fun _ h => h, fun w _ => ⟨w-p, by simp [T]⟩, ?_, A.pull_bounded hb p ht⟩
    have hc : Continuous (fun x => p + T x) := continuous_const.add T.continuous
    refine ⟨0, mem_interior_iff_mem_nhds.mpr ?_⟩
    have hmem : p + T 0 ∈ interior A.domain := by simpa using hq
    exact Filter.mem_of_superset (hc.continuousAt (x := 0) (mem_interior_iff_mem_nhds.mp hmem))
      fun y hy => (A.mem_pull p T y).mpr hy
  have tight : ∃ i, A.lhs i ≠ 0 ∧ ∀ x ∈ A.domain, A.lhs i x = A.rhs i := by
    by_contra! h
    exact hf (A.full hne fun i hi => by
      obtain ⟨x,hx,hne'⟩ := h i hi
      exact ⟨x,hx,lt_of_le_of_ne (hx i) hne'⟩)
  obtain ⟨i,hi,htight⟩ := tight
  obtain ⟨s,fs,a,U,hcard,ha,hu,hrat,solve⟩ := A.pivot i hi (hr i) (hl i)
  have hne' : (A.pull a U).domain.Nonempty := by
    obtain ⟨x,hx⟩ := hne
    obtain ⟨y,rfl⟩ := solve x (htight x hx)
    exact ⟨y, (A.mem_pull a U y).mpr hx⟩
  obtain ⟨h₁,h₂⟩ := A.pull_rational hr hl ha hrat
  obtain ⟨d,fd,p,T,hp,hpr,ht,htr,hcov,hfull,hb'⟩ :=
    chart (A.pull a U) h₁ h₂ hne' (A.pull_bounded hb a hu)
  have eq (y : d → ℝ) : a + U (p + T y) = (a + U p) + U.comp T y := by
    rw [map_add, ← add_assoc]; rfl
  have same : (A.pull (a + U p) (U.comp T)).domain = ((A.pull a U).pull p T).domain := by
    ext y
    rw [mem_pull, mem_pull, mem_pull, eq]
  refine ⟨d,fd,a + U p,U.comp T,(A.mem_pull a U p).mp hp,
    fun j => rats.add_mem (ha j) (hrat p hpr j), hu.comp ht,
    fun x hx => hrat _ (htr x hx), ?_, same.symm ▸ hfull, same.symm ▸ hb'⟩
  intro w hw
  obtain ⟨x,rfl⟩ := solve w (htight w hw)
  obtain ⟨y,rfl⟩ := hcov x ((A.mem_pull a U x).mpr hw)
  exact ⟨y, eq y⟩
termination_by Fintype.card n
decreasing_by exact hcard

end Model.Rows
end Minlp.ReachableCurvature
