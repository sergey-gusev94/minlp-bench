module

public import Minlp.ConcaveCountSweep

@[expose] public section

/-!
# Open intervals and prefix counts for the concave cardinality sweep

Realize each left order strictly between crossings. At each event charge
every reevaluated prefix to a different crossing pair, including in blocks
with identical lines. This gives one reevaluation per pair in aggregate.
-/

noncomputable section
open Finset
open scoped Classical
namespace Minlp.ConcaveCount.Model

variable {I K : Type*} [LinearOrder I] [Fintype I]
  [Field K] [LinearOrder K] [IsStrictOrderedRing K] (M : Model I K)

omit [Fintype I] [LinearOrder I] in
theorem chord_lower {l h : K} {S : Finset I} (bounds : l ≤ M.weight S ∧ M.weight S ≤ h) :
    M.chord l h S ≤ M.obj S := by
  rw [← sub_nonneg, M.chord_gap]
  exact mul_nonneg (mul_nonneg M.pos.le (sub_nonneg.mpr bounds.1)) (sub_nonneg.mpr bounds.2)

omit [Fintype I] [LinearOrder I] in
/-- A positive product on a triangle rules out a negative rank-one
completion, regardless of the missing diagonal. -/
theorem triangle_obstruction (A a b c : K) (pos : 0 < A) :
    (-2*A*a*b) * (-2*A*b*c) * (-2*A*a*c) ≤ 0 := by
  rw [show (-2*A*a*b) * (-2*A*b*c) * (-2*A*a*c) =
    -(8*A^3*(a*b*c)^2) by ring]
  exact neg_nonpos.mpr (mul_nonneg (mul_nonneg (by norm_num) (pow_nonneg pos.le _)) (sq_nonneg _))

