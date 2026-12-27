module

public import Minlp.AnchorEnvelope
public import Minlp.CompactHull
public import Mathlib.Analysis.Convex.Integral
public import Mathlib.MeasureTheory.Integral.DominatedConvergence
public import Mathlib.MeasureTheory.SpecificCodomains.Pi

@[expose] public section

/-!
# Arbitrary scalar laws for the common-factor anchor hull

A measurable fraction of each scalar value describes one leaf. An upper tail
selects the largest first moment at fixed mass, including when an atom has to
be split. The complement of a second tail gives the smallest moment. We then
compare every compatible probability law with the finite envelope law.
-/

namespace Minlp.AnchorEnvelope.Scalar
noncomputable section

open MeasureTheory Filter Set Topology

variable {μ : Measure ℝ} [IsProbabilityMeasure μ] {a b m q w : ℝ} {θ η : ℝ → ℝ}

def call (μ : Measure ℝ) (s : ℝ) : ℝ := ∫ x, max (x-s) 0 ∂μ

/-- A leaf may take any measurable value in its box at each scalar value. -/
def Fraction (θ : ℝ → ℝ) : Prop := Measurable θ ∧ ∀ x, θ x ∈ Icc (0 : ℝ) 1

def Select (μ : Measure ℝ) (q w : ℝ) : Prop :=
  ∃ θ : ℝ → ℝ, Fraction θ ∧ (∫ x, θ x ∂μ) = q ∧ (∫ x, x * θ x ∂μ) = w

private lemma Fraction.norm_le (h : Fraction θ) (x : ℝ) : ‖θ x‖ ≤ 1 := by
  rw [Real.norm_eq_abs, abs_of_nonneg (h.2 x).1]
  exact (h.2 x).2

private lemma Fraction.integrable (h : Fraction θ) : Integrable θ μ :=
  (integrable_const (1 : ℝ)).mono' h.1.aestronglyMeasurable (ae_of_all _ h.norm_le)

private lemma integrable_scalar (hs : ∀ᵐ x ∂μ, x ∈ Icc a b) : Integrable (fun x => x) μ := by
  have h := continuousOn_id.integrableOn_compact (μ := μ) (isCompact_Icc (a := a) (b := b))
  rwa [IntegrableOn, Measure.restrict_eq_self_of_ae_mem hs] at h

private lemma Fraction.moment (h : Fraction θ) (hs : ∀ᵐ x ∂μ, x ∈ Icc a b) :
    Integrable (fun x => x * θ x) μ :=
  (integrable_scalar hs).mul_bdd h.1.aestronglyMeasurable (ae_of_all _ h.norm_le)

private lemma integrable_call (hs : ∀ᵐ x ∂μ, x ∈ Icc a b) (s : ℝ) :
    Integrable (fun x => max (x-s) 0) μ :=
  ((integrable_scalar hs).sub (integrable_const s)).sup (integrable_const (0 : ℝ))

private lemma indicator_fraction {A : Set ℝ} (hA : MeasurableSet A) :
    Fraction (A.indicator (1 : ℝ → ℝ)) := by
  refine ⟨(measurable_const (a := (1 : ℝ))).indicator hA, fun x => ?_⟩
  by_cases hx : x ∈ A <;> simp [indicator, hx]

