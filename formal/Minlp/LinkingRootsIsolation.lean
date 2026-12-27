module

public import Minlp.LinkingRootsDegree

@[expose] public section

/-!
# Exact comparisons for the scalar search

For a finite family of root events, choose disjoint rational intervals.
Rational labels inside those intervals preserve order, equality, floors
and ceilings. Root ownership records the zero case. Otherwise one rational
evaluation gives both signs. All statements concern existence and correctness
of exact representations, independent of an isolation implementation.
-/

noncomputable section
namespace Minlp.LinkingRoots
open LinkingOracle Polynomial Set

/-- Rational isolating intervals with gaps between distinct roots. -/
structure Bands (S : Finset ℝ) where
  l : ℝ → ℚ
  u : ℝ → ℚ
  inside : ∀ x ∈ S, x ∈ Ioo (l x : ℝ) (u x)
  sep : ∀ x ∈ S, ∀ y ∈ S, x < y → u x < l y

private theorem left_bound (S : Finset ℝ) (x : ℝ) :
    ∃ l : ℚ, (l : ℝ) < x ∧ ∀ y ∈ S, y < x → (x+y)/2 < (l : ℝ) := by
  let T := S.filter (· < x)
  rcases T.eq_empty_or_nonempty with he | hn
  · obtain ⟨l, -, hl⟩ := exists_rat_btwn (sub_one_lt x)
    refine ⟨l, hl, fun y hy lt => ?_⟩
    exact (Finset.notMem_empty y (he ▸ (show y ∈ T from Finset.mem_filter.mpr ⟨hy, lt⟩))).elim
  have lt := (Finset.mem_filter.mp (T.max'_mem hn)).2
  obtain ⟨l, h, hl⟩ := exists_rat_btwn (show (x + T.max' hn)/2 < x by linarith)
  refine ⟨l, hl, fun y hy lt => ?_⟩
  have le := T.le_max' y (Finset.mem_filter.mpr ⟨hy, lt⟩)
  linarith

private theorem right_bound (S : Finset ℝ) (x : ℝ) :
    ∃ u : ℚ, x < (u : ℝ) ∧ ∀ y ∈ S, x < y → (u : ℝ) < (x+y)/2 := by
  obtain ⟨q, hq, h⟩ := left_bound (S.image Neg.neg) (-x)
  refine ⟨-q, ?_, fun y hy lt => ?_⟩
  · rw [Rat.cast_neg]
    linarith
  have hn := h (-y) (Finset.mem_image_of_mem _ hy) (neg_lt_neg lt)
  rw [Rat.cast_neg]
  linarith

theorem isolation (S : Finset ℝ) : Nonempty (Bands S) := by
  choose l hl hleft using left_bound S
  choose u hu hright using right_bound S
  refine ⟨l, u, fun x _ => ⟨hl x, hu x⟩, fun x hx y hy lt => ?_⟩
  have le : (u x : ℝ) < (l y : ℝ) := by
    linarith only [hright x y hy lt, hleft y x hx lt]
  exact_mod_cast le

namespace Bands
variable {S : Finset ℝ} {x y : ℝ} (B : Bands S)

theorem order (hx : x ∈ S) (hy : y ∈ S) : x < y ↔ B.u x < B.l y := by
  refine ⟨B.sep x hx y hy, fun lt => ?_⟩
  exact (B.inside x hx).2.trans ((show (B.u x : ℝ) < B.l y by exact_mod_cast lt).trans
    (B.inside y hy).1)

theorem unique (hx : x ∈ S) (hy : y ∈ S) (h : y ∈ Ioo (B.l x : ℝ) (B.u x)) : y = x := by
  rcases lt_trichotomy x y with lt | eq | lt
  · have gt : (B.u x : ℝ) < B.l y := by exact_mod_cast B.sep x hx y hy lt
    exact (h.2.not_ge (gt.trans (B.inside y hy).1).le).elim
  · exact eq.symm
  · have gt : (B.u y : ℝ) < B.l x := by exact_mod_cast B.sep y hy x hx lt
    exact (h.1.not_ge ((B.inside y hy).2.trans gt).le).elim

/-- Integral events receive their exact integer label. For every other
event choose a rational in the same unit interval. -/
theorem labels :
    ∃ f : ℝ → ℚ, (∀ x ∈ S, (f x : ℝ) ∈ Ioo (B.l x : ℝ) (B.u x)) ∧
      (∀ x ∈ S, ⌊f x⌋ = ⌊x⌋ ∧ ⌈f x⌉ = ⌈x⌉) ∧
      (∀ x ∈ S, ∀ y ∈ S, x < y ↔ f x < f y) := by
  have ex (x : ℝ) (hx : x ∈ S) :
      ∃ q : ℚ, (q : ℝ) ∈ Ioo (B.l x : ℝ) (B.u x) ∧ ⌊q⌋ = ⌊x⌋ ∧ ⌈q⌉ = ⌈x⌉ := by
    have h := B.inside x hx
    rcases (Int.floor_le x).eq_or_lt with eq | lt
    · refine ⟨(⌊x⌋ : ℚ), ?_⟩
      have hc : ⌈x⌉ = ⌊x⌋ := by
        exact le_antisymm (Int.ceil_le.mpr eq.ge) (Int.floor_le_ceil x)
      simpa [eq, hc] using h
    have hf := Int.lt_floor_add_one x
    obtain ⟨q, lo, hi⟩ := exists_rat_btwn
      ((max_lt h.1 lt).trans (lt_min h.2 hf))
    obtain ⟨hl, h1⟩ := max_lt_iff.mp lo
    obtain ⟨hu, h2⟩ := lt_min_iff.mp hi
    have lq : (⌊x⌋ : ℚ) < q := by exact_mod_cast h1
    have uq : q < (⌊x⌋ : ℚ) + 1 := by exact_mod_cast h2
    have fq := Int.floor_eq_iff.mpr ⟨lq.le, uq⟩
    have cx : ⌈x⌉ = ⌊x⌋+1 := by
      apply Int.ceil_eq_iff.mpr
      push_cast
      constructor <;> linarith
    refine ⟨q, ⟨hl, hu⟩, fq, ?_⟩
    rw [cx, Int.ceil_eq_iff]
    push_cast
    constructor <;> linarith
  choose! f hf he using ex
  refine ⟨f, hf, he, fun x hx y hy => ?_⟩
  have mono (a : ℝ) (ha : a ∈ S) (b : ℝ) (hb : b ∈ S) (lt : a < b) : f a < f b := by
    have sep : (B.u a : ℝ) < B.l b := by exact_mod_cast B.sep a ha b hb lt
    exact_mod_cast (hf a ha).2.trans (sep.trans (hf b hb).1)
  refine ⟨mono _ hx _ hy, fun lt => ?_⟩
  rcases lt_trichotomy x y with lt | eq | gt
  · exact lt
  · exact (lt.ne (congrArg f eq)).elim
  · exact (lt.not_ge (mono _ hy _ hx gt).le).elim

end Bands

variable {T : Finset ℝ[X]} {l u x : ℝ}

/-- One rational sample resolves both weak signs throughout a root-free
open cell, including tests that vanish identically. -/
theorem sample (lt : l < u) (free : ∀ z ∈ Ioo l u, z ∉ events T)
    (rat : ∀ p ∈ T, RationalPoly p) :
    ∃ q : ℚ, (q : ℝ) ∈ Ioo l u ∧ ∀ p ∈ T, ∃ r : ℚ, (r : ℝ) = p.eval (q : ℝ) ∧
      ∀ x ∈ Ioo l u, (0 ≤ p.eval x ↔ 0 ≤ r) ∧ (p.eval x ≤ 0 ↔ r ≤ 0) := by
  obtain ⟨q, hq, hq'⟩ := exists_rat_btwn lt
  refine ⟨q, ⟨hq, hq'⟩, fun p hp => ?_⟩
  obtain ⟨r, hr⟩ := (rat p hp).at_rat q
  refine ⟨r, hr, fun x hx => ?_⟩
  have h := event_sign free hx ⟨hq, hq'⟩ hp
  rw [← hr] at h
  exact_mod_cast h

/-- Root ownership can be recorded by rational labels. Repeated roots
and roots shared by multiple tests have a single label. -/
theorem root_label {f : ℝ → ℚ}
    (ord : ∀ x ∈ events T, ∀ y ∈ events T, x < y ↔ f x < f y)
    (hx : x ∈ events T) {p : ℝ[X]} (hp : p ∈ T) (hn : p ≠ 0) :
    p.eval x = 0 ↔ f x ∈ p.roots.toFinset.image f := by
  constructor
  · intro hz
    exact Finset.mem_image_of_mem f (Multiset.mem_toFinset.mpr ((mem_roots hn).mpr hz))
  intro hm
  obtain ⟨y, hy, eq⟩ := Finset.mem_image.mp hm
  have mem : y ∈ events T := Finset.mem_biUnion.mpr ⟨p, hp, hy⟩
  have he : x = y := by
    apply le_antisymm
    · exact le_of_not_gt fun h => ((ord y mem x hx).mp h).ne eq
    · exact le_of_not_gt fun h => ((ord x hx y mem).mp h).ne eq.symm
  rw [he]
  exact (mem_roots hn).mp (Multiset.mem_toFinset.mp hy)

/-- At an event with no root of the tested polynomial, the rational
representative of the event gives the exact sign. -/
theorem event_sample (B : Bands (events T)) (hx : x ∈ events T) {p : ℝ[X]}
    (hp : p ∈ T) (rat : RationalPoly p) (hne : p.eval x ≠ 0)
    (q : ℚ) (hq : (q : ℝ) ∈ Ioo (B.l x : ℝ) (B.u x)) :
    ∃ r : ℚ, (r : ℝ) = p.eval (q : ℝ) ∧ (0 ≤ p.eval x ↔ 0 ≤ r) ∧
      (p.eval x ≤ 0 ↔ r ≤ 0) := by
  have free (z : ℝ) (hz : z ∈ Ioo (B.l x : ℝ) (B.u x)) : z ∉ events {p} := by
    intro he
    obtain ⟨p', h, hr⟩ := Finset.mem_biUnion.mp he
    obtain rfl := Finset.mem_singleton.mp h
    have ht : z ∈ events T := Finset.mem_biUnion.mpr ⟨_, hp, hr⟩
    rw [B.unique hx ht hz] at hr
    exact hne (mem_roots'.mp (Multiset.mem_toFinset.mp hr)).2
  obtain ⟨r, hr⟩ := rat.at_rat q
  refine ⟨r, hr, ?_⟩
  have h := event_sign free (B.inside x hx) hq (Finset.mem_singleton_self p)
  rw [← hr] at h
  exact_mod_cast h

/-- Comparing two algebraic candidate values reduces to locating a
single isolated root relative to zero. If that root is zero, both
inequalities are equalities. The zero polynomial is never used. -/
theorem comparison {y : ℝ} {d e : ℕ} (hx : Degree d x) (hy : Degree e y) :
    ∃ p : ℝ[X], RationalPoly p ∧ p ≠ 0 ∧ p.natDegree ≤ d*e ∧ p.eval (x-y) = 0 ∧
      ∃ a b : ℚ, x-y ∈ Ioo (a : ℝ) (b : ℝ) ∧
        (∀ z ∈ Ioo (a : ℝ) (b : ℝ), p.eval z = 0 → z = x-y) ∧
        (x < y ↔ b < 0) ∧ (y < x ↔ 0 < a) ∧ (x = y ↔ a < 0 ∧ 0 < b) := by
  have hd := hx.joint hy (sub_mem (IntermediateField.mem_adjoin_pair_left ℚ x y)
    (IntermediateField.mem_adjoin_pair_right ℚ x y))
  obtain ⟨p, rat, hn, bound, root⟩ := hd.polynomial
  let S := insert (0 : ℝ) p.roots.toFinset
  obtain ⟨B⟩ := isolation S
  have hzero : (0 : ℝ) ∈ S := Finset.mem_insert_self _ _
  have hroot : x-y ∈ S :=
    Finset.mem_insert_of_mem (Multiset.mem_toFinset.mpr ((mem_roots hn).mpr root))
  have hi := B.inside _ hroot
  have hz := B.inside _ hzero
  refine ⟨p, rat, hn, bound, root, B.l (x-y), B.u (x-y), hi, ?_, ?_, ?_, ?_⟩
  · exact fun z h hr => B.unique hroot (Finset.mem_insert_of_mem
      (Multiset.mem_toFinset.mpr ((mem_roots hn).mpr hr))) h
  · constructor
    · intro lt
      exact (B.sep _ hroot 0 hzero (sub_neg.mpr lt)).trans (by exact_mod_cast hz.1)
    · intro lt
      exact sub_neg.mp (hi.2.trans (by exact_mod_cast lt))
  · constructor
    · intro lt
      exact lt_trans (by exact_mod_cast hz.2) (B.sep 0 hzero _ hroot (sub_pos.mpr lt))
    · intro lt
      exact sub_pos.mp (lt_trans (by exact_mod_cast lt) hi.1)
  · constructor
    · intro eq
      rw [sub_eq_zero.mpr eq]
      exact ⟨by exact_mod_cast hz.1, by exact_mod_cast hz.2⟩
    · rintro ⟨hl, hu⟩
      exact sub_eq_zero.mp (B.unique hroot hzero
        ⟨by exact_mod_cast hl, by exact_mod_cast hu⟩).symm

end Minlp.LinkingRoots
