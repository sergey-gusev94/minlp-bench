module

public import Minlp.Quadratic
public import Mathlib.Algebra.BigOperators.Fin
public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Algebra.Order.Floor.Ring
public import Mathlib.Data.Finset.Max
public import Mathlib.Data.Finset.Sigma
public import Mathlib.Data.Fintype.BigOperators
public import Mathlib.Data.Fintype.Pi
public import Mathlib.Data.Int.Interval
public import Mathlib.Tactic.Positivity
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Exact search on finite images and rational fibers

Supplement A, `finite-fibers`. A quadratic of a product needs at most two
left table entries per distinct right value. The tables are finite sets,
so tied preimages need no ordering. The definitions specify which entries
a sorted search must return, without prescribing a sorting implementation.
-/

namespace Minlp.FiniteImages

open Finset

variable {K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]

/-- The image of private binary digits is exactly the shifted integer interval.
Mathlib's finite digit equivalence also yields uniqueness at each value. -/
theorem binary_decoder (m : ℕ) (δ z : ℤ) :
    (∃! b : Fin m → Fin 2, z = δ + ((∑ i, (b i).val * 2 ^ i.val : ℕ) : ℤ)) ↔
      δ ≤ z ∧ z < δ + 2 ^ m := by
  have cast : (2 : ℤ) ^ m = ((2 ^ m : ℕ) : ℤ) := by simp
  rw [cast]
  simp_rw [← finFunctionFinEquiv_apply]
  constructor
  · rintro ⟨b, hb, _⟩
    have := (finFunctionFinEquiv b).isLt
    omega
  · rintro ⟨hl,hu⟩
    let t : Fin (2 ^ m) := ⟨(z-δ).toNat, by omega⟩
    refine ⟨finFunctionFinEquiv.symm t, ?_, ?_⟩
    · dsimp only
      rw [Equiv.apply_symm_apply]
      dsimp [t]
      omega
    · intro b hb
      apply finFunctionFinEquiv.injective
      rw [Equiv.apply_symm_apply]
      apply Fin.ext
      dsimp [t]
      omega

/-- Signed shifts have an explicit inverse on the original integer domain. -/
theorem signed_decoder (D : Finset ℤ) (δ σ z : ℤ) (hσ : σ = -1 ∨ σ = 1) :
    (∃! x, x ∈ D ∧ δ + σ*x = z) ↔ σ*(z-δ) ∈ D := by
  have inv (x : ℤ) : δ + σ*x = z ↔ x = σ*(z-δ) := by
    rcases hσ with rfl | rfl <;> simp only [neg_one_mul, one_mul] <;> omega
  constructor
  · rintro ⟨x, ⟨hx, eq⟩, _⟩
    exact (inv x).mp eq ▸ hx
  · exact fun h => ⟨_, ⟨h, (inv _).mpr rfl⟩, fun y hy => (inv y).mp hy.2⟩

/-- Eliminate a free carrier using the required finite extreme of the row range.
The opposite side need not be bounded. -/
theorem carrier (D : Set K) (a k r z : K) (ha : a ≠ 0) (hk : k ≠ 0) (hz : z ∈ D)
    (lo : 0 < k/a → ∀ w ∈ D, z ≤ w) (hi : k/a < 0 → ∀ w ∈ D, w ≤ z) :
    let u := (z-r)/a
    a*u+r ∈ D ∧ ∀ t, a*t+r ∈ D → t ≠ u → k*u < k*t := by
  dsimp only
  have row : a*((z-r)/a)+r = z := by rw [mul_div_cancel₀ _ ha]; ring
  refine ⟨row.symm ▸ hz, ?_⟩
  intro t ht hne
  have diff : a*t+r ≠ z := fun he =>
    hne (mul_left_cancel₀ ha (add_right_cancel (he.trans row.symm)))
  rw [← div_mul_cancel₀ k ha, mul_assoc, mul_assoc]
  rcases lt_or_gt_of_ne (div_ne_zero hk ha) with neg | pos
  · exact mul_lt_mul_of_neg_left (by linarith [lt_of_le_of_ne (hi neg _ ht) diff]) neg
  · exact mul_lt_mul_of_pos_left (by linarith [lt_of_le_of_ne (lo pos _ ht) diff.symm]) pos

