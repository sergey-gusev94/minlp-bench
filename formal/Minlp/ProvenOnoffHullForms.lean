module

public import Minlp.OnOffHull
public import Minlp.OnOffHullCopies
public import Mathlib.Topology.Semicontinuity.Basic

@[expose] public section

/-!
# Uniform perspective bounds and exact compaction of disjunctions

Supplement A, `onoff-hull-forms`. Both constants in the uniform gap estimate
are attained on the scaled box. A radial secant bounds the derivative from
above, so the proof needs no continuity assumption on the derivative.
For private copies, the binary partition gives both formulations of the
box rows. A single pass over rational endpoints computes the exact bound
for a convex diagonal quadratic on the real box.
-/

namespace Minlp.OnOffHull
open Set Filter
open scoped Topology

variable {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]
variable {E : V → ℝ} {S D : Set V}

/-- A strict upper bound on the divergence at an anchor persists nearby.
Choose one outward secant at the anchor and use the same scale nearby. -/
private theorem divergence_usc (h : ConvexOn ℝ D E) (ho : IsOpen D)
    (hd : ∀ u ∈ D, DifferentiableAt ℝ E u) (hs : S ⊆ D) :
    UpperSemicontinuousOn (fun u => E 0 - intercept E u) S := by
  intro u hu b hb
  have hu' := hs hu
  have hp : HasDerivAt (fun t : ℝ => t • u) u 1 := by
    simpa using (hasDerivAt_id' (1 : ℝ)).smul_const u
  have he : HasDerivAt (fun t : ℝ => E (t • u)) (fderiv ℝ E u u) 1 := by
    have dd : HasFDerivAt E (fderiv ℝ E u) ((1 : ℝ) • u) := by
      simpa using (hd u hu').hasFDerivAt
    exact dd.comp_hasDerivAt _ hp
  have htend := (hasDerivAt_iff_tendsto_slope_left_right.mp he).2
  have hlt : fderiv ℝ E u u < b - E 0 + E u := by
    change E 0 - intercept E u < b at hb
    unfold intercept at hb
    linarith
  have hmem : ∀ᶠ t : ℝ in 𝓝[>] 1, t • u ∈ D :=
    (hp.continuousAt.continuousWithinAt).eventually (ho.mem_nhds (by simpa using hu'))
  obtain ⟨t, ⟨hsec, htu⟩, ht⟩ := (((htend.eventually (gt_mem_nhds hlt)).and hmem).and
    (self_mem_nhdsWithin (s := Ioi (1 : ℝ)))).exists
  have ht' : 0 < t - 1 := sub_pos.mpr ht
  rw [slope_def_field, one_smul] at hsec
  have hc : ContinuousAt (fun z : V => t • z) u := by fun_prop
  have huE := (hd u hu').continuousAt
  have htE := (hd _ htu).continuousAt.comp hc
  have hg : ContinuousAt (fun z => E 0 - E z + (E (t • z) - E z)/(t - 1)) u :=
    (continuousAt_const.sub huE).add ((htE.sub huE).div_const _)
  have hsmall : E 0 - E u + (E (t • u) - E u)/(t - 1) < b := by linarith only [hsec]
  filter_upwards [self_mem_nhdsWithin, hg.continuousWithinAt.eventually (gt_mem_nhds hsmall),
    hc.continuousWithinAt.eventually (ho.mem_nhds htu)] with z hz hzlt htz
  have hh := support h (hs hz) (hd _ (hs hz)) zero_lt_one
    (v := t • z) (by rw [inv_one, one_smul]; exact htz)
  simp only [plane, perspective, intercept, inv_one, one_smul, one_mul, map_smul,
    smul_eq_mul] at hh
  have hslope : fderiv ℝ E z z ≤ (E (t • z) - E z)/(t - 1) :=
    (le_div_iff₀ ht').mpr (by linarith only [hh])
  change E 0 - intercept E z < b
  unfold intercept
  linarith only [hslope, hzlt]

/-- The constants work simultaneously for all positive scales and linked
copies. The set of anchors may be any compact subset containing zero. -/
theorem uniform_gap (h : ConvexOn ℝ D E) (ho : IsOpen D)
    (hd : ∀ u ∈ D, DifferentiableAt ℝ E u) (hs : S ⊆ D)
    (hk : IsCompact S) (h0 : 0 ∈ S) :
    ∃ B C : ℝ,
      IsGreatest ((fun u => E 0 - intercept E u) '' S) B ∧
      IsGreatest ((fun u => E u - E 0 - fderiv ℝ E 0 u) '' S) C ∧
      ∀ (α β y : ℝ) (u v : V), 0 < α → 0 < β → y ∈ Icc (0 : ℝ) 1 →
        u ∈ S → v = ((α + β)*y) • u →
        slices E α β v y - perspective E v (α + β*y) ∈
          Icc 0 (min (α*(1-y)*B) ((α+β)*y*C)) := by
  have hc : ContinuousOn E S := fun u hu => (hd u (hs hu)).continuousAt.continuousWithinAt
  have hc' : ContinuousOn (fun u => E u - E 0 - fderiv ℝ E 0 u) S :=
    (hc.sub continuousOn_const).sub (fderiv ℝ E 0).continuous.continuousOn
  obtain ⟨w, hw, hB⟩ := (divergence_usc h ho hd hs).exists_isMaxOn ⟨0,h0⟩ hk
  obtain ⟨z, hz, hC⟩ := hk.exists_isMaxOn ⟨0,h0⟩ hc'
  refine ⟨_, _, ⟨⟨w, hw, rfl⟩, ?_⟩, ⟨⟨z, hz, rfl⟩, ?_⟩, ?_⟩
  · rintro _ ⟨u, hu, rfl⟩
    exact hB hu
  · rintro _ ⟨u, hu, rfl⟩
    exact hC hu
  intro α β y u v ha hb hy hu hv
  have hg := gap h (hs h0) (hs hu) (hd 0 (hs h0)) (hd u (hs hu)) ha hb hy hv
  exact ⟨hg.1, hg.2.trans (min_le_min
    (mul_le_mul_of_nonneg_left (hB hu) (mul_nonneg ha.le (sub_nonneg.mpr hy.2)))
    (mul_le_mul_of_nonneg_left (hC hu) (mul_nonneg (add_pos ha hb).le hy.1)))⟩

/-- Copy displacement for the optional integer-slice allowance. The target
selector can be any nonnegative number, including either binary value. -/
theorem clipped_copy {l u v y b η δ₁ δ₂ : ℝ} (hl : l ≤ u) (hb : 0 ≤ b)
    (hy : |y - b| ≤ η) (hδ : 0 ≤ δ₁) (hv : v ∈ Icc (l*y - δ₁) (u*y + δ₂)) :
    |v - (projIcc _ _ (mul_le_mul_of_nonneg_right hl hb) v : ℝ)| ≤
      η * max |l| |u| + max δ₁ δ₂ := by
  have hη := (abs_nonneg _).trans hy
  have hL := mul_le_mul hy (le_max_left |l| |u|) (abs_nonneg _) hη
  have hU := mul_le_mul hy (le_max_right |l| |u|) (abs_nonneg _) hη
  rw [← abs_mul] at hL hU
  let d := η * max |l| |u| + max δ₁ δ₂
  have hd : 0 ≤ d := add_nonneg
    (mul_nonneg hη ((abs_nonneg _).trans (le_max_left _ _))) (hδ.trans (le_max_left _ _))
  have h1 : l*b ≤ d + v := by
    unfold d
    linarith only [hv.1, (abs_le.mp hL).1, le_max_left δ₁ δ₂]
  have h2 : v - d ≤ u*b := by
    unfold d
    linarith only [hv.2, (abs_le.mp hU).2, le_max_right δ₁ δ₂]
  change |v - (projIcc _ _ _ v : ℝ)| ≤ d
  rw [coe_projIcc, abs_le]
  constructor
  · rw [le_sub_comm]
    exact max_le (by linarith only [h1]) ((min_le_right _ _).trans (by linarith only [hd]))
  · rw [sub_le_comm]
    exact (le_min h2 (sub_le_self v hd)).trans (le_max_right _ _)

open Finset FiniteLog
variable {I K R : Type*}

/-- With a binary partition the aggregate bounds can be intersected with
each alternative before forming the box rows. The remaining constraints
may restrict the aggregate to any subset of the retained box. -/
theorem Block.binary_compaction [Fintype K] (P : Block I K R)
    {x l u : I → ℝ} {y : K → ℝ} (hy : ∀ k, y k = 0 ∨ y k = 1)
    (hp : ∑ k, y k = 1) (hb : P.bounds) (ho : ∀ r, P.row r 0 0 ≤ 0)
    (hd : ∀ z ∈ P.retained, ∀ i, z i ∈ Icc (l i) (u i)) :
    ((∃ v, P.links x y v ∧ P.rows y v) ↔ P.compact x y) ∧
    (∀ v, P.links x y v → (P.rows y v ↔ P.compactRows x y)) ∧
    (P.compact x y ↔ x ∈ P.retained ∧
      (∀ i, x i ∈ Icc (value (fun k => max (P.lower k i) (l i)) y)
        (value (fun k => min (P.upper k i) (u i)) y)) ∧ P.compactRows x y) := by
  have hi (k : K) : ∃ z : ℤ, 0 ≤ z ∧ y k = z := by
    rcases hy k with h | h
    · exact ⟨0, le_rfl, by simp [h]⟩
    · exact ⟨1, zero_le_one, by simp [h]⟩
  choose z hz hzy using hi
  have hs : ∑ k, z k = 1 := by
    simp_rw [hzy] at hp
    exact_mod_cast hp
  obtain ⟨j, hj⟩ := integer_choice hz hs
  have he : y = choice j := (funext hzy).trans hj
  refine ⟨P.compact_exact hb ho ⟨j, he⟩, ?_, ?_⟩
  · rw [he]
    exact fun _ hv => P.exchange hb ho hv
  rw [he]
  simp only [Block.compact, choice_value]
  refine and_congr_right fun hx => and_congr_left fun _ => ?_
  constructor
  · exact fun h i => ⟨max_le (h i).1 (hd x hx i).1, le_min (h i).2 (hd x hx i).2⟩
  · exact fun h i => ⟨(max_le_iff.mp (h i).1).1, (le_min_iff.mp (h i).2).1⟩

/-- A compact point lifts exactly if and only if every row that fails
at the origin belongs to the selected alternative. In particular, two
distinct forced alternatives preclude an exact lift. -/
theorem Block.off_criterion [Fintype K] (P : Block I K R) (hb : P.bounds)
    {x : I → ℝ} {j : K} :
    (∃ v, P.links x (choice j) v ∧ P.rows (choice j) v) ↔
      P.compact x (choice j) ∧ ∀ r, 0 < P.row r 0 0 → j = P.owner r := by
  constructor
  · rintro ⟨v, hl, hr⟩
    obtain ⟨hx, rfl⟩ := P.unique_lift.mp hl
    refine ⟨⟨hx.1, by simpa only [choice_value] using hx.2, fun r => ?_⟩, ?_⟩
    · rw [choice_value]
      by_cases he : j = P.owner r
      · simpa [he, choice, P.diag] using hr r
      · exact hb r j he x hx
    · intro r hp
      by_contra he
      exact hp.not_ge (by simpa [choice, he] using hr r)
  · rintro ⟨hc, hf⟩
    obtain ⟨v, hl, hr⟩ := P.relaxed_lift (δ := fun r => P.row r 0 0) (fun _ => le_rfl) hc
    refine ⟨v, hl, fun r => (hr r).trans ?_⟩
    by_cases he : j = P.owner r
    · simp [choice, he]
    · simpa [choice, he] using le_of_not_gt (mt (hf r) he)

/-- The first component sums contributions to one big-M coefficient.
The second counts the two endpoint evaluations at each coordinate. -/
def scanEndpoints (q : I → Quadratic ℚ) (l u : I → ℚ) : List I → ℚ × ℕ
  | [] => (0,0)
  | i :: is =>
    let tail := scanEndpoints q l u is
    (max ((q i).eval (l i)) ((q i).eval (u i)) + tail.1, tail.2 + 2)

/-- Rational arithmetic gives the attained maximum over the real box
using two quadratic evaluations per coordinate. -/
theorem endpoint_scan_exact [Fintype I] (q : I → Quadratic ℚ) (c : ℚ)
    {l u : I → ℚ} (ha : ∀ i, 0 ≤ (q i).a) (h : ∀ i, l i ≤ u i) :
    let result := scanEndpoints q l u univ.toList
    let p : I → Quadratic ℝ := fun i => ⟨(q i).a, (q i).b, (q i).c⟩
    result.2 = 2 * Fintype.card I ∧
      IsGreatest ((fun x : I → ℝ => (c : ℝ) + ∑ i, (p i).eval (x i)) ''
        {x | ∀ i, x i ∈ Icc (l i : ℝ) (u i : ℝ)}) ((c + result.1 : ℚ) : ℝ) := by
  have he (is : List I) : scanEndpoints q l u is =
      ((is.map fun i => max ((q i).eval (l i)) ((q i).eval (u i))).sum, 2 * is.length) := by
    induction is with
    | nil => simp [scanEndpoints]
    | cons i is ih =>
      simp only [scanEndpoints, ih, List.map_cons, List.sum_cons, List.length_cons, mul_add, mul_one]
  intro result p
  have hp := quadratic_maximum p (c : ℝ) (l := fun i => (l i : ℝ))
    (u := fun i => (u i : ℝ)) (fun i => Rat.cast_nonneg.mpr (ha i))
    (fun i => Rat.cast_le.mpr (h i))
  simp only [result, he, sum_map_toList, length_toList, card_univ, true_and]
  simpa only [p, Quadratic.eval, Rat.cast_add, Rat.cast_mul, Rat.cast_sum, Rat.cast_max] using hp

end Minlp.OnOffHull
