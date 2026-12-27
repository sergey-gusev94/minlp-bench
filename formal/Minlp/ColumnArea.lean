module

public import Mathlib.Analysis.Convex.Hull
public import Mathlib.MeasureTheory.Measure.Lebesgue.Basic
public import Mathlib.MeasureTheory.Measure.Real
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Column area cuts for rectangles in a fixed container

Supplement B, "Column-area rows for rectangle layouts in a fixed container".
Each lemma uses the first axis as the width direction. Exchanging the two
axes gives the height bound. Open rectangles let boundaries touch and also
handle zero-sized rectangles without exceptional cases.
-/

namespace Minlp.ColumnArea

open MeasureTheory Finset
noncomputable section

structure Side where
  lo : ℝ
  hi : ℝ

def Side.len (x : Side) := x.hi - x.lo
def Side.inside (x : Side) (W : ℝ) := 0 ≤ x.lo ∧ x.lo ≤ x.hi ∧ x.hi ≤ W
def Side.apart (x y : Side) := x.hi ≤ y.lo ∨ y.hi ≤ x.lo

def rect (x y : Side) : Set (ℝ × ℝ) :=
  Set.Ioo x.lo x.hi ×ˢ Set.Ioo y.lo y.hi

variable {W H : ℝ} {ι : Type*} {x y : ι → Side} {a : ι → ℝ}

structure Packing (W H : ℝ) (x y : ι → Side) (a : ι → ℝ) : Prop where
  x_in : ∀ i, (x i).inside W
  y_in : ∀ i, (y i).inside H
  area : ∀ i, a i ≤ (x i).len * (y i).len
  disjoint : ∀ i j, i ≠ j → Disjoint (rect (x i) (y i)) (rect (x j) (y j))

theorem Packing.swap (h : Packing W H x y a) : Packing H W y x a where
  x_in := h.y_in
  y_in := h.x_in
  area i := by rw [mul_comm]; exact h.area i
  disjoint i j hij := Set.disjoint_left.mpr fun z hi hj =>
    Set.disjoint_left.mp (h.disjoint i j hij)
      (show (z.2,z.1) ∈ rect (x i) (y i) from ⟨hi.2, hi.1⟩) ⟨hj.2, hj.1⟩

private theorem rect_area {s t : Side} (hs : s.inside W) (ht : t.inside H) :
    volume.real (rect s t) = s.len * t.len := by
  rw [rect, Measure.volume_eq_prod, measureReal_prod_prod,
    Real.volume_real_Ioo_of_le hs.2.1, Real.volume_real_Ioo_of_le ht.2.1]
  rfl

private theorem rect_finite (s t : Side) : volume (rect s t) ≠ ⊤ := by
  rw [rect, Measure.volume_eq_prod, Measure.prod_prod, Real.volume_Ioo, Real.volume_Ioo]
  exact ENNReal.mul_ne_top ENNReal.ofReal_ne_top ENNReal.ofReal_ne_top

private theorem rect_in {s t : Side} (hs : s.inside W) (ht : t.inside H) :
    rect s t ⊆ rect ⟨0,W⟩ ⟨0,H⟩ :=
  Set.prod_mono (Set.Ioo_subset_Ioo hs.1 hs.2.2) (Set.Ioo_subset_Ioo ht.1 ht.2.2)

private theorem excl {s t : Side} (h : s.apart t) {p : ℝ}
    (hs : p ∈ Set.Ioo s.lo s.hi) (ht : p ∈ Set.Ioo t.lo t.hi) : False := by
  rcases h with h|h
  · exact (hs.2.trans_le h).not_ge ht.1.le
  · exact (ht.2.trans_le h).not_ge hs.1.le

