module

public import Minlp.CompatibleLaws
public import Minlp.CompactHull
public import Mathlib.Analysis.Convex.Integral
public import Mathlib.MeasureTheory.Measure.HasOuterApproxClosed

@[expose] public section

/-!
# Scalar laws of arbitrary joint representations on compact leaf sets

For each continuous test function, a finite graph representation preserves
its expectation, the square and all the prescribed moments. At the least
square this determines the entire scalar marginal, even when the original
joint distribution has infinite support.
-/

noncomputable section
namespace Minlp.CompatibleLaws

open MeasureTheory Set Minlp.AnchorEnvelope

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
  [FiniteDimensional ℝ E] [MeasurableSpace E] [BorelSpace E]
  {π : Measure (ℝ × E)} [IsProbabilityMeasure π] {P : Set E}
  {q w Δ : E} {a b m u v r : ℝ}

/-- The coordinates of the joint distribution are the scalar and the leaf vector. -/
structure Represents (π : Measure (ℝ × E)) (P : Set E) (a b m : ℝ) (q w : E) : Prop where
  compact : IsCompact P
  support : ∀ᵐ z ∂π, z ∈ Icc a b ×ˢ P
  mean : (∫ z, z.1 ∂π) = m
  leaf : (∫ z, z.2 ∂π) = q
  product : (∫ z, z.1 • z.2 ∂π) = w

omit [FiniteDimensional ℝ E] in
private theorem Represents.integrable (h : Represents π P a b m q w)
    {G : Type*} [NormedAddCommGroup G] {g : ℝ × E → G}
    (hg : ContinuousOn g (Icc a b ×ˢ P)) : Integrable g π := by
  have hi := hg.integrableOn_compact (μ := π) (isCompact_Icc.prod h.compact)
  rwa [IntegrableOn, Measure.restrict_eq_self_of_ae_mem h.support] at hi

/-- Reduce to a finite combination while keeping both the square and a test function. -/
theorem Represents.reduce (h : Represents π P a b m q w)
    {f : ℝ → ℝ} (hf : ContinuousOn f (Icc a b)) :
    ∃ μ : Law, Coupled μ P a b m q w ∧ μ.expect (·^2) = (∫ z, z.1^2 ∂π) ∧
      μ.expect f = ∫ z, f z.1 ∂π := by
  have := FiniteDimensional.complete ℝ E
  let D := Icc a b ×ˢ P
  let F : ℝ × E → ℝ × E × E × ℝ × ℝ :=
    fun z => (z.1, z.2, z.1 • z.2, z.1^2, f z.1)
  have hc : IsCompact D := isCompact_Icc.prod h.compact
  have cf : ContinuousOn (fun z : ℝ × E => f z.1) D :=
    hf.comp continuous_fst.continuousOn (fun _ hz => hz.1)
  have cxy : Continuous (fun z : ℝ × E => z.1 • z.2) := continuous_fst.smul continuous_snd
  have csq : Continuous (fun z : ℝ × E => z.1^2) := continuous_fst.pow 2
  have hF : IsCompact (F '' D) := hc.image_of_continuousOn
    (continuous_fst.continuousOn.prodMk (continuous_snd.continuousOn.prodMk
      (cxy.continuousOn.prodMk (csq.continuousOn.prodMk cf))))
  have ix := h.integrable continuous_fst.continuousOn
  have iy := h.integrable continuous_snd.continuousOn
  have iw := h.integrable cxy.continuousOn
  have isq := h.integrable csq.continuousOn
  have ig := h.integrable cf
  have hs : ∀ᵐ z ∂π, F z ∈ convexHull ℝ (F '' D) :=
    h.support.mono fun z hz => subset_convexHull ℝ _ ⟨z, hz, rfl⟩
  have hh := (convex_convexHull ℝ _).integral_mem
    (Minlp.isCompact_convexHull hF).isClosed hs
    (ix.prodMk (iy.prodMk (iw.prodMk (isq.prodMk ig))))
  unfold F at hh
  rw [integral_pair ix (iy.prodMk (iw.prodMk (isq.prodMk ig))),
    integral_pair iy (iw.prodMk (isq.prodMk ig)), integral_pair iw (isq.prodMk ig),
    integral_pair isq ig, h.mean, h.leaf, h.product] at hh
  obtain ⟨ι, _, p, z, hp, ht, hz, he⟩ := mem_convexHull_iff_exists_fintype.mp hh
  choose X hX hG using hz
  simp_rw [← hG] at he
  let e := (Fintype.equivFin ι).symm
  let μ : Law := ⟨Fintype.card ι, fun i => p (e i), fun i => (X (e i)).1⟩
  refine ⟨μ, ⟨fun i => ⟨hp _, (hX _).1⟩, (e.sum_comp p).trans ht, ?_,
    fun i => (X (e i)).2, fun i => (hX _).2, ?_, ?_⟩, ?_, ?_⟩
  · refine (e.sum_comp fun i => p i * (X i).1).trans ?_
    simpa [Prod.fst_sum] using congrArg Prod.fst he
  · refine (e.sum_comp fun i => p i • (X i).2).trans ?_
    simpa [Prod.fst_sum, Prod.snd_sum] using congrArg (fun y => y.2.1) he
  · refine (e.sum_comp fun i => (p i * (X i).1) • (X i).2).trans ?_
    simpa [Prod.fst_sum, Prod.snd_sum, mul_smul] using congrArg (fun y => y.2.2.1) he
  · refine (e.sum_comp fun i => p i * (X i).1^2).trans ?_
    simpa [Prod.fst_sum, Prod.snd_sum] using congrArg (fun y => y.2.2.2.1) he
  · refine (e.sum_comp fun i => p i * f (X i).1).trans ?_
    simpa [Prod.snd_sum] using congrArg (fun y => y.2.2.2.2) he

