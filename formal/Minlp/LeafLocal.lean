module

public import Minlp.LeafBasic
public import Mathlib.Tactic.Linarith

@[expose] public section

/-!
# Local lower bounds at zeros of a star quadratic

At a zero with nonzero center slope, the center must be an endpoint.
The secant from that endpoint still has slope bounded away from zero
when the leaves move slightly. Compactness turns such local lower
bounds into a uniform one on the cube.
-/

noncomputable section
namespace Minlp.Leaf

variable {m : ℕ}
open Set Filter Topology

def LocalDom (p : Data m) (f : ℝ → X m → ℝ) (t : ℝ) (y : X m) : Prop :=
  ∃ ε : ℝ, 0 < ε ∧ ∀ᶠ w in 𝓝 (t,y), w ∈ cube → ε * f w.1 w.2 ≤ val p w.1 w.2

variable {p : Data m} {t : ℝ} {y : X m} {f : ℝ → X m → ℝ}

theorem LocalDom.mono (h : LocalDom p f t y) {g : ℝ → X m → ℝ}
    (le : ∀ s ∈ Icc (0:ℝ) 1, ∀ u ∈ box, g s u ≤ f s u) : LocalDom p g t y := by
  obtain ⟨ε, hε, h⟩ := h
  refine ⟨ε, hε, ?_⟩
  filter_upwards [h] with w hw
  intro hbox
  exact (mul_le_mul_of_nonneg_left (le _ hbox.1 _ hbox.2) hε.le).trans (hw hbox)

theorem dom_glue (hp : Valid p) (hf : ∀ s ∈ Icc (0:ℝ) 1, ∀ u ∈ box, f s u ≤ 1)
    (hz : ∀ s ∈ Icc (0:ℝ) 1, ∀ u ∈ box, val p s u = 0 → LocalDom p f s u) :
    Dom p f := by
  have loc (w : ℝ × X m) (hw : w ∈ cube) : LocalDom p f w.1 w.2 := by
    rcases (hp _ hw.1 _ hw.2).eq_or_lt with h|h
    · exact hz _ hw.1 _ hw.2 h.symm
    obtain ⟨ε,hε,hlt⟩ := exists_between h
    refine ⟨ε,hε,?_⟩
    have ev : ∀ᶠ z in 𝓝 w, ε < val p z.1 z.2 :=
      continuousAt_const.eventually_lt (continuous_val p).continuousAt hlt
    filter_upwards [ev] with z he
    intro hz
    exact (mul_le_of_le_one_right hε.le (hf _ hz.1 _ hz.2)).trans he.le
  have h : ∀ᶠ ε in 𝓝 (0:ℝ), ∀ w ∈ cube, w ∈ cube → 0 < ε → ε * f w.1 w.2 ≤ val p w.1 w.2 := by
    apply compact_cube.eventually_forall_of_forall_eventually
    intro w hw
    obtain ⟨δ,hδ,hd⟩ := loc w hw
    have hs : ∀ᶠ z : ℝ × ℝ × X m in 𝓝 (0,w), z.1 < δ :=
      continuous_fst.continuousAt.eventually_lt continuousAt_const hδ
    have h₂ : ∀ᶠ z : ℝ × ℝ × X m in 𝓝 (0,w),
        z.2 ∈ cube → δ * f z.2.1 z.2.2 ≤ val p z.2.1 z.2.2 :=
      (continuous_snd.tendsto (0,w)).eventually hd
    filter_upwards [hs,h₂] with z hlt he
    intro hcube hpos
    rcases le_total 0 (f z.2.1 z.2.2) with hnn|hnp
    · exact (mul_le_mul_of_nonneg_right hlt.le hnn).trans (he hcube)
    · exact (mul_nonpos_of_nonneg_of_nonpos hpos.le hnp).trans (hp _ hcube.1 _ hcube.2)
  obtain ⟨ε,hall,hpos⟩ := ((h.filter_mono nhdsWithin_le_nhds).and
    (eventually_mem_nhdsWithin (a := (0:ℝ)) (s := Ioi 0))).exists
  exact ⟨ε,hpos,fun s hs u hu => hall (s,u) ⟨hs,hu⟩ ⟨hs,hu⟩ hpos⟩

private def secant (p : Data m) (t s : ℝ) (u : X m) := dt p t u + a p * (s-t)

private theorem secant_val (p : Data m) (t s : ℝ) (u : X m) :
    val p s u = val p t u + (s-t) * secant p t s u := by
  simp only [val,secant,dt,Finset.sum_add_distrib]
  simp only [show ∀ i, k p i * s * u i = s * (k p i * u i) by intro i; ring,
    show ∀ i, k p i * t * u i = t * (k p i * u i) by intro i; ring,
    ← Finset.mul_sum]
  ring

