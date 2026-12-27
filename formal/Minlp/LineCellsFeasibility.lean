module

public import Mathlib.Data.Finset.Prod
public import Mathlib.Data.Finset.Max
public import Mathlib.Data.Rat.Cast.Order
public import Mathlib.Algebra.Order.Archimedean.Real.Basic
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Exact witnesses for planar sign tests

Eliminate the multiplier by comparing every lower bound with every upper
bound. For a missing side, move a unit past the finite bound. With both
sides present, the midpoint respects strict inequalities, including when
weak bounds force the interval to collapse to a point.
-/

namespace Minlp.LineCells
open Finset

structure Row where
  a : ℚ
  b : ℚ
  c : ℚ
  strict : Bool
deriving DecidableEq

namespace Row

def holds (r : Row) (x y : ℝ) : Prop :=
  0 ≤ r.a*x + r.b*y + r.c ∧ (r.strict → 0 < r.a*x + r.b*y + r.c)

def test (r : Row) (x y : ℚ) : Bool :=
  decide (0 ≤ r.a*x + r.b*y + r.c ∧ (r.strict → 0 < r.a*x + r.b*y + r.c))

theorem test_iff (r : Row) (x y : ℚ) : r.test x y ↔ r.holds x y := by
  simp only [test, decide_eq_true_eq, holds]
  norm_cast

def flat (r : Row) : Row := ⟨0,r.a,r.c,r.strict⟩

theorem flat_iff {r : Row} (hb : r.b = 0) (x y : ℝ) :
    r.flat.holds 0 x ↔ r.holds x y := by simp [flat, holds, hb]

def pair (l u : Row) : Row :=
  ⟨0,l.a/l.b - u.a/u.b,l.c/l.b - u.c/u.b,l.strict || u.strict⟩

