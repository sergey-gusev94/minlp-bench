module

public import Mathlib.Analysis.Convex.Deriv
public import Mathlib.Analysis.Convex.Topology
public import Mathlib.Analysis.SpecialFunctions.Log.Deriv
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Joint concavity for the logarithm of a function affine in one coordinate

This is the general endpoint theorem in the termwise-convexity chapter.
The proof computes derivatives only on lines. Completing a square in the
line direction gives the determinant test without introducing a matrix.
The reverse implication uses the direction that makes this square vanish.
Continuity then extends the result to the boundary of the rectangle.
-/

namespace Minlp.LogCurvature
noncomputable section

open Set
open scoped Topology

/-- The coefficient function and its derivatives on the given interval.
At finite endpoints only one-sided derivatives are needed. -/
structure SmoothOn (a da dda : ℝ → ℝ) (X : Set ℝ) : Prop where
  first : ∀ x ∈ X, HasDerivWithinAt a (da x) X x
  second : ∀ x ∈ X, HasDerivWithinAt da (dda x) X x
  continuous : ContinuousOn dda X

/-- The sign of this polynomial in the coefficient data decides concavity.
It is affine in the first coordinate of the rectangle. -/
def criterion (a b da db dda ddb t : ℝ) : ℝ :=
  2 * da * b * db - a * db ^ 2 - b ^ 2 * dda + t * b * (db ^ 2 - b * ddb)

/-- The block on the original pair of coordinates. -/
def block (a b : ℝ → ℝ) (p : ℝ × ℝ) : ℝ := Real.log (a p.2 + b p.2 * p.1)

private def test (a b da db dda ddb : ℝ → ℝ) (p : ℝ × ℝ) : ℝ :=
  criterion (a p.2) (b p.2) (da p.2) (db p.2) (dda p.2) (ddb p.2) p.1

/-- The numerator of the second derivative along the direction (u,v). -/
private def num (a b da db dda ddb t u v : ℝ) : ℝ :=
  (dda * v ^ 2 + ddb * v ^ 2 * t + 2 * db * v * u) * (a + b * t) -
    (da * v + (db * v * t + b * u)) ^ 2

private theorem num_nonpos {a b da db dda ddb t : ℝ} (hp : 0 < a + b * t) (hb : b ≠ 0)
    (hn : 0 ≤ criterion a b da db dda ddb t) (u v : ℝ) :
    num a b da db dda ddb t u v ≤ 0 := by
  have h : b ^ 2 * num a b da db dda ddb t u v =
      - (b ^ 2 * u - (a * db - b * da) * v) ^ 2 -
        (a + b * t) * criterion a b da db dda ddb t * v ^ 2 := by
    unfold num criterion
    ring
  apply nonpos_of_mul_nonpos_right _ (sq_pos_of_ne_zero hb)
  rw [h]
  exact sub_nonpos.mpr <| (neg_nonpos.mpr (sq_nonneg _)).trans
    (mul_nonneg (mul_nonneg hp.le hn) (sq_nonneg _))

private theorem test_of_num {a b da db dda ddb t : ℝ} (hp : 0 < a + b * t) (hb : b ≠ 0)
    (h : ∀ u v, num a b da db dda ddb t u v ≤ 0) :
    0 ≤ criterion a b da db dda ddb t := by
  have eq : num a b da db dda ddb t (a * db - b * da) (b ^ 2) =
      -(b ^ 2 * (a + b * t) * criterion a b da db dda ddb t) := by
    unfold num criterion
    ring
  have h' := h (a * db - b * da) (b ^ 2)
  rw [eq, neg_nonpos] at h'
  exact nonneg_of_mul_nonneg_right h' (mul_pos (sq_pos_of_ne_zero hb) hp)