/-- The left order at any parameter occurs at a parameter strictly
between events, or to the left of all events. -/
theorem open_order (x : K) :
    ∃ y < x, y ∉ M.events ∧ ∀ k ≤ Fintype.card I,
      first (M.leftKey x) k = first (M.rightKey y) k := by
  let past := M.events.filter (· < x)
  have gap : ∃ y < x, ∀ u ∈ M.events, u < x → u < y := by
    by_cases ne : past.Nonempty
    · obtain ⟨y,hy,hx⟩ := exists_between (mem_filter.mp (max'_mem past ne)).2
      exact ⟨y,hx,fun u hu lt => (le_max' past u (mem_filter.mpr ⟨hu,lt⟩)).trans_lt hy⟩
    exact ⟨x-1,sub_lt_self _ zero_lt_one,
      fun u hu lt => (ne ⟨u,mem_filter.mpr ⟨hu,lt⟩⟩).elim⟩
  obtain ⟨y,lt,h⟩ := gap
  refine ⟨y,lt,fun hy => (lt_irrefl y) (h y hy lt), ?_⟩
  intro k hk
  apply (first_iff (v := M.rightKey y) (key_injective _ _) (first_card _ hk)).mpr
  exact fun i hi j hj => (M.adjacent lt
    (fun u hu yu => le_of_not_gt fun ux => (h u hu ux).not_ge yu.le) i j).mpr
      (first_le _ hi hj)

/-- Every support has a prefix of the same size and no greater cost at
a parameter where no two lines of different weights tie. -/
theorem interval_prefix (S : Finset I) :
    ∃ y ∉ M.events, (first (M.rightKey y) S.card).card = S.card ∧
      M.obj (first (M.rightKey y) S.card) ≤ M.obj S := by
  obtain ⟨y,_,hy,order⟩ := M.open_order (2*M.A*M.weight S)
  refine ⟨y,hy,first_card _ (card_le_univ _),?_⟩
  rw [← order S.card (card_le_univ S)]
  exact M.prefix_coverage S M.t

private def lastAt (u : K) (i : I) : Prop :=
  ∀ j, M.score u j = M.score u i → M.rightKey u j ≤ M.rightKey u i

/-- For a crossing pair, consider its earlier and later members in the
right order. Assign the pair to the earlier member if the later one ends
the block, and to the later member otherwise. -/
private def charged (u : K) (p : I × I) : I :=
  let a := if M.t p.1 < M.t p.2 then p.2 else p.1
  let b := if M.t p.1 < M.t p.2 then p.1 else p.2
  if M.lastAt u b then a else b

private theorem pair_charge {u : K} {a b : I} (eq : M.score u a = M.score u b)
    (gt : M.t b < M.t a) :
    ∃ e ∈ M.atEvent u, M.charged u e = if M.lastAt u b then a else b := by
  have ne : a ≠ b := fun h => gt.ne (congrArg M.t h.symm)
  rcases ne.lt_or_gt with ab | ba
  · exact ⟨(a,b), mem_filter.mpr ⟨by simp [pairs,ab,gt.ne'],(M.crosses gt.ne').mpr eq⟩,
      by simp [charged,not_lt.mpr gt.le]⟩
  exact ⟨(b,a), mem_filter.mpr ⟨by simp [pairs,ba,gt.ne],(M.crosses gt.ne).mpr eq.symm⟩,
    by simp [charged,gt]⟩

omit [Fintype I] in
private theorem right_weight {u : K} {a b : I} (eq : M.score u a = M.score u b)
    (le : M.rightKey u a ≤ M.rightKey u b) : M.t b ≤ M.t a :=
  neg_le_neg_iff.mp ((key_le.mp le).2 eq).1

/-- Every member except the last in a nontrivial block receives a pair.
A line of minimum weight may have identical copies later in the block.
In that case use a higher-weight line instead of the last line. -/
private theorem charged_line {u : K} {i j m : I} (edge : M.Edge u i j)
    (im : M.rightKey u i ≤ M.rightKey u m) (mj : M.rightKey u m < M.rightKey u j) :
    ∃ e ∈ M.atEvent u, M.charged u e = m := by
  have eq := M.contiguous u (-M.t) im mj.le edge.1
  let block := univ.filter fun a => M.score u a = M.score u m
  have mem (a : I) : a ∈ block ↔ M.score u a = M.score u m := by simp [block]
  obtain ⟨l,hl,top⟩ := exists_max_image block (M.rightKey u) ⟨m,(mem m).mpr rfl⟩
  have last : M.lastAt u l :=
    fun a ha => top a ((mem a).mpr (ha.trans ((mem l).mp hl)))
  have ml := M.right_weight ((mem l).mp hl).symm (top m ((mem m).mpr rfl))
  rcases ml.eq_or_lt with tie | lt
  · have jm := (eq.trans edge.1).symm
    have lj := M.right_weight (jm.trans ((mem l).mp hl).symm) (top j ((mem j).mpr jm))
    have mi := M.right_weight eq.symm im
    have ne : M.t m ≠ M.t i := by
      intro e
      exact edge.2 (e.symm.trans (le_antisymm (M.right_weight jm.symm mj.le)
        (tie.symm.trans_le lj)).symm)
    obtain ⟨e,he,h⟩ := M.pair_charge eq.symm (lt_of_le_of_ne mi ne)
    have notLast : ¬ M.lastAt u m := fun h => mj.not_ge (h j jm)
    exact ⟨e,he,h.trans (ite_eq_right notLast)⟩
  obtain ⟨e,he,h⟩ := M.pair_charge ((mem l).mp hl).symm lt
  exact ⟨e,he,h.trans (ite_eq_left last)⟩

/-- A cut is determined by its last line. Charging that line to a pair
bounds the number of cuts by the number of crossings at this event. -/
theorem cuts_le_pairs (u : K) : (M.cuts u).card ≤ (M.atEvent u).card := by
  let rank (i : I) := (univ.filter fun j => M.rightKey u j ≤ M.rightKey u i).card
  suffices M.cuts u ⊆ (M.atEvent u).image (fun e => rank (M.charged u e)) from
    (card_le_card this).trans card_image_le
  intro k hk
  let S := first (M.rightKey u) k
  obtain ⟨hr,i,hi,j,hj,edge⟩ := mem_filter.mp hk
  obtain ⟨m,hm,top⟩ := exists_max_image S (M.rightKey u) ⟨i,hi⟩
  have inj : Function.Injective (M.rightKey u) := key_injective _ _
  have lt : M.rightKey u m < M.rightKey u j :=
    lt_of_le_of_ne (first_le _ hm hj) (inj.ne fun eq => hj (eq ▸ hm))
  obtain ⟨e,he,h⟩ := M.charged_line edge (top i hi) lt
  refine mem_image.mpr ⟨e,he,?_⟩
  have cut : (univ.filter fun a => M.rightKey u a ≤ M.rightKey u m) = S := by
    ext a
    rw [mem_filter, and_iff_right (mem_univ a)]
    refine ⟨fun le => ?_, top a⟩
    by_contra hn
    exact hn ((inj (le.antisymm (first_le _ hm hn))).symm ▸ hm)
  rw [h]
  exact (congrArg Finset.card cut).trans (first_card _ (Nat.le_of_lt_succ (mem_range.mp hr)))

theorem cut_pair_bound : ∑ u ∈ M.events, (M.cuts u).card ≤ M.pairs.card := by
  apply (sum_le_sum (fun u _ => M.cuts_le_pairs u)).trans_eq
  exact (card_eq_sum_card_fiberwise fun _ h => mem_image_of_mem M.cross h).symm

section Magnitudes

omit [LinearOrder I]

omit [Fintype I] in
/-- Only the pivot entry in its row can have twice the input magnitude.
The bound holds even for the difference of the two cross products. -/
theorem event_comparison_bound (p i j k r : I)
    (ha : ∀ s, |M.a s| ≤ 2^41) (hp : |M.t p| ≤ 2^41)
    (ht : ∀ s, s ≠ p → |M.t s| ≤ 2^40) :
    |(M.a i - M.a j) * (M.t k - M.t r) - (M.a k - M.a r) * (M.t i - M.t j)| < 2^85 := by
  have diff (a b : I) : |M.t a - M.t b| ≤ 3 * 2^40 := by
    by_cases h : a = p
    · subst a
      by_cases g : b = p
      · subst b
        rw [sub_self,abs_zero]
        norm_num
      exact (abs_sub _ _).trans ((add_le_add hp (ht _ g)).trans (by norm_num))
    by_cases g : b = p
    · subst b
      exact (abs_sub _ _).trans ((add_le_add (ht _ h) hp).trans (by norm_num))
    exact (abs_sub _ _).trans ((add_le_add (ht _ h) (ht _ g)).trans (by norm_num))
  have prod (a b c d : I) :
      |(M.a a - M.a b) * (M.t c - M.t d)| ≤ (2^41 + 2^41) * (3 * 2^40) := by
    rw [abs_mul]
    exact mul_le_mul ((abs_sub _ _).trans (add_le_add (ha _) (ha _)))
      (diff c d) (abs_nonneg _) (by norm_num)
  exact (abs_sub _ _).trans_lt ((add_le_add (prod i j k r) (prod k r i j)).trans_lt
    (by norm_num))

/-- The scaled objective and secant fit the stated bounds on every
support. The two supports defining the chord need not even be extremal. -/
theorem scaled_bound (S L H : Finset I) (D : K) (scale : D * M.A = 1)
    (n : Fintype.card I ≤ 70) (hd : |D| ≤ 2^42) (hc : |M.c| ≤ 2^40)
    (ha : ∀ i, |M.a i| ≤ 2^41) (ht : ∀ i, |M.t i| ≤ 2^41) :
    |D * M.obj S| < 2^97 ∧ |D * M.chord (M.weight L) (M.weight H) S| < 2^97 := by
  have total (f : I → K) (h : ∀ i, |f i| ≤ 2^41) (T : Finset I) :
      |∑ i ∈ T, f i| ≤ 70 * 2^41 := by
    have card : (T.card : K) ≤ 70 := by exact_mod_cast (card_le_univ T).trans n
    apply (abs_sum_le_sum_abs _ _).trans
    apply (sum_le_card_nsmul T (fun i => |f i|) _ (fun i _ => h i)).trans
    rw [nsmul_eq_mul]
    exact mul_le_mul_of_nonneg_right card (by norm_num)
  have wt (T : Finset I) : |M.weight T| ≤ 70 * 2^41 := total _ ht T
  have diff (X Y : Finset I) : |M.weight X - M.weight Y| ≤ 70 * 2^41 + 70 * 2^41 :=
    (abs_sub _ _).trans (add_le_add (wt X) (wt Y))
  have obj : |D * M.obj S| ≤ 2^42 * (2^40 + 70 * 2^41) + (70 * 2^41)^2 := by
    rw [Model.obj, mul_sub, ← mul_assoc, scale, one_mul]
    apply (abs_sub _ _).trans
    rw [abs_mul, abs_pow]
    exact add_le_add (mul_le_mul hd ((abs_add_le _ _).trans (add_le_add hc (total _ ha S)))
      (abs_nonneg _) (by norm_num)) (pow_le_pow_left₀ (abs_nonneg _) (wt S) 2)
  have gap : D * M.obj S - D * M.chord (M.weight L) (M.weight H) S =
      (M.weight S - M.weight L) * (M.weight H - M.weight S) := by
    rw [← mul_sub, M.chord_gap, ← mul_assoc, ← mul_assoc, scale, one_mul]
  refine ⟨obj.trans_lt (by norm_num), ?_⟩
  rw [← sub_sub_cancel (D * M.obj S) (D * M.chord _ _ S), gap]
  apply (abs_sub _ _).trans_lt
  rw [abs_mul (M.weight S - M.weight L)]
  exact (add_le_add obj (mul_le_mul (diff S L) (diff H S) (abs_nonneg _) (by norm_num))).trans_lt
    (by norm_num)

end Magnitudes
end Minlp.ConcaveCount.Model