/-- A full-height column and all rectangles certified outside it fit in the
container. The outside set can be any subset, including the empty set. -/
theorem Packing.strip (h : Packing W H x y a) (i : ι) (S : Finset ι)
    (sep : ∀ j ∈ S, (x i).apart (x j)) :
    H * (x i).len + ∑ j ∈ S, a j ≤ W * H := by
  let col := rect (x i) ⟨0,H⟩
  let R := fun j => rect (x j) (y j)
  let B := rect ⟨0,W⟩ ⟨0,H⟩
  have bw : Side.inside ⟨0,W⟩ W :=
    ⟨le_rfl, (h.x_in i).1.trans ((h.x_in i).2.1.trans (h.x_in i).2.2), le_rfl⟩
  have bh : Side.inside ⟨0,H⟩ H :=
    ⟨le_rfl, (h.y_in i).1.trans ((h.y_in i).2.1.trans (h.y_in i).2.2), le_rfl⟩
  have hinc : (⋃ j ∈ S, R j) ⊆ B := Set.iUnion₂_subset fun j _ => rect_in (h.x_in j) (h.y_in j)
  have hdis : Disjoint (⋃ j ∈ S, R j) col := by
    refine Set.disjoint_left.mpr fun z hz hcol => ?_
    obtain ⟨j, hj, hr⟩ := Set.mem_iUnion₂.mp hz
    exact excl (sep j hj) hcol.1 hr.1
  have harea := measureReal_mono (Set.union_subset hinc (rect_in (h.x_in i) bh))
    (rect_finite _ _)
  have hp : Set.PairwiseDisjoint (↑S) R := fun j _ k _ hjk => h.disjoint j k hjk
  rw [measureReal_union hdis (measurableSet_Ioo.prod measurableSet_Ioo)
      (measure_ne_top_of_subset hinc (rect_finite _ _)) (rect_finite _ _),
    measureReal_biUnion_finset hp (fun _ _ => measurableSet_Ioo.prod measurableSet_Ioo)
      (fun _ _ => rect_finite _ _), rect_area bw bh, rect_area (h.x_in i) bh] at harea
  have hsum : ∑ j ∈ S, a j ≤ ∑ j ∈ S, volume.real (R j) :=
    sum_le_sum fun j _ => (h.area j).trans_eq (rect_area (h.x_in j) (h.y_in j)).symm
  simp only [Side.len, sub_zero] at harea hsum ⊢
  linarith

/-- A width lower bound can refute one more horizontal separation. -/
theorem Packing.exclude [DecidableEq ι] (h : Packing W H x y a) (i : ι) (S : Finset ι)
    (sep : ∀ j ∈ S, (x i).apart (x j)) {j : ι} (hj : j ∉ S)
    (lower : W * H - ∑ k ∈ S, a k - a j < H * (x i).len) : ¬ (x i).apart (x j) := by
  intro hsep
  have h' := h.strip i (insert j S) (by
    intro k hk
    rcases mem_insert.mp hk with rfl|hk
    · exact hsep
    · exact sep k hk)
  rw [sum_insert hj] at h'
  linarith

section Rows
variable [Fintype ι] [DecidableEq ι]

def slack (W H : ℝ) (a : ι → ℝ) := W*H - ∑ j, a j

omit [DecidableEq ι] in
theorem Packing.slack_nonneg (h : Packing W H x y a) (hW : 0 ≤ W) (hH : 0 ≤ H) :
    0 ≤ slack W H a := by
  let R := fun j => rect (x j) (y j)
  have hinc : (⋃ j ∈ univ, R j) ⊆ rect ⟨0,W⟩ ⟨0,H⟩ :=
    Set.iUnion₂_subset fun j _ => rect_in (h.x_in j) (h.y_in j)
  have harea := measureReal_mono hinc (rect_finite _ _)
  have hp : Set.PairwiseDisjoint (↑(univ : Finset ι)) R :=
    fun j _ k _ hjk => h.disjoint j k hjk
  rw [measureReal_biUnion_finset hp (fun _ _ => measurableSet_Ioo.prod measurableSet_Ioo)
    (fun _ _ => rect_finite _ _), rect_area
      (show Side.inside ⟨0,W⟩ W from ⟨le_rfl, hW, le_rfl⟩)
      (show Side.inside ⟨0,H⟩ H from ⟨le_rfl, hH, le_rfl⟩)] at harea
  simp only [Side.len, sub_zero] at harea
  exact sub_nonneg.mpr ((sum_le_sum fun j _ =>
    (h.area j).trans_eq (rect_area (h.x_in j) (h.y_in j)).symm).trans harea)

/-- The selected horizontal separations have indicator zero. -/
def Select (x y : ι → Side) (i : ι) (χ : ι → ℝ) : Prop :=
  ∀ j, j ≠ i → (χ j = 0 ∧ (x i).apart (x j)) ∨ (χ j = 1 ∧ (y i).apart (y j))

omit [Fintype ι] [DecidableEq ι] in
theorem Select.swap {i : ι} {χ : ι → ℝ} (hs : Select x y i χ) :
    Select y x i (fun j => 1 - χ j) := by
  intro j hji
  rcases hs j hji with ⟨h,h'⟩ | ⟨h,h'⟩
  · exact Or.inr ⟨by simp [h], h'⟩
  · exact Or.inl ⟨by simp [h], h'⟩

