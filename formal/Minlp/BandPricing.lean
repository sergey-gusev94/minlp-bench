module

public import Minlp.Quadratic
public import Mathlib.Algebra.Field.Subfield.Basic
public import Mathlib.Algebra.Order.BigOperators.Ring.Finset
public import Mathlib.Data.Finset.Max
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Pricing a fixed embedding of a band form

In Supplement A, `book-star-cuts`, the row is homogeneous of degree two in
the two hub scales and the page scales. We absorb the given literal moments
into the coefficients. The argument works over any linearly ordered field,
including the rationals, and for any finite family of pages.
-/

namespace Minlp.BandPricing

open Finset Set

variable {ι K : Type*} [Fintype ι] [Field K] [LinearOrder K] [IsStrictOrderedRing K]

/-- The coefficients are ν ηrr, −2 μ ηrs, ηss, eⱼ πⱼ, fⱼ ρⱼ and dⱼ σⱼ. -/
structure Row (ι K : Type*) [Zero K] [LT K] where
  rr : K
  rs : K
  ss : K
  u : ι → K
  v : ι → K
  d : ι → K
  positive : ∀ j, 0 < d j

namespace Row
variable (p : Row ι K)

def hub (a b : K) : K := p.rr*a^2 + p.rs*a*b + p.ss*b^2

def value (a b : K) (g : ι → K) : K :=
  p.hub a b + ∑ j, (p.d j * (g j)^2 + 2*(p.u j*a + p.v j*b)*g j)

def linear (x : K) (j : ι) : K := p.u j*(1-x) + p.v j*x

def price (x : K) : K :=
  p.hub (1-x) x - ∑ j, (min 0 (p.linear x j))^2 / p.d j

def scales (x : K) (j : ι) : K := max 0 (-p.linear x j) / p.d j

omit [Fintype ι] in
theorem scales_nonneg (x : K) (j : ι) : 0 ≤ p.scales x j :=
  div_nonneg (le_max_left _ _) (p.positive j).le

private theorem page_min {d z : K} (hd : 0 < d) (l : K) (hz : 0 ≤ z) :
    -(min 0 l)^2 / d ≤ d*z^2 + 2*l*z := by
  rcases le_total l 0 with h|h
  · rw [min_eq_right h, div_le_iff₀ hd]
    linarith only [sq_nonneg (d*z+l)]
  · rw [min_eq_left h, zero_pow (by decide : 2 ≠ 0), neg_zero, zero_div]
    exact add_nonneg (mul_nonneg hd.le (sq_nonneg _))
      (mul_nonneg (mul_nonneg zero_le_two h) hz)

private theorem page_at {d : K} (hd : 0 < d) (l : K) :
    d * (max 0 (-l) / d)^2 + 2*l*(max 0 (-l) / d) = -((min 0 l)^2 / d) := by
  rcases le_total l 0 with h|h
  · rw [max_eq_right (neg_nonneg.mpr h), min_eq_right h]
    field_simp
    ring
  · rw [max_eq_left (neg_nonpos.mpr h), min_eq_left h]
    simp

/-- Independent optimal page scales at the given normalized hub. -/
theorem scales_attain (x : K) : p.value (1-x) x (p.scales x) = p.price x := by
  unfold value price scales
  rw [sub_eq_add_neg (p.hub _ _), ← Finset.sum_neg_distrib]
  exact congrArg _ (Finset.sum_congr rfl fun j _ => page_at (p.positive j) (p.linear x j))

theorem price_le (x : K) {g : ι → K} (hg : ∀ j, 0 ≤ g j) :
    p.price x ≤ p.value (1-x) x g := by
  unfold value price
  rw [sub_eq_add_neg (p.hub _ _), ← Finset.sum_neg_distrib]
  apply add_le_add_right
  exact Finset.sum_le_sum fun j _ => by
    rw [← neg_div]
    exact page_min (p.positive j) (p.linear x j) (hg j)

omit [IsStrictOrderedRing K] in
theorem homogeneous (a b t : K) (g : ι → K) :
    p.value (t*a) (t*b) (fun j => t*g j) = t^2 * p.value a b g := by
  unfold value hub
  rw [mul_add (t^2), Finset.mul_sum]
  congr 1
  · ring
  · exact Finset.sum_congr rfl fun j _ => by ring

