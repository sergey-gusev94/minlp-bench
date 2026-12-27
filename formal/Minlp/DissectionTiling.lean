module

public import Minlp.ColumnArea
public import Mathlib.Data.Fintype.BigOperators

@[expose] public section

/-!
# Exact tiling and rigidity with zero slack

Appendix to `dissection-layouts`. A shared direction for each pair suffices
for uniqueness. The argument uses the area inequality for packings twice.
An uncovered point would allow one more small rectangle. A displaced room
could be stretched towards the wall, contradicting exact area.
-/

namespace Minlp.Dissection

open Minlp.ColumnArea Finset
noncomputable section

variable {I : Type*} {x y x' y' : I → Side} {a : I → ℝ} {W H : ℝ}

/-- A pair with a common oriented separating axis in both layouts. -/
def Same (x y x' y' : I → Side) : Prop :=
  ∀ i j, i ≠ j →
    ((x i).hi ≤ (x j).lo ∧ (x' i).hi ≤ (x' j).lo) ∨
    ((x j).hi ≤ (x i).lo ∧ (x' j).hi ≤ (x' i).lo) ∨
    ((y i).hi ≤ (y j).lo ∧ (y' i).hi ≤ (y' j).lo) ∨
    ((y j).hi ≤ (y i).lo ∧ (y' j).hi ≤ (y' i).lo)

theorem Same.symm (p : Same x y x' y') : Same x' y' x y := by
  intro i j hij
  rcases p i j hij with h|h|h|h
  · exact Or.inl h.symm
  · exact Or.inr (Or.inl h.symm)
  · exact Or.inr (Or.inr (Or.inl h.symm))
  · exact Or.inr (Or.inr (Or.inr h.symm))

theorem Same.swap (p : Same x y x' y') : Same y x y' x' := by
  intro i j hij
  rcases p i j hij with h|h|h|h
  · exact Or.inr (Or.inr (Or.inl h))
  · exact Or.inr (Or.inr (Or.inr h))
  · exact Or.inl h
  · exact Or.inr (Or.inl h)

private theorem apart {s t u v : Side} (h : s.apart t ∨ u.apart v) :
    Disjoint (rect s u) (rect t v) := by
  refine Set.disjoint_left.mpr fun z hs ht => ?_
  rcases h with (h|h)|(h|h)
  · exact (hs.1.2.trans_le h).not_ge ht.1.1.le
  · exact (ht.1.2.trans_le h).not_ge hs.1.1.le
  · exact (hs.2.2.trans_le h).not_ge ht.2.1.le
  · exact (ht.2.2.trans_le h).not_ge hs.2.1.le

variable [Fintype I]

theorem exact_area (hW : 0 < W) (hH : 0 < H) (zero : ∑ i, a i = W*H)
    (p : Packing W H x y a) (i : I) : a i = (x i).len * (y i).len := by
  let area := fun j => (x j).len * (y j).len
  have h : Packing W H x y area := ⟨p.x_in, p.y_in, fun _ => le_rfl, p.disjoint⟩
  have le : ∑ j, area j ≤ ∑ j, a j := by
    rw [zero]
    exact sub_nonneg.mp (h.slack_nonneg hW.le hH.le)
  have eq := le_antisymm (sum_le_sum (fun j (_ : j ∈ univ) => p.area j)) le
  exact (sum_eq_sum_iff_of_le (fun j _ => p.area j)).mp eq i (mem_univ _)

private def gap (s : Side) (p : ℝ) := max (s.lo - p) (p - s.hi)

private theorem gap_pos {s : Side} {p : ℝ} (h : p ∉ Set.Icc s.lo s.hi) :
    0 < gap s p := by
  by_contra! bad
  obtain ⟨l,u⟩ := max_le_iff.mp bad
  exact h ⟨by linarith, by linarith⟩

private def around (W p ε : ℝ) : Side := ⟨max 0 (p-ε), min W (p+ε)⟩

