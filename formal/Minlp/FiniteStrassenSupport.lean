module

public import Minlp.CompatibleLaws
public import Minlp.FiniteFarkas

@[expose] public section

/-!
# Supporting slabs for common-factor laws

The polyhedral tests in `report/theory/common-factor-compatible-laws/method.tex`.
Restrict to the supporting hyperplanes through the prescribed mean, compute
chord lengths by row ratios, and certify a common normal by nonnegative
multipliers on active rows. A slab valid on the whole leaf set gives an
affine anchor bound for every choice of moments.
-/

noncomputable section
namespace Minlp.CompatibleLaws
open Minlp.AnchorEnvelope Finset
open scoped Topology

variable {E : Type*} [AddCommGroup E] [Module ℝ E]
    {P : Set E} {q Δ w : E} {a b m u v : ℝ} {μ : Law}

/-- Intersect P with every supporting hyperplane through the leaf mean. -/
def activeFace (P : Set E) (q : E) : Set E :=
  {y | y ∈ P ∧ ∀ L : E →ₗ[ℝ] ℝ, (∀ z ∈ P, L z ≤ L q) → L y = L q}

/-- Every positive-mass leaf already lies on the face. Replace any zero-mass
leaves by the prescribed mean, preserving the scalar law and both moments. -/
theorem restrict_face (hq : q ∈ P) :
    Coupled μ P a b m q w ↔ Coupled μ (activeFace P q) a b m q w := by
  constructor
  · rintro ⟨valid,ht,hm,Y,hY,hmean,hmul⟩
    let Z i := if μ.p i = 0 then q else Y i
    refine ⟨valid,ht,hm,Z,fun i => ?_,?_,?_⟩
    · by_cases hi : μ.p i = 0
      · simp only [Z,hi,↓reduceIte]
        exact ⟨hq,fun _ _ => rfl⟩
      simp only [Z,hi,↓reduceIte]
      refine ⟨hY i,fun L hL => ?_⟩
      have e := congrArg L hmean
      simp only [map_sum,map_smul,smul_eq_mul] at e
      unfold Law.total at ht
      have ez : ∑ j, μ.p j * (L q - L (Y j)) = 0 := by
        simp_rw [mul_sub,sum_sub_distrib,← sum_mul,ht,e,one_mul,sub_self]
      have z := (sum_eq_zero_iff_of_nonneg (fun j _ =>
        mul_nonneg (valid j).1 (sub_nonneg.mpr (hL _ (hY j))))).mp ez i (mem_univ _)
      exact (sub_eq_zero.mp ((mul_eq_zero.mp z).resolve_left hi)).symm
    · refine Eq.trans (sum_congr rfl fun i _ => ?_) hmean
      by_cases hi : μ.p i = 0 <;> simp [Z,hi]
    · refine Eq.trans (sum_congr rfl fun i _ => ?_) hmul
      by_cases hi : μ.p i = 0 <;> simp [Z,hi]
  · rintro ⟨valid,ht,hm,Y,hY,hmean,hmul⟩
    exact ⟨valid,ht,hm,Y,fun i => (hY i).1,hmean,hmul⟩

theorem Coupled.face_span (h : Coupled μ P a b m q (m • q + Δ)) (hq : q ∈ P) :
    Δ ∈ Submodule.span ℝ ((fun y => y-q) '' activeFace P q) :=
  ((restrict_face hq).mp h).span

variable {ι : Type*} {A : ι → E →ₗ[ℝ] ℝ} {d : ι → ℝ}

/-- In either direction, the admissible nonnegative steps are exactly those
bounded by every positive-rate ratio. Opposing rows can encode equalities. -/
theorem chord_step (rows : ∀ z, z ∈ P ↔ ∀ i, A i z ≤ d i) (hq : q ∈ P) (hu : 0 ≤ u) :
    q + u • Δ ∈ P ↔ ∀ i, 0 < A i Δ → u ≤ (d i - A i q) / A i Δ := by
  simp only [rows,map_add,map_smul,smul_eq_mul]
  constructor
  · intro h i hi
    exact (le_div_iff₀ hi).mpr (by linarith only [h i])
  · intro h i
    rcases le_or_gt (A i Δ) 0 with hi | hi
    · exact (add_le_of_nonpos_right (mul_nonpos_of_nonneg_of_nonpos hu hi)).trans
        ((rows _).mp hq i)
    linarith only [(le_div_iff₀ hi).mp (h i hi)]

variable [Fintype ι]

