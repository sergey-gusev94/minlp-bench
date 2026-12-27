module

public import Minlp.ActivationCovers
public import Mathlib.Data.Finset.Prod

@[expose] public section

/-!
# Slab sampling for signed activation thresholds

Thresholds can be irrational. The construction uses comparisons of real
events and rational samples strictly between consecutive events, including
one sample in each unbounded tail. Equal events occupy a single position.
-/

noncomputable section
namespace Minlp.ActivationCovers.Regions
open Finset

theorem below (E : Finset ℝ) : ∃ q : ℚ, ∀ t ∈ E, (q : ℝ) < t := by
  by_cases h : E.Nonempty
  · obtain ⟨q,hq⟩ := exists_rat_lt (E.min' h)
    exact ⟨q, fun t ht => hq.trans_le (min'_le E t ht)⟩
  exact ⟨0, fun _ ht => (h ⟨_,ht⟩).elim⟩

theorem after (E : Finset ℝ) (r : ℝ) :
    ∃ q : ℚ, r < q ∧ ∀ t ∈ E, r < t → (q : ℝ) < t := by
  let T := E.filter (r < ·)
  by_cases h : T.Nonempty
  · obtain ⟨q,hr,hq⟩ := exists_rat_btwn (mem_filter.mp (T.min'_mem h)).2
    exact ⟨q,hr,fun t ht lt => hq.trans_le (min'_le T t (mem_filter.mpr ⟨ht,lt⟩))⟩
  obtain ⟨q,hq⟩ := exists_rat_gt r
  exact ⟨q,hq,fun t ht lt => (h ⟨t,mem_filter.mpr ⟨ht,lt⟩⟩).elim⟩

/-- One point before the first event and one immediately after each event. -/
def gaps (E : Finset ℝ) : Finset ℚ :=
  insert (below E).choose (E.image fun r => (after E r).choose)

theorem gaps_size (E : Finset ℝ) : (gaps E).card ≤ E.card + 1 :=
  (card_insert_le _ _).trans (Nat.add_le_add_right card_image_le 1)

theorem gaps_avoid {E : Finset ℝ} {q : ℚ} (hq : q ∈ gaps E) : (q : ℝ) ∉ E := by
  intro h
  rcases mem_insert.mp hq with rfl|hq
  · exact lt_irrefl _ ((below E).choose_spec _ h)
  obtain ⟨r,_,rfl⟩ := mem_image.mp hq
  exact lt_irrefl _ ((after E r).choose_spec.2 _ h (after E r).choose_spec.1)

/-- A sample realizes each compatible split of the events into lower
and upper sets. Either set may be empty. -/
theorem gap_between (A B E : Finset ℝ) (sub : A ⊆ E) (sup : B ⊆ E)
    (sep : ∀ a ∈ A, ∀ b ∈ B, a < b) :
    ∃ q ∈ gaps E, (∀ a ∈ A, a < (q : ℝ)) ∧ ∀ b ∈ B, (q : ℝ) < b := by
  by_cases h : A.Nonempty
  · let r := A.max' h
    have hr : r ∈ A := A.max'_mem h
    exact ⟨_,mem_insert_of_mem (mem_image_of_mem _ (sub hr)),
      fun a ha => (le_max' A a ha).trans_lt (after E r).choose_spec.1,
      fun b hb => (after E r).choose_spec.2 b (sup hb) (sep r hr b hb)⟩
  exact ⟨_,mem_insert_self _ _,fun _ ha => (h ⟨_,ha⟩).elim,
    fun b hb => (below E).choose_spec b (sup hb)⟩

def Same (x y r : ℝ) := (x < r ∧ y < r) ∨ (r < x ∧ r < y)

theorem same_gap (E : Finset ℝ) {x : ℝ} (hx : x ∉ E) :
    ∃ q ∈ gaps E, ∀ r ∈ E, Same x q r := by
  obtain ⟨q,hq,lo,hi⟩ := gap_between (E.filter (· < x)) (E.filter (x < ·)) E
    (filter_subset _ _) (filter_subset _ _)
    (fun _ ha _ hb => (mem_filter.mp ha).2.trans (mem_filter.mp hb).2)
  refine ⟨q,hq,fun r hr => ?_⟩
  rcases lt_or_gt_of_ne (show x ≠ r from fun e => hx (e.symm ▸ hr)) with h|h
  · exact .inl ⟨h,hi r (mem_filter.mpr ⟨hr,h⟩)⟩
  · exact .inr ⟨h,lo r (mem_filter.mpr ⟨hr,h⟩)⟩

private theorem same_lt {a b x x' : ℝ} (h : a ≠ 0 → Same x x' (b / a)) :
    a*x < b ↔ a*x' < b := by
  rcases lt_trichotomy a 0 with ha|rfl|ha
  · rw [← div_lt_iff_of_neg' ha, ← div_lt_iff_of_neg' ha]
    rcases h ha.ne with hh|hh
    · exact iff_of_false (not_lt.mpr hh.1.le) (not_lt.mpr hh.2.le)
    · exact iff_of_true hh.1 hh.2
  · simp
  · rw [← lt_div_iff₀' ha, ← lt_div_iff₀' ha]
    rcases h ha.ne' with hh|hh
    · exact iff_of_true hh.1 hh.2
    · exact iff_of_false (not_lt.mpr hh.1.le) (not_lt.mpr hh.2.le)

def slope (i : Test) := -i.1 0 / i.1 1
def offset (i : Test) := i.2 / i.1 1
def height (x : ℝ) (i : Test) := slope i * x + offset i
def crossing (i j : Test) := (offset j - offset i) / (slope i - slope j)

def nonvertical (L : Finset Test) := L.filter fun i => i.1 1 ≠ 0

def events (L : Finset Test) : Finset ℝ :=
  ((L.filter fun i => i.1 1 = 0 ∧ i.1 0 ≠ 0).image fun i => i.2 / i.1 0) ∪
    (((nonvertical L ×ˢ nonvertical L).filter fun ij => slope ij.1 ≠ slope ij.2).image
      fun ij => crossing ij.1 ij.2)

def heights (L : Finset Test) (x : ℝ) : Finset ℝ := (nonvertical L).image (height x)

def samples (L : Finset Test) : Finset (ℚ × ℚ) :=
  (gaps (events L)).biUnion fun q => (gaps (heights L q)).image fun r => (q,r)

theorem samples_size (L : Finset Test) :
    (samples L).card ≤ (L.card + L.card*L.card + 1)*(L.card + 1) := by
  have hn : (nonvertical L).card ≤ L.card := card_filter_le _ _
  have he : (events L).card ≤ L.card + L.card*L.card := by
    refine (card_union_le _ _).trans (Nat.add_le_add
      (card_image_le.trans (card_filter_le _ _))
      (card_image_le.trans ((card_filter_le _ _).trans ?_)))
    rw [card_product]
    exact Nat.mul_le_mul hn hn
  refine card_biUnion_le.trans ((sum_le_sum fun q _ => ?_).trans
    (b := ∑ _ ∈ gaps (events L), (L.card + 1)) ?_)
  · exact card_image_le.trans ((gaps_size _).trans
      (Nat.add_le_add_right (card_image_le.trans hn) 1))
  · rw [sum_const, smul_eq_mul]
    exact Nat.mul_le_mul_right _ ((gaps_size _).trans (Nat.add_le_add_right he 1))

variable {L : Finset Test} {x x' : ℝ}

private theorem heights_order (hx : ∀ r ∈ events L, Same x x' r)
    {i j : Test} (hi : i ∈ nonvertical L) (hj : j ∈ nonvertical L)
    (lt : height x i < height x j) : height x' i < height x' j := by
  have h : slope i - slope j ≠ 0 → Same x x' (crossing i j) := by
    intro nz
    exact hx _ (mem_union_right _ (mem_image.mpr ⟨(i,j),mem_filter.mpr
      ⟨mem_product.mpr ⟨hi,hj⟩,sub_ne_zero.mp nz⟩,rfl⟩))
  have old : (slope i - slope j)*x < offset j - offset i := by
    unfold height at lt
    linarith
  unfold height
  have new := (same_lt h).mp old
  linarith

private theorem same_heights (hx : ∀ r ∈ events L, Same x x' r) {y : ℝ}
    (hy : y ∉ heights L x) :
    ∃ q ∈ gaps (heights L x'), ∀ i ∈ nonvertical L,
      (height x i < y ∧ height x' i < (q : ℝ)) ∨ (y < height x i ∧ (q : ℝ) < height x' i) := by
  let A := (nonvertical L).filter fun i => height x i < y
  let B := (nonvertical L).filter fun i => y < height x i
  have sep : ∀ a ∈ A.image (height x'), ∀ b ∈ B.image (height x'), a < b := by
    intro a ha b hb
    obtain ⟨i,hi,rfl⟩ := mem_image.mp ha
    obtain ⟨j,hj,rfl⟩ := mem_image.mp hb
    obtain ⟨ia,lt⟩ := mem_filter.mp hi
    obtain ⟨jb,gt⟩ := mem_filter.mp hj
    exact heights_order hx ia jb (lt.trans gt)
  obtain ⟨q,hq,lo,hi⟩ := gap_between _ _ (heights L x')
    (image_mono _ (filter_subset _ _)) (image_mono _ (filter_subset _ _)) sep
  refine ⟨q,hq,fun i h => ?_⟩
  have ne : height x i ≠ y := fun e => hy (mem_image.mpr ⟨i,h,e⟩)
  rcases ne.lt_or_gt with lt|gt
  · exact .inl ⟨lt,lo _ (mem_image_of_mem _ (mem_filter.mpr ⟨h,lt⟩))⟩
  · exact .inr ⟨gt,hi _ (mem_image_of_mem _ (mem_filter.mpr ⟨h,gt⟩))⟩

private theorem vertical_eval (i : Test) (hb : i.1 1 ≠ 0) (x y : ℝ) :
    i.2 ≤ i.1 0*x + i.1 1*y ↔ 0 ≤ i.1 1*(y-height x i) := by
  have eq : i.1 1 * height x i = -(i.1 0*x) + i.2 := by
    rw [height, slope, offset, mul_add, ← mul_assoc, mul_div_cancel₀ _ hb, mul_div_cancel₀ _ hb,
      neg_mul]
  rw [mul_sub,eq]
  constructor <;> intro h <;> linarith

private theorem vertical_same (i : Test) (hb : i.1 1 ≠ 0) {y y' : ℝ}
    (h : (height x i < y ∧ height x' i < y') ∨ (y < height x i ∧ y' < height x' i)) :
    i.2 ≤ i.1 0*x + i.1 1*y ↔ i.2 ≤ i.1 0*x' + i.1 1*y' := by
  rw [vertical_eval i hb, vertical_eval i hb]
  rcases hb.lt_or_gt with hn|hp
  · rcases h with h|h
    · exact iff_of_false (not_le.mpr (mul_neg_of_neg_of_pos hn (sub_pos.mpr h.1)))
        (not_le.mpr (mul_neg_of_neg_of_pos hn (sub_pos.mpr h.2)))
    · exact iff_of_true (mul_pos_of_neg_of_neg hn (sub_neg.mpr h.1)).le
        (mul_pos_of_neg_of_neg hn (sub_neg.mpr h.2)).le
  · rw [mul_nonneg_iff_of_pos_left hp, mul_nonneg_iff_of_pos_left hp]
    rcases h with h|h
    · exact iff_of_true (sub_nonneg.mpr h.1.le) (sub_nonneg.mpr h.2.le)
    · exact iff_of_false (not_le.mpr (sub_neg.mpr h.1)) (not_le.mpr (sub_neg.mpr h.2))

def point (q : ℚ × ℚ) : Plane := ![(q.1 : ℝ),(q.2 : ℝ)]

/-- The same complete sign label is realized by a rational sample,
even for parallel lines, simultaneous crossings and constant scores. -/
theorem representative (h : Plane) (hx : h 0 ∉ events L) (hy : h 1 ∉ heights L (h 0)) :
    ∃ q ∈ samples L, signature L (point q) = signature L h := by
  obtain ⟨u,hu,hs⟩ := same_gap _ hx
  obtain ⟨v,hv,ht⟩ := same_heights hs hy
  refine ⟨(u,v),mem_biUnion.mpr ⟨_,hu,mem_image_of_mem _ hv⟩,?_⟩
  symm
  refine filter_congr fun i _ => ?_
  simp only [score, Fin.sum_univ_two, point, Matrix.cons_val_zero, Matrix.cons_val_one]
  by_cases zero : i.val.1 1 = 0
  · rw [zero,zero_mul,add_zero,zero_mul,add_zero,← not_lt,← not_lt (a := i.val.1 0 * ↑u)]
    exact not_congr (same_lt fun nz => hs _ (mem_union_left _ (mem_image.mpr
      ⟨i.val,mem_filter.mpr ⟨i.property,zero,nz⟩,rfl⟩)))
  · exact vertical_same _ zero (ht _ (mem_filter.mpr ⟨i.property,zero⟩))

end Minlp.ActivationCovers.Regions