def quad (a b c x : K) : K := (Quadratic.mk a b c).eval x

omit [LinearOrder K] [IsStrictOrderedRing K] in
private lemma difference (a b c x y : K) :
    quad a b c y - quad a b c x = (y - x) * (2*a*x + b) + a*(y - x)^2 := by
  simp only [quad, Quadratic.eval]
  ring

/-- A concave or affine quadratic attains a minimum on one of the two ends. -/
theorem ends {a l x u : K} (b c : K) (ha : a ≤ 0) (hl : l ≤ x) (hu : x ≤ u) :
    quad a b c l ≤ quad a b c x ∨ quad a b c u ≤ quad a b c x := by
  let p := Quadratic.mk a b c
  apply min_le_iff.mp
  exact (p.lower_Icc_iff (hl.trans hu) (min (p.eval l) (p.eval u))).mpr
    ⟨min_le_left _ _, min_le_right _ _, fun h => (ha.not_gt h).elim⟩ x ⟨hl, hu⟩

private lemma left_decreases {a b x y : K} (c : K) (ha : 0 < a)
    (hxy : x ≤ y) (hy : y ≤ -b / (2*a)) : quad a b c y ≤ quad a b c x := by
  have slope : 2*a*y+b ≤ 0 := by linarith [(le_div_iff₀ (by positivity)).mp hy]
  rw [← sub_nonneg, difference]
  exact add_nonneg (mul_nonneg_of_nonpos_of_nonpos (sub_nonpos.mpr hxy) slope)
    (mul_nonneg ha.le (sq_nonneg _))

private lemma right_increases {a b x y : K} (c : K) (ha : 0 < a)
    (hx : -b / (2*a) ≤ x) (hxy : x ≤ y) : quad a b c x ≤ quad a b c y := by
  have slope : 0 ≤ 2*a*x+b := by linarith [(div_le_iff₀ (by positivity)).mp hx]
  rw [← sub_nonneg, difference]
  exact add_nonneg (mul_nonneg (sub_nonneg.mpr hxy) slope)
    (mul_nonneg ha.le (sq_nonneg _))

section Tips
omit [Field K] [IsStrictOrderedRing K]

/-- Largest member of the first set, smallest of the second, skipping empty sets. -/
def tips (s t : Finset K) : Finset K :=
  (if h : s.Nonempty then {s.max' h} else ∅) ∪ (if h : t.Nonempty then {t.min' h} else ∅)

private lemma max_mem_tips {s t : Finset K} (h : s.Nonempty) : s.max' h ∈ tips s t := by
  unfold tips
  exact mem_union_left _ (by simp [h])

private lemma min_mem_tips {s t : Finset K} (h : t.Nonempty) : t.min' h ∈ tips s t := by
  unfold tips
  exact mem_union_right _ (by simp [h])

private lemma tips_subset (s t : Finset K) : tips s t ⊆ s ∪ t := by
  intro x hx
  rcases mem_union.mp hx with h | h
  · apply mem_union_left
    split at h
    · exact (mem_singleton.mp h).symm ▸ s.max'_mem _
    · exact (notMem_empty _ h).elim
  · apply mem_union_right
    split at h
    · exact (mem_singleton.mp h).symm ▸ t.min'_mem _
    · exact (notMem_empty _ h).elim

private lemma card_tips (s t : Finset K) : (tips s t).card ≤ 2 := by
  unfold tips
  apply (card_union_le _ _).trans
  split <;> split <;> simp

end Tips

/-- The predecessor and successor include the vertex if it is already present.
Outside the range, the nonempty half returns just the nearest endpoint. -/
def candidates (a b r : K) (s : Finset K) : Finset K :=
  if 0 < a ∧ r ≠ 0 then
    tips (s.filter fun x => x ≤ -b/(2*a*r)) (s.filter fun x => -b/(2*a*r) ≤ x)
  else tips s s

