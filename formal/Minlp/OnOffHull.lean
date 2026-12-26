module

public import Minlp.FiniteLog
public import Mathlib.Analysis.Convex.Deriv
public import Mathlib.Analysis.Calculus.Deriv.AffineMap
public import Mathlib.Analysis.Calculus.Deriv.Inv
public import Mathlib.Analysis.Calculus.Deriv.Mul

@[expose] public section

/-!
# Written on/off perspectives

Supplement A, `onoff-hull-forms`. The inner domain S is the scaled box D/m,
or any convex set containing zero. Using a linked point v = (m y) • u
keeps u available even at y = 0. The two bounds on the gap follow from
the ordinary supporting planes at u and at zero, without integration.
-/

noncomputable section
namespace Minlp.OnOffHull
open Set

variable {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]
variable {E : V → ℝ} {S : Set V} {w v u : V} {α β y t : ℝ}

/-- At scale zero this definition returns zero, as needed for the closed
slice at the linked off point. The support and differentiability results
require a strictly positive scale. -/
def perspective (E : V → ℝ) (v : V) (t : ℝ) := t * E (t⁻¹ • v)

def intercept (E : V → ℝ) (w : V) := E w - fderiv ℝ E w w

def plane (E : V → ℝ) (w v : V) (t : ℝ) := fderiv ℝ E w v + t * intercept E w

