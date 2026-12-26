module

public import Minlp.AnchorEnvelope
public import Mathlib.Tactic.Module

@[expose] public section

/-!
# Coupled leaves on a supported chord

The chord theorem of `report/theory/common-factor-compatible-laws/method.tex`.
Project an arbitrary admissible leaf vector to a selector, then lift a selector
of each scalar atom by affine interpolation on the chord. This reduces the
anchor interval to the single-leaf case of `Minlp.AnchorEnvelope.single_anchor`.
-/

namespace Minlp.CompatibleLaws

open Minlp.AnchorEnvelope Finset
noncomputable section

variable {μ : Law} {a b m p x y t : ℝ} {φ : ℝ → ℝ}

/-- The selected mass p has first moment p*x. -/
def Split (μ : Law) (a b m p x : ℝ) : Prop :=
  μ.Fits a b m (fun _ : Fin 1 => p) (fun _ => p*x)

private abbrev pair (p x y : ℝ) : Law :=
  ⟨2,fun i => if i = 0 then p else 1-p,fun i => if i = 0 then x else y⟩

private theorem pair_fits (hp : 0 < p) (hp' : p < 1)
    (hx : x ∈ Set.Icc a b) (hy : y ∈ Set.Icc a b)
    (hm : m = p*x+(1-p)*y) : Split (pair p x y) a b m p x := by
  refine ⟨?_, ?_, ?_, fun _ => ⟨fun i => if i = 0 then p else 0, ?_, ?_, ?_⟩⟩
  · intro i
    simp only
    split
    exacts [⟨hp.le,hx⟩,⟨sub_nonneg.mpr hp'.le,hy⟩]
  · simp [pair, Law.total, Fin.sum_univ_two]
  · simp [pair, Law.mean, Fin.sum_univ_two, hm]
  · intro i
    simp only [pair]
    split
    exacts [⟨hp.le,le_rfl⟩,⟨le_rfl,sub_nonneg.mpr hp'.le⟩]
  · simp [pair]
  · simp [pair, Fin.sum_univ_two]

private theorem locations (hμ : Split μ a b m p x) (hp : 0 < p) (hp' : p < 1)
    (hm : m = p*x+(1-p)*y) : x ∈ Set.Icc a b ∧ y ∈ Set.Icc a b := by
  have h : μ.Fits a b m (fun _ : Fin 1 => p) (fun _ => p*x) := hμ
  obtain ⟨_,_,hl,hu,hl',hu'⟩ := h.bounds.2.2 0
  dsimp only at hl hu hl' hu'
  have hq := sub_pos.mpr hp'
  exact ⟨⟨le_of_mul_le_mul_right (by linarith) hp, le_of_mul_le_mul_right (by linarith) hp⟩,
    ⟨le_of_mul_le_mul_right (by linarith) hq, le_of_mul_le_mul_right (by linarith) hq⟩⟩

private theorem pair_expect (p x y : ℝ) (φ : ℝ → ℝ) :
    (pair p x y).expect φ = p * φ x + (1-p) * φ y := by
  simp [Law.expect, pair, Fin.sum_univ_two]

/-- A two-atom law minimizes every convex expectation simultaneously. -/
theorem split_least (hab : a < b) (hp : 0 < p) (hp' : p < 1)
    (hm : m = p*x+(1-p)*y) (hμ : Split μ a b m p x)
    (hf : ConvexOn ℝ (Set.Icc a b) φ) :
    p * φ x + (1-p) * φ y ≤ μ.expect φ := by
  have h : μ.Fits a b m (fun _ : Fin 1 => p) (fun _ => p*x) := hμ
  obtain ⟨hx,hy⟩ := locations hμ hp hp' hm
  have hpair := pair_fits hp hp' hx hy hm
  rw [← pair_expect]
  refine expect_le_of_call_le hab hf hpair.1 h.1
    (hpair.2.1.trans h.2.1.symm) (hpair.2.2.1.trans h.2.2.1.symm) ?_
  intro s
  obtain ⟨hz,hl,hj⟩ := h.lower s
  obtain ⟨hx',hy'⟩ := hj 0
  change (pair p x y).expect (fun z => max (z-s) 0) ≤ μ.call s
  rw [pair_expect]
  rcases max_choice (x-s) 0 with ex|ex <;>
    rcases max_choice (y-s) 0 with ey|ey <;> rw [ex,ey] <;> linarith

theorem split_interval (hab : a < b) (hp : 0 < p) (hp' : p < 1)
    (hm : m = p*x+(1-p)*y) (hf : ConvexOn ℝ (Set.Icc a b) φ) :
    (∃ μ : Law, Split μ a b m p x ∧ μ.expect φ = t) ↔
      x ∈ Set.Icc a b ∧ y ∈ Set.Icc a b ∧
      p * φ x + (1-p) * φ y ≤ t ∧ t ≤ secantValue a b m φ := by
  constructor
  · rintro ⟨ν,hν,rfl⟩
    obtain ⟨hx,hy⟩ := locations hν hp hp' hm
    have h : ν.Fits a b m (fun _ : Fin 1 => p) (fun _ => p*x) := hν
    obtain ⟨_,_,_,bounds⟩ := single_anchor hab h.bounds
    exact ⟨hx,hy,split_least hab hp hp' hm hν hf,
      ((bounds φ hf _).1 ⟨ν, h, rfl⟩).2⟩
  · rintro ⟨hx,hy,hl,hu⟩
    have h : (pair p x y).Fits a b m (fun _ : Fin 1 => p) (fun _ => p*x) :=
      pair_fits hp hp' hx hy hm
    obtain ⟨_,_,_,bounds⟩ := single_anchor hab h.bounds
    have low := ((bounds φ hf _).1 ⟨_, h, pair_expect _ _ _ φ⟩).1
    obtain ⟨ν,_,hν,ht⟩ := (bounds φ hf t).2 ⟨low.trans hl,hu⟩
    exact ⟨ν,hν,ht⟩

variable {E : Type*} [AddCommGroup E] [Module ℝ E]
    {P : Set E} {q Δ y₀ y₁ : E} {u v : ℝ}

/-- A finite convex combination of graph points with coupled leaves and fixed scalar law. -/
def Coupled (μ : Law) (P : Set E) (a b m : ℝ) (q w : E) : Prop :=
  μ.Valid a b ∧ μ.total = 1 ∧ μ.mean = m ∧
    ∃ Y : Fin μ.size → E, (∀ i, Y i ∈ P) ∧
      (∑ i, μ.p i • Y i) = q ∧ (∑ i, (μ.p i * μ.x i) • Y i) = w

/-- A normalized supporting slab projects arbitrary leaves to a selector.
Every selector can be lifted on the segment between the supporting points. -/
theorem project (hP : Convex ℝ P) (h₀ : y₀ ∈ P) (h₁ : y₁ ∈ P)
    (L : E →ₗ[ℝ] ℝ) (dir : L (y₁-y₀) = 1)
    (slab : ∀ z ∈ P, L y₀ ≤ L z ∧ L z ≤ L y₁) :
    Coupled μ P a b m (y₀ + p • (y₁-y₀)) (m • y₀ + (p*x) • (y₁-y₀)) ↔
      Split μ a b m p x := by
  constructor
  · rintro ⟨valid,ht,hm,Y,hY,hq,hw⟩
    have eq (f : Fin μ.size → ℝ) (v w : ℝ) (hv : ∑ i, f i = v)
        (h : ∑ i, f i • Y i = v • y₀ + w • (y₁-y₀)) :
        (∑ i, f i * (L (Y i) - L y₀)) = w := by
      have he := congrArg L h
      simp only [map_sum, map_smul, map_add, dir, smul_eq_mul, mul_one] at he
      simp_rw [mul_sub, sum_sub_distrib, ← sum_mul, hv, he]
      ring
    refine ⟨valid,ht,hm,fun _ =>
      ⟨fun i => μ.p i * (L (Y i) - L y₀), ?_, eq μ.p 1 _ ht (by simpa using hq), ?_⟩⟩
    · intro i
      have ⟨lo,hi⟩ := slab _ (hY i)
      rw [map_sub] at dir
      exact ⟨mul_nonneg (valid i).1 (sub_nonneg.mpr lo),
        mul_le_of_le_one_right (valid i).1 (by linarith)⟩
    · refine (sum_congr rfl fun i _ => mul_right_comm _ _ _).trans
        (eq (fun i => μ.p i * μ.x i) m _ hm hw)
  · rintro ⟨valid,ht,hm,sel⟩
    obtain ⟨r,hr,hrp,hrx⟩ := sel 0
    let θ i := r i / μ.p i
    let Y i := (1-θ i) • y₀ + θ i • y₁
    have hθ (i) : 0 ≤ θ i ∧ θ i ≤ 1 := by
      rcases (valid i).1.eq_or_lt with hz | hpos
      · simp [θ, ← hz]
      exact ⟨div_nonneg (hr i).1 hpos.le, (div_le_one hpos).mpr (hr i).2⟩
    have wt (i) : μ.p i * θ i = r i := by
      rcases (valid i).1.eq_or_lt with hz | hpos
      · have := hr i
        rw [← hz, zero_mul]
        linarith
      exact mul_div_cancel₀ _ hpos.ne'
    have hY (i) : μ.p i • Y i = μ.p i • y₀ + r i • (y₁-y₀) := by
      rw [← wt i]
      unfold Y
      module
    refine ⟨valid,ht,hm,Y,fun i => hP h₀ h₁ (sub_nonneg.mpr (hθ i).2)
      (hθ i).1 (by ring),?_,?_⟩
    · unfold Law.total at ht
      simp_rw [hY, sum_add_distrib, ← sum_smul, ht, hrp, one_smul]
    · have hY' (i) : (μ.p i * μ.x i) • Y i =
          (μ.p i * μ.x i) • y₀ + (r i * μ.x i) • (y₁-y₀) := by
        rw [mul_comm, mul_smul, hY]
        module
      unfold Law.mean at hm
      simp_rw [hY', sum_add_distrib, ← sum_smul, hm, hrx]

/-- A chord with endpoints on parallel supporting hyperplanes.
The direction is the covariance vector and u,v are the two chord lengths
in units of that vector. -/
structure Supported (P : Set E) (q Δ : E) (u v : ℝ) : Prop where
  convex : Convex ℝ P
  upos : 0 < u
  vpos : 0 < v
  left : q-v • Δ ∈ P
  right : q+u • Δ ∈ P
  support : ∃ L : E →ₗ[ℝ] ℝ, L Δ = 1 ∧ ∀ z ∈ P, L (q-v • Δ) ≤ L z ∧ L z ≤ L (q+u • Δ)

theorem Supported.split (h : Supported P q Δ u v) :
    Coupled μ P a b m q (m • q + Δ) ↔ Split μ a b m (v/(u+v)) (m+1/v) := by
  obtain ⟨L,dir,slab⟩ := h.support
  have hv := h.vpos
  have hs := add_pos h.upos hv
  let F := (u+v)⁻¹ • L
  have dir' : F ((q+u • Δ)-(q-v • Δ)) = 1 := by
    simp only [F, LinearMap.smul_apply, map_sub, map_add, map_smul, dir, smul_eq_mul]
    field_simp
    ring
  have slab' (z) (hz : z ∈ P) : F (q-v • Δ) ≤ F z ∧ F z ≤ F (q+u • Δ) :=
    ⟨mul_le_mul_of_nonneg_left (slab _ hz).1 (inv_pos.mpr hs).le,
      mul_le_mul_of_nonneg_left (slab _ hz).2 (inv_pos.mpr hs).le⟩
  have he := project (μ := μ) (a := a) (b := b) (m := m)
    (p := v/(u+v)) (x := m+1/v) h.convex h.left h.right F dir' slab'
  have hq : q-v • Δ + (v/(u+v)) • ((q+u • Δ)-(q-v • Δ)) = q := by
    match_scalars <;> field_simp <;> ring
  have hw : m • (q-v • Δ) + (v/(u+v)*(m+1/v)) • ((q+u • Δ)-(q-v • Δ)) = m • q + Δ := by
    match_scalars <;> field_simp <;> ring
  rwa [hq,hw] at he

private theorem weights (hu : 0 < u) (hv : 0 < v) (m : ℝ) :
    0 < v/(u+v) ∧ v/(u+v) < 1 ∧
    m = (v/(u+v))*(m+1/v)+(1-v/(u+v))*(m-1/u) := by
  have hs := add_pos hu hv
  refine ⟨div_pos hv hs, (div_lt_one hs).mpr (by linarith), ?_⟩
  field_simp
  ring

/-- Exact feasibility, with a single least law that works for all convex anchors. -/
theorem Supported.least (h : Supported P q Δ u v) (hab : a < b) :
    (∃ μ : Law, Coupled μ P a b m q (m • q + Δ) ∧
      ∀ φ : ℝ → ℝ, μ.expect φ = v/(u+v)*φ (m+1/v) + (1-v/(u+v))*φ (m-1/u) ∧
        (ConvexOn ℝ (Set.Icc a b) φ → ∀ ν : Law,
          Coupled ν P a b m q (m • q + Δ) → μ.expect φ ≤ ν.expect φ)) ↔
      a ≤ m-1/u ∧ m-1/u < m+1/v ∧ m+1/v ≤ b := by
  obtain ⟨hp,hp',hm⟩ := weights h.upos h.vpos m
  constructor
  · rintro ⟨ν,hν,_⟩
    obtain ⟨hx,hy⟩ := locations (h.split.mp hν) hp hp' hm
    exact ⟨hy.1, by linarith [one_div_pos.mpr h.upos, one_div_pos.mpr h.vpos], hx.2⟩
  · rintro ⟨hl,hs,hu⟩
    have hx : m+1/v ∈ Set.Icc a b := ⟨hl.trans hs.le,hu⟩
    have hy : m-1/u ∈ Set.Icc a b := ⟨hl,hs.le.trans hu⟩
    refine ⟨_, h.split.mpr (pair_fits hp hp' hx hy hm), fun f =>
      ⟨pair_expect _ _ _ f, fun hf ν hν => ?_⟩⟩
    rw [pair_expect]
    exact split_least hab hp hp' hm (h.split.mp hν) hf

/-- The complete supported-chord interval in the report, including its two endpoints. -/
theorem Supported.interval (h : Supported P q Δ u v) (hab : a < b)
    (hf : ConvexOn ℝ (Set.Icc a b) φ) :
    (∃ μ : Law, Coupled μ P a b m q (m • q + Δ) ∧ μ.expect φ = t) ↔
      a ≤ m-1/u ∧ m-1/u < m+1/v ∧ m+1/v ≤ b ∧
      v/(u+v)*φ (m+1/v) + (1-v/(u+v))*φ (m-1/u) ≤ t ∧ t ≤ secantValue a b m φ := by
  obtain ⟨hp,hp',hm⟩ := weights h.upos h.vpos m
  simp_rw [h.split, split_interval hab hp hp' hm hf]
  constructor
  · rintro ⟨hx,hy,hb⟩
    exact ⟨hy.1, by linarith [one_div_pos.mpr h.upos, one_div_pos.mpr h.vpos], hx.2,hb⟩
  · rintro ⟨hl,hs,hu,hb⟩
    exact ⟨⟨hl.trans hs.le,hu⟩,⟨hl,hs.le.trans hu⟩,hb⟩

theorem constant_split (hq : q ∈ P) :
    Coupled μ P a b m q (m • q) ↔ Split μ a b m (1/2) m := by
  constructor
  · rintro ⟨valid,ht,hm,_⟩
    refine ⟨valid,ht,hm,fun _ => ⟨fun i => 1/2*μ.p i,fun i => ?_,?_,?_⟩⟩
    · constructor <;> linarith [(valid i).1]
    · unfold Law.total at ht
      rw [← mul_sum, ht,mul_one]
    · unfold Law.mean at hm
      simp_rw [mul_assoc, ← mul_sum, hm]
  · rintro ⟨valid,ht,hm,_⟩
    refine ⟨valid,ht,hm,fun _ => q,fun _ => hq,?_,?_⟩
    · unfold Law.total at ht
      rw [← sum_smul,ht,one_smul]
    · unfold Law.mean at hm
      rw [← sum_smul,hm]

/-- For zero covariance a constant leaf suffices for every scalar law. -/
theorem constant_interval (hq : q ∈ P) (hab : a < b)
    (hf : ConvexOn ℝ (Set.Icc a b) φ) :
    (∃ μ : Law, Coupled μ P a b m q (m • q) ∧ μ.expect φ = t) ↔
      m ∈ Set.Icc a b ∧ φ m ≤ t ∧ t ≤ secantValue a b m φ := by
  have hm : m = 1/2*m+(1-1/2)*m := by ring
  have he : 1/2*φ m+(1-1/2)*φ m = φ m := by ring
  simp_rw [constant_split hq, split_interval hab (by norm_num) (by norm_num) hm hf,he]
  simp only [and_self_left]

/-- Conditional variance and the equality case. Equality determines the expectation
of *every* function on the atoms, with no regularity assumptions. -/
theorem split_square (hμ : Split μ a b m p x) (hm : m = p*x+(1-p)*y) :
    p*x^2+(1-p)*y^2 ≤ μ.expect (·^2) ∧
    (μ.expect (·^2) = p*x^2+(1-p)*y^2 →
      ∀ g : ℝ → ℝ, μ.expect g = p*g x+(1-p)*g y) := by
  obtain ⟨_,ht,hmean,sel⟩ := hμ
  unfold Law.total at ht
  unfold Law.mean at hmean
  obtain ⟨r,hr,hrp,hrx⟩ := sel 0
  let s i := μ.p i - r i
  have hs (i) : 0 ≤ s i := sub_nonneg.mpr (hr i).2
  have hsp : ∑ i, s i = 1-p := by simp only [s, sum_sub_distrib, ht, hrp]
  have hsy : ∑ i, s i * μ.x i = (1-p)*y := by
    simp only [s, sub_mul, sum_sub_distrib, hmean, hrx, hm]
    ring
  let V i := r i*(μ.x i-x)^2 + s i*(μ.x i-y)^2
  have hV (i) : 0 ≤ V i :=
    add_nonneg (mul_nonneg (hr i).1 (sq_nonneg _)) (mul_nonneg (hs i) (sq_nonneg _))
  have identity : ∑ i, V i = μ.expect (·^2) - (p*x^2+(1-p)*y^2) := by
    have expand (i) :
        V i = μ.p i*(μ.x i)^2 - r i*μ.x i*(2*x) + r i*x^2 -
          s i*μ.x i*(2*y) + s i*y^2 := by
      unfold V s
      ring
    simp only [expand, sum_add_distrib, sum_sub_distrib, ← sum_mul, hrx, hrp, hsy, hsp]
    unfold Law.expect
    ring
  constructor
  · exact sub_nonneg.mp (identity ▸ sum_nonneg fun i _ => hV i : 0 ≤ μ.expect (·^2) - _)
  intro he g
  have hz : ∑ i, V i = 0 := by rw [identity,he,sub_self]
  have eq (c z d : ℝ) (h : c*(z-d)^2 = 0) : c*g z = c*g d := by
    rcases mul_eq_zero.mp h with h | h
    · rw [h,zero_mul,zero_mul]
    · rw [sub_eq_zero.mp (sq_eq_zero_iff.mp h)]
  have point (i) : μ.p i * g (μ.x i) = r i*g x + s i*g y := by
    have hv := (sum_eq_zero_iff_of_nonneg (fun i _ => hV i)).mp hz i (mem_univ _)
    unfold V at hv
    have h₁ := mul_nonneg (hr i).1 (sq_nonneg (μ.x i-x))
    have h₂ := mul_nonneg (hs i) (sq_nonneg (μ.x i-y))
    rw [← eq (r i) (μ.x i) x (by linarith), ← eq (s i) (μ.x i) y (by linarith)]
    unfold s
    ring
  simp_rw [Law.expect, point, sum_add_distrib, ← sum_mul, hrp, hsp]

theorem Supported.square (h : Supported P q Δ u v)
    (hμ : Coupled μ P a b m q (m • q + Δ)) :
    m^2 + 1/(u*v) ≤ μ.expect (·^2) ∧
    (μ.expect (·^2) = m^2 + 1/(u*v) → ∀ g : ℝ → ℝ,
      μ.expect g = v/(u+v)*g (m+1/v) + (1-v/(u+v))*g (m-1/u)) := by
  have hu := h.upos
  have hv := h.vpos
  have hs := add_pos hu hv
  obtain ⟨_,_,hm⟩ := weights hu hv m
  have e : v/(u+v)*(m+1/v)^2 + (1-v/(u+v))*(m-1/u)^2 = m^2 + 1/(u*v) := by
    field_simp
    ring
  rw [← e]
  exact split_square (h.split.mp hμ) hm

theorem constant_square (hq : q ∈ P) (hμ : Coupled μ P a b m q (m • q)) :
    m^2 ≤ μ.expect (·^2) ∧
    (μ.expect (·^2) = m^2 → ∀ g : ℝ → ℝ, μ.expect g = g m) := by
  have hm : m = 1/2*m+(1-1/2)*m := by ring
  have e (z : ℝ) : 1/2*z+(1-1/2)*z = z := by ring
  simpa only [e] using split_square ((constant_split hq).mp hμ) hm

/-- Any feasible covariance is in the linear span of the centered leaf set. -/
theorem Coupled.span (h : Coupled μ P a b m q (m • q + Δ)) :
    Δ ∈ Submodule.span ℝ ((fun y => y-q) '' P) := by
  obtain ⟨_,_,hm,Y,hY,_,hw⟩ := h
  unfold Law.mean at hm
  have he : ∑ i, (μ.p i*μ.x i) • (Y i-q) = Δ := by
    simp_rw [smul_sub, sum_sub_distrib, ← sum_smul, hm, hw, add_sub_cancel_left]
  rw [← he]
  exact Submodule.sum_mem _ fun i _ => Submodule.smul_mem _ _
    (Submodule.subset_span ⟨Y i,hY i,rfl⟩)

/-- The Minkowski gauge, specified by its minimum over nonnegative dilations. -/
def Gauge (P : Set E) (q Δ : E) (r : ℝ) : Prop :=
  IsLeast {s : ℝ | 0 ≤ s ∧ ∃ z ∈ P, Δ = s • (z-q)} r

/-- A symmetric polytope in half-space form. Equalities can use two opposite
rows with zero slack. The last hypothesis excludes nonzero recession directions. -/
structure SymmetricRows {ι : Type*} (P : Set E) (q : E)
    (A : ι → E →ₗ[ℝ] ℝ) (d : ι → ℝ) : Prop where
  convex : Convex ℝ P
  center : q ∈ P
  reflect : ∀ z ∈ P, q-(z-q) ∈ P
  rows : ∀ z, z ∈ P ↔ ∀ i, A i (z-q) ≤ d i
  bounded : ∀ w, (∀ i, A i w ≤ 0) → w = 0

variable {ι : Type*} [Fintype ι] {A : ι → E →ₗ[ℝ] ℝ} {d : ι → ℝ} {r : ℝ}

/-- At a symmetric center, a maximizing row supplies both supporting hyperplanes.
The gauge is the largest absolute row displacement divided by its positive slack. -/
theorem SymmetricRows.chord (h : SymmetricRows P q A d)
    (hspan : Δ ∈ Submodule.span ℝ ((fun y => y-q) '' P)) (hne : Δ ≠ 0) :
    ∃ r : ℝ, Gauge P q Δ r ∧ 0 < r ∧ Supported P q Δ r⁻¹ r⁻¹ ∧
      (∀ i, 0 < d i → |A i Δ| / d i ≤ r) ∧ (∃ i, 0 < d i ∧ |A i Δ| / d i = r) := by
  classical
  have hd (i) : 0 ≤ d i := by simpa using (h.rows _).mp h.center i
  have abs_bound (z) (hz : z ∈ P) (i) : |A i (z-q)| ≤ d i := by
    have hl := (h.rows _).mp (h.reflect _ hz) i
    simp only [map_sub] at hl
    rw [abs_le]
    exact ⟨by rw [map_sub]; linarith, (h.rows _).mp hz i⟩
  have zero (i) (hi : d i = 0) : A i Δ = 0 := by
    have hker : Submodule.span ℝ ((fun y => y-q) '' P) ≤ LinearMap.ker (A i) := by
      apply Submodule.span_le.mpr
      rintro _ ⟨z,hz,rfl⟩
      exact LinearMap.mem_ker.mpr (abs_nonpos_iff.mp (hi ▸ abs_bound _ hz i))
    exact LinearMap.mem_ker.mp (hker hspan)
  obtain ⟨j,hj⟩ : ∃ i, 0 < A i Δ := by
    by_contra! h'
    exact hne (h.bounded Δ h')
  have dj := (hd j).lt_of_ne fun e => hj.ne' (zero j e.symm)
  obtain ⟨k,_,hk⟩ := exists_max_image univ (fun i => A i Δ/d i) ⟨j,mem_univ j⟩
  let ρ := A k Δ/d k
  have hr : 0 < ρ := (div_pos hj dj).trans_le (hk j (mem_univ j))
  have dk := (hd k).lt_of_ne fun e => by
    simp [ρ,← e] at hr
  have hA : A k Δ = ρ*d k := (div_mul_cancel₀ _ dk.ne').symm
  have hAk : 0 < A k Δ := hA.symm ▸ mul_pos hr dk
  have eqk : ρ⁻¹ * A k Δ = d k := by rw [hA, inv_mul_cancel_left₀ hr.ne']
  have right : q+ρ⁻¹ • Δ ∈ P := by
    rw [h.rows]
    intro i
    rw [add_sub_cancel_left, map_smul, smul_eq_mul, inv_mul_le_iff₀ hr]
    rcases (hd i).eq_or_lt with hi|hi
    · rw [zero i hi.symm,← hi,mul_zero]
    exact (div_le_iff₀ hi).mp (hk i (mem_univ i))
  have left : q-ρ⁻¹ • Δ ∈ P := by simpa using h.reflect _ right
  refine ⟨ρ,⟨⟨hr.le,_,right,?_⟩,?_⟩,hr,⟨h.convex, inv_pos.mpr hr, inv_pos.mpr hr,
    left,right, (A k Δ)⁻¹ • A k,?_,?_⟩,?_, k,dk,?_⟩
  · rw [add_sub_cancel_left,smul_inv_smul₀ hr.ne']
  · rintro s ⟨hs,z,hz,he⟩
    have e : ρ*d k ≤ s*d k := by
      rw [← hA, he, map_smul, smul_eq_mul]
      exact mul_le_mul_of_nonneg_left ((h.rows _).mp hz k) hs
    exact le_of_mul_le_mul_right e dk
  · exact inv_mul_cancel₀ hAk.ne'
  · intro z hz
    have ⟨hl,hu⟩ := abs_le.mp (abs_bound z hz k)
    rw [map_sub] at hl hu
    simp only [LinearMap.smul_apply, smul_eq_mul]
    simp only [map_sub, map_add, map_smul, smul_eq_mul, eqk]
    exact ⟨mul_le_mul_of_nonneg_left (by linarith) (inv_pos.mpr hAk).le,
      mul_le_mul_of_nonneg_left (by linarith) (inv_pos.mpr hAk).le⟩
  · intro i hi
    have hval := abs_bound _ right i
    rw [add_sub_cancel_left,map_smul,smul_eq_mul,abs_mul,abs_of_pos (inv_pos.mpr hr),
      inv_mul_le_iff₀ hr] at hval
    exact (div_le_iff₀ hi).mpr hval
  · rw [abs_of_pos hAk]

/-- A symmetric center gives equal weights, even in lower-dimensional polytopes.
The zero direction uses the same formula with zero gauge. -/
theorem SymmetricRows.center_split (h : SymmetricRows P q A d)
    (hspan : Δ ∈ Submodule.span ℝ ((fun y => y-q) '' P)) :
    ∃ r, Gauge P q Δ r ∧ ∀ (μ : Law) (a b m : ℝ),
      Coupled μ P a b m q (m • q + Δ) ↔ Split μ a b m (1/2) (m+r) := by
  by_cases he : Δ = 0
  · subst Δ
    refine ⟨0, ⟨⟨le_rfl, q, h.center, by simp⟩,fun _ hz => hz.1⟩, ?_⟩
    intro ν l u s
    simp only [add_zero,constant_split h.center]
  obtain ⟨r,hg,hr,hc,_⟩ := h.chord hspan he
  refine ⟨r,hg,fun ν l u s => ?_⟩
  have half : r⁻¹/(r⁻¹+r⁻¹) = 1/2 := by
    rw [← two_mul]
    field_simp
  rw [hc.split,half,one_div r⁻¹,inv_inv]

theorem SymmetricRows.center_interval (h : SymmetricRows P q A d)
    (hspan : Δ ∈ Submodule.span ℝ ((fun y => y-q) '' P))
    (hg : Gauge P q Δ r) (hab : a < b) (hf : ConvexOn ℝ (Set.Icc a b) φ) :
    (∃ μ : Law, Coupled μ P a b m q (m • q + Δ) ∧ μ.expect φ = t) ↔
      a ≤ m-r ∧ m-r ≤ m+r ∧ m+r ≤ b ∧
      (φ (m-r)+φ (m+r))/2 ≤ t ∧ t ≤ secantValue a b m φ := by
  obtain ⟨ρ,hρ,he⟩ := h.center_split hspan
  have eq : ρ = r := IsLeast.unique hρ hg
  subst ρ
  have hm : m = 1/2*(m+r)+(1-1/2)*(m-r) := by ring
  have hφ : 1/2*φ (m+r)+(1-1/2)*φ (m-r) = (φ (m-r)+φ (m+r))/2 := by ring
  simp_rw [he,split_interval hab (by norm_num) (by norm_num) hm hf,hφ]
  constructor
  · rintro ⟨hx,hy,hb⟩
    exact ⟨hy.1,by linarith [show 0 ≤ r from hg.1.1],hx.2,hb⟩
  · rintro ⟨hl,hs,hu,hb⟩
    exact ⟨⟨hl.trans hs,hu⟩,⟨hl,hs.trans hu⟩,hb⟩

theorem SymmetricRows.center_square (h : SymmetricRows P q A d)
    (hg : Gauge P q Δ r) (hμ : Coupled μ P a b m q (m • q + Δ)) :
    m^2 + r^2 ≤ μ.expect (·^2) ∧
    (μ.expect (·^2) = m^2 + r^2 →
      ∀ g : ℝ → ℝ, μ.expect g = (g (m-r)+g (m+r))/2) := by
  obtain ⟨ρ,hρ,he⟩ := h.center_split hμ.span
  have eq : ρ = r := IsLeast.unique hρ hg
  subst ρ
  have hm : m = 1/2*(m+r)+(1-1/2)*(m-r) := by ring
  have hsq : 1/2*(m+r)^2+(1-1/2)*(m-r)^2 = m^2+r^2 := by ring
  have hφ (g : ℝ → ℝ) : 1/2*g (m+r)+(1-1/2)*g (m-r) = (g (m-r)+g (m+r))/2 := by ring
  simpa only [hsq,hφ] using split_square ((he μ a b m).mp hμ) hm

/-- Eliminating the anchor gives the exact chord feasibility test. -/
theorem Supported.feasible (h : Supported P q Δ u v) (hab : a < b) :
    (∃ μ : Law, Coupled μ P a b m q (m • q + Δ)) ↔
      a ≤ m-1/u ∧ m-1/u < m+1/v ∧ m+1/v ≤ b := by
  constructor
  · rintro ⟨ν,hν⟩
    obtain ⟨hp,hp',hm⟩ := weights h.upos h.vpos m
    obtain ⟨hx,hy⟩ := locations (h.split.mp hν) hp hp' hm
    exact ⟨hy.1, by linarith [one_div_pos.mpr h.upos, one_div_pos.mpr h.vpos], hx.2⟩
  · intro hloc
    obtain ⟨ν,hν,_⟩ := (h.least hab).mpr hloc
    exact ⟨ν,hν⟩

theorem constant_feasible (hq : q ∈ P) :
    (∃ μ : Law, Coupled μ P a b m q (m • q)) ↔ m ∈ Set.Icc a b := by
  have hm : m = 1/2*m+(1-1/2)*m := by ring
  constructor
  · rintro ⟨ν,hν⟩
    exact (locations ((constant_split hq).mp hν) (by norm_num) (by norm_num) hm).1
  · intro hx
    exact ⟨_,(constant_split hq).mpr (pair_fits (by norm_num) (by norm_num) hx hx hm)⟩

end

end Minlp.CompatibleLaws