private lemma tail_limit {l : Filter ℝ} [l.IsCountablyGenerated] {A : Set ℝ}
    (hA : MeasurableSet A) (h : ∀ x, ∀ᶠ t in l, t < x ↔ x ∈ A) :
    Tendsto (fun t => μ.real (Ioi t)) l (𝓝 (μ.real A)) := by
  simp_rw [← integral_indicator_one measurableSet_Ioi, ← integral_indicator_one hA]
  refine tendsto_integral_filter_of_dominated_convergence (fun _ => 1)
    (Eventually.of_forall fun _ => (indicator_fraction measurableSet_Ioi).1.aestronglyMeasurable)
    (Eventually.of_forall fun _ => ae_of_all _ (indicator_fraction measurableSet_Ioi).norm_le)
    (integrable_const _) (ae_of_all _ fun x => tendsto_const_nhds.congr' ?_)
  filter_upwards [h x] with t ht
  by_cases hx : x ∈ A
  · rw [indicator_of_mem hx, indicator_of_mem (show x ∈ Ioi t from ht.mpr hx)]
  · rw [indicator_of_notMem hx, indicator_of_notMem (show x ∉ Ioi t from mt ht.mp hx)]

/-- A quantile threshold, with the endpoint masses zero and one allowed. -/
theorem threshold (hs : ∀ᵐ x ∂μ, x ∈ Icc a b) (hab : a ≤ b) (hq : q ∈ Icc (0 : ℝ) 1) :
    ∃ s ∈ Icc a b, μ.real (Ioi s) ≤ q ∧ q ≤ μ.real (Ici s) := by
  let T := {t : ℝ | a ≤ t ∧ μ.real (Ioi t) ≤ q}
  have hb : b ∈ T := by
    refine ⟨hab, ?_⟩
    have hzero : μ (Ioi b) = 0 := by
      rw [← measure_empty (μ := μ)]
      apply measure_congr
      filter_upwards [hs] with x hx
      exact propext (iff_of_false (not_lt.mpr hx.2) (notMem_empty x))
    simpa [Measure.real, hzero] using hq.1
  have hn : T.Nonempty := ⟨b, hb⟩
  have hd : a ∈ lowerBounds T := fun _ ht => ht.1
  let s := sInf T
  refine ⟨s, ⟨le_csInf hn hd, csInf_le ⟨a, hd⟩ hb⟩, ?_, ?_⟩
  · apply le_of_tendsto (tail_limit (l := 𝓝[>] s) measurableSet_Ioi ?_)
    · filter_upwards [self_mem_nhdsWithin] with t ht
      obtain ⟨u, hu, hut⟩ := exists_lt_of_csInf_lt hn ht
      exact (measureReal_mono (Ioi_subset_Ioi hut.le)).trans hu.2
    · intro x
      by_cases hx : s < x
      · filter_upwards [mem_nhdsWithin_of_mem_nhds (gt_mem_nhds hx)] with t ht
        exact iff_of_true ht hx
      · filter_upwards [self_mem_nhdsWithin] with t ht
        exact iff_of_false (not_lt.mpr ((le_of_not_gt hx).trans (le_of_lt ht))) hx
  · apply ge_of_tendsto (tail_limit (l := 𝓝[<] s) measurableSet_Ici ?_)
    · filter_upwards [self_mem_nhdsWithin] with t ht
      by_cases hat : a ≤ t
      · exact le_of_not_gt fun hq' =>
          (not_le.mpr ht) (csInf_le ⟨a, hd⟩ (show t ∈ T from ⟨hat, hq'.le⟩))
      · have hfull : μ (Ioi t) = 1 := by
          rw [← measure_univ (μ := μ)]
          apply measure_congr
          filter_upwards [hs] with x hx
          exact propext (iff_of_true ((lt_of_not_ge hat).trans_le hx.1) (mem_univ x))
        simpa [Measure.real, hfull] using hq.2
    · intro x
      by_cases hx : s ≤ x
      · filter_upwards [self_mem_nhdsWithin] with t ht
        exact iff_of_true (lt_of_lt_of_le ht hx) hx
      · filter_upwards [mem_nhdsWithin_of_mem_nhds (lt_mem_nhds (lt_of_not_ge hx))] with t ht
        exact iff_of_false (not_lt.mpr (le_of_lt ht)) hx

private lemma Fraction.mix {u v : ℝ} (hθ : Fraction θ) (hη : Fraction η)
    (hu : 0 ≤ u) (hv : 0 ≤ v) (huv : u + v = 1) :
    Fraction (fun x => u * θ x + v * η x) := by
  refine ⟨(measurable_const.mul hθ.1).add (measurable_const.mul hη.1), fun x => ?_⟩
  exact convex_Icc (0 : ℝ) 1 (hθ.2 x) (hη.2 x) hu hv huv

omit [IsProbabilityMeasure μ] in
private lemma integral_mix {u v : ℝ} (hθ : Integrable θ μ) (hη : Integrable η μ) :
    (∫ x, u * θ x + v * η x ∂μ) = u * (∫ x, θ x ∂μ) + v * (∫ x, η x ∂μ) := by
  rw [integral_add (hθ.const_mul u) (hη.const_mul v), integral_const_mul, integral_const_mul]

/-- Select every value above the strike and a fraction of the atom at the
strike. The resulting selection saturates the call bound. -/
theorem upper_tail (hs : ∀ᵐ x ∂μ, x ∈ Icc a b) (hab : a ≤ b) (hq : q ∈ Icc (0 : ℝ) 1) :
    ∃ s ∈ Icc a b, ∃ θ : ℝ → ℝ, Fraction θ ∧ (∫ x, θ x ∂μ) = q ∧
      (∀ x < s, θ x = 0) ∧ (∀ x > s, θ x = 1) ∧
      (∫ x, x * θ x ∂μ) = q * s + call μ s := by
  obtain ⟨s, hs', h₁, h₂⟩ := threshold hs hab hq
  have hseg : q ∈ segment ℝ (μ.real (Ioi s)) (μ.real (Ici s)) :=
    (segment_eq_Icc (h₁.trans h₂)).symm ▸ (show q ∈ Icc _ _ from ⟨h₁, h₂⟩)
  obtain ⟨u, v, hu, hv, huv, hq'⟩ := hseg
  let θ := fun x => u * (Ioi s).indicator (1 : ℝ → ℝ) x + v * (Ici s).indicator 1 x
  have hθ : Fraction θ :=
    (indicator_fraction measurableSet_Ioi).mix (indicator_fraction measurableSet_Ici) hu hv huv
  have hmass : (∫ x, θ x ∂μ) = q := by
    unfold θ
    rw [integral_mix (indicator_fraction measurableSet_Ioi).integrable
      (indicator_fraction measurableSet_Ici).integrable,
      integral_indicator_one measurableSet_Ioi, integral_indicator_one measurableSet_Ici]
    exact hq'
  have hlo (x : ℝ) (hx : x < s) : θ x = 0 := by
    simp [θ, indicator, hx.not_ge, hx.not_gt]
  have hhi (x : ℝ) (hx : s < x) : θ x = 1 := by
    simp [θ, indicator, hx, hx.le, huv]
  refine ⟨s, hs', θ, hθ, hmass, hlo, hhi, ?_⟩
  have he (x : ℝ) : x * θ x = θ x * s + max (x-s) 0 := by
    rcases lt_trichotomy x s with hx|hx|hx
    · simp [hlo x hx, max_eq_right (sub_nonpos.mpr hx.le)]
    · simp [hx, mul_comm]
    · rw [hhi x hx, max_eq_left (sub_nonneg.mpr hx.le)]
      ring
  simp_rw [he]
  rw [integral_add (hθ.integrable.mul_const _) (integrable_call hs s),
    integral_mul_const, hmass, call]

private lemma integral_bound {Ω : Type*} [MeasurableSpace Ω] {P : Measure Ω}
    {X Y : Ω → ℝ} (hY : ∀ᵐ x ∂P, Y x ∈ Icc (0 : ℝ) 1)
    (hy : Integrable Y P) (hxy : Integrable (fun x => X x * Y x) P) (s : ℝ)
    (hc : Integrable (fun x => max (X x - s) 0) P) :
    (∫ x, X x * Y x ∂P) - (∫ x, Y x ∂P) * s ≤ ∫ x, max (X x - s) 0 ∂P := by
  rw [← integral_mul_const, ← integral_sub hxy (hy.mul_const _)]
  apply integral_mono_ae (hxy.sub (hy.mul_const _)) hc
  filter_upwards [hY] with x hx
  change X x * Y x - Y x * s ≤ max (X x - s) 0
  rcases le_total (X x) s with h|h
  · exact le_max_of_le_right (by nlinarith [hx.1])
  · exact le_max_of_le_left (by nlinarith [hx.2])

/-- Every selection satisfies every call bound. -/
theorem Select.bound (h : Select μ q w) (hs : ∀ᵐ x ∂μ, x ∈ Icc a b) (s : ℝ) :
    w - q * s ≤ call μ s := by
  obtain ⟨θ, hθ, rfl, rfl⟩ := h
  exact integral_bound (X := fun x => x) (ae_of_all _ hθ.2) hθ.integrable
    (hθ.moment hs) s (integrable_call hs s)

/-- The largest selected moment is the minimum of the shifted calls. -/
theorem maximum_moment (hs : ∀ᵐ x ∂μ, x ∈ Icc a b) (hab : a ≤ b)
    (hq : q ∈ Icc (0 : ℝ) 1) :
    ∃ W : ℝ, IsGreatest {z | Select μ q z} W ∧
      IsLeast ((fun s => q*s + call μ s) '' Icc a b) W := by
  obtain ⟨s, hs', θ, hθ, hmass, _, _, hmom⟩ := upper_tail hs hab hq
  have hw : Select μ q (q*s + call μ s) := ⟨θ, hθ, hmass, hmom⟩
  refine ⟨_, ⟨hw, fun z hz => ?_⟩, ⟨⟨s, hs', rfl⟩, ?_⟩⟩
  · linarith [(show Select μ q z from hz).bound hs s]
  · rintro _ ⟨t, _, rfl⟩
    linarith [hw.bound hs t]

theorem Select.complement (h : Select μ q w) (hs : ∀ᵐ x ∂μ, x ∈ Icc a b)
    (hm : (∫ x, x ∂μ) = m) : Select μ (1-q) (m-w) := by
  obtain ⟨θ, hθ, rfl, rfl⟩ := h
  refine ⟨fun x => 1 - θ x, ⟨measurable_const.sub hθ.1, fun x => ?_⟩, ?_, ?_⟩
  · exact ⟨sub_nonneg.mpr (hθ.2 x).2, sub_le_self _ (hθ.2 x).1⟩
  · rw [integral_sub (integrable_const _) hθ.integrable]
    simp
  · simp_rw [mul_sub, mul_one]
    rw [integral_sub (integrable_scalar hs) (hθ.moment hs), hm]

/-- The smallest moment is the largest lower bound from the complementary calls. -/
theorem minimum_moment (hs : ∀ᵐ x ∂μ, x ∈ Icc a b) (hab : a ≤ b)
    (hm : (∫ x, x ∂μ) = m) (hq : q ∈ Icc (0 : ℝ) 1) :
    ∃ W : ℝ, IsLeast {z | Select μ q z} W ∧
      IsGreatest ((fun s => m - ((1-q)*s + call μ s)) '' Icc a b) W := by
  have hc : 1-q ∈ Icc (0 : ℝ) 1 := ⟨sub_nonneg.mpr hq.2, sub_le_self _ hq.1⟩
  obtain ⟨V, hV, ⟨s, hs', he⟩, hlo⟩ := maximum_moment hs hab hc
  have hw := (show Select μ (1-q) V from hV.1).complement hs hm
  rw [sub_sub_cancel] at hw
  refine ⟨_, ⟨hw, fun z hz => ?_⟩, ⟨⟨s, hs', congrArg (m - ·) he⟩, ?_⟩⟩
  · have h := hV.2 ((show Select μ q z from hz).complement hs hm)
    linarith
  · rintro _ ⟨t, ht, rfl⟩
    exact sub_le_sub_left (hlo ⟨t, ht, rfl⟩) m

private lemma interpolate {w₁ w₂ : ℝ} (hs : ∀ᵐ x ∂μ, x ∈ Icc a b)
    (h₁ : Select μ q w₁) (h₂ : Select μ q w₂) (hw : w ∈ Icc w₁ w₂) :
    Select μ q w := by
  rw [← segment_eq_Icc (hw.1.trans hw.2)] at hw
  obtain ⟨u, v, hu, hv, huv, he⟩ := hw
  obtain ⟨θ, hθ, hθq, hθw⟩ := h₁
  obtain ⟨η, hη, hηq, hηw⟩ := h₂
  refine ⟨_, hθ.mix hη hu hv huv, ?_, ?_⟩
  · rw [integral_mix hθ.integrable hη.integrable, hθq, hηq, ← add_mul, huv, one_mul]
  · simp_rw [mul_add, mul_left_comm _ u, mul_left_comm _ v]
    rw [integral_mix (hθ.moment hs) (hη.moment hs), hθw, hηw]
    exact he

/-- Exact mass and first moment feasibility on an arbitrary scalar law.
The lower endpoint comes from the complement of an upper tail of mass 1−q. -/
theorem select_iff (hs : ∀ᵐ x ∂μ, x ∈ Icc a b) (hab : a ≤ b)
    (hm : (∫ x, x ∂μ) = m) (hq : q ∈ Icc (0 : ℝ) 1) :
    Select μ q w ↔ ∀ s, w - q*s ≤ call μ s ∧ m-w - (1-q)*s ≤ call μ s := by
  refine ⟨fun h s => ⟨h.bound hs s, (h.complement hs hm).bound hs s⟩, fun h => ?_⟩
  obtain ⟨W, hW, ⟨s, _, hs'⟩, _⟩ := maximum_moment hs hab hq
  obtain ⟨V, hV, ⟨t, _, ht'⟩, _⟩ := minimum_moment hs hab hm hq
  exact interpolate hs hV.1 hW.1 ⟨by linarith [(h t).2], by linarith [(h s).1]⟩

/-- Even if a leaf uses extra randomness, a measurable fraction of X alone
has the same two moments. No joint density or atomlessness is required. -/
theorem select_of_joint {Ω : Type*} [MeasurableSpace Ω] {P : Measure Ω}
    [IsProbabilityMeasure P] {X Y : Ω → ℝ} (hX : Measurable X) (hY : Measurable Y)
    (hs : ∀ᵐ x ∂P, X x ∈ Icc a b) (hab : a ≤ b) (hy : ∀ᵐ x ∂P, Y x ∈ Icc (0 : ℝ) 1) :
    Select (P.map X) (∫ x, Y x ∂P) (∫ x, X x * Y x ∂P) := by
  have hμ : ∀ᵐ z ∂P.map X, z ∈ Icc a b :=
    (ae_map_iff hX.aemeasurable measurableSet_Icc).mpr hs
  have hx : Integrable X P := (integrable_map_measure
    measurable_id.aestronglyMeasurable hX.aemeasurable).mp (integrable_scalar hμ)
  have hnorm : ∀ᵐ x ∂P, ‖Y x‖ ≤ 1 := by
    filter_upwards [hy] with x h
    rw [Real.norm_eq_abs, abs_of_nonneg h.1]
    exact h.2
  have hy' : Integrable Y P :=
    (integrable_const _).mono' hY.aestronglyMeasurable hnorm
  have hxy := hx.mul_bdd hY.aestronglyMeasurable hnorm
  have hq : (∫ x, Y x ∂P) ∈ Icc (0 : ℝ) 1 := by
    refine ⟨integral_nonneg_of_ae (hy.mono fun _ h => h.1), ?_⟩
    simpa using integral_mono_ae hy' (integrable_const (1 : ℝ)) (hy.mono fun _ h => h.2)
  refine (select_iff hμ hab (m := ∫ x, X x ∂P)
    (integral_map hX.aemeasurable measurable_id.aestronglyMeasurable) hq).mpr fun s => ?_
  have hc := integrable_call hμ s
  have hi := (integrable_map_measure hc.aestronglyMeasurable hX.aemeasurable).mp hc
  rw [call, integral_map hX.aemeasurable hc.aestronglyMeasurable]
  refine ⟨integral_bound hy hy' hxy s hi, ?_⟩
  have hc' : ∀ᵐ x ∂P, 1 - Y x ∈ Icc (0 : ℝ) 1 :=
    hy.mono fun _ h => ⟨sub_nonneg.mpr h.2, sub_le_self _ h.1⟩
  have hxy' : Integrable (fun x => X x * (1 - Y x)) P := by
    simp_rw [mul_sub, mul_one]
    exact hx.sub hxy
  have hle := integral_bound (X := X) (Y := fun x => 1 - Y x)
    hc' ((integrable_const _).sub hy') hxy' s hi
  simp_rw [mul_sub, mul_one] at hle
  rw [integral_sub hx hxy, integral_sub (integrable_const _) hy'] at hle
  simpa using hle

variable {n : ℕ} {Q W : Fin n → ℝ}

/-- All leaves use the same scalar distribution. -/
def Fits (μ : Measure ℝ) (Q W : Fin n → ℝ) : Prop :=
  ∀ j, Select μ (Q j) (W j)

/-- The envelope's calls are the exact feasibility test for every scalar
probability law on the interval with the prescribed mean. -/
theorem fits_iff {ν : Law} (he : ν.Envelope m Q W) (hs : ∀ᵐ x ∂μ, x ∈ Icc a b)
    (hab : a ≤ b) (hm : (∫ x, x ∂μ) = m) (hq : ∀ j, Q j ∈ Icc (0 : ℝ) 1) :
    Fits μ Q W ↔ ∀ s, ν.call s ≤ call μ s := by
  refine ⟨fun h s => (he _ _).mpr ⟨?_, ?_, fun j => ?_⟩, fun h j => ?_⟩
  · exact integral_nonneg fun _ => le_max_right _ _
  · have hle := integral_mono ((integrable_scalar hs).sub (integrable_const s))
      (integrable_call hs s) (fun _ => le_max_left _ _)
    simp only [Pi.sub_apply] at hle
    rw [integral_sub (integrable_scalar hs) (integrable_const s), hm] at hle
    simpa [call] using hle
  · exact (select_iff hs hab hm (hq j)).mp (h j) s
  · exact (select_iff hs hab hm (hq j)).mpr fun s => ((he _ _).mp (h s)).2.2 j

variable {φ : ℝ → ℝ}

private lemma compact_graph (n : ℕ) (hc : ContinuousOn φ (Icc a b)) :
    IsCompact (graph n a b φ) := by
  let D := Icc a b ×ˢ Icc (0 : Fin n → ℝ) 1
  let F : ℝ × (Fin n → ℝ) → Point n :=
    fun p => (p.1, φ p.1, p.2, fun j => p.1 * p.2 j)
  have he : graph n a b φ = F '' D := by
    ext ⟨x, t, y, z⟩
    constructor
    · rintro ⟨hx, ht, hy⟩
      exact ⟨(x, y), ⟨hx, fun j => (hy j).1.1, fun j => (hy j).1.2⟩,
        Prod.ext rfl (Prod.ext ht.symm (Prod.ext rfl (funext fun j => (hy j).2.symm)))⟩
    · rintro ⟨⟨x₀, y₀⟩, ⟨hx, hlo, hhi⟩, hxy⟩
      rw [← hxy]
      exact ⟨hx, rfl, fun j => ⟨⟨hlo j, hhi j⟩, rfl⟩⟩
  rw [he]
  have hφ : ContinuousOn (fun p : ℝ × (Fin n → ℝ) => φ p.1) D :=
    hc.comp continuous_fst.continuousOn (fun _ hp => hp.1)
  have hprod : Continuous (fun p : ℝ × (Fin n → ℝ) => fun j => p.1 * p.2 j) :=
    continuous_pi fun j => continuous_fst.mul ((continuous_apply j).comp continuous_snd)
  exact (isCompact_Icc.prod isCompact_Icc).image_of_continuousOn
    (continuous_fst.continuousOn.prodMk (hφ.prodMk
      (continuous_snd.continuousOn.prodMk hprod.continuousOn)))

/-- Integrating the graph gives a point of its convex hull. Compactness
removes any need for a closure or a finite support assumption. -/
theorem Fits.mem_hull (h : Fits μ Q W) (hs : ∀ᵐ x ∂μ, x ∈ Icc a b)
    (hm : (∫ x, x ∂μ) = m) (hc : ContinuousOn φ (Icc a b)) :
    (m, (∫ x, φ x ∂μ), Q, W) ∈ convexHull ℝ (graph n a b φ) := by
  choose θ hθ hq hw using (show ∀ j, ∃ θ : ℝ → ℝ, Fraction θ ∧
    (∫ x, θ x ∂μ) = Q j ∧ (∫ x, x * θ x ∂μ) = W j from h)
  let y := fun x j => θ j x
  let z := fun x j => x * θ j x
  have hy : Integrable y μ := Integrable.of_eval fun j => (hθ j).integrable
  have hz : Integrable z μ := Integrable.of_eval fun j => (hθ j).moment hs
  have hy' : (∫ x, y x ∂μ) = Q := funext fun j => (eval_integral hy.eval j).trans (hq j)
  have hz' : (∫ x, z x ∂μ) = W := funext fun j => (eval_integral hz.eval j).trans (hw j)
  have hf := hc.integrableOn_compact (μ := μ) isCompact_Icc
  rw [IntegrableOn, Measure.restrict_eq_self_of_ae_mem hs] at hf
  have hmem : ∀ᵐ x ∂μ, (x, φ x, y x, z x) ∈ convexHull ℝ (graph n a b φ) := by
    filter_upwards [hs] with x hx
    exact subset_convexHull ℝ _ ⟨hx, rfl, fun j => ⟨(hθ j).2 x, rfl⟩⟩
  have hpoint := (convex_convexHull ℝ _).integral_mem
    (Minlp.isCompact_convexHull (compact_graph n hc)).isClosed hmem
    ((integrable_scalar hs).prodMk (hf.prodMk (hy.prodMk hz)))
  rwa [integral_pair (integrable_scalar hs) (hf.prodMk (hy.prodMk hz)),
    integral_pair hf (hy.prodMk hz), integral_pair hy hz, hm, hy', hz'] at hpoint

/-- Put each finite-law mass at its scalar value. Coincident atoms are added. -/
def atomic (ν : Law) : Measure ℝ :=
  ∑ i, ENNReal.ofReal (ν.p i) • Measure.dirac (ν.x i)

variable {ν : Law}

theorem integral_atomic (hν : ν.Valid a b) (f : ℝ → ℝ) :
    (∫ x, f x ∂atomic ν) = ν.expect f := by
  unfold atomic Law.expect
  rw [integral_finsetSum_measure fun _ _ =>
    (integrable_dirac enorm_lt_top).smul_measure ENNReal.ofReal_ne_top]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [integral_smul_measure, integral_dirac, ENNReal.toReal_ofReal (hν i).1, smul_eq_mul]

theorem call_atomic (hν : ν.Valid a b) (s : ℝ) : call (atomic ν) s = ν.call s :=
  integral_atomic hν (fun x => max (x-s) 0)

/-- Compatibility includes the support, the mean and all simultaneous leaf moments. -/
def Compatible (μ : Measure ℝ) (a b m : ℝ) (Q W : Fin n → ℝ) : Prop :=
  IsProbabilityMeasure μ ∧ (∀ᵐ x ∂μ, x ∈ Icc a b) ∧ (∫ x, x ∂μ) = m ∧ Fits μ Q W

theorem atomic_compatible (hν : ν.Fits a b m Q W) : Compatible (atomic ν) a b m Q W := by
  have hp : IsProbabilityMeasure (atomic ν) := by
    constructor
    simp only [atomic, Measure.finsetSum_apply, Measure.smul_apply, measure_univ,
      smul_eq_mul, mul_one]
    rw [← ENNReal.ofReal_sum_of_nonneg (fun i _ => (hν.1 i).1)]
    exact (congrArg ENNReal.ofReal hν.2.1).trans ENNReal.ofReal_one
  have hs : ∀ᵐ x ∂atomic ν, x ∈ Icc a b := by
    rw [ae_iff, atomic, Measure.finsetSum_apply]
    apply Finset.sum_eq_zero
    intro i _
    have hx : ν.x i ∈ Icc a b := (hν.1 i).2
    simp [Measure.smul_apply, Measure.dirac_apply, hx.1, hx.2]
  have hm : (∫ x, x ∂atomic ν) = m :=
    (integral_atomic hν.1 id).trans hν.2.2.1
  obtain ⟨ha, hb, hj⟩ := hν.bounds
  refine ⟨hp, hs, hm, fun j =>
    (select_iff hs (ha.trans hb) hm ⟨(hj j).1, (hj j).2.1⟩).mpr fun s => ?_⟩
  rw [call_atomic hν.1]
  exact (hν.lower s).2.2 j

/-- A single law with at most n+1 atoms is least in convex order among
all compatible probability laws, including those with infinite support.
Its upper counterpart is the endpoint law, whose integral is the secant. -/
theorem least_law (hab : a < b) (h : Bounds a b m Q W) :
    ∃ ν : Law, ν.size ≤ n+1 ∧ ν.Fits a b m Q W ∧ ν.Envelope m Q W ∧
      Compatible (atomic ν) a b m Q W ∧
      ∀ μ : Measure ℝ, Compatible μ a b m Q W →
        ∀ φ : ℝ → ℝ, ContinuousOn φ (Icc a b) → ConvexOn ℝ (Icc a b) φ →
          (∫ x, φ x ∂atomic ν) ≤ (∫ x, φ x ∂μ) ∧ (∫ x, φ x ∂μ) ≤ secantValue a b m φ := by
  obtain ⟨ν, hsize, hν, he, hull⟩ := hull_interval hab h
  refine ⟨ν, hsize, hν, he, atomic_compatible hν, ?_⟩
  rintro μ ⟨hμ, hs, hm, hfit⟩ φ hc hf
  rw [integral_atomic hν.1]
  exact (hull φ hf _).mp (hfit.mem_hull hs hm hc)

omit [IsProbabilityMeasure μ] in
/-- A compatible law of any support size can be replaced by at most n+3
atoms while preserving the leaf data and the chosen anchor expectation. -/
theorem finite_reduction (hab : a < b) (h : Compatible μ a b m Q W)
    (hc : ContinuousOn φ (Icc a b)) (hf : ConvexOn ℝ (Icc a b) φ) :
    ∃ ν : Law, ν.size ≤ n+3 ∧ ν.Fits a b m Q W ∧ Compatible (atomic ν) a b m Q W ∧
      (∫ x, φ x ∂atomic ν) = ∫ x, φ x ∂μ := by
  obtain ⟨hμ, hs, hm, hfit⟩ := h
  have hmem := hfit.mem_hull hs hm hc
  have hb := (hull_witness hab hf hmem).1
  obtain ⟨ρ, _, hρ, _, hull⟩ := hull_interval hab hb
  obtain ⟨ξ, _, _, hint⟩ := single_anchor hab hb
  have hle' := (hint φ hf _).1 ⟨ρ, hρ, rfl⟩
  obtain ⟨ν, hsize, hν, hexp⟩ := (hint φ hf _).2
    ⟨hle'.1.trans ((hull φ hf _).mp hmem).1, ((hull φ hf _).mp hmem).2⟩
  exact ⟨ν, hsize, hν, atomic_compatible hν, (integral_atomic hν.1 φ).trans hexp⟩

end
end Minlp.AnchorEnvelope.Scalar