/-- The supported chord gives the same convex-order bound for any joint measure. -/
theorem Represents.chord_bounds (h : Represents π P a b m q (m • q + Δ))
    (hc : Supported P q Δ u v) (hab : a < b) {f : ℝ → ℝ}
    (hf : ContinuousOn f (Icc a b)) (hconv : ConvexOn ℝ (Icc a b) f) :
    a ≤ m - 1/u ∧ m - 1/u < m + 1/v ∧ m + 1/v ≤ b ∧
      v/(u+v)*f (m+1/v) + (1-v/(u+v))*f (m-1/u) ≤ (∫ z, f z.1 ∂π) ∧
      (∫ z, f z.1 ∂π) ≤ secantValue a b m f := by
  obtain ⟨μ, hμ, _, he⟩ := h.reduce hf
  exact (hc.interval hab hconv).mp ⟨μ, hμ, he⟩

/-- Every feasible joint measure at the center has covariance in the requisite span.
The gauge gives the same convex-order bound without restricting the support size. -/
theorem Represents.center_bounds {ι : Type*} [Fintype ι] {A : ι → E →ₗ[ℝ] ℝ} {d : ι → ℝ}
    (h : Represents π P a b m q (m • q + Δ))
    (hc : SymmetricRows P q A d) (hg : Gauge P q Δ r) (hab : a < b)
    {f : ℝ → ℝ} (hf : ContinuousOn f (Icc a b)) (hconv : ConvexOn ℝ (Icc a b) f) :
    Δ ∈ Submodule.span ℝ ((fun y => y-q) '' P) ∧
      a ≤ m-r ∧ m-r ≤ m+r ∧ m+r ≤ b ∧
      (f (m-r)+f (m+r))/2 ≤ (∫ z, f z.1 ∂π) ∧ (∫ z, f z.1 ∂π) ≤ secantValue a b m f := by
  obtain ⟨μ, hμ, _, he⟩ := h.reduce hf
  exact ⟨hμ.span, (hc.center_interval hμ.span hg hab hconv).mp ⟨μ, hμ, he⟩⟩

/-- For zero covariance the least expectation is the value at the scalar mean. -/
theorem Represents.constant_bounds (h : Represents π P a b m q (m • q))
    (hq : q ∈ P) (hab : a < b) {f : ℝ → ℝ}
    (hf : ContinuousOn f (Icc a b)) (hconv : ConvexOn ℝ (Icc a b) f) :
    m ∈ Icc a b ∧ f m ≤ (∫ z, f z.1 ∂π) ∧ (∫ z, f z.1 ∂π) ≤ secantValue a b m f := by
  obtain ⟨μ, hμ, _, he⟩ := h.reduce hf
  exact (constant_interval hq hab hconv).mp ⟨μ, hμ, he⟩