private theorem interpolate {a b da db dda ddb t l u : ℝ} (hlu : l < u) (ht : t ∈ Icc l u)
    (hl : 0 ≤ criterion a b da db dda ddb l) (hu : 0 ≤ criterion a b da db dda ddb u) :
    0 ≤ criterion a b da db dda ddb t := by
  apply nonneg_of_mul_nonneg_right _ (sub_pos.mpr hlu)
  have eq : (u - l) * criterion a b da db dda ddb t =
      (u - t) * criterion a b da db dda ddb l + (t - l) * criterion a b da db dda ddb u := by
    unfold criterion
    ring
  rw [eq]
  exact add_nonneg (mul_nonneg (sub_nonneg.mpr ht.2) hl) (mul_nonneg (sub_nonneg.mpr ht.1) hu)

private def path (p d : ℝ × ℝ) : ℝ →ᵃ[ℝ] ℝ × ℝ := AffineMap.lineMap p (d + p)

private theorem path_zero (p d : ℝ × ℝ) : path p d 0 = p := AffineMap.lineMap_apply_zero _ _

private def slope (a b da db : ℝ → ℝ) (d p : ℝ × ℝ) : ℝ :=
  (da p.2 * d.2 + (db p.2 * d.2 * p.1 + b p.2 * d.1)) / (a p.2 + b p.2 * p.1)

private def second (a b da db dda ddb : ℝ → ℝ) (d p : ℝ × ℝ) : ℝ :=
  num (a p.2) (b p.2) (da p.2) (db p.2) (dda p.2) (ddb p.2) p.1 d.1 d.2 /
    (a p.2 + b p.2 * p.1) ^ 2

variable {a b da db dda ddb : ℝ → ℝ} {X : Set ℝ} {l u : ℝ}

