module

public import Mathlib.Analysis.Real.Sqrt
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.LinearCombination

@[expose] public section

/-!
# Three separated centers in a strip

The three-center lemma of `packing-floors`. Horizontal order fixes the two
successive horizontal gaps. A single vertical threshold forces either a long
successive gap or a long distance between the outer centers. The resulting
bound is attained in every regime, including zero separation and zero height.
-/

noncomputable section

namespace Minlp.ThreeCenters

open Real Set

/-- Required horizontal gap when the vertical gap is at most `y`.
The real square root vanishes on negative arguments. -/
def gap (d y : ℝ) : ℝ := √(d ^ 2 - y ^ 2)

/-- Vertical difference between the outer centers of the construction. -/
def offset (d e : ℝ) : ℝ := max 0 ((e - √3 * gap d e) / 2)

/-- Least width accommodating three centers of separation `d` in height `e`. -/
def span (d e : ℝ) : ℝ := gap d e + gap d (e - offset d e)

variable {d e : ℝ}

private lemma gap_nonneg (d y : ℝ) : 0 ≤ gap d y := sqrt_nonneg _

private lemma gap_zero (hd : 0 ≤ d) (h : d ≤ e) : gap d e = 0 :=
  sqrt_eq_zero_of_nonpos (sub_nonpos.mpr (pow_le_pow_left₀ hd h 2))