private theorem small_box {p ε : ℝ} (hw : 0 < W) (hp : p ∈ Set.Icc 0 W) (he : 0 < ε) :
    (around W p ε).inside W ∧ 0 < (around W p ε).len := by
  have h : max 0 (p-ε) < min W (p+ε) := max_lt
    (lt_min hw (by linarith [hp.1])) (lt_min (by linarith [hp.2]) (by linarith))
  exact ⟨⟨le_max_left _ _, h.le, min_le_left _ _⟩, sub_pos.mpr h⟩

private theorem gap_apart {p ε : ℝ} {s : Side} (h : ε ≤ gap s p) :
    (around W p ε).apart s := by
  rcases le_max_iff.mp h with l|u
  · exact Or.inl ((min_le_right W (p+ε)).trans (by linarith))
  · exact Or.inr (le_trans (by linarith : s.hi ≤ p-ε) (le_max_right 0 _))

/-- Closed rectangles cover even the outer border and corners. -/
theorem tiling (hW : 0 < W) (hH : 0 < H) (zero : ∑ i, a i = W*H)
    (p : Packing W H x y a) {r s : ℝ} (hr : r ∈ Set.Icc 0 W) (hs : s ∈ Set.Icc 0 H) :
    ∃ i, r ∈ Set.Icc (x i).lo (x i).hi ∧ s ∈ Set.Icc (y i).lo (y i).hi := by
  classical
  by_contra miss
  have ne : Nonempty I := by
    by_contra! he
    exact (mul_pos hW hH).ne' (by simpa using zero.symm)
  let dist := fun i => max (gap (x i) r) (gap (y i) s)
  obtain ⟨j,_,least⟩ := univ.exists_min_image dist univ_nonempty
  have hε : 0 < dist j := by
    by_cases hx : r ∈ Set.Icc (x j).lo (x j).hi
    · exact lt_max_of_lt_right (gap_pos (fun hy => miss ⟨j,hx,hy⟩))
    · exact lt_max_of_lt_left (gap_pos hx)
  let b := around W r (dist j)
  let c := around H s (dist j)
  obtain ⟨hb,pb⟩ := small_box hW hr hε
  obtain ⟨hc,pc⟩ := small_box hH hs hε
  have sep (i : I) : Disjoint (rect b c) (rect (x i) (y i)) := by
    apply apart
    rcases le_max_iff.mp (least i (mem_univ _)) with hx|hy
    · exact Or.inl (gap_apart hx)
    · exact Or.inr (gap_apart hy)
  have larger : Packing W H (fun i : Option I => i.elim b x) (fun i => i.elim c y)
      (fun i => i.elim (b.len*c.len) a) := {
    x_in := by rintro (_|i); exact hb; exact p.x_in i
    y_in := by rintro (_|i); exact hc; exact p.y_in i
    area := by rintro (_|i); exact le_rfl; exact p.area i
    disjoint := by
      rintro (_|i) (_|k) h
      · exact (h rfl).elim
      · exact sep k
      · exact (sep i).symm
      · exact p.disjoint i k (fun eq => h (congrArg some eq))
  }
  have ha := sub_nonneg.mp (larger.slack_nonneg hW.le hH.le)
  rw [Fintype.sum_option] at ha
  change b.len*c.len + ∑ i, a i ≤ W*H at ha
  rw [zero] at ha
  exact (lt_add_of_pos_left _ (mul_pos pb pc)).not_ge ha

/-! ## Fixed dimensions from a midpoint packing -/

private def mid (s t : Side) : Side := ⟨(s.lo+t.lo)/2, (s.hi+t.hi)/2⟩

private theorem mid_len (s t : Side) : (mid s t).len = (s.len + t.len)/2 := by
  unfold mid Side.len
  dsimp
  ring