/-- The sum of the nominal outside areas for the chosen horizontal separations. -/
theorem Packing.selected_strip (h : Packing W H x y a) {i : ι} {χ : ι → ℝ}
    (hs : Select x y i χ) :
    H * (x i).len + ∑ j ∈ univ.erase i, a j * (1 - χ j) ≤ W*H := by
  classical
  let S := (univ.erase i).filter (fun j => χ j = 0)
  have sep : ∀ j ∈ S, (x i).apart (x j) := by
    intro j hj
    obtain ⟨hj', hz⟩ := mem_filter.mp hj
    rcases hs j (mem_erase.mp hj').1 with h'|h'
    · exact h'.2
    · exact (zero_ne_one (hz.symm.trans h'.1)).elim
  apply le_trans _ (h.strip i S sep)
  unfold S
  rw [sum_filter]
  apply le_of_eq
  congr 1
  apply sum_congr rfl
  intro j hj
  rcases hs j (mem_erase.mp hj).1 with h'|h' <;> simp [h'.1]

private theorem rhs (W H : ℝ) (a χ : ι → ℝ) (i : ι) :
    a i + slack W H a + ∑ j ∈ univ.erase i, a j * χ j =
      W*H - ∑ j ∈ univ.erase i, a j * (1 - χ j) := by
  unfold slack
  simp_rw [mul_sub, mul_one, sum_sub_distrib]
  linarith [sum_erase_add univ a (mem_univ i)]

theorem Packing.row (h : Packing W H x y a) {i : ι} {χ : ι → ℝ} (hs : Select x y i χ) :
    H*(x i).len ≤ a i + slack W H a + ∑ j ∈ univ.erase i, a j * χ j := by
  rw [rhs]
  exact le_sub_iff_add_le.mpr (h.selected_strip hs)

theorem Packing.rows (h : Packing W H x y a) {i : ι} {χ : ι → ℝ} (hs : Select x y i χ) :
    H*(x i).len ≤ a i + slack W H a + ∑ j ∈ univ.erase i, a j * χ j ∧
    W*(y i).len ≤ a i + slack W H a + ∑ j ∈ univ.erase i, a j * (1 - χ j) :=
  ⟨h.row hs, by simpa only [slack, mul_comm H W] using h.swap.row hs.swap⟩

/-- An affine selector can be fractional in the hull. Integrality and
the packing constraints are needed only at the generating points. -/
theorem hull_row {E : Type*} [AddCommGroup E] [Module ℝ E] (i : ι) (S : Set E)
    (w : E →ᵃ[ℝ] ℝ) (χ : ι → E →ᵃ[ℝ] ℝ)
    (hs : ∀ p ∈ S, ∃ x y, Packing W H x y a ∧ w p = (x i).len ∧
      Select x y i (fun j => χ j p))
    {p : E} (hp : p ∈ convexHull ℝ S) :
    H*w p ≤ a i + slack W H a + ∑ j ∈ univ.erase i, a j * χ j p := by
  let f := H • w - ∑ j ∈ univ.erase i, a j • χ j
  have feq (q : E) : f q = H*w q - ∑ j ∈ univ.erase i, a j * χ j q := by
    let ev : (E →ᵃ[ℝ] ℝ) →+ ℝ := ⟨⟨fun g => g q, rfl⟩, fun _ _ => rfl⟩
    exact congrArg (H*w q - ·) (map_sum ev (fun j => a j • χ j) (univ.erase i))
  have gen : S ⊆ f ⁻¹' Set.Iic (a i + slack W H a) := by
    intro q hq
    obtain ⟨x, y, h, hw, hz⟩ := hs q hq
    change f q ≤ _
    rw [feq, hw]
    exact sub_le_iff_le_add.mpr (h.row hz)
  have h : f p ≤ _ := convexHull_min gen ((convex_Iic _).affine_preimage f) hp
  rw [feq] at h
  exact sub_le_iff_le_add.mp h

theorem hull_rows {E : Type*} [AddCommGroup E] [Module ℝ E] (i : ι) (S : Set E)
    (w h : E →ᵃ[ℝ] ℝ) (χ : ι → E →ᵃ[ℝ] ℝ)
    (hs : ∀ p ∈ S, ∃ x y, Packing W H x y a ∧ w p = (x i).len ∧ h p = (y i).len ∧
      Select x y i (fun j => χ j p))
    {p : E} (hp : p ∈ convexHull ℝ S) :
    H*w p ≤ a i + slack W H a + ∑ j ∈ univ.erase i, a j * χ j p ∧
    W*h p ≤ a i + slack W H a + ∑ j ∈ univ.erase i, a j * (1 - χ j p) := by
  constructor
  · refine hull_row i S w χ ?_ hp
    intro q hq
    obtain ⟨x, y, pack, hw, _, hz⟩ := hs q hq
    exact ⟨x, y, pack, hw, hz⟩
  · rw [show slack W H a = slack H W a by unfold slack; rw [mul_comm W H]]
    refine hull_row i S h (fun j => AffineMap.const ℝ E (1 : ℝ) - χ j) ?_ hp
    intro q hq
    obtain ⟨x, y, pack, _, hh, hz⟩ := hs q hq
    exact ⟨y, x, pack.swap, hh, hz.swap⟩

end Rows

/-! ## Restoring the original dimensions and encoding after rounding -/

def pad (c r : ℝ) := max c (r/2)

private theorem pad_nonneg {c : ℝ} (hc : 0 ≤ c) (r : ℝ) : 0 ≤ 2 * pad c r :=
  mul_nonneg (by norm_num) (hc.trans (le_max_left _ _))

def Side.shrink (x : Side) (d : ℝ) : Side := ⟨x.lo+d, x.hi-d⟩

def Side.near (x y : Side) (r : ℝ) := x.hi ≤ y.lo+r ∨ y.hi ≤ x.lo+r

structure Side.Fits (x : Side) (W c r U : ℝ) : Prop where
  left : -c ≤ x.lo
  right : x.hi ≤ W+c
  upper : x.len ≤ U
  lower : 2 * pad c r ≤ x.len

theorem Side.len_shrink (s : Side) (d : ℝ) : (s.shrink d).len = s.len - 2*d := by
  unfold Side.len Side.shrink
  dsimp
  ring

theorem Side.near.shrink {s t : Side} {r : ℝ} (h : s.near t r) (c : ℝ) :
    (s.shrink (pad c r)).apart (t.shrink (pad c r)) := by
  have hpad : r/2 ≤ pad c r := le_max_right _ _
  change s.hi - _ ≤ t.lo + _ ∨ t.hi - _ ≤ s.lo + _
  rcases h with h|h
  · left; linarith
  · right; linarith

theorem Side.Fits.shrink {s : Side} {c r U : ℝ} (h : s.Fits W c r U) :
    (s.shrink (pad c r)).inside W := by
  have hpad : c ≤ pad c r := le_max_left _ _
  have hw := h.lower
  unfold Side.len at hw
  simp only [inside, Side.shrink]
  exact ⟨by linarith [h.left], by linarith, by linarith [h.right]⟩

theorem Side.Fits.bound {s : Side} {c r U : ℝ} (h : s.Fits W c r U) :
    s.len ≤ min U (W+2*c) := by
  refine le_min h.upper ?_
  unfold Side.len
  linarith [h.left, h.right]

/-- The reciprocal area row gives an absolute area deficit using the width bound. -/
theorem reciprocal_deficit {w h U A η : ℝ} (hw : 0 < w) (hu : w ≤ U)
    (hη : 0 ≤ η) (hr : A / w - h ≤ η) : A - η * U ≤ w * h := by
  have hav := (div_le_iff₀ hw).mp (sub_le_iff_le_add.mp hr)
  linarith [mul_le_mul_of_nonneg_left hu hη]

variable {cx cy rx ry : ℝ} {e U V δ : ι → ℝ}

/-- Maximum loss in the minimum area after shrinking each edge. -/
def loss (W H cx cy rx ry : ℝ) (a e U V : ι → ℝ) (j : ι) :=
  min (a j) (e j + 2 * pad cx rx * min (V j) (H+2*cy) +
    2 * pad cy ry * min (U j) (W+2*cx))

/-- The residuals are for the geometric inequalities selected after rounding. -/
structure Candidate (W H cx cy rx ry : ℝ) (x y : ι → Side)
    (a e U V : ι → ℝ) (χ : ι → ι → ℝ) : Prop where
  cx_nonneg : 0 ≤ cx
  cy_nonneg : 0 ≤ cy
  x_in : ∀ j, (x j).Fits W cx rx (U j)
  y_in : ∀ j, (y j).Fits H cy ry (V j)
  area_nonneg : ∀ j, 0 ≤ a j
  deficit_nonneg : ∀ j, 0 ≤ e j
  area : ∀ j, a j - e j ≤ (x j).len * (y j).len
  sep : ∀ i j, j ≠ i →
    (χ i j = 0 ∧ (x i).near (x j) rx) ∨ (χ i j = 1 ∧ (y i).near (y j) ry)

namespace Candidate
variable {χ : ι → ι → ℝ} (h : Candidate W H cx cy rx ry x y a e U V χ)
include h

theorem select (i : ι) :
    Select (fun j => (x j).shrink (pad cx rx)) (fun j => (y j).shrink (pad cy ry)) i (χ i) := by
  intro j hji
  rcases h.sep i j hji with ⟨hz,hs⟩|⟨hz,hs⟩
  · exact Or.inl ⟨hz, hs.shrink cx⟩
  · exact Or.inr ⟨hz, hs.shrink cy⟩

theorem loss_nonneg (j : ι) : 0 ≤ loss W H cx cy rx ry a e U V j := by
  have hx := pad_nonneg h.cx_nonneg rx
  have hy := pad_nonneg h.cy_nonneg ry
  exact le_min (h.area_nonneg j) (add_nonneg (add_nonneg (h.deficit_nonneg j)
    (mul_nonneg hx (hy.trans ((h.y_in j).lower.trans (h.y_in j).bound))))
    (mul_nonneg hy (hx.trans ((h.x_in j).lower.trans (h.x_in j).bound))))

theorem shrunk :
    Packing W H (fun j => (x j).shrink (pad cx rx)) (fun j => (y j).shrink (pad cy ry))
      (fun j => a j - loss W H cx cy rx ry a e U V j) where
  x_in j := (h.x_in j).shrink
  y_in j := (h.y_in j).shrink
  area j := by
    rw [Side.len_shrink, Side.len_shrink, loss, sub_le_comm]
    apply le_min
    · exact sub_le_self _ (mul_nonneg (sub_nonneg.mpr (h.x_in j).lower)
        (sub_nonneg.mpr (h.y_in j).lower))
    · have hx := pad_nonneg h.cx_nonneg rx
      have hy := pad_nonneg h.cy_nonneg ry
      linarith [h.area j, mul_nonneg hx hy, mul_le_mul_of_nonneg_left (h.y_in j).bound hx,
        mul_le_mul_of_nonneg_left (h.x_in j).bound hy]
  disjoint i j hij := by
    refine Set.disjoint_left.mpr fun z hi hj => ?_
    rcases h.select i j (Ne.symm hij) with hs|hs
    · exact excl hs.2 hi.1 hj.1
    · exact excl hs.2 hi.2 hj.2

end Candidate

/-- A bound on the maximum coordinate error controls affine selectors.
The coefficient norm is the sum of the absolute values. -/
theorem affine_rounding {κ : Type*} [Fintype κ] (c : ℝ) (b : κ → ℝ)
    {z z' : κ → ℝ} {t : ℝ} (hz : ∀ k, |z k - z' k| ≤ t) :
    |(c + ∑ k, b k * z k) - (c + ∑ k, b k * z' k)| ≤ t * ∑ k, |b k| := by
  rw [add_sub_add_left_eq_sub, ← sum_sub_distrib, mul_sum]
  refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun k _ => ?_)
  rw [← mul_sub, abs_mul, mul_comm t]
  exact mul_le_mul_of_nonneg_left (hz k) (abs_nonneg _)

section Restore
variable {dx dy : ℝ}

/-- Local strip bound with a tolerance for each certified separation. -/
theorem Packing.restored_strip
    (p : Packing W H (fun j => (x j).shrink dx) (fun j => (y j).shrink dy) (fun j => a j - δ j))
    (i : ι) (S : Finset ι)
    (hs : ∀ j ∈ S, ((x i).shrink dx).apart ((x j).shrink dx)) :
    H * (x i).len + ∑ j ∈ S, a j ≤ W * H + (2 * dx * H + ∑ j ∈ S, δ j) := by
  have h := p.strip i S hs
  rw [sum_sub_distrib, Side.len_shrink] at h
  linarith

variable [Fintype ι] [DecidableEq ι]

/-- The original indicator value need not be integral. The rounded one
selects a valid separation for the smaller rectangles. -/
theorem Packing.restored_row
    (p : Packing W H (fun j => (x j).shrink dx) (fun j => (y j).shrink dy) (fun j => a j - δ j))
    {i : ι} {χ χ' err : ι → ℝ} (ha : ∀ j, 0 ≤ a j) (hδ : ∀ j, 0 ≤ δ j)
    (hs : Select (fun j => (x j).shrink dx) (fun j => (y j).shrink dy) i χ)
    (herr : ∀ j, j ≠ i → |χ j - χ' j| ≤ err j) :
    H * (x i).len ≤ a i + slack W H a + (∑ j ∈ univ.erase i, a j * χ' j) +
      (2 * dx * H + ∑ j ∈ univ.erase i, (δ j + a j * err j)) := by
  have hsum : ∑ j ∈ univ.erase i, a j * (1 - χ' j) ≤
      ∑ j ∈ univ.erase i, ((a j - δ j) * (1 - χ j) + (δ j + a j * err j)) := by
    apply sum_le_sum
    intro j hj
    have hji := (mem_erase.mp hj).1
    have bound := mul_le_mul_of_nonneg_left ((le_abs_self _).trans (herr j hji)) (ha j)
    rcases hs j hji with h|h <;> rw [h.1] at bound ⊢ <;> linarith [hδ j]
  have h := p.selected_strip hs
  rw [Side.len_shrink] at h
  rw [sum_add_distrib] at hsum
  rw [rhs]
  linarith

end Restore

/-- Local bounds need only the separations implied by the node's domains. -/
theorem Candidate.strips {χ : ι → ι → ℝ}
    (h : Candidate W H cx cy rx ry x y a e U V χ) (i : ι) (S T : Finset ι)
    (hs : ∀ j ∈ S, (x i).near (x j) rx)
    (ht : ∀ j ∈ T, (y i).near (y j) ry) :
    let δ := loss W H cx cy rx ry a e U V
    H * (x i).len + ∑ j ∈ S, a j ≤ W * H + (2 * pad cx rx * H + ∑ j ∈ S, δ j) ∧
    W * (y i).len + ∑ j ∈ T, a j ≤ W * H + (2 * pad cy ry * W + ∑ j ∈ T, δ j) := by
  refine ⟨h.shrunk.restored_strip i S (fun j hj => (hs j hj).shrink cx), ?_⟩
  simpa only [mul_comm H W] using
    h.shrunk.swap.restored_strip i T (fun j hj => (ht j hj).shrink cy)

/-- For each axis, restore the original dimensions and affine encodings.
The two bounds share an allowance for area losses and rounding errors. -/
theorem Candidate.rows [Fintype ι] [DecidableEq ι]
    {κ : Type*} [Fintype κ] {χ : ι → ι → ℝ}
    (h : Candidate W H cx cy rx ry x y a e U V χ) (i : ι)
    (c : ι → ℝ) (b z z' : ι → κ → ℝ) {t : ℝ}
    (hχ : ∀ j, j ≠ i → χ i j = c j + ∑ k, b j k * z j k)
    (hz : ∀ j, j ≠ i → ∀ k, |z j k - z' j k| ≤ t) :
    let χ' := fun j => c j + ∑ k, b j k * z' j k
    let extra := ∑ j ∈ univ.erase i, (loss W H cx cy rx ry a e U V j + a j * (t * ∑ k, |b j k|))
    H * (x i).len ≤ a i + slack W H a + (∑ j ∈ univ.erase i, a j * χ' j) +
      (2 * pad cx rx * H + extra) ∧
    W * (y i).len ≤ a i + slack W H a + (∑ j ∈ univ.erase i, a j * (1 - χ' j)) +
      (2 * pad cy ry * W + extra) := by
  let χ' := fun j => c j + ∑ k, b j k * z' j k
  let err := fun j => t * ∑ k, |b j k|
  have herr (j) (hji : j ≠ i) : |χ i j - χ' j| ≤ err j := by
    rw [hχ j hji]
    exact affine_rounding (c j) (b j) (hz j hji)
  have herr' (j) (hji : j ≠ i) : |(1 - χ i j) - (1 - χ' j)| ≤ err j := by
    rw [sub_sub_sub_cancel_left, abs_sub_comm]
    exact herr j hji
  refine ⟨h.shrunk.restored_row h.area_nonneg h.loss_nonneg (h.select i) herr, ?_⟩
  simpa only [slack, mul_comm H W] using
    h.shrunk.swap.restored_row h.area_nonneg h.loss_nonneg (h.select i).swap herr'

end

end Minlp.ColumnArea