/-- For a bounded row description and a nonzero direction in the span of
the face, some positive-rate row attains the positive maximum step. Apply
this also to -Δ to obtain both ends of the chord. -/
theorem chord_length (rows : ∀ z, z ∈ P ↔ ∀ i, A i z ≤ d i)
    (bounded : ∀ x, (∀ i, A i x ≤ 0) → x = 0) (hq : q ∈ P) (hne : Δ ≠ 0)
    (hspan : Δ ∈ Submodule.span ℝ ((fun y => y-q) '' activeFace P q)) :
    ∃ i, 0 < A i Δ ∧ 0 < (d i - A i q) / A i Δ ∧
      IsGreatest {t : ℝ | 0 ≤ t ∧ q + t • Δ ∈ P} ((d i - A i q) / A i Δ) := by
  classical
  obtain ⟨j,hj⟩ : ∃ j, 0 < A j Δ := by
    by_contra! h
    exact hne (bounded _ h)
  let rates := univ.filter (fun i => 0 < A i Δ)
  obtain ⟨i,hi,hmin⟩ := exists_min_image rates (fun k => (d k - A k q) / A k Δ)
    ⟨j,mem_filter.mpr ⟨mem_univ _,hj⟩⟩
  have hpos := (mem_filter.mp hi).2
  have slack := ((rows _).mp hq i).lt_of_ne fun he => by
    have hker : Submodule.span ℝ ((fun y => y-q) '' activeFace P q) ≤ LinearMap.ker (A i) := by
      apply Submodule.span_le.mpr
      rintro _ ⟨y,hy,rfl⟩
      apply LinearMap.mem_ker.mpr
      rw [map_sub,hy.2 (A i) (fun z hz => ((rows _).mp hz i).trans_eq he.symm),sub_self]
    exact hpos.ne' (LinearMap.mem_ker.mp (hker hspan))
  have step := div_pos (sub_pos.mpr slack) hpos
  refine ⟨i,hpos,step,⟨step.le,(chord_step rows hq step.le).mpr fun k hk =>
    hmin k (mem_filter.mpr ⟨mem_univ _,hk⟩)⟩,fun t ht => ?_⟩
  exact (chord_step rows hq ht.1).mp ht.2 i hpos

/-- The active rows at y generate this linear functional with nonnegative weights. -/
def ActiveNormal (A : ι → E →ₗ[ℝ] ℝ) (d : ι → ℝ) (y : E) (L : E →ₗ[ℝ] ℝ) : Prop :=
  ∃ r : ι → ℝ, (∀ i, 0 ≤ r i) ∧ (∀ i, r i * (d i - A i y) = 0) ∧
    ∀ z, L z = ∑ i, r i * A i z

private theorem normal_iff {y : E} (rows : ∀ z, z ∈ P ↔ ∀ i, A i z ≤ d i)
    (hy : y ∈ P) (L : E →ₗ[ℝ] ℝ) :
    (∀ z ∈ P, L z ≤ L y) ↔ ActiveNormal A d y L := by
  constructor
  · intro h
    apply finite_farkas A (fun i => d i - A i y)
    intro x hx
    have slacks : ∀ᶠ t : ℝ in 𝓝[>] 0, ∀ i, 0 ≤ d i - A i y + t * A i x :=
      Filter.eventually_all.mpr fun i =>
        small_step _ _ (sub_nonneg.mpr ((rows _).mp hy i)) (hx i)
    obtain ⟨t,ht,hpos⟩ := (slacks.and
      (show ∀ᶠ t : ℝ in 𝓝[>] 0, 0 < t from self_mem_nhdsWithin)).exists
    have hs : y - t • x ∈ P := by
      rw [rows]
      intro i
      rw [map_sub,map_smul,smul_eq_mul]
      linarith only [ht i]
    have he := h _ hs
    rw [map_sub,map_smul,smul_eq_mul] at he
    exact nonneg_of_mul_nonneg_right (by linarith only [he] : 0 ≤ t * L x) hpos
  · rintro ⟨r,hr,hs,he⟩ z hz
    rw [he,he]
    refine sum_le_sum fun i _ => ?_
    have h := hs i
    rw [mul_sub] at h
    exact (mul_le_mul_of_nonneg_left ((rows _).mp hz i) (hr i)).trans_eq
      (sub_eq_zero.mp h)

/-- The normalized supporting-slab condition is equivalent to two systems of
active-row multipliers sharing the same normal, with opposite signs. -/
theorem support_iff (rows : ∀ z, z ∈ P ↔ ∀ i, A i z ≤ d i)
    (h₀ : q-v • Δ ∈ P) (h₁ : q+u • Δ ∈ P) :
    (∃ L : E →ₗ[ℝ] ℝ, L Δ = 1 ∧ ∀ z ∈ P, L (q-v • Δ) ≤ L z ∧ L z ≤ L (q+u • Δ)) ↔
      ∃ L : E →ₗ[ℝ] ℝ, L Δ = 1 ∧
        ActiveNormal A d (q-v • Δ) (-L) ∧ ActiveNormal A d (q+u • Δ) L := by
  simp only [← normal_iff rows h₀,← normal_iff rows h₁,LinearMap.neg_apply,
    neg_le_neg_iff,forall_and]