private theorem line_derivatives (ha : SmoothOn a da dda X) (hb : SmoothOn b db ddb X)
    (hp : ∀ p ∈ Icc l u ×ˢ X, 0 < a p.2 + b p.2 * p.1)
    (p d : ℝ × ℝ) (s : ℝ) (hs : s ∈ interior (path p d ⁻¹' (Icc l u ×ˢ X))) :
    HasDerivAt (block a b ∘ path p d) (slope a b da db d (path p d s)) s ∧
    HasDerivAt (slope a b da db d ∘ path p d) (second a b da db dda ddb d (path p d s)) s := by
  have hpt : path p d s ∈ Icc l u ×ˢ X := (interior_subset hs : s ∈ path p d ⁻¹' (Icc l u ×ˢ X))
  have ht : HasDerivAt (fun y => (path p d y).1) d.1 s := by
    simpa [path, AffineMap.lineMap_apply_module'] using
      ((hasDerivAt_id' s).mul_const d.1).add_const p.1
  have hx : HasDerivAt (fun y => (path p d y).2) d.2 s := by
    simpa [path, AffineMap.lineMap_apply_module'] using
      ((hasDerivAt_id' s).mul_const d.2).add_const p.2
  have along {f f' : ℝ → ℝ} (h : ∀ x ∈ X, HasDerivWithinAt f (f' x) X x) :
      HasDerivAt (fun y => f (path p d y).2) (f' (path p d s).2 * d.2) s := by
    have maps : MapsTo (fun y => (path p d y).2) (path p d ⁻¹' (Icc l u ×ˢ X)) X :=
      fun _ hy => hy.2
    exact ((h _ hpt.2).comp s hx.hasDerivWithinAt maps).hasDerivAt
      (mem_interior_iff_mem_nhds.mp hs)
  have hR := (along ha.first).add ((along hb.first).mul ht)
  have hR' := ((along ha.second).mul_const d.2).add
    ((((along hb.second).mul_const d.2).mul ht).add ((along hb.first).mul_const d.1))
  have hn := (hp _ hpt).ne'
  refine ⟨hR.log hn, (hR'.div hR hn).congr_deriv ?_⟩
  simp only [second, num, Pi.add_apply, Pi.mul_apply]
  ring

private theorem second_nonpos_of_concave {D : Set ℝ} {f f' f'' : ℝ → ℝ}
    (hf : ConcaveOn ℝ D f)
    (hd : ∀ s ∈ interior D, HasDerivAt f (f' s) s ∧ HasDerivAt f' (f'' s) s)
    (s : ℝ) (hs : s ∈ interior D) : f'' s ≤ 0 := by
  have h := (hf.subset interior_subset hf.1.interior).antitoneOn_deriv
    (fun y hy => (hd y hy).1.differentiableAt)
  have h' : AntitoneOn f' (interior D) := by
    intro y hy z hz hyz
    rw [← (hd y hy).1.deriv, ← (hd z hz).1.deriv]
    exact h hy hz hyz
  rw [← (hd s hs).2.deriv, ← derivWithin_of_mem_nhds (isOpen_interior.mem_nhds hs)]
  exact h'.derivWithin_nonpos

/-- Concavity gives the test in the interior by considering all directions. -/
private theorem interior_test (ha : SmoothOn a da dda X) (hb : SmoothOn b db ddb X)
    (hp : ∀ p ∈ Icc l u ×ˢ X, 0 < a p.2 + b p.2 * p.1) (hn : ∀ x ∈ X, b x ≠ 0)
    (hc : ConcaveOn ℝ (Icc l u ×ˢ X) (block a b))
    (p : ℝ × ℝ) (h : p ∈ interior (Icc l u ×ˢ X)) : 0 ≤ test a b da db dda ddb p := by
  have hmem := interior_subset h
  apply test_of_num (hp p hmem) (hn _ hmem.2)
  intro v w
  let d : ℝ × ℝ := (v, w)
  have h0 : (0 : ℝ) ∈ interior (path p d ⁻¹' (Icc l u ×ˢ X)) := by
    have hcont : Continuous (path p d) := AffineMap.lineMap_continuous
    rw [mem_interior_iff_mem_nhds]
    apply hcont.continuousAt.preimage_mem_nhds
    rw [path_zero]
    exact mem_interior_iff_mem_nhds.mp h
  have hsec := second_nonpos_of_concave (hc.comp_affineMap (path p d))
    (f' := slope a b da db d ∘ path p d) (f'' := second a b da db dda ddb d ∘ path p d)
    (line_derivatives ha hb hp p d) 0 h0
  rw [Function.comp_apply, path_zero, second] at hsec
  simpa using (div_le_iff₀ (pow_pos (hp p hmem) 2)).mp hsec

private theorem smooth_cont {f g : ℝ → ℝ} (h : ∀ x ∈ X, HasDerivWithinAt f (g x) X x) :
    ContinuousOn (fun p : ℝ × ℝ => f p.2) (Icc l u ×ˢ X) := by
  have hc : ContinuousOn f X := fun x hx => (h x hx).continuousWithinAt
  exact hc.comp' continuous_snd.continuousOn fun _ h => h.2

private theorem test_cont (ha : SmoothOn a da dda X) (hb : SmoothOn b db ddb X) :
    ContinuousOn (test a b da db dda ddb) (Icc l u ×ˢ X) := by
  have hf := smooth_cont (l := l) (u := u) ha.first
  have hg := smooth_cont (l := l) (u := u) hb.first
  have hf' := smooth_cont (l := l) (u := u) ha.second
  have hg' := smooth_cont (l := l) (u := u) hb.second
  have maps : MapsTo Prod.snd (Icc l u ×ˢ X) X := fun _ h => h.2
  have hf'' := ha.continuous.comp' continuous_snd.continuousOn maps
  have hg'' := hb.continuous.comp' continuous_snd.continuousOn maps
  unfold test criterion
  exact ((((continuousOn_const.mul hf').mul hg).mul hg').sub
    (hf.mul (hg'.pow 2)) |>.sub ((hg.pow 2).mul hf'')).add
      ((continuous_fst.continuousOn.mul hg).mul ((hg'.pow 2).sub (hg.mul hg'')))

/-- A nonpositive second derivative on every line proves joint concavity. -/
private theorem concave_of_test (ha : SmoothOn a da dda X) (hb : SmoothOn b db ddb X)
    (hx : Convex ℝ X)
    (hp : ∀ p ∈ Icc l u ×ˢ X, 0 < a p.2 + b p.2 * p.1) (hn : ∀ x ∈ X, b x ≠ 0)
    (htest : ∀ p ∈ Icc l u ×ˢ X, 0 ≤ test a b da db dda ddb p) :
    ConcaveOn ℝ (Icc l u ×ˢ X) (block a b) := by
  have hc := (convex_Icc l u).prod hx
  have cont : ContinuousOn (block a b) (Icc l u ×ˢ X) :=
    ((smooth_cont ha.first).add ((smooth_cont hb.first).mul continuous_fst.continuousOn)).log
      (fun p h => (hp p h).ne')
  refine ⟨hc, ?_⟩
  intro p hp' q hq i j hi hj hij
  let d := q - p
  let D := path p d ⁻¹' (Icc l u ×ˢ X)
  have hder := line_derivatives ha hb hp p d
  have hcont : Continuous (path p d) := AffineMap.lineMap_continuous
  have hline : ConcaveOn ℝ D (block a b ∘ path p d) := by
    apply concaveOn_of_hasDerivWithinAt2_nonpos (hc.affine_preimage (path p d))
      (cont.comp hcont.continuousOn fun _ h => h)
      (f' := slope a b da db d ∘ path p d) (f'' := second a b da db dda ddb d ∘ path p d)
    · exact fun s hs => (hder s hs).1.hasDerivWithinAt
    · exact fun s hs => (hder s hs).2.hasDerivWithinAt
    · intro s hs
      have hm : path p d s ∈ Icc l u ×ˢ X := (interior_subset hs : s ∈ D)
      exact div_nonpos_of_nonpos_of_nonneg (num_nonpos (hp _ hm) (hn _ hm.2)
        (htest _ hm) d.1 d.2) (sq_nonneg _)
  have hz : path p d 0 = p := path_zero _ _
  have ho : path p d 1 = q := by simp [path, d]
  have h₀ : (0 : ℝ) ∈ D := show path p d 0 ∈ _ from hz.symm ▸ hp'
  have h₁ : (1 : ℝ) ∈ D := show path p d 1 ∈ _ from ho.symm ▸ hq
  have h := hline.2 h₀ h₁ hi hj hij
  simp only [Function.comp_apply, Convex.combo_affine_apply hij, hz, ho] at h
  exact h

/-- For a nondegenerate closed rectangle, possibly unbounded in the second
coordinate, the two endpoint inequalities are necessary and sufficient for
joint concavity. They are required throughout the second coordinate interval. -/
theorem concaveOn_iff (ha : SmoothOn a da dda X) (hb : SmoothOn b db ddb X)
    (hlu : l < u) (hx : Convex ℝ X) (hclosed : IsClosed X) (hint : (interior X).Nonempty)
    (hp : ∀ p ∈ Icc l u ×ˢ X, 0 < a p.2 + b p.2 * p.1) (hn : ∀ x ∈ X, b x ≠ 0) :
    ConcaveOn ℝ (Icc l u ×ˢ X) (block a b) ↔ ∀ x ∈ X,
      0 ≤ criterion (a x) (b x) (da x) (db x) (dda x) (ddb x) l ∧
      0 ≤ criterion (a x) (b x) (da x) (db x) (dda x) (ddb x) u := by
  constructor
  · intro hf
    have hi : (interior (Icc l u ×ˢ X)).Nonempty := by
      rw [interior_prod_eq, interior_Icc]
      exact (nonempty_Ioo.mpr hlu).prod hint
    have eq := ((convex_Icc l u).prod hx).closure_interior_eq_closure_of_nonempty_interior hi
    rw [(isClosed_Icc.prod hclosed).closure_eq] at eq
    have htest : ∀ p ∈ Icc l u ×ˢ X, 0 ≤ test a b da db dda ddb p := by
      intro p h
      apply le_on_closure (interior_test ha hb hp hn hf) continuousOn_const
      · rw [eq]
        exact test_cont ha hb
      · rwa [eq]
    intro x h
    exact ⟨htest (l, x) ⟨left_mem_Icc.mpr hlu.le, h⟩, htest (u, x) ⟨right_mem_Icc.mpr hlu.le, h⟩⟩
  · intro ht
    apply concave_of_test ha hb hx hp hn
    exact fun p h => interpolate hlu h.1 (ht p.2 h.2).1 (ht p.2 h.2).2

end
end Minlp.LogCurvature