private lemma gap_sq (d y : ℝ) : d ^ 2 ≤ gap d y ^ 2 + y ^ 2 := by
  unfold gap
  rw [sq_sqrt']
  exact sub_le_iff_le_add.mp (le_max_left _ _)

private lemma offset_bounds (d : ℝ) (he : 0 ≤ e) : offset d e ∈ Icc 0 (e / 2) := by
  have := mul_nonneg (sqrt_nonneg 3) (gap_nonneg d e)
  exact ⟨le_max_left _ _, max_le (by linarith) (by linarith)⟩

private lemma narrow (h : e ≤ √3 * gap d e) :
    offset d e = 0 ∧ span d e = 2 * gap d e := by
  have ht : offset d e = 0 := max_eq_left (by linarith)
  exact ⟨ht, by rw [span, ht, sub_zero, two_mul]⟩

private lemma tall (hd : 0 ≤ d) (h : d ≤ e) :
    offset d e = e / 2 ∧ span d e = gap d (e / 2) := by
  have ht : offset d e = e / 2 := by
    rw [offset, gap_zero hd h, mul_zero, sub_zero, max_eq_right (by linarith : 0 ≤ e / 2)]
  exact ⟨ht, by rw [span, gap_zero hd h, ht, zero_add, show e - e / 2 = e / 2 by ring]⟩

/-- The intermediate configuration is an equilateral triangle tilted to fit. -/
private lemma tilted (he : 0 ≤ e) (hed : e ≤ d) (h : √3 * gap d e ≤ e) :
    span d e = (gap d e + √3 * e) / 2 ∧
    gap d (offset d e) = (gap d e + √3 * e) / 2 := by
  let a := gap d e
  have ha : 0 ≤ a := gap_nonneg d e
  have hroot : (√3 : ℝ) ^ 2 = 3 := sq_sqrt (by norm_num)
  have hs : d ^ 2 = a ^ 2 + e ^ 2 := by
    have hx : 0 ≤ d ^ 2 - e ^ 2 := sub_nonneg.mpr (pow_le_pow_left₀ he hed 2)
    change d ^ 2 = √(d ^ 2 - e ^ 2) ^ 2 + e ^ 2
    rw [sq_sqrt hx, sub_add_cancel]
  have hm := mul_le_mul_of_nonneg_left h (sqrt_nonneg 3)
  rw [← mul_assoc, ← pow_two, hroot] at hm
  have hl : 0 ≤ (√3 * e - a) / 2 := by linarith only [ha, hm]
  have ht : offset d e = (e - √3 * a) / 2 := max_eq_right (by linarith only [h])
  have hq : gap d (e - offset d e) = (√3 * e - a) / 2 := by
    rw [gap, ht, ← sqrt_sq hl]
    congr 1
    linear_combination hs - (a ^ 2 + e ^ 2) / 4 * hroot
  constructor
  · rw [span, hq]
    change a + (√3 * e - a) / 2 = (a + √3 * e) / 2
    ring
  · have hw : 0 ≤ (a + √3 * e) / 2 := by linarith only [ha, hm]
    change gap d (offset d e) = (a + √3 * e) / 2
    rw [gap, ht, ← sqrt_sq hw]
    congr 1
    linear_combination hs - (a ^ 2 + e ^ 2) / 4 * hroot

private lemma outer_gap (hd : 0 ≤ d) (he : 0 ≤ e) :
    gap d (offset d e) ≤ span d e ∧
      (0 < offset d e → span d e ≤ gap d (offset d e)) := by
  rcases le_total d e with h | h
  · rw [(tall hd h).1, (tall hd h).2]
    exact ⟨le_rfl, fun _ ↦ le_rfl⟩
  rcases le_total (√3 * gap d e) e with h' | h'
  · obtain ⟨hw, hg⟩ := tilted he h h'
    rw [hw, hg]
    exact ⟨le_rfl, fun _ ↦ le_rfl⟩
  obtain ⟨ht, hw⟩ := narrow h'
  rw [hw, ht]
  have hx := pow_le_pow_left₀ he h' 2
  rw [mul_pow, sq_sqrt (by norm_num : (0 : ℝ) ≤ 3)] at hx
  refine ⟨sqrt_le_iff.mpr ⟨?_, ?_⟩, fun bad ↦ (lt_irrefl _ bad).elim⟩
  · linarith only [gap_nonneg d e]
  · linarith only [hx, gap_sq d e]

private lemma gap_le {x y t : ℝ} (hx : 0 ≤ x) (hy : |y| ≤ t)
    (h : d ^ 2 ≤ x ^ 2 + y ^ 2) : gap d t ≤ x := by
  have := sq_le_sq.mpr (hy.trans (le_abs_self t))
  exact (sqrt_le_left hx).mpr (by linarith)

/-- If both successive vertical differences exceed `e - t ≥ e / 2`,
the two outer centers lie on the same side of the middle center and
their heights differ by at most `t`. -/
private lemma threshold {a b c t : ℝ} (ht : t ≤ e / 2) (ha : a ∈ Icc 0 e)
    (hb : b ∈ Icc 0 e) (hc : c ∈ Icc 0 e) :
    |a - b| ≤ e - t ∨ |b - c| ≤ e - t ∨ (0 < t ∧ |a - c| ≤ t) := by
  simp only [mem_Icc, abs_le] at *
  grind

/-- The bound for centers in horizontal order, with successive gaps `p`, `q`
and heights `a`, `b`, `c`. Ties in the horizontal order are allowed. -/
theorem span_le {p q a b c : ℝ} (hd : 0 ≤ d) (he : 0 ≤ e) (hp : 0 ≤ p) (hq : 0 ≤ q)
    (ha : a ∈ Icc 0 e) (hb : b ∈ Icc 0 e) (hc : c ∈ Icc 0 e)
    (hab : d ^ 2 ≤ p ^ 2 + (a - b) ^ 2) (hbc : d ^ 2 ≤ q ^ 2 + (b - c) ^ 2)
    (hac : d ^ 2 ≤ (p + q) ^ 2 + (a - c) ^ 2) : span d e ≤ p + q := by
  rcases threshold (offset_bounds d he).2 ha hb hc with h | h | ⟨ht, h⟩
  · have hy : |b - c| ≤ e := by
      simp only [mem_Icc, abs_le] at *
      grind
    rw [span, add_comm (gap d e)]
    exact add_le_add (gap_le hp h hab) (gap_le hq hy hbc)
  · have hy : |a - b| ≤ e := by
      simp only [mem_Icc, abs_le] at *
      grind
    exact add_le_add (gap_le hp hy hab) (gap_le hq h hbc)
  · exact ((outer_gap hd he).2 ht).trans (gap_le (add_nonneg hp hq) h hac)

/-- Membership in the closed rectangle of height `e` and width `w`. -/
def Inside (e w : ℝ) (x : ℝ × ℝ) : Prop :=
  x.1 ∈ Icc 0 w ∧ x.2 ∈ Icc 0 e

/-- Squared Euclidean distance at least `d²`. -/
def Apart (d : ℝ) (x y : ℝ × ℝ) : Prop :=
  d ^ 2 ≤ (x.1 - y.1) ^ 2 + (x.2 - y.2) ^ 2

private lemma Apart.symm {x y : ℝ × ℝ} (h : Apart d x y) : Apart d y x := by
  rw [Apart, sub_sq_comm y.1, sub_sq_comm y.2]
  exact h

/-- Three planar centers in a closed rectangle of height `e` and width `w`,
each pair separated by Euclidean distance at least `d` for `d ≥ 0`. -/
def Fits (d e w : ℝ) : Prop :=
  ∃ x y z, Inside e w x ∧ Inside e w y ∧ Inside e w z ∧
    Apart d x y ∧ Apart d y z ∧ Apart d x z

private lemma sorted {w : ℝ} {x y z : ℝ × ℝ} (hd : 0 ≤ d) (he : 0 ≤ e)
    (hx : Inside e w x) (hy : Inside e w y) (hz : Inside e w z)
    (hxy : Apart d x y) (hyz : Apart d y z) (hxz : Apart d x z)
    (h₁ : x.1 ≤ y.1) (h₂ : y.1 ≤ z.1) : span d e ≤ w := by
  unfold Apart at hxy hyz hxz
  rw [sub_sq_comm x.1] at hxy hxz
  rw [sub_sq_comm y.1] at hyz
  have hgap : y.1 - x.1 + (z.1 - y.1) = z.1 - x.1 := by ring
  have h := span_le hd he (sub_nonneg.mpr h₁) (sub_nonneg.mpr h₂) hx.2 hy.2 hz.2 hxy hyz
    (by rw [hgap]; exact hxz)
  linarith only [h, hx.1.1, hz.1.2]

/-- The strip bound is independent of the labeling of the three centers. -/
theorem Fits.lower {w : ℝ} (h : Fits d e w) (hd : 0 ≤ d) (he : 0 ≤ e) : span d e ≤ w := by
  obtain ⟨x, y, z, hx, hy, hz, hxy, hyz, hxz⟩ := h
  rcases le_total x.1 y.1 with a | a
  · rcases le_total y.1 z.1 with b | b
    · exact sorted hd he hx hy hz hxy hyz hxz a b
    rcases le_total x.1 z.1 with c | c
    · exact sorted hd he hx hz hy hxz hyz.symm hxy c b
    · exact sorted hd he hz hx hy hxz.symm hxy hyz.symm c a
  · rcases le_total x.1 z.1 with b | b
    · exact sorted hd he hy hx hz hxy.symm hxz hyz a b
    rcases le_total y.1 z.1 with c | c
    · exact sorted hd he hy hz hx hyz hxz.symm hxy.symm c b
    · exact sorted hd he hz hy hx hyz.symm hxy.symm hxz.symm c a

/-- The placements (0,e), (gap d e,0) and (span d e,e-offset d e) attain the bound. -/
theorem fits_span (hd : 0 ≤ d) (he : 0 ≤ e) : Fits d e (span d e) := by
  have ha := gap_nonneg d e
  have hb := gap_nonneg d (e - offset d e)
  have ha' : gap d e ≤ span d e := le_add_of_nonneg_right hb
  have hw := ha.trans ha'
  obtain ⟨ht, ht'⟩ := offset_bounds d he
  refine ⟨(0, e), (gap d e, 0), (span d e, e - offset d e),
    ⟨⟨le_rfl, hw⟩, he, le_rfl⟩, ⟨⟨ha, ha'⟩, le_rfl, he⟩,
    ⟨⟨hw, le_rfl⟩, by linarith, by linarith⟩, ?_, ?_, ?_⟩
  · simpa [Apart] using gap_sq d e
  · simp only [Apart, zero_sub, neg_sq]
    rw [show gap d e - span d e = -gap d (e - offset d e) by rw [span]; ring, neg_sq]
    exact gap_sq d _
  · simp only [Apart, zero_sub, neg_sq, sub_sub_cancel]
    exact (gap_sq d _).trans (add_le_add_left
      (pow_le_pow_left₀ (gap_nonneg _ _) (outer_gap hd he).1 2) _)

/-- The minimum over all rectangles of the given height, with no ordering premise. -/
theorem least_span (hd : 0 ≤ d) (he : 0 ≤ e) :
    IsLeast {w : ℝ | Fits d e w} (span d e) :=
  ⟨fits_span hd he, fun _ h ↦ Fits.lower h hd he⟩

/-- Relaxing the distance requirement or increasing the height preserves feasibility. -/
theorem Fits.mono {d' e' w : ℝ} (h : Fits d e w) (hd : 0 ≤ d') (hdd : d' ≤ d)
    (hee : e ≤ e') : Fits d' e' w := by
  obtain ⟨x, y, z, hx, hy, hz, hxy, hyz, hxz⟩ := h
  have inside (p : ℝ × ℝ) (hp : Inside e w p) : Inside e' w p :=
    ⟨hp.1, hp.2.1, hp.2.2.trans hee⟩
  have apart (p q : ℝ × ℝ) (h : Apart d p q) : Apart d' p q :=
    (pow_le_pow_left₀ hd hdd 2).trans h
  exact ⟨x, y, z, inside _ hx, inside _ hy, inside _ hz,
    apart _ _ hxy, apart _ _ hyz, apart _ _ hxz⟩

/-- The minimum is nondecreasing in separation and nonincreasing in strip height. -/
theorem span_mono {d' e' : ℝ} (hd : 0 ≤ d) (hdd : d ≤ d') (he : 0 ≤ e)
    (hee : e ≤ e') : span d e' ≤ span d' e :=
  ((fits_span (hd.trans hdd) he).mono hd hdd hee).lower hd (he.trans hee)

/-- The single construction gives joint continuity even at the junctions. -/
theorem continuous_span : Continuous (fun p : ℝ × ℝ ↦ span p.1 p.2) := by
  unfold span offset gap
  fun_prop

private lemma narrow_iff (he : 0 ≤ e) (hed : e ≤ d) :
    e ≤ √3 * gap d e ↔ 2 * e ≤ √3 * d := by
  rw [← sq_le_sq₀ he (mul_nonneg (sqrt_nonneg _) (gap_nonneg d e)),
      ← sq_le_sq₀ (mul_nonneg (by norm_num) he) (mul_nonneg (sqrt_nonneg _) (he.trans hed)),
      mul_pow, mul_pow, mul_pow, sq_sqrt (by norm_num : (0 : ℝ) ≤ 3),
      gap, sq_sqrt (sub_nonneg.mpr (pow_le_pow_left₀ he hed 2))]
  constructor <;> intro <;> linarith

/-- The four regimes, expressed without dividing by the separation. -/
theorem span_formula (hd : 0 ≤ d) (he : 0 ≤ e) :
    span d e =
      if e ≤ √3 * d / 2 then 2 * √(d ^ 2 - e ^ 2)
      else if e ≤ d then (√(d ^ 2 - e ^ 2) + √3 * e) / 2
      else if e ≤ 2 * d then √(d ^ 2 - e ^ 2 / 4)
      else 0 := by
  split_ifs with h₁ h₂ h₃
  · have hs : (√3 : ℝ) ≤ 2 := sqrt_le_iff.mpr (by norm_num)
    have hed : e ≤ d := by linarith only [h₁, mul_le_mul_of_nonneg_right hs hd]
    exact (narrow ((narrow_iff he hed).mpr (by linarith))).2
  · have h : ¬ e ≤ √3 * gap d e := mt (narrow_iff he h₂).mp (by linarith)
    exact (tilted he h₂ (le_of_not_ge h)).1
  · rw [(tall hd (le_of_not_ge h₂)).2, gap]
    congr 1
    ring
  · rw [(tall hd (le_of_not_ge h₂)).2]
    exact gap_zero hd (by linarith)

private lemma gap_scale {k : ℝ} (hk : 0 ≤ k) (d e : ℝ) :
    gap (k * d) (k * e) = k * gap d e := by
  rw [gap, gap, mul_pow, mul_pow, ← mul_sub, sqrt_mul (sq_nonneg k), sqrt_sq hk]

/-- Uniform scaling multiplies the span by the same factor. -/
theorem span_scale {k : ℝ} (hk : 0 ≤ k) (d e : ℝ) :
    span (k * d) (k * e) = k * span d e := by
  have ho : offset (k * d) (k * e) = k * offset d e := by
    rw [offset, offset, mul_max_of_nonneg _ _ hk, mul_zero, gap_scale hk]
    congr 1
    ring
  rw [span, span, ho, ← mul_sub, gap_scale hk, gap_scale hk, mul_add]

/-- Unit-separation normalization from the three-center lemma. -/
theorem span_normalized (hd : 0 < d) (e : ℝ) : span d e = d * span 1 (e / d) := by
  rw [← span_scale hd.le, mul_one, mul_div_cancel₀ _ hd.ne']

@[simp] theorem span_zero (e : ℝ) : span 0 e = 0 := by
  have h (y : ℝ) : gap 0 y = 0 := sqrt_eq_zero_of_nonpos (by nlinarith [sq_nonneg y])
  simp only [span, h, add_zero]

end Minlp.ThreeCenters
