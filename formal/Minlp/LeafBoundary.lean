module

public import Minlp.LeafLocal
public import Minlp.LeafStationSigns
public import Mathlib.Tactic.Linarith

@[expose] public section

/-!
# Leaf motion at the last stationary zero

If motion away from a leaf bound improves the mixed term at larger
center values, the inward derivative decreases with the center. A
strictly positive derivative at the last stationary zero would give a
uniform lower bound by a positive multiple of an RLT product. The same
holds even for a zero derivative if the center is already at one.
-/

noncomputable section
namespace Minlp.Leaf

variable {m : ℕ}
open Set Filter Topology

variable {p : Data m} {r : ℝ} {u : X m}

private theorem lit_bounds (j : Bool) (y : X m) (hy : y ∈ box) (i : Fin m) :
    lit j (y i) ∈ Icc (0:ℝ) 1 := by
  have low : 0 ≤ y i := hy.1 i
  have high : y i ≤ 1 := hy.2 i
  cases j
  · exact ⟨sub_nonneg.mpr high, sub_le_self _ low⟩
  · exact ⟨low,high⟩

/-- Compare a point to the point with the given leaf reset to the
stationary value. The discarded square has nonnegative coefficient. -/
private theorem tangent (s : Last p r u) (h : Tight p) (i : Fin m)
    (t : ℝ) (ht : t ∈ Icc (0:ℝ) 1) (y : X m) (hy : y ∈ box) :
    (grad p r u i + k p i * (t-r)) * (y i-u i) ≤ val p t y := by
  have ha := h.valid t ht _ (update_box hy i (show u i ∈ Icc (0 : ℝ) 1 from ⟨s.point.1 i,s.point.2 i⟩))
  rw [leaf_update] at ha
  unfold grad at ha ⊢
  linarith only [ha, mul_nonneg (h.d_nonneg i) (sq_nonneg (y i-u i))]

/-- The lower bound for the derivative is affine with negative slope.
Tightness forces a zero at the last stationary center, strictly below one. -/
private theorem inward_slope (s : Last p r u) (h : Tight p) (i : Fin m) (j : Bool)
    {g slope : ℝ} (hg : 0 ≤ g) (hslope : 0 < slope)
    (bound : ∀ t ∈ Icc (0:ℝ) 1, ∀ y ∈ box,
      (g + slope * (r-t)) * lit j (y i) ≤ val p t y) :
    g = 0 ∧ r ≠ 1 := by
  have no : ¬ Dom p (fun t y => (1-t) * lit j (y i)) := h.cross i false j
  constructor
  · by_contra ne
    have pos := hg.lt_of_ne (Ne.symm ne)
    apply no
    refine dom_glue h.valid ?_ ?_
    · intro t ht y hy
      have hi := lit_bounds j y hy i
      exact (mul_le_of_le_one_left hi.1 (sub_le_self _ ht.1)).trans hi.2
    intro t ht y hy hz
    rcases le_or_gt t r with le | gt
    · have lim : Continuous fun w : ℝ × X m => g + slope * (r-w.1) := by fun_prop
      have strict : g/2 < g + slope * (r-t) := by
        linarith only [pos, mul_nonneg hslope.le (sub_nonneg.mpr le)]
      refine ⟨g/2,half_pos pos,?_⟩
      filter_upwards [(lim.continuousAt (x := (t,y))).eventually (lt_mem_nhds strict)] with w hw
      intro hc
      rw [← mul_assoc]
      apply le_trans _ (bound w.1 hc.1 w.2 hc.2)
      apply mul_le_mul_of_nonneg_right _ (lit_bounds j w.2 hc.2 i).1
      exact (mul_le_of_le_one_right (half_pos pos).le (sub_le_self _ hc.1.1)).trans hw.le
    · have hne : dt p t y ≠ 0 := fun he =>
        (not_le.mpr gt) (s.last t y ⟨ht,hy,hz,he⟩)
      apply (nonstat_upper h.valid ⟨s.time.1.trans_lt gt,ht.2⟩ hy hz hne).mono
      intro t' ht' y' hy'
      exact mul_le_of_le_one_right (sub_nonneg.mpr ht'.2) (lit_bounds j y' hy' i).2
  · intro eq
    apply no
    refine ⟨slope,hslope,?_⟩
    intro t ht y hy
    rw [← mul_assoc, ← eq]
    exact le_trans (mul_le_mul_of_nonneg_right (le_add_of_nonneg_left hg)
      (lit_bounds j y hy i).1) (bound t ht y hy)

/-- A leaf move with negative mixed increment has zero first variation.
At an upper-endpoint center it can also be traversed in reverse locally. -/
theorem Last.inward (s : Last p r u) (h : Tight p) (i : Fin m) (v : ℝ)
    (hv : v ∈ Icc (0:ℝ) 1) (hk : k p i*(v-u i)<0) :
    grad p r u i = 0 ∧ (r=1 → u i ∈ Ioo (0:ℝ) 1) := by
  have lo : 0 ≤ u i := s.point.1 i
  have hi : u i ≤ 1 := s.point.2 i
  rcases lo.eq_or_lt with e | ltu
  · have kg : k p i < 0 := by
      by_contra! hn
      exact (not_le.mpr hk) (mul_nonneg hn (sub_nonneg.mpr (e.symm.le.trans hv.1)))
    have g := s.toStationary.grad_nonneg h.valid i 1 ⟨zero_le_one,le_rfl⟩
    simp only [← e,sub_zero,mul_one] at g
    have hp := inward_slope s h i true g (neg_pos.mpr kg) (by
      intro t ht y hy
      have bnd := tangent s h i t ht y hy
      rw [← e, sub_zero] at bnd
      change _ * y i ≤ _
      linarith only [bnd])
    exact ⟨hp.1, fun he => (hp.2 he).elim⟩
  rcases hi.eq_or_lt with e | ult
  · have kg : 0 < k p i := by
      by_contra! hn
      exact (not_le.mpr hk) (mul_nonneg_of_nonpos_of_nonpos hn
        (sub_nonpos.mpr (hv.2.trans e.symm.le)))
    have g := s.toStationary.grad_nonneg h.valid i 0 ⟨le_rfl,zero_le_one⟩
    simp only [e,zero_sub,mul_neg,mul_one] at g
    have hp := inward_slope s h i false g kg (by
      intro t ht y hy
      have bnd := tangent s h i t ht y hy
      rw [e] at bnd
      change _ * (1-y i) ≤ _
      linarith only [bnd])
    exact ⟨neg_eq_zero.mp hp.1, fun he => (hp.2 he).elim⟩
  exact ⟨s.toStationary.grad_zero h.valid i ⟨ltu,ult⟩, fun _ => ⟨ltu,ult⟩⟩

end Minlp.Leaf