private theorem endpoint (hp : Valid p) (ht : t ∈ Icc (0:ℝ) 1) (hy : y ∈ box)
    (hv : val p t y = 0) (hne : dt p t y ≠ 0) :
    (t = 0 ∧ 0 < dt p t y) ∨ (t = 1 ∧ dt p t y < 0) := by
  have hcont : Continuous fun s => secant p t s y := by unfold secant; fun_prop
  have he : secant p t t y = dt p t y := by simp [secant]
  rcases lt_or_gt_of_ne hne with h|h
  · right
    refine ⟨ht.2.eq_of_not_lt ?_,h⟩
    intro lt
    have e : ∀ᶠ s in 𝓝 t, secant p t s y < 0 :=
      hcont.continuousAt.eventually_lt continuousAt_const (he.trans_lt h)
    obtain ⟨s,hs,hst,hs1⟩ := ((e.filter_mono nhdsWithin_le_nhds).and
      (eventually_mem_set.mpr (Ioo_mem_nhdsGT lt))).exists
    have nn := hp s ⟨ht.1.trans hst.le,hs1.le⟩ y hy
    rw [secant_val p t, hv, zero_add] at nn
    exact (mul_neg_of_pos_of_neg (sub_pos.mpr hst) hs).not_ge nn
  · left
    refine ⟨(ht.1.eq_of_not_lt ?_).symm,h⟩
    intro lt
    have e : ∀ᶠ s in 𝓝 t, 0 < secant p t s y :=
      continuousAt_const.eventually_lt hcont.continuousAt (h.trans_eq he.symm)
    obtain ⟨s,hs,hs0,hst⟩ := ((e.filter_mono nhdsWithin_le_nhds).and
      (eventually_mem_set.mpr (Ioo_mem_nhdsLT lt))).exists
    have nn := hp s ⟨hs0.le,hst.le.trans ht.2⟩ y hy
    rw [secant_val p t, hv, zero_add] at nn
    exact (mul_neg_of_neg_of_pos (sub_neg.mpr hst) hs).not_ge nn

theorem interior_stationary (hp : Valid p) (ht : t ∈ Ioo (0:ℝ) 1) (hy : y ∈ box)
    (hv : val p t y = 0) : Stationary p t y := by
  refine ⟨Ioo_subset_Icc_self ht,hy,hv,?_⟩
  by_contra h
  rcases endpoint hp (Ioo_subset_Icc_self ht) hy hv h with hl|hr
  · exact ht.1.ne' hl.1
  · exact ht.2.ne hr.1

private theorem continuous_secant (p : Data m) (t : ℝ) :
    Continuous fun w : ℝ × X m => secant p t w.1 w.2 := by
  unfold secant dt
  fun_prop

theorem nonstat_upper (hp : Valid p) (ht : t ∈ Ioc (0:ℝ) 1) (hy : y ∈ box)
    (hv : val p t y = 0) (hne : dt p t y ≠ 0) :
    LocalDom p (fun s _ => 1-s) t y := by
  obtain ⟨rfl, hs⟩ := (endpoint hp ⟨ht.1.le,ht.2⟩ hy hv hne).resolve_left
    (fun hl => ht.1.ne' hl.1)
  obtain ⟨ε,hε,he⟩ := exists_between (neg_pos.mpr hs)
  refine ⟨ε,hε,?_⟩
  have e : ∀ᶠ w : ℝ × X m in 𝓝 (1,y), secant p 1 w.1 w.2 < -ε :=
    (continuous_secant p 1).continuousAt.eventually_lt continuousAt_const
      (by simpa [secant] using (lt_neg.mpr he : dt p 1 y < -ε))
  filter_upwards [e] with w hw
  intro hbox
  rw [secant_val p 1]
  nlinarith [hp 1 (right_mem_Icc.mpr zero_le_one) _ hbox.2,
    mul_le_mul_of_nonpos_left hw.le (sub_nonpos.mpr hbox.1.2)]

private theorem lower (hp : Valid p) (hs : 0 < dt p 0 y) :
    LocalDom p (fun s _ => s) 0 y := by
  obtain ⟨ε,hε,he⟩ := exists_between hs
  refine ⟨ε,hε,?_⟩
  have e : ∀ᶠ w : ℝ × X m in 𝓝 (0,y), ε < secant p 0 w.1 w.2 :=
    continuousAt_const.eventually_lt (continuous_secant p 0).continuousAt
      (by simpa [secant] using he)
  filter_upwards [e] with w hw
  intro hbox
  rw [secant_val p 0, sub_zero, mul_comm ε]
  exact le_add_of_nonneg_of_le (hp 0 (left_mem_Icc.mpr zero_le_one) _ hbox.2)
    (mul_le_mul_of_nonneg_left hw.le hbox.1.1)

theorem nonstat_bounds (hp : Valid p) (ht : t ∈ Icc (0:ℝ) 1) (hy : y ∈ box)
    (hv : val p t y = 0) (hne : dt p t y ≠ 0) :
    LocalDom p (fun s _ => s*(1-s)) t y := by
  rcases endpoint hp ht hy hv hne with ⟨rfl,h⟩|⟨rfl,_⟩
  · refine (lower hp h).mono ?_
    intro s hs _ _
    exact mul_le_of_le_one_right hs.1 (sub_le_self _ hs.1)
  · refine (nonstat_upper hp ⟨zero_lt_one,le_rfl⟩ hy hv hne).mono ?_
    intro s hs _ _
    exact mul_le_of_le_one_left (sub_nonneg.mpr hs.2) hs.2

end Minlp.Leaf