private theorem mid_in {s t : Side} (hs : s.inside W) (ht : t.inside W) :
    (mid s t).inside W := by
  obtain ⟨sl,sm,su⟩ := hs
  obtain ⟨tl,tm,tu⟩ := ht
  simp only [Side.inside, mid]
  exact ⟨by linarith, by linarith, by linarith⟩

private theorem mid_sep {s t v w : Side} (h : s.hi ≤ v.lo ∧ t.hi ≤ w.lo) :
    (mid s t).hi ≤ (mid v w).lo := by
  simp only [mid]
  linarith [h.1,h.2]

omit [Fintype I] in
private theorem positive (p : Packing W H x y a) (ha : ∀ i, 0 < a i) (i : I) :
    0 < (x i).len ∧ 0 < (y i).len := by
  have h := (ha i).trans_le (p.area i)
  exact ⟨pos_of_mul_pos_left h (sub_nonneg.mpr (p.y_in i).2.1),
    pos_of_mul_pos_right h (sub_nonneg.mpr (p.x_in i).2.1)⟩

private theorem strict_avg {w h u v A : ℝ} (hw : 0 < w) (hv : 0 < v)
    (p : A = w*h) (q : A = u*v) (smaller : w < u) :
    A < (w+u)/2 * ((h+v)/2) := by
  have hi : v < h := by
    apply lt_of_mul_lt_mul_left _ hw.le
    linarith [mul_lt_mul_of_pos_right smaller hv]
  nlinarith only [p,q,mul_pos (sub_pos.mpr smaller) (sub_pos.mpr hi)]