/-- When both hub scales vanish, no choice of page scales can violate the row. -/
theorem zero_hub (g : ι → K) : 0 ≤ p.value 0 0 g := by
  simpa [value, hub] using
    (Finset.sum_nonneg (s := Finset.univ) fun j _ =>
      mul_nonneg (p.positive j).le (sq_nonneg (g j)))

theorem negative_iff :
    (∃ a b g, 0 ≤ a ∧ 0 ≤ b ∧ (∀ j, 0 ≤ g j) ∧ p.value a b g < 0) ↔
    ∃ x ∈ Icc (0 : K) 1, p.price x < 0 := by
  constructor
  · rintro ⟨a,b,g,ha,hb,hg,neg⟩
    have ht : 0 < a+b := by
      by_contra! h
      have za : a = 0 := by linarith
      have zb : b = 0 := by linarith
      rw [za,zb] at neg
      exact (p.zero_hub g).not_gt neg
    have inv : 0 < (a+b)⁻¹ := inv_pos.mpr ht
    refine ⟨(a+b)⁻¹*b, ⟨mul_nonneg inv.le hb, ?_⟩, ?_⟩
    · rw [inv_mul_le_iff₀ ht]
      simpa using ha
    · have eq : 1 - (a+b)⁻¹*b = (a+b)⁻¹*a := by
        linarith only [inv_mul_cancel₀ ht.ne']
      apply lt_of_le_of_lt (p.price_le _ (g := fun j => (a+b)⁻¹*g j)
        (fun j => mul_nonneg inv.le (hg j)))
      rw [eq, p.homogeneous]
      exact mul_neg_of_pos_of_neg (pow_pos inv _) neg
  · rintro ⟨x,⟨hx,hx'⟩,neg⟩
    exact ⟨1-x,x,p.scales x, sub_nonneg.mpr hx', hx, p.scales_nonneg x,
      (p.scales_attain x).trans_lt neg⟩

/- The endpoints and affine roots partition the unit interval. A constant
page needs no split, and its formal root (division by zero) is already 0. -/

def slope (j : ι) : K := p.v j - p.u j

def root (j : ι) : K := -p.u j / p.slope j

def breaks : Finset K :=
  insert 0 (insert 1 ((Finset.univ.image p.root).filter fun x => 0 < x ∧ x < 1))

theorem zero_mem : 0 ∈ p.breaks := by simp [breaks]

theorem one_mem : 1 ∈ p.breaks := by simp [breaks]

theorem breaks_subset {x : K} (hx : x ∈ p.breaks) : x ∈ Icc (0 : K) 1 := by
  simp only [breaks, Finset.mem_insert, Finset.mem_filter] at hx
  rcases hx with rfl|rfl|⟨_,h,h'⟩
  · exact ⟨le_rfl, zero_le_one⟩
  · exact ⟨zero_le_one, le_rfl⟩
  · exact ⟨h.le,h'.le⟩

omit [IsStrictOrderedRing K] in
theorem breaks_card : p.breaks.card ≤ Fintype.card ι + 2 := by
  unfold breaks
  refine (card_insert_le _ _).trans (Nat.add_le_add_right ?_ 1)
  refine (card_insert_le _ _).trans (Nat.add_le_add_right ?_ 1)
  exact (Finset.card_filter_le _ _).trans (Finset.card_image_le.trans (le_of_eq card_univ))

/-- The squared negative part of a page is active just to the right of l
when its line falls through zero at or before l, or rises through zero later. -/
def active (l : K) (j : ι) : Prop :=
  if p.slope j = 0 then p.u j ≤ 0
  else if p.root j ≤ l then p.slope j < 0 else 0 < p.slope j

instance activeDec (l : K) (j : ι) : Decidable (p.active l j) := by
  unfold active
  split_ifs <;> infer_instance

def pageQuad (l : K) (j : ι) : Quadratic K :=
  if p.active l j then
    ⟨p.slope j ^ 2 / p.d j, 2*p.u j*p.slope j / p.d j, p.u j ^ 2 / p.d j⟩
  else ⟨0, 0, 0⟩

def cell (l : K) : Quadratic K :=
  ⟨p.rr-p.rs+p.ss - ∑ j, (p.pageQuad l j).a,
   p.rs-2*p.rr - ∑ j, (p.pageQuad l j).b,
   p.rr - ∑ j, (p.pageQuad l j).c⟩

omit [Fintype ι] in
private theorem sign_page {l x : K} (j : ι) (hx : l ≤ x)
    (h : p.root j ≤ l ∨ x ≤ p.root j) :
    (p.active l j → p.linear x j ≤ 0) ∧ (¬p.active l j → 0 ≤ p.linear x j) := by
  by_cases hc : p.slope j = 0
  · have e : p.linear x j = p.u j := by
      unfold linear
      have := congrArg (· * x) hc
      unfold slope at this
      linarith
    simp only [active, hc, ite_true, e]
    exact ⟨id, fun k => (lt_of_not_ge k).le⟩
  have e : p.linear x j = p.slope j*(x-p.root j) := by
    unfold root
    rw [mul_sub, mul_div_cancel₀ _ hc]
    unfold slope linear
    ring
  rw [e]
  unfold active
  rw [ite_eq_right hc]
  split
  next hle =>
    have he := sub_nonneg.mpr (hle.trans hx)
    exact ⟨fun hs => mul_nonpos_of_nonpos_of_nonneg hs.le he,
      fun hs => mul_nonneg (le_of_not_gt hs) he⟩
  next hgt =>
    have he := sub_nonpos.mpr (h.resolve_left hgt)
    exact ⟨fun hs => mul_nonpos_of_nonneg_of_nonpos hs.le he,
      fun hs => mul_nonneg_of_nonpos_of_nonpos (le_of_not_gt hs) he⟩

omit [Fintype ι] in
private theorem eval_page {l x : K} (j : ι) (hx : l ≤ x)
    (h : p.root j ≤ l ∨ x ≤ p.root j) :
    (p.pageQuad l j).eval x = (min 0 (p.linear x j))^2 / p.d j := by
  obtain ⟨onH, offH⟩ := p.sign_page j hx h
  unfold pageQuad
  split
  next ha =>
    rw [min_eq_right (onH ha)]
    simp only [Quadratic.eval, linear, slope]
    ring
  next ha =>
    rw [min_eq_left (offH ha)]
    simp [Quadratic.eval]

/-- The right-hand polynomial agrees on the *closed* cell. -/
theorem eval_cell {l u x : K} (hl : 0 ≤ l) (hu : u ≤ 1)
    (adj : ∀ y ∈ p.breaks, y ≤ l ∨ u ≤ y) (hx : x ∈ Icc l u) :
    (p.cell l).eval x = p.price x := by
  have he : ∀ j, (p.pageQuad l j).eval x = (min 0 (p.linear x j))^2 / p.d j := by
    intro j
    apply p.eval_page j hx.1
    by_cases h : p.root j ≤ l
    · exact Or.inl h
    right
    by_cases hu' : 1 ≤ p.root j
    · exact hx.2.trans (hu.trans hu')
    have hroot : p.root j ∈ p.breaks := by
      apply Finset.mem_insert_of_mem
      apply Finset.mem_insert_of_mem
      exact Finset.mem_filter.mpr ⟨Finset.mem_image_of_mem _ (Finset.mem_univ j),
        hl.trans_lt (lt_of_not_ge h), lt_of_not_ge hu'⟩
    exact hx.2.trans ((adj _ hroot).resolve_left h)
  unfold price
  simp_rw [← he]
  simp only [cell, Quadratic.eval, hub, Finset.sum_add_distrib, ← Finset.sum_mul]
  ring

/-- All endpoints and the vertex of each strictly convex piece when it lies
in that piece. Index each cell by its left endpoint to avoid sorting. -/
def candidates : Finset K :=
  p.breaks ∪ (((p.breaks.erase 1).filter fun l =>
    0 < (p.cell l).a ∧ l ≤ (p.cell l).vertex ∧
      ∀ y ∈ p.breaks, l < y → (p.cell l).vertex ≤ y).image fun l => (p.cell l).vertex)

theorem candidates_subset {x : K} (h : x ∈ p.candidates) : x ∈ Icc (0 : K) 1 := by
  rcases Finset.mem_union.mp h with ht|ht
  · exact p.breaks_subset ht
  obtain ⟨l,hl,rfl⟩ := Finset.mem_image.mp ht
  obtain ⟨hl',_,hvl,hvr⟩ := Finset.mem_filter.mp hl
  obtain ⟨ne,mem⟩ := Finset.mem_erase.mp hl'
  have h01 := p.breaks_subset mem
  exact ⟨h01.1.trans hvl,hvr _ p.one_mem (lt_of_le_of_ne h01.2 ne)⟩

theorem candidates_card : p.candidates.card ≤ 2 * Fintype.card ι + 3 := by
  have bound : p.candidates.card ≤ p.breaks.card + (p.breaks.erase 1).card :=
    (Finset.card_union_le _ _).trans <|
      Nat.add_le_add_left (Finset.card_image_le.trans (Finset.card_filter_le _ _)) _
  rw [Finset.card_erase_of_mem p.one_mem] at bound
  have := p.breaks_card
  omega

theorem four_pages {q : Row (Fin 4) K} : q.candidates.card ≤ 11 := by
  simpa using q.candidates_card

/-- Checking a lower bound on the candidate set is equivalent to checking it
everywhere on the interval. -/
theorem price_lower_iff (m : K) :
    (∀ x ∈ Icc (0 : K) 1, m ≤ p.price x) ↔ (∀ x ∈ p.candidates, m ≤ p.price x) := by
  refine ⟨fun h x hx => h x (p.candidates_subset hx), ?_⟩
  intro hc x hx
  have hb : ∀ y ∈ p.breaks, m ≤ p.price y :=
    fun y hy => hc y (Finset.mem_union_left _ hy)
  by_cases ht : x ∈ p.breaks
  · exact hb _ ht
  have hlo : (p.breaks.filter (· ≤ x)).Nonempty :=
    ⟨0, Finset.mem_filter.mpr ⟨p.zero_mem, hx.1⟩⟩
  have hup : (p.breaks.filter (x ≤ ·)).Nonempty :=
    ⟨1, Finset.mem_filter.mpr ⟨p.one_mem, hx.2⟩⟩
  obtain ⟨l,hl,hmax⟩ := Finset.exists_max_image _ id hlo
  obtain ⟨u,hu,hmin⟩ := Finset.exists_min_image _ id hup
  obtain ⟨hlb,hlx⟩ := Finset.mem_filter.mp hl
  obtain ⟨hub,hxu⟩ := Finset.mem_filter.mp hu
  have adj : ∀ y ∈ p.breaks, y ≤ l ∨ u ≤ y := by
    intro y hy
    rcases le_total y x with h|h
    · exact Or.inl (hmax y (Finset.mem_filter.mpr ⟨hy,h⟩))
    · exact Or.inr (hmin y (Finset.mem_filter.mpr ⟨hy,h⟩))
  have he := fun {z : K} (hz : z ∈ Icc l u) =>
    p.eval_cell (p.breaks_subset hlb).1 (p.breaks_subset hub).2 adj hz
  have hlu := hlx.trans hxu
  rw [← he ⟨hlx,hxu⟩]
  apply ((p.cell l).lower_Icc_iff hlu m).mpr _ x ⟨hlx,hxu⟩
  refine ⟨(he (left_mem_Icc.mpr hlu)).symm ▸ hb _ hlb,
    (he (right_mem_Icc.mpr hlu)).symm ▸ hb _ hub, ?_⟩
  intro ha hv
  have ne : l ≠ 1 := by
    intro hl1
    have eq := le_antisymm hx.2 (hl1 ▸ hlx : 1 ≤ x)
    exact ht (eq ▸ p.one_mem)
  rw [he hv]
  apply hc
  refine Finset.mem_union_right _ (Finset.mem_image.mpr ⟨l, ?_, rfl⟩)
  exact Finset.mem_filter.mpr ⟨Finset.mem_erase.mpr ⟨ne,hlb⟩,ha,hv.1,
    fun y hy hly => hv.2.trans ((adj _ hy).resolve_left hly.not_ge)⟩

/-- The complete test for a violated row, without any normalization hypothesis. -/
theorem negative_iff_candidate :
    (∃ a b g, 0 ≤ a ∧ 0 ≤ b ∧ (∀ j, 0 ≤ g j) ∧ p.value a b g < 0) ↔
    ∃ x ∈ p.candidates, p.price x < 0 := by
  rw [p.negative_iff]
  simpa [and_assoc] using not_congr (p.price_lower_iff 0)

/-- A candidate realizes the minimum over every normalized choice of scales. -/
theorem pricing :
    ∃ x ∈ p.candidates, x ∈ Icc (0 : K) 1 ∧ (∀ j, 0 ≤ p.scales x j) ∧
      p.value (1-x) x (p.scales x) = p.price x ∧
      (∀ y ∈ Icc (0 : K) 1, p.price x ≤ p.price y) ∧
      ∀ a b g, 0 ≤ a → 0 ≤ b → a + b = 1 → (∀ j, 0 ≤ g j) →
        p.price x ≤ p.value a b g := by
  have hn : p.candidates.Nonempty := ⟨0, Finset.mem_union_left _ p.zero_mem⟩
  obtain ⟨x,hx,hmin⟩ := Finset.exists_min_image _ p.price hn
  have hall := (p.price_lower_iff _).mpr hmin
  refine ⟨x,hx,p.candidates_subset hx,p.scales_nonneg x,p.scales_attain x,hall,?_⟩
  intro a b g ha hb hab hg
  have heq : a = 1-b := by linarith
  rw [heq]
  exact (hall b ⟨hb,by linarith⟩).trans (p.price_le b hg)

omit [IsStrictOrderedRing K] in
/-- Exact pricing needs no extension of the coefficient field. In particular
the real minimum for rational input is attained by rational scales. -/
theorem candidate_arithmetic (S : Subfield K)
    (hr : p.rr ∈ S) (hs : p.rs ∈ S) (ht : p.ss ∈ S)
    (hu : ∀ j, p.u j ∈ S) (hv : ∀ j, p.v j ∈ S) (hd : ∀ j, p.d j ∈ S)
    {x : K} (hx : x ∈ p.candidates) :
    1-x ∈ S ∧ x ∈ S ∧ (∀ j, p.scales x j ∈ S) ∧ p.price x ∈ S := by
  have two : (2 : K) ∈ S := by simp
  have sl (j : ι) : p.slope j ∈ S := S.sub_mem (hv j) (hu j)
  have mx : x ∈ S := by
    rcases Finset.mem_union.mp hx with h|h
    · simp only [breaks, Finset.mem_insert, Finset.mem_filter, Finset.mem_image] at h
      rcases h with rfl|rfl|⟨⟨j,_,rfl⟩,_⟩
      · exact S.zero_mem
      · exact S.one_mem
      · exact S.div_mem (S.neg_mem (hu j)) (sl j)
    · obtain ⟨l,_,rfl⟩ := Finset.mem_image.mp h
      have mem (j : ι) : (p.pageQuad l j).a ∈ S ∧ (p.pageQuad l j).b ∈ S := by
        unfold pageQuad
        split
        · exact ⟨S.div_mem (S.pow_mem (sl j) 2) (hd j),
            S.div_mem (S.mul_mem (S.mul_mem two (hu j)) (sl j)) (hd j)⟩
        · exact ⟨S.zero_mem,S.zero_mem⟩
      have ma : (p.cell l).a ∈ S := S.sub_mem (S.add_mem (S.sub_mem hr hs) ht)
        (S.sum_mem fun j _ => (mem j).1)
      have mb : (p.cell l).b ∈ S := S.sub_mem (S.sub_mem hs (S.mul_mem two hr))
        (S.sum_mem fun j _ => (mem j).2)
      exact S.div_mem (S.neg_mem mb) (S.mul_mem two ma)
  have my := S.sub_mem S.one_mem mx
  have ml (j : ι) : p.linear x j ∈ S :=
    S.add_mem (S.mul_mem (hu j) my) (S.mul_mem (hv j) mx)
  refine ⟨my,mx,fun j => S.div_mem ?_ (hd j), ?_⟩
  · rcases max_choice (0 : K) (-p.linear x j) with h|h <;> rw [h]
    · exact S.zero_mem
    · exact S.neg_mem (ml j)
  · have mk : p.hub (1-x) x ∈ S :=
      S.add_mem (S.add_mem (S.mul_mem hr (S.pow_mem my 2)) (S.mul_mem (S.mul_mem hs my) mx))
        (S.mul_mem ht (S.pow_mem mx 2))
    unfold price
    apply S.sub_mem mk
    refine S.sum_mem fun j _ => S.div_mem (S.pow_mem ?_ 2) (hd j)
    rcases min_choice (0 : K) (p.linear x j) with h|h <;> rw [h]
    · exact S.zero_mem
    · exact ml j

end Row
end Minlp.BandPricing