/-- The expected interpolation of the lines k*x+c and l*x+d by a selector
L(y)-s. For a fixed slab and lines this is affine in the three moments. -/
def slabValue (L : E →ₗ[ℝ] ℝ) (s k c l d m : ℝ) (q w : E) : ℝ :=
  k*m + c + (l-k)*(L w - s*m) + (d-c)*(L q - s)

/-- This cut applies to every compatible moment tuple whenever the slab holds
on the full leaf set. Each line need only be a minorant on the scalar interval. -/
theorem Coupled.slab_bound {L : E →ₗ[ℝ] ℝ} {s k c l d : ℝ} {φ : ℝ → ℝ}
    (h : Coupled μ P a b m q w) (slab : ∀ y ∈ P, s ≤ L y ∧ L y ≤ s + 1)
    (lo : ∀ x ∈ Set.Icc a b, k*x+c ≤ φ x) (hi : ∀ x ∈ Set.Icc a b, l*x+d ≤ φ x) :
    slabValue L s k c l d m q w ≤ μ.expect φ := by
  obtain ⟨valid,ht,hm,Y,hY,hq,hw⟩ := h
  have qeq := congrArg L hq
  have weq := congrArg L hw
  simp only [map_sum,map_smul,smul_eq_mul] at qeq weq
  unfold Law.total at ht
  unfold Law.mean at hm
  let θ i := L (Y i) - s
  have wt : ∑ i, μ.p i * θ i = L q - s := by
    simp only [θ,mul_sub,sum_sub_distrib,← sum_mul,ht,one_mul,qeq]
  have wtX : ∑ i, μ.p i * μ.x i * θ i = L w - s*m := by
    simp only [θ,mul_sub,sum_sub_distrib,← sum_mul,hm,weq,mul_comm m s]
  calc
    _ = ∑ i, (k * (μ.p i * μ.x i) + c * μ.p i +
          (l-k) * (μ.p i * μ.x i * θ i) + (d-c) * (μ.p i * θ i)) := by
      simp only [slabValue,sum_add_distrib,← mul_sum,wt,wtX,hm,ht,mul_one]
    _ ≤ μ.expect φ := by
      refine sum_le_sum fun i _ => ?_
      have hθ : 0 ≤ θ i := sub_nonneg.mpr (slab _ (hY i)).1
      have hc : 0 ≤ 1 - θ i := by unfold θ; linarith only [(slab _ (hY i)).2]
      have le : (1-θ i)*(k*μ.x i+c) + θ i*(l*μ.x i+d) ≤ φ (μ.x i) := by
        apply le_trans (add_le_add (mul_le_mul_of_nonneg_left (lo _ (valid i).2) hc)
          (mul_le_mul_of_nonneg_left (hi _ (valid i).2) hθ))
        exact le_of_eq (by ring)
      exact le_trans (le_of_eq (by ring)) (mul_le_mul_of_nonneg_left le (valid i).1)

/-- Normalize the supporting slab to width one. Lines touching at the two
scalar locations give exactly the least anchor value from `Supported.interval`. -/
theorem slab_tight {L : E →ₗ[ℝ] ℝ} {k c l d : ℝ} {φ : ℝ → ℝ}
    (hu : 0 < u) (hv : 0 < v) (dir : L Δ = 1)
    (slab : ∀ y ∈ P, L (q-v • Δ) ≤ L y ∧ L y ≤ L (q+u • Δ))
    (lo : k*(m-1/u)+c = φ (m-1/u)) (hi : l*(m+1/v)+d = φ (m+1/v)) :
    let F := (u+v)⁻¹ • L
    let s := F (q-v • Δ)
    (∀ y ∈ P, s ≤ F y ∧ F y ≤ s+1) ∧
      slabValue F s k c l d m q (m • q + Δ) =
        v/(u+v)*φ (m+1/v) + (1-v/(u+v))*φ (m-1/u) := by
  have hs := add_pos hu hv
  dsimp only
  constructor
  · intro y hy
    have he : ((u+v)⁻¹ • L) (q+u • Δ) = ((u+v)⁻¹ • L) (q-v • Δ) + 1 := by
      simp only [LinearMap.smul_apply,map_add,map_sub,map_smul,smul_eq_mul,dir]
      field_simp
      ring
    rw [← he]
    exact ⟨mul_le_mul_of_nonneg_left (slab _ hy).1 (inv_pos.mpr hs).le,
      mul_le_mul_of_nonneg_left (slab _ hy).2 (inv_pos.mpr hs).le⟩
  · simp only [slabValue,LinearMap.smul_apply,map_add,map_sub,map_smul,
      smul_eq_mul,dir,← lo,← hi]
    field_simp
    ring

end Minlp.CompatibleLaws