omit [IsStrictOrderedRing K] in
theorem candidates_subset (a b r : K) (s : Finset K) : candidates a b r s ⊆ s := by
  unfold candidates
  split
  · exact (tips_subset _ _).trans (union_subset (filter_subset _ _) (filter_subset _ _))
  · exact (tips_subset _ _).trans (union_subset (Subset.refl _) (Subset.refl _))

/-- Any proposed product can be replaced by a tested product of no greater cost.
Neither factor needs a sign restriction. -/
theorem candidate_dominates (a b c r : K) {s : Finset K} {x : K} (hx : x ∈ s) :
    ∃ y ∈ candidates a b r s, quad a b c (y*r) ≤ quad a b c (x*r) := by
  have hs : s.Nonempty := ⟨x, hx⟩
  have scale (z : K) : quad a b c (z*r) = quad (a*r^2) (b*r) c z := by
    simp only [quad, Quadratic.eval]
    ring
  simp only [scale, candidates]
  split
  · rename_i hpos
    obtain ⟨ha,hr⟩ := hpos
    have hp : 0 < a*r^2 := by positivity
    have vertex : -(b*r)/(2*(a*r^2)) = -b/(2*a*r) := by field_simp
    rcases le_total x (-b/(2*a*r)) with h | h
    · let t := s.filter fun y => y ≤ -b/(2*a*r)
      have ht : x ∈ t := mem_filter.mpr ⟨hx, h⟩
      exact ⟨_, max_mem_tips ⟨x, ht⟩, left_decreases c hp (t.le_max' x ht)
        (vertex.symm ▸ (mem_filter.mp (t.max'_mem ⟨x, ht⟩)).2)⟩
    · let t := s.filter fun y => -b/(2*a*r) ≤ y
      have ht : x ∈ t := mem_filter.mpr ⟨hx, h⟩
      exact ⟨_, min_mem_tips ⟨x, ht⟩, right_increases c hp
        (vertex.symm ▸ (mem_filter.mp (t.min'_mem ⟨x, ht⟩)).2) (t.min'_le x ht)⟩
  · rename_i h
    have hn : a*r^2 ≤ 0 := by
      by_cases hr : r = 0
      · simp [hr]
      exact mul_nonpos_of_nonpos_of_nonneg (le_of_not_gt fun ha => h ⟨ha, hr⟩) (sq_nonneg _)
    rcases ends (b*r) c hn (s.min'_le x hx) (s.le_max' x hx) with hmin | hmax
    · exact ⟨_, min_mem_tips hs, hmin⟩
    · exact ⟨_, max_mem_tips hs, hmax⟩

/-- Pairs of distinct image values retained for objective evaluation. -/
def search (a b : K) (L R : Finset K) : Finset (K × K) :=
  R.biUnion fun r => (candidates a b r L).image fun l => (l, r)

omit [IsStrictOrderedRing K] in
/-- The table contains at most two tested pairs per distinct right value. -/
theorem card_search (a b : K) (L R : Finset K) :
    (search a b L R).card ≤ R.card * 2 := by
  apply card_biUnion_le_card_mul
  intro r _
  refine card_image_le.trans ?_
  unfold candidates
  split <;> apply card_tips

omit [IsStrictOrderedRing K] in
theorem mem_search {a b l r : K} {L R : Finset K} :
    (l, r) ∈ search a b L R ↔ r ∈ R ∧ l ∈ candidates a b r L := by
  simp [search]

/-- A minimum over the search table lifts to an original pair of points and
minimizes over every original pair. The component domains are independent. -/
theorem lift_minimum {X Y : Type*} {S : Finset X} {T : Finset Y} {f : X → K} {g : Y → K}
    {a b c l r : K} (hp : (l,r) ∈ search a b (S.image f) (T.image g))
    (hmin : ∀ p ∈ search a b (S.image f) (T.image g),
      quad a b c (l*r) ≤ quad a b c (p.1*p.2)) :
    ∃ x ∈ S, ∃ y ∈ T, f x = l ∧ g y = r ∧
      ∀ u ∈ S, ∀ v ∈ T, quad a b c (l*r) ≤ quad a b c (f u * g v) := by
  obtain ⟨hr, hl⟩ := mem_search.mp hp
  obtain ⟨x, hx, hxl⟩ := mem_image.mp (candidates_subset _ _ _ _ hl)
  obtain ⟨y, hy, hyr⟩ := mem_image.mp hr
  refine ⟨x, hx, y, hy, hxl, hyr, ?_⟩
  intro u hu v hv
  obtain ⟨k, hk, hle⟩ := candidate_dominates a b c (g v) (mem_image_of_mem f hu)
  exact (hmin (k,g v) (mem_search.mpr ⟨mem_image_of_mem g hv, hk⟩)).trans hle

/-- Some table entry represents a global minimum on the two original domains. -/
theorem image_search {X Y : Type*} {S : Finset X} {T : Finset Y}
    (a b c : K) (f : X → K) (g : Y → K) (hS : S.Nonempty) (hT : T.Nonempty) :
    ∃ x ∈ S, ∃ y ∈ T, (f x, g y) ∈ search a b (S.image f) (T.image g) ∧
      ∀ u ∈ S, ∀ v ∈ T, quad a b c (f x * g y) ≤ quad a b c (f u * g v) := by
  obtain ⟨x, hx⟩ := hS
  obtain ⟨y, hy⟩ := hT
  obtain ⟨k, hk, _⟩ := candidate_dominates a b c (g y) (mem_image_of_mem f hx)
  have h : (search a b (S.image f) (T.image g)).Nonempty :=
    ⟨(k,g y), mem_search.mpr ⟨mem_image_of_mem g hy,hk⟩⟩
  obtain ⟨⟨l,r⟩, hp, hm⟩ := exists_min_image _ (fun p => quad a b c (p.1*p.2)) h
  obtain ⟨u, hu, v, hv, rfl, rfl, hle⟩ := lift_minimum hp hm
  exact ⟨u, hu, v, hv, hp, hle⟩

section Laurent

variable {ι κ : Type*} [Fintype ι] [Fintype κ] [DecidableEq ι] [DecidableEq κ]

/-- Exclude poles before evaluating any powers, even when their coefficient vanishes. -/
def domain (D : ι → Finset ℤ) (e : ι → ℤ) : Finset (ι → ℤ) :=
  Fintype.piFinset fun i => (D i).filter fun n => e i < 0 → n ≠ 0

def monomial (K : Type*) [Field K] (e : ι → ℤ) (x : ι → ℤ) : K :=
  ∏ i, (x i : K) ^ (e i)

/-- A partition of the coordinates is represented by the sum type. Separate
tables suffice even for signed inputs and negative exponents. -/
theorem laurent_image (a b c : K) (D : ι → Finset ℤ) (E : κ → Finset ℤ)
    (e : ι → ℤ) (d : κ → ℤ) (hs : (domain D e).Nonempty) (ht : (domain E d).Nonempty) :
    ∃ z ∈ domain (Sum.elim D E) (Sum.elim e d),
      (monomial K e (z ∘ Sum.inl), monomial K d (z ∘ Sum.inr)) ∈
        search a b ((domain D e).image (monomial K e)) ((domain E d).image (monomial K d)) ∧
      ∀ w ∈ domain (Sum.elim D E) (Sum.elim e d),
        quad a b c (monomial K (Sum.elim e d) z) ≤
          quad a b c (monomial K (Sum.elim e d) w) := by
  obtain ⟨x, hx, y, hy, hp, hmin⟩ :=
    image_search a b c (monomial K e) (monomial K d) hs ht
  refine ⟨Sum.elim x y, ?_, hp, ?_⟩
  · apply Fintype.mem_piFinset.mpr
    rintro (i | j)
    · exact Fintype.mem_piFinset.mp hx i
    · exact Fintype.mem_piFinset.mp hy j
  · intro w hw
    have hL : w ∘ Sum.inl ∈ domain D e :=
      Fintype.mem_piFinset.mpr fun i => Fintype.mem_piFinset.mp hw (Sum.inl i)
    have hR : w ∘ Sum.inr ∈ domain E d :=
      Fintype.mem_piFinset.mpr fun j => Fintype.mem_piFinset.mp hw (Sum.inr j)
    unfold monomial
    rw [Fintype.prod_sum_type, Fintype.prod_sum_type]
    exact hmin _ hL _ hR

end Laurent

section Lifts

variable {ι X : Type*} [LinearOrder ι]

/-- At a fixed core, each remaining coordinate is forced by a nonzero
affine row once the earlier coordinates have been fixed. -/
def Forced (P : (ι → K) → Prop) (w : ι → K) : Prop :=
  ∀ i, ∃ a b r : K, a ≠ 0 ∧ a*w i + b = r ∧
    ∀ y, P y → (∀ j < i, y j = w j) → a*y i + b = r

omit [LinearOrder K] [IsStrictOrderedRing K] in
theorem forced_unique [WellFoundedLT ι] {P : (ι → K) → Prop} {w y : ι → K}
    (hw : Forced P w) (hy : P y) : y = w := by
  funext i
  induction i using WellFoundedLT.induction with
  | ind i ih =>
    obtain ⟨a, b, r, ha, hr, h⟩ := hw i
    exact mul_left_cancel₀ ha (add_right_cancel ((h y hy ih).trans hr.symm))

omit [IsStrictOrderedRing K] in
/-- Enumeration of checked lifts gives a global optimum if each core is either
excluded or fully forced. A forced lift can still fail another constraint. -/
theorem lift_search [WellFoundedLT ι] (S : Finset X) (P : X → (ι → K) → Prop)
    (w : X → ι → K) (obj : X → (ι → K) → K)
    (h : ∀ x ∈ S, (∀ y, ¬P x y) ∨ Forced (P x) (w x))
    (ok : ∃ x ∈ S, P x (w x)) :
    ∃ x ∈ S, P x (w x) ∧ ∀ u ∈ S, ∀ y, P u y → obj x (w x) ≤ obj u y := by
  classical
  obtain ⟨u, hu, hpu⟩ := ok
  have hs : (S.filter fun x => P x (w x)).Nonempty := ⟨u, mem_filter.mpr ⟨hu, hpu⟩⟩
  obtain ⟨x, hx, hbest⟩ := exists_min_image _ (fun x => obj x (w x)) hs
  refine ⟨x, (mem_filter.mp hx).1, (mem_filter.mp hx).2, ?_⟩
  intro u hu y hy
  rcases h u hu with excluded | forced
  · exact (excluded y hy).elim
  · have eq := forced_unique forced hy
    subst y
    exact hbest _ (mem_filter.mpr ⟨hu, hy⟩)

end Lifts

section Segments

private lemma interval_of_between {s : Finset ℤ}
    (h : ∀ x ∈ s, ∀ z ∈ s, ∀ y, x ≤ y → y ≤ z → y ∈ s) :
    ∃ l u, s = Icc l u := by
  rcases s.eq_empty_or_nonempty with rfl | hs
  · exact ⟨1, 0, (Icc_eq_empty_of_lt (by decide : (0 : ℤ) < 1)).symm⟩
  refine ⟨s.min' hs, s.max' hs, ?_⟩
  ext i
  rw [mem_Icc]
  exact ⟨fun hi => ⟨s.min'_le i hi, s.le_max' i hi⟩,
    fun hi => h _ (s.min'_mem hs) _ (s.max'_mem hs) _ hi.1 hi.2⟩

/-- A linear slope has one sign throughout an interval if it has that
sign at the endpoints. -/
private lemma slope_between {a b x y z : K} (hxy : x ≤ y) (hyz : y ≤ z)
    (hx : 2*a*x+b ≤ 0) (hz : 2*a*z+b ≤ 0) : 2*a*y+b ≤ 0 := by
  rcases le_total 0 (2*a) with ha | ha
  · exact (add_le_add_left (mul_le_mul_of_nonneg_left hyz ha) b).trans hz
  · exact (add_le_add_left (mul_le_mul_of_nonpos_left hxy ha) b).trans hx

private lemma nonincreasing {a b x y : K} (c : K) (hxy : x ≤ y)
    (hx : 2*a*x+b ≤ 0) (hy : 2*a*y+b ≤ 0) : quad a b c y ≤ quad a b c x := by
  have sign : a*(x+y)+b ≤ 0 := by linarith
  have := mul_nonpos_of_nonneg_of_nonpos (sub_nonneg.mpr hxy) sign
  simp only [quad, Quadratic.eval]
  linarith

/-- A sublevel set on an integer interval has at most two interval pieces.
Splitting at the sign of the derivative avoids root and rounding assumptions.
An empty piece is represented by reversed endpoints. -/
theorem row_intervals (a b c : K) (l u : ℤ) :
    ∃ l₁ u₁ l₂ u₂, ((Icc l u).filter fun z : ℤ => quad a b c (z : K) ≤ 0) =
      Icc l₁ u₁ ∪ Icc l₂ u₂ := by
  let s := (Icc l u).filter fun z : ℤ => quad a b c (z : K) ≤ 0
  have split : s = (s.filter fun z : ℤ => 2*a*(z : K)+b ≤ 0) ∪
      (s.filter fun z : ℤ => 0 ≤ 2*a*(z : K)+b) := by
    ext x
    simp only [mem_union, mem_filter]
    exact ⟨fun hx => (le_total _ _).imp (And.intro hx) (And.intro hx),
      fun h => h.elim And.left And.left⟩
  have left : ∃ l₁ u₁, (s.filter fun z : ℤ => 2*a*(z : K)+b ≤ 0) = Icc l₁ u₁ := by
    apply interval_of_between
    simp only [s, mem_filter, mem_Icc]
    rintro x ⟨⟨⟨hl,_⟩, qx⟩, dx⟩ z ⟨⟨⟨_,hu⟩,_⟩,dz⟩ y hxy hyz
    have hxy' : (x : K) ≤ y := by exact_mod_cast hxy
    have hyz' : (y : K) ≤ z := by exact_mod_cast hyz
    have dy := slope_between hxy' hyz' dx dz
    exact ⟨⟨⟨hl.trans hxy, hyz.trans hu⟩, (nonincreasing c hxy' dx dy).trans qx⟩, dy⟩
  have right : ∃ l₂ u₂, (s.filter fun z : ℤ => 0 ≤ 2*a*(z : K)+b) = Icc l₂ u₂ := by
    apply interval_of_between
    simp only [s, mem_filter, mem_Icc]
    rintro x ⟨⟨⟨hl,_⟩,_⟩,dx⟩ z ⟨⟨⟨_,hu⟩,qz⟩,dz⟩ y hxy hyz
    have hxy' : (x : K) ≤ y := by exact_mod_cast hxy
    have hyz' : (y : K) ≤ z := by exact_mod_cast hyz
    have dz' : 2*(-a)*(z : K)+(-b) ≤ 0 := by linarith
    have dy := slope_between hxy' hyz' (by linarith) dz'
    have hq := nonincreasing (-c) hyz' dy dz'
    refine ⟨⟨⟨hl.trans hxy, hyz.trans hu⟩, ?_⟩, by linarith⟩
    simp only [quad, Quadratic.eval] at qz hq ⊢
    linarith
  obtain ⟨l₁, u₁, h₁⟩ := left
  obtain ⟨l₂, u₂, h₂⟩ := right
  exact ⟨l₁, u₁, l₂, u₂, split.trans (by rw [h₁, h₂])⟩

end Segments

section IntegerFibers

variable [FloorRing K]

/-- Both candidates lie in a nonempty interval. For reversed endpoints there
is no integer to test. -/
def integerTests (a b : K) (l u : ℤ) : Finset ℤ :=
  if l ≤ u then
    if 0 < a then
      let v := -b / (2*a)
      {max l (min u ⌊v⌋), min u (max l ⌈v⌉)}
    else {l, u}
  else ∅

omit [IsStrictOrderedRing K] in
theorem integerTests_subset (a b : K) (l u : ℤ) : integerTests a b l u ⊆ Icc l u := by
  intro k hk
  unfold integerTests at hk
  split at hk
  · split at hk <;> simp only [mem_insert, mem_singleton] at hk <;> rw [mem_Icc] <;> omega
  · exact (notMem_empty _ hk).elim

/-- A quadratic on an integer interval attains its minimum at an endpoint
or a clamped rounding of the vertex. -/
theorem integer_dominates (a b c : K) {l u x : ℤ} (hx : x ∈ Icc l u) :
    ∃ t ∈ integerTests a b l u, quad a b c (t : K) ≤ quad a b c (x : K) := by
  obtain ⟨hl, hu⟩ := mem_Icc.mp hx
  rw [integerTests, ite_eq_left (hl.trans hu)]
  split
  · rename_i ha
    let v := -b/(2*a)
    rcases le_total (x : K) v with h | h
    · have := Int.le_floor.mpr h
      refine ⟨max l (min u ⌊v⌋), mem_insert_self .., left_decreases c ha ?_ ?_⟩
      · exact_mod_cast (show x ≤ max l (min u ⌊v⌋) by omega)
      · apply Int.le_floor.mp
        change max l (min u ⌊v⌋) ≤ ⌊v⌋
        omega
    · have := Int.ceil_le.mpr h
      refine ⟨min u (max l ⌈v⌉), by simp [v], right_increases c ha ?_ ?_⟩
      · apply Int.ceil_le.mp
        change ⌈v⌉ ≤ min u (max l ⌈v⌉)
        omega
      · exact_mod_cast (show min u (max l ⌈v⌉) ≤ x by omega)
  · rename_i ha
    have hl' : (l : K) ≤ x := by exact_mod_cast hl
    have hu' : (x : K) ≤ u := by exact_mod_cast hu
    rcases ends b c (le_of_not_gt ha) hl' hu' with h | h
    · exact ⟨l, by simp, h⟩
    · exact ⟨u, by simp, h⟩

/-- Interval lists may contain overlaps and empty intervals. -/
def points (s : Finset (ℤ × ℤ)) : Finset ℤ :=
  s.biUnion fun p => Icc p.1 p.2

private lemma clip (s t : Finset (ℤ × ℤ)) :
    ∃ r, points r = points s ∩ points t := by
  refine ⟨(s ×ˢ t).image fun p => (max p.1.1 p.2.1, min p.1.2 p.2.2), ?_⟩
  ext x
  simp only [points, mem_inter, mem_biUnion, mem_image, mem_product, mem_Icc]
  constructor
  · rintro ⟨_, ⟨⟨p,q⟩, ⟨hp,hq⟩, rfl⟩, h⟩
    exact ⟨⟨p, hp, (max_le_iff.mp h.1).1, (le_min_iff.mp h.2).1⟩,
      ⟨q, hq, (max_le_iff.mp h.1).2, (le_min_iff.mp h.2).2⟩⟩
  · rintro ⟨⟨p,hp,hp₁,hp₂⟩,⟨q,hq,hq₁,hq₂⟩⟩
    exact ⟨_, ⟨(p,q), ⟨hp,hq⟩, rfl⟩, max_le hp₁ hq₁, le_min hp₂ hq₂⟩

omit [FloorRing K] in
/-- Intersect any finite family of quadratic inequalities, splitting around
zero whenever the original coordinate occurs in a denominator. Equalities
can be supplied as two opposite inequalities. -/
theorem fiber_intervals {ι : Type*} (rows : Finset ι) (a b c : ι → K)
    (l u : ℤ) (pole : Bool) :
    ∃ s, ∀ z : ℤ, z ∈ points s ↔ z ∈ Icc l u ∧ (pole = true → z ≠ 0) ∧
      ∀ i ∈ rows, quad (a i) (b i) (c i) (z : K) ≤ 0 := by
  classical
  induction rows using Finset.induction_on with
  | empty =>
    cases pole
    · exact ⟨{(l,u)}, by simp [points]⟩
    · refine ⟨{(l, min u (-1)), (max l 1, u)}, ?_⟩
      intro z
      simp [points, mem_Icc]
      omega
  | insert i rows _ ih =>
    obtain ⟨s, hs⟩ := ih
    obtain ⟨p,q,r,t,h⟩ := row_intervals (a i) (b i) (c i) l u
    obtain ⟨v,hv⟩ := clip s {(p,q),(r,t)}
    have row : points {(p,q),(r,t)} =
        ((Icc l u).filter fun z : ℤ => quad (a i) (b i) (c i) (z : K) ≤ 0) := by
      rw [h]
      simp [points]
    refine ⟨v, ?_⟩
    intro z
    rw [hv, mem_inter, hs, row, mem_filter, forall_mem_insert]
    exact ⟨fun ⟨⟨h₁,h₂,h₃⟩,_,h₄⟩ => ⟨h₁,h₂,h₄,h₃⟩,
      fun ⟨h₁,h₂,h₄,h₃⟩ => ⟨⟨h₁,h₂,h₃⟩,h₁,h₄⟩⟩

/-- Candidate integer values after the row constraints have been intersected. -/
def fiberTests (a b : K) (s : Finset (ℤ × ℤ)) : Finset ℤ :=
  s.biUnion fun p => integerTests a b p.1 p.2

private lemma represented (a b c : K) {s : Finset (ℤ × ℤ)} {x : ℤ} (hx : x ∈ points s) :
    ∃ y ∈ fiberTests a b s, quad a b c (y : K) ≤ quad a b c (x : K) := by
  obtain ⟨p, hp, h⟩ := mem_biUnion.mp hx
  obtain ⟨y, hy, hle⟩ := integer_dominates a b c h
  exact ⟨y, mem_biUnion.mpr ⟨p,hp,hy⟩, hle⟩

/-- The best tested point over the outer assignments is a global optimum
of the exact problem. Each fiber is represented by its interval union. -/
theorem quadratic_fibers {X : Type*} (S : Finset X) (s : X → Finset (ℤ × ℤ))
    (a b c : X → K) (h : ∃ x ∈ S, (points (s x)).Nonempty) :
    ∃ x ∈ S, ∃ t ∈ fiberTests (a x) (b x) (s x), t ∈ points (s x) ∧
      ∀ y ∈ S, ∀ z ∈ points (s y),
        quad (a x) (b x) (c x) (t : K) ≤ quad (a y) (b y) (c y) (z : K) := by
  let pool := S.sigma (fun x => fiberTests (a x) (b x) (s x))
  have hn : pool.Nonempty := by
    obtain ⟨x,hx,t,ht⟩ := h
    obtain ⟨u,hu,_⟩ := represented (a x) (b x) (c x) ht
    exact ⟨⟨x,u⟩, mem_sigma.mpr ⟨hx,hu⟩⟩
  obtain ⟨⟨x,t⟩, hx, hm⟩ := exists_min_image pool
    (fun p => quad (a p.1) (b p.1) (c p.1) (p.2 : K)) hn
  obtain ⟨hS,ht⟩ := mem_sigma.mp hx
  refine ⟨x,hS,t,ht,?_,?_⟩
  · obtain ⟨p,hp,hmem⟩ := mem_biUnion.mp ht
    exact mem_biUnion.mpr ⟨p,hp,integerTests_subset _ _ _ _ hmem⟩
  · intro y hy z hz
    obtain ⟨u,hu,hle⟩ := represented (a y) (b y) (c y) hz
    exact (hm ⟨y,u⟩ (mem_sigma.mpr ⟨hy,hu⟩)).trans hle

end IntegerFibers

end Minlp.FiniteImages