theorem pair_of {l u : Row} (hl : 0 < l.b) (hu : u.b < 0)
    {x y : ℝ} (sl : l.holds x y) (su : u.holds x y) : (pair l u).holds 0 x := by
  have pl : (0 : ℝ) < l.b := by exact_mod_cast hl
  have pu : (u.b : ℝ) < 0 := by exact_mod_cast hu
  have eq : ((↑(l.a/l.b - u.a/u.b) : ℝ)*x + ↑(l.c/l.b - u.c/u.b)) =
      (l.a*x + l.b*y + l.c) / l.b + (u.a*x + u.b*y + u.c) / (-u.b) := by
    push_cast
    simp only [add_div, mul_div_right_comm (l.a : ℝ), mul_div_right_comm (u.a : ℝ),
      div_neg, mul_div_cancel_left₀ _ pl.ne', mul_div_cancel_left₀ _ pu.ne]
    ring
  simp only [pair, holds, Rat.cast_zero, zero_mul, zero_add, eq, Bool.or_eq_true]
  exact ⟨add_nonneg (div_nonneg sl.1 pl.le) (div_nonneg su.1 (neg_pos.mpr pu).le), by
    rintro (h|h)
    · exact add_pos_of_pos_of_nonneg (div_pos (sl.2 h) pl) (div_nonneg su.1 (neg_pos.mpr pu).le)
    · exact add_pos_of_nonneg_of_pos (div_nonneg sl.1 pl.le) (div_pos (su.2 h) (neg_pos.mpr pu))⟩

def cut (r : Row) (x : ℚ) := -(r.a/r.b*x + r.c/r.b)

theorem pair_iff (l u : Row) (x : ℚ) : (pair l u).holds 0 x ↔
    l.cut x ≤ u.cut x ∧ (l.strict || u.strict → l.cut x < u.cut x) := by
  rw [← Rat.cast_zero (α := ℝ), ← test_iff]
  simp only [pair, test, zero_mul, zero_add, decide_eq_true_eq, cut]
  constructor
  · rintro ⟨h,hh⟩
    exact ⟨by linarith, fun s => by linarith [hh s]⟩
  · rintro ⟨h,hh⟩
    exact ⟨by linarith, fun s => by linarith [hh s]⟩

private theorem cut_eq (r : Row) (x y : ℚ) (hb : r.b ≠ 0) :
    r.a*x + r.b*y + r.c = r.b*(y-r.cut x) := by
  simp only [cut, sub_neg_eq_add, mul_add, ← mul_assoc, mul_div_cancel₀ _ hb]
  ring

theorem above {r : Row} {x y : ℚ} (hb : 0 < r.b) (h : r.cut x ≤ y)
    (hs : r.strict → r.cut x < y) : r.holds x y := by
  rw [← test_iff]
  simp only [test, decide_eq_true_eq, cut_eq r x y hb.ne']
  exact ⟨mul_nonneg hb.le (sub_nonneg.mpr h), fun s => mul_pos hb (sub_pos.mpr (hs s))⟩

theorem below {r : Row} {x y : ℚ} (hb : r.b < 0) (h : y ≤ r.cut x)
    (hs : r.strict → y < r.cut x) : r.holds x y := by
  rw [← test_iff]
  simp only [test, decide_eq_true_eq, cut_eq r x y hb.ne]
  exact ⟨mul_nonneg_of_nonpos_of_nonpos hb.le (sub_nonpos.mpr h),
    fun s => mul_pos_of_neg_of_neg hb (sub_neg.mpr (hs s))⟩

def mid (L U : Finset ℚ) : ℚ :=
  if hl : L.Nonempty then
    if hu : U.Nonempty then (L.max' hl + U.min' hu)/2 else L.max' hl + 1
  else
    if hu : U.Nonempty then U.min' hu - 1 else 0

private theorem mid_between {L U : Finset ℚ}
    (h : ∀ l ∈ L, ∀ u ∈ U, l ≤ u) :
    (∀ l ∈ L, l ≤ mid L U ∧ ((∀ u ∈ U, l < u) → l < mid L U)) ∧
    (∀ u ∈ U, mid L U ≤ u ∧ ((∀ l ∈ L, l < u) → mid L U < u)) := by
  unfold mid
  split
  next hl =>
    split
    next hu =>
      have e := h _ (max'_mem _ hl) _ (min'_mem _ hu)
      constructor
      · intro l h₁
        have lt := le_max' L l h₁
        exact ⟨by linarith, fun p => by linarith [p _ (min'_mem _ hu)]⟩
      · intro u h₁
        have lt := min'_le U u h₁
        exact ⟨by linarith, fun p => by linarith [p _ (max'_mem _ hl)]⟩
    next hu =>
      constructor
      · intro l h₁
        have lt := le_max' L l h₁
        exact ⟨by linarith, fun _ => by linarith⟩
      · exact fun _ h₁ => (hu ⟨_,h₁⟩).elim
  next hl =>
    refine ⟨fun _ h₁ => (hl ⟨_,h₁⟩).elim, fun u h₁ => ?_⟩
    simp only [dite_eq_left (show U.Nonempty from ⟨u,h₁⟩)]
    have lt := min'_le U u h₁
    exact ⟨by linarith, fun _ => by linarith⟩

def lowers (P : Finset Row) := P.filter fun r => 0 < r.b
def uppers (P : Finset Row) := P.filter fun r => r.b < 0

/-- Substitute every lower and upper pair. Copy rows that contain no y. -/
def project (P : Finset Row) : Finset Row :=
  ((P.filter fun r => r.b = 0).image flat) ∪
    ((lowers P ×ˢ uppers P).image fun p => pair p.1 p.2)

theorem project_size (P : Finset Row) :
    (project P).card ≤ P.card + P.card * P.card := by
  unfold project
  refine (card_union_le _ _).trans (Nat.add_le_add
    (card_image_le.trans (card_filter_le _ _)) (card_image_le.trans ?_))
  rw [card_product]
  exact Nat.mul_le_mul (card_filter_le _ _) (card_filter_le _ _)

theorem project_sound {P : Finset Row} {x y : ℝ} (sat : ∀ r ∈ P, r.holds x y) :
    ∀ r ∈ project P, r.holds 0 x := by
  intro r hr
  rcases mem_union.mp hr with h|h
  · obtain ⟨l,h₁,rfl⟩ := mem_image.mp h
    obtain ⟨hl,e⟩ := mem_filter.mp h₁
    exact (flat_iff e x y).mpr (sat l hl)
  · obtain ⟨⟨l,u⟩,h₁,rfl⟩ := mem_image.mp h
    obtain ⟨hl,hu⟩ := mem_product.mp h₁
    obtain ⟨pl,lb⟩ := mem_filter.mp hl
    obtain ⟨pu,ub⟩ := mem_filter.mp hu
    exact pair_of lb ub (sat l pl) (sat u pu)

def pick (P : Finset Row) (x : ℚ) : ℚ :=
  mid ((lowers P).image fun r => cut r x) ((uppers P).image fun r => cut r x)

theorem pick_spec {P : Finset Row} {x : ℚ} (sat : ∀ r ∈ project P, r.holds 0 x) :
    ∀ r ∈ P, r.holds x (pick P x) := by
  have comp (l : Row) (hl : l ∈ lowers P) (u : Row) (hu : u ∈ uppers P) :
      l.cut x ≤ u.cut x ∧ (l.strict || u.strict → l.cut x < u.cut x) :=
    (pair_iff l u x).mp (sat _ (mem_union_right _ (mem_image.mpr
      ⟨(l,u),mem_product.mpr ⟨hl,hu⟩,rfl⟩)))
  obtain ⟨left,right⟩ := mid_between (L := (lowers P).image fun r => cut r x)
    (U := (uppers P).image fun r => cut r x) (by
      intro _ hl _ hu
      obtain ⟨l,h,rfl⟩ := mem_image.mp hl
      obtain ⟨u,k,rfl⟩ := mem_image.mp hu
      exact (comp l h u k).1)
  intro r hr
  rcases lt_trichotomy 0 r.b with gt|e|lt
  · have lo : r ∈ lowers P := mem_filter.mpr ⟨hr,gt⟩
    obtain ⟨le,h⟩ := left _ (mem_image_of_mem _ lo)
    refine above gt le fun t => h fun _ h₁ => ?_
    obtain ⟨u,hu,rfl⟩ := mem_image.mp h₁
    exact (comp _ lo u hu).2 (by simp [t])
  · apply (flat_iff e.symm _ _).mp
    exact sat _ (mem_union_left _ (mem_image.mpr ⟨r,mem_filter.mpr ⟨hr,e.symm⟩,rfl⟩))
  · have up : r ∈ uppers P := mem_filter.mpr ⟨hr,lt⟩
    obtain ⟨le,h⟩ := right _ (mem_image_of_mem _ up)
    refine below lt le fun t => h fun _ h₁ => ?_
    obtain ⟨l,hl,rfl⟩ := mem_image.mp h₁
    exact (comp l hl _ up).2 (by simp [t])

def witness (P : Finset Row) : ℚ × ℚ :=
  let x := pick (project P) 0
  (x, pick P x)

/-- If the real inequalities are feasible, two eliminations recover an
exact rational witness, including feasible lower-dimensional cells. -/
theorem witness_spec {P : Finset Row} {x y : ℝ} (sat : ∀ r ∈ P, r.holds x y) :
    ∀ r ∈ P, r.holds (witness P).1 (witness P).2 := by
  have t : ∀ r ∈ project (project P), r.holds 0 ((0 : ℚ) : ℝ) := by
    simpa using project_sound (project_sound sat)
  apply pick_spec
  simpa [witness] using pick_spec t

end Row
end Minlp.LineCells