theorem widths (hW : 0 < W) (hH : 0 < H) (zero : ∑ i, a i = W*H) (ha : ∀ i, 0 < a i)
    (p : Packing W H x y a) (q : Packing W H x' y' a) (fix : Same x y x' y') (i : I) :
    (x i).len = (x' i).len := by
  have avg (j : I) (h : (x j).len ≠ (x' j).len) :
      a j < (mid (x j) (x' j)).len * (mid (y j) (y' j)).len := by
    rw [mid_len,mid_len]
    have ep := exact_area hW hH zero p j
    have eq := exact_area hW hH zero q j
    rcases lt_or_gt_of_ne h with h|h
    · exact strict_avg (positive p ha j).1 (positive q ha j).2 ep eq h
    · rw [add_comm (x j).len, add_comm (y j).len]
      exact strict_avg (positive q ha j).1 (positive p ha j).2 eq ep h
  have m : Packing W H (fun j => mid (x j) (x' j)) (fun j => mid (y j) (y' j)) a := {
    x_in j := mid_in (p.x_in j) (q.x_in j)
    y_in j := mid_in (p.y_in j) (q.y_in j)
    area j := by
      by_cases h : (x j).len = (x' j).len
      · have ep := exact_area hW hH zero p j
        have eq := exact_area hW hH zero q j
        rw [mid_len,mid_len,h]
        rw [h] at ep
        nlinarith only [ep,eq]
      exact (avg j h).le
    disjoint j k hjk := by
      apply apart
      rcases fix j k hjk with h|h|h|h
      · exact Or.inl (Or.inl (mid_sep h))
      · exact Or.inl (Or.inr (mid_sep h))
      · exact Or.inr (Or.inl (mid_sep h))
      · exact Or.inr (Or.inr (mid_sep h))
  }
  by_contra bad
  exact (avg i bad).ne (exact_area hW hH zero m i)

/-! ## Fixed positions -/

/-- If a left edge moved closer to zero, stretch the first displaced
room exactly that far. Every predecessor stays to its left. This avoids
a separate contact-graph construction. -/
private theorem left_le (hW : 0 < W) (hH : 0 < H) (zero : ∑ i, a i = W*H)
    (ha : ∀ i, 0 < a i) (p : Packing W H x y a) (q : Packing W H x' y' a)
    (fix : Same x y x' y') (k : I) : (x k).lo ≤ (x' k).lo := by
  classical
  by_contra! moved
  let S := univ.filter (fun i => (x' i).lo < (x i).lo)
  have hk : k ∈ S := mem_filter.mpr ⟨mem_univ _,moved⟩
  obtain ⟨i,hi,least⟩ := S.exists_min_image (fun i => (x i).lo) ⟨k,hk⟩
  have move : (x' i).lo < (x i).lo := (mem_filter.mp hi).2
  let wider : Side := ⟨(x' i).lo,(x i).hi⟩
  let z := fun j => if j = i then wider else x j
  have zi : z i = wider := ite_eq_left rfl
  have inc : (x i).len < wider.len := sub_lt_sub_left move _
  have sep (j : I) (hj : i ≠ j) : Disjoint (rect (z i) (y i)) (rect (z j) (y j)) := by
    rw [zi, show z j = x j from ite_eq_right hj.symm]
    apply apart
    rcases fix i j hj with h|h|h|h
    · exact Or.inl (Or.inl h.1)
    · have before : (x j).lo < (x i).lo :=
        (sub_pos.mp (positive p ha j).1).trans_le h.1
      have left : (x j).lo ≤ (x' j).lo := by
        by_contra! bad
        exact before.not_ge (least j (mem_filter.mpr ⟨mem_univ _,bad⟩))
      have len := widths hW hH zero ha p q fix j
      unfold Side.len at len
      exact Or.inl (Or.inr (le_trans (by linarith : (x j).hi ≤ (x' j).hi) h.2))
    · exact Or.inr (Or.inl h.1)
    · exact Or.inr (Or.inr h.1)
  have stretch : Packing W H z y a := {
    x_in j := by
      by_cases h : j = i
      · rw [h,zi]
        exact ⟨(q.x_in i).1,move.le.trans (p.x_in i).2.1,(p.x_in i).2.2⟩
      rw [show z j = x j from ite_eq_right h]
      exact p.x_in j
    y_in := p.y_in
    area j := by
      by_cases h : j = i
      · rw [h,zi]
        exact (p.area i).trans (mul_le_mul_of_nonneg_right inc.le (positive p ha i).2.le)
      rw [show z j = x j from ite_eq_right h]
      exact p.area j
    disjoint j m hjm := by
      by_cases hj : j = i
      · subst j
        exact sep m hjm
      by_cases hm : m = i
      · subst m
        exact (sep j hjm.symm).symm
      rw [show z j = x j from ite_eq_right hj, show z m = x m from ite_eq_right hm]
      exact p.disjoint j m hjm
  }
  have eq := exact_area hW hH zero stretch i
  rw [zi] at eq
  exact ((p.area i).trans_lt (mul_lt_mul_of_pos_right inc (positive p ha i).2)).ne eq

private theorem sides_eq (hW : 0 < W) (hH : 0 < H) (zero : ∑ i, a i = W*H)
    (ha : ∀ i, 0 < a i) (p : Packing W H x y a) (q : Packing W H x' y' a)
    (fix : Same x y x' y') : x = x' := by
  funext i
  have lo := le_antisymm (left_le hW hH zero ha p q fix i)
    (left_le hW hH zero ha q p fix.symm i)
  have eq := widths hW hH zero ha p q fix i
  unfold Side.len at eq
  have hi : (x i).hi = (x' i).hi := by linarith
  exact congrArg₂ Side.mk lo hi

/-- All endpoints (hence all centres and dimensions) coincide. No
uniqueness of epigraph distances is required. -/
theorem rigid (hW : 0 < W) (hH : 0 < H) (zero : ∑ i, a i = W*H) (ha : ∀ i, 0 < a i)
    (p : Packing W H x y a) (q : Packing W H x' y' a) (fix : Same x y x' y') :
    x = x' ∧ y = y' :=
  ⟨sides_eq hW hH zero ha p q fix,
    sides_eq hH hW (zero.trans (mul_comm _ _)) ha p.swap q.swap fix.swap⟩

end
end Minlp.Dissection