/-- Derivative along any differentiable path. An affine selector scale has derivative
β times the selector velocity. -/
theorem slope_formula {p : ℝ → V} {s : ℝ → ℝ} {z ds : ℝ} {dp : V}
    (hp : HasDerivAt p dp z) (hs : HasDerivAt s ds z) (ht : 0 < s z)
    (hd : DifferentiableAt ℝ E ((s z)⁻¹ • p z)) :
    HasDerivAt (fun r => perspective E (p r) (s r))
      (plane E ((s z)⁻¹ • p z) dp ds) z := by
  have h := hs.mul (hd.hasFDerivAt.comp_hasDerivAt z ((hs.inv ht.ne').smul hp))
  convert! h using 1
  simp only [plane, intercept, Function.comp_apply, Pi.smul_apply', Pi.inv_apply, map_add,
    map_smul, smul_eq_mul]
  field_simp
  ring

/-- Joint convexity in the argument and the positive scale. -/
theorem convex_perspective (h : ConvexOn ℝ S E) :
    ConvexOn ℝ {p : V × ℝ | 0 < p.2 ∧ p.2⁻¹ • p.1 ∈ S}
      (fun p => perspective E p.1 p.2) := by
  have mix (x z : V × ℝ) (hx : 0 < x.2 ∧ x.2⁻¹ • x.1 ∈ S)
      (hz : 0 < z.2 ∧ z.2⁻¹ • z.1 ∈ S) (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
      (hab : a + b = 1) :
      let r := a*x.2 + b*z.2
      0 < r ∧ r⁻¹ • (a • x.1 + b • z.1) ∈ S ∧
        perspective E (a • x.1 + b • z.1) r ≤
          a * perspective E x.1 x.2 + b * perspective E z.1 z.2 := by
    intro r
    have hr : 0 < r := by
      rcases ha.eq_or_lt with he | hp
      · have : b = 1 := by linarith
        simpa [r, ← he, this] using hz.1
      · exact add_pos_of_pos_of_nonneg (mul_pos hp hx.1) (mul_nonneg hb hz.1.le)
    have h1 := div_nonneg (mul_nonneg ha hx.1.le) hr.le
    have h2 := div_nonneg (mul_nonneg hb hz.1.le) hr.le
    have hn : a*x.2/r + b*z.2/r = 1 := by rw [← add_div]; exact div_self hr.ne'
    have he : (a*x.2/r) • (x.2⁻¹ • x.1) + (b*z.2/r) • (z.2⁻¹ • z.1) =
        r⁻¹ • (a • x.1 + b • z.1) := by
      rw [smul_add, smul_smul, smul_smul, smul_smul, smul_smul]
      have hx' := hx.1
      have hz' := hz.1
      congr 2 <;> field_simp
    have hm := h.1 hx.2 hz.2 h1 h2 hn
    have hj := h.2 hx.2 hz.2 h1 h2 hn
    rw [he] at hm hj
    refine ⟨hr, hm, ?_⟩
    simp only [smul_eq_mul] at hj
    calc
      _ ≤ _ := mul_le_mul_of_nonneg_left hj hr.le
      _ = _ := by unfold perspective; field_simp
  constructor
  · intro x hx z hz a b ha hb hab
    exact ⟨(mix x z hx hz a b ha hb hab).1, (mix x z hx hz a b ha hb hab).2.1⟩
  · intro x hx z hz a b ha hb hab
    exact (mix x z hx hz a b ha hb hab).2.2

/-- Composition with the actual affine scale in the stored row. -/
theorem written_convex (h : ConvexOn ℝ S E) (α β : ℝ) :
    ConvexOn ℝ {p : V × ℝ | 0 < α + β*p.2 ∧ (α + β*p.2)⁻¹ • p.1 ∈ S}
      (fun p => perspective E p.1 (α + β*p.2)) := by
  let scale : V × ℝ →ᵃ[ℝ] ℝ := AffineMap.const ℝ _ α + β • AffineMap.snd
  exact (convex_perspective h).comp_affineMap (AffineMap.prod AffineMap.fst scale)

/-- The proof uses convexity on the segment from the anchor to the argument. -/
theorem support (h : ConvexOn ℝ S E) (hw : w ∈ S) (hd : DifferentiableAt ℝ E w)
    (ht : 0 < t) (hv : t⁻¹ • v ∈ S) : plane E w v t ≤ perspective E v t := by
  let L := AffineMap.lineMap (k := ℝ) w (t⁻¹ • v)
  have d : HasFDerivAt E (fderiv ℝ E w) (L 0) := by simpa [L] using hd.hasFDerivAt
  have h0 : 0 ∈ L ⁻¹' S := by simpa [L] using hw
  have h1 : 1 ∈ L ⁻¹' S := by simpa [L] using hv
  have hs := (h.comp_affineMap L).le_slope_of_hasDerivAt h0 h1 zero_lt_one
    (d.comp_hasDerivAt 0 AffineMap.hasDerivAt_lineMap)
  simp [slope_def_field, L, map_sub, map_smul] at hs
  have hm := mul_le_mul_of_nonneg_left hs ht.le
  rw [← mul_assoc, mul_inv_cancel₀ ht.ne'] at hm
  unfold plane intercept perspective
  linarith

theorem tight (ht : 0 < t) :
    plane E (t⁻¹ • v) v t = perspective E v t := by
  unfold plane intercept perspective
  rw [map_smul, smul_eq_mul, mul_sub, ← mul_assoc, mul_inv_cancel₀ ht.ne']
  ring

/-- A whole upper row pays its source allowance once, then pays for the final
stored coefficients, including any dropped terms, over the accepted box.
A coordinate fixed at one can carry the affine constant. -/
theorem accepted_support {I J : Type*} [Fintype I] [Fintype J]
    {F : I → V → ℝ} {D : I → Set V} {p q : I → V} {s : I → ℝ}
    {a A x X : J → ℝ} {affine b δ c : ℝ}
    (h : ∀ i, ConvexOn ℝ (D i) (F i)) (hw : ∀ i, q i ∈ D i)
    (hd : ∀ i, DifferentiableAt ℝ (F i) (q i))
    (ht : ∀ i, 0 < s i) (hv : ∀ i, (s i)⁻¹ • p i ∈ D i)
    (hrow : affine + ∑ i, perspective (F i) (p i) (s i) ≤ b + δ)
    (he : FiniteLog.value a x = affine + ∑ i, plane (F i) (q i) (p i) (s i))
    (hx : ∀ j, |x j| ≤ X j) (hc : 0 < c) :
    FiniteLog.value A x ≤ c*(b + δ) + ∑ j, |A j - c*a j| * X j := by
  have hb : FiniteLog.value a x ≤ b + δ := by
    rw [he]
    exact (add_le_add le_rfl (Finset.sum_le_sum fun i _ =>
      support (h i) (hw i) (hd i) (ht i) (hv i))).trans hrow
  exact (FiniteLog.stored_row (a := a) (A := A) hx hc ⟨le_rfl, hb⟩).2

def normalized (E : V → ℝ) (α β : ℝ) (v : V) (y : ℝ) :=
  perspective E v (α + β) - β * (1-y) * E 0

def slices (E : V → ℝ) (α β : ℝ) (v : V) (y : ℝ) :=
  perspective E v ((α + β) * y) + α * (1-y) * E 0

def cut (E : V → ℝ) (α β : ℝ) (w v : V) (y : ℝ) :=
  plane E w v ((α + β) * y) + α * (1-y) * E 0

/-- Binary equivalence requires no convexity or exact normalization α + β = 1. -/
theorem binary (hy : y = 0 ∨ y = 1) (hoff : y = 0 → v = 0) :
    normalized E α β v y = perspective E v (α + β*y) ∧
    perspective E v (α + β*y) = slices E α β v y := by
  rcases hy with rfl | rfl
  · simp [hoff rfl, normalized, slices, perspective, add_mul]
  · simp [normalized, slices]

/-- With coefficients in exact agreement, the corrected perspective enforces
the original row on the active slice and vanishes on the inactive one. -/
theorem corrected (hy : y = 0 ∨ y = 1) (hoff : y = 0 → v = 0) {ε : ℝ} (hε : 0 < ε) :
    0 < ε + (1-ε)*y ∧ perspective E v (ε + (1-ε)*y) - ε*(1-y)*E 0 = y*E v := by
  rcases hy with rfl | rfl
  · simp [hoff rfl, perspective, hε]
  · simp [perspective]

/-- Convert the copy link into the scaled-domain representation used below.
At the off point this does not divide the copy by the selector. -/
theorem linked_iff {m : ℝ} {D : Set V} (hm : m ≠ 0) :
    (∃ z ∈ D, v = y • z) ↔
      ∃ u ∈ (fun u => m • u) ⁻¹' D, v = (m*y) • u := by
  constructor
  · rintro ⟨z, hz, rfl⟩
    exact ⟨m⁻¹ • z, by simpa only [mem_preimage, smul_inv_smul₀ hm] using hz, by
      rw [mul_comm, mul_smul, smul_inv_smul₀ hm]⟩
  · rintro ⟨u, hu, rfl⟩
    exact ⟨m • u, hu, by rw [mul_comm, mul_smul]⟩

private theorem shrink {s : ℝ} (h : ConvexOn ℝ S E) (h0 : 0 ∈ S) (hu : u ∈ S)
    (hs : 0 ≤ s) (hst : s ≤ t) (ht : 0 < t) :
    t⁻¹ • (s • u) ∈ S ∧ perspective E (s • u) t ≤ s * E u + (t-s) * E 0 := by
  have h1 := div_nonneg hs ht.le
  have h2 := div_nonneg (sub_nonneg.mpr hst) ht.le
  have hn : s/t + (t-s)/t = 1 := by field_simp; ring
  have hm := h.1 hu h0 h1 h2 hn
  have hj := h.2 hu h0 h1 h2 hn
  simp only [smul_zero, add_zero, smul_eq_mul] at hm hj
  rw [perspective, smul_smul, ← div_eq_inv_mul]
  refine ⟨hm, ?_⟩
  calc
    _ ≤ _ := mul_le_mul_of_nonneg_left hj ht.le
    _ = _ := by field_simp

private theorem linked_eq {s : ℝ} (hv : v = s • u) :
    perspective E v s = s * E u := by
  by_cases hz : s = 0
  · simp [perspective, hz]
  rw [perspective, hv, inv_smul_smul₀ hz]

/-- The normalized expression, written perspective and perspective of
the binary slices are ordered on the entire linked box. -/
theorem sandwich (h : ConvexOn ℝ S E) (h0 : 0 ∈ S) (hu : u ∈ S)
    (ha : 0 < α) (hb : 0 < β) (hy : y ∈ Icc (0 : ℝ) 1)
    (hv : v = ((α + β)*y) • u) :
    normalized E α β v y ≤ perspective E v (α + β*y) ∧
    perspective E v (α + β*y) ≤ slices E α β v y := by
  have ht := add_pos_of_pos_of_nonneg ha (mul_nonneg hb.le hy.1)
  have hs := mul_nonneg (add_pos ha hb).le hy.1
  have hst : (α + β)*y ≤ α + β*y := by nlinarith [hy.2]
  have htm : α + β*y ≤ α + β := by nlinarith [hy.2]
  have hx := shrink h h0 hu hs hst ht
  rw [← hv] at hx
  have hn := (shrink h h0 hx.1 ht.le htm (add_pos ha hb)).2
  rw [smul_inv_smul₀ ht.ne'] at hn
  unfold normalized slices
  rw [linked_eq hv]
  unfold perspective at hn hx ⊢
  constructor
  · linarith only [hn]
  · linarith only [hx.2]

/-- Every cut lies below the closed perspective and the maximum over anchors
is attained, even at the off point. -/
theorem closure (h : ConvexOn ℝ S E) (hd : ∀ z ∈ S, DifferentiableAt ℝ E z)
    (hu : u ∈ S) (hs : 0 ≤ (α + β)*y) (hv : v = ((α + β)*y) • u) :
    IsGreatest ((fun w => cut E α β w v y) '' S) (slices E α β v y) := by
  constructor
  · refine ⟨u, hu, ?_⟩
    change cut E α β u v y = slices E α β v y
    unfold cut slices
    rw [linked_eq hv, hv, plane, intercept, map_smul, smul_eq_mul]
    ring
  · rintro _ ⟨w, hw, rfl⟩
    apply add_le_add_left
    rcases hs.eq_or_lt with hz | hp
    · simp [hv, plane, perspective, ← hz]
    · exact support h hw (hd w hw) hp (by rw [hv, inv_smul_smul₀ hp.ne']; exact hu)

/-- Pointwise gap bound. Either divergence can be replaced by its maximum
over S. No smoothness of the derivative as a function of its anchor is needed. -/
theorem gap (h : ConvexOn ℝ S E) (h0 : 0 ∈ S) (hu : u ∈ S)
    (d0 : DifferentiableAt ℝ E 0) (du : DifferentiableAt ℝ E u)
    (ha : 0 < α) (hb : 0 < β) (hy : y ∈ Icc (0 : ℝ) 1)
    (hv : v = ((α + β)*y) • u) :
    slices E α β v y - perspective E v (α + β*y) ∈ Icc 0
      (min (α*(1-y)*(E 0 - intercept E u))
        ((α + β)*y*(E u - E 0 - fderiv ℝ E 0 u))) := by
  have ht := add_pos_of_pos_of_nonneg ha (mul_nonneg hb.le hy.1)
  have hs := mul_nonneg (add_pos ha hb).le hy.1
  have hst : (α + β)*y ≤ α + β*y := by nlinarith [hy.2]
  have hx := (shrink h h0 hu hs hst ht).1
  rw [← hv] at hx
  refine ⟨sub_nonneg.mpr (sandwich h h0 hu ha hb hy hv).2, le_min ?_ ?_⟩
  · refine (sub_le_sub_left (support h hu du ht hx) _).trans_eq ?_
    rw [slices, linked_eq hv, plane, hv, map_smul, smul_eq_mul, intercept]
    ring
  · refine (sub_le_sub_left (support h h0 d0 ht hx) _).trans_eq ?_
    rw [slices, linked_eq hv, plane, hv, map_smul, smul_eq_mul, intercept, map_zero]
    ring

end Minlp.OnOffHull