private theorem Represents.lift_square (h : Represents π P a b m q w)
    {p x y V : ℝ} (hp : 0 ≤ p) (hp' : p ≤ 1)
    (finite : ∀ μ : Law, Coupled μ P a b m q w →
      V ≤ μ.expect (·^2) ∧ (μ.expect (·^2) = V →
        ∀ g : ℝ → ℝ, μ.expect g = p*g x + (1-p)*g y)) :
    V ≤ (∫ z, z.1^2 ∂π) ∧ ((∫ z, z.1^2 ∂π) = V →
      π.map Prod.fst = ENNReal.ofReal p • Measure.dirac x +
        ENNReal.ofReal (1-p) • Measure.dirac y) := by
  constructor
  · obtain ⟨μ, hμ, hs, _⟩ := h.reduce continuous_id.continuousOn
    exact (finite μ hμ).1.trans_eq hs
  intro he
  have : IsFiniteMeasure (ENNReal.ofReal p • Measure.dirac x +
      ENNReal.ofReal (1-p) • Measure.dirac y) :=
    ⟨by simp [ENNReal.add_lt_top]⟩
  apply ext_of_forall_integral_eq_of_IsFiniteMeasure
  intro f
  obtain ⟨μ, hμ, hs, hf⟩ := h.reduce f.continuous.continuousOn
  rw [integral_map measurable_fst.aemeasurable f.continuous.aestronglyMeasurable,
    integral_add_measure
      ((integrable_dirac enorm_lt_top).smul_measure ENNReal.ofReal_ne_top)
      ((integrable_dirac enorm_lt_top).smul_measure ENNReal.ofReal_ne_top),
    integral_smul_measure, integral_smul_measure, integral_dirac, integral_dirac,
    ENNReal.toReal_ofReal hp, ENNReal.toReal_ofReal (sub_nonneg.mpr hp')]
  exact hf.symm.trans ((finite μ hμ).2 (hs.trans he) f)

/-- Equality in the square bound fixes the entire scalar marginal on a supported chord. -/
theorem Represents.chord_law (h : Represents π P a b m q (m • q + Δ))
    (hc : Supported P q Δ u v) :
    m^2 + 1/(u*v) ≤ (∫ z, z.1^2 ∂π) ∧ ((∫ z, z.1^2 ∂π) = m^2 + 1/(u*v) →
      π.map Prod.fst = ENNReal.ofReal (v/(u+v)) • Measure.dirac (m+1/v) +
        ENNReal.ofReal (1-v/(u+v)) • Measure.dirac (m-1/u)) := by
  have hs := add_pos hc.upos hc.vpos
  exact h.lift_square (div_pos hc.vpos hs).le
    ((div_le_one hs).mpr (le_add_of_nonneg_left hc.upos.le)) (fun _ hμ => hc.square hμ)

/-- At the center the scalar marginal assigns equal weights to the two locations. -/
theorem Represents.center_law {ι : Type*} [Fintype ι] {A : ι → E →ₗ[ℝ] ℝ} {d : ι → ℝ}
    (h : Represents π P a b m q (m • q + Δ))
    (hc : SymmetricRows P q A d) (hg : Gauge P q Δ r) :
    m^2 + r^2 ≤ (∫ z, z.1^2 ∂π) ∧ ((∫ z, z.1^2 ∂π) = m^2 + r^2 →
      π.map Prod.fst = ENNReal.ofReal (1/2) • Measure.dirac (m-r) +
        ENNReal.ofReal (1/2) • Measure.dirac (m+r)) := by
  have e : 1-(1:ℝ)/2 = 1/2 := by ring
  have hfinite (μ : Law) (hμ : Coupled μ P a b m q (m • q + Δ)) :
      m^2 + r^2 ≤ μ.expect (·^2) ∧ (μ.expect (·^2) = m^2 + r^2 →
        ∀ g : ℝ → ℝ, μ.expect g = 1/2*g (m-r) + (1-1/2)*g (m+r)) := by
    obtain ⟨hl, he⟩ := hc.center_square hg hμ
    refine ⟨hl, fun hv g => ?_⟩
    rw [he hv g]
    ring
  simpa only [e] using h.lift_square (p := 1/2) (by norm_num) (by norm_num) hfinite

/-- At zero covariance equality forces the scalar to be constant almost surely. -/
theorem Represents.constant_law (h : Represents π P a b m q (m • q)) (hq : q ∈ P) :
    m^2 ≤ (∫ z, z.1^2 ∂π) ∧ ((∫ z, z.1^2 ∂π) = m^2 → π.map Prod.fst = Measure.dirac m) := by
  have he := h.lift_square (p := 1) (x := m) (y := m) (V := m^2)
    zero_le_one le_rfl (fun μ hμ => by simpa using constant_square hq hμ)
  simpa using he

end Minlp.CompatibleLaws
