module

public import Minlp.CardinalityCore
public import Mathlib.Algebra.Order.Ring.Abs
public import Mathlib.Data.Finset.Prod

@[expose] public section

/-!
# Finding a residual cover

The bounded search branches on an uncovered pair. A matching bounds the
number of additional vertices needed. Combining the search with the triple
proposals makes failure conclusive for any positive budget.
-/

noncomputable section
open scoped Classical
open Finset
namespace Minlp.CardinalityCore

section Search
variable {ι : Type*} [DecidableEq ι] {U C D : Finset ι} {q : ι → ι → ℚ} {p : ι → ℚ}

def Uncovered (U C : Finset ι) (q : ι → ι → ℚ) (p : ι → ℚ) (e : ι × ι) : Prop :=
  e.1 ∈ U \ C ∧ e.2 ∈ U \ C ∧ residual q p e.1 e.2 ≠ 0

theorem uncovered_pair (h : ¬ Covers U C q p) : ∃ e, Uncovered U C q p e := by
  by_contra! none
  apply h
  intro i hi j hj
  exact by_contra fun ne => none (i,j) ⟨hi,hj,ne⟩

theorem cover_endpoint {e : ι × ι} (h : Uncovered U C q p e) (cover : Covers U D q p) :
    e.1 ∈ D ∨ e.2 ∈ D := by
  by_contra! miss
  exact h.2.2 (cover _ (mem_sdiff.mpr ⟨sdiff_subset h.1, miss.1⟩)
    _ (mem_sdiff.mpr ⟨sdiff_subset h.2.1, miss.2⟩))

/-- Every matching of currently uncovered pairs gives a lower bound.
Maximality of the matching is unnecessary. -/
theorem matching_bound (M : Finset (ι × ι)) (edges : ∀ e ∈ M, Uncovered U C q p e)
    (disj : Set.PairwiseDisjoint (↑M : Set (ι × ι)) (fun e : ι × ι => ({e.1, e.2} : Finset ι)))
    (cover : Covers U D q p) : M.card ≤ (D \ C).card := by
  let f (e : ι × ι) := if e.1 ∈ D then e.1 else e.2
  have mem (e : ι × ι) : f e ∈ ({e.1, e.2} : Finset ι) := by
    unfold f
    split <;> simp
  apply card_le_card_of_injOn f
  · intro e he
    obtain ⟨h₁,h₂,_⟩ := edges e he
    have endpoint := cover_endpoint (edges e he) cover
    unfold f
    split
    next h => exact mem_sdiff.mpr ⟨h, (mem_sdiff.mp h₁).2⟩
    next h => exact mem_sdiff.mpr ⟨endpoint.resolve_left h, (mem_sdiff.mp h₂).2⟩
  · intro e he a ha eq
    by_contra ne
    exact disjoint_left.mp (disj he ha ne) (mem e) (eq.symm ▸ mem a)

structure Search (ι : Type*) where
  covers : Finset (Finset ι)
  nodes : ℕ

/-- Explore both endpoints of one uncovered pair until a cover is found
on that branch or the budget runs out. The node count includes the root. -/
def search (U : Finset ι) (q : ι → ι → ℚ) (p : ι → ℚ) : ℕ → Finset ι → Search ι
  | 0, C => ⟨if Covers U C q p then {C} else ∅, 1⟩
  | b+1, C =>
    if h : Covers U C q p then ⟨{C},1⟩ else
      let e := (uncovered_pair h).choose
      let l := search U q p b (insert e.1 C)
      let r := search U q p b (insert e.2 C)
      ⟨l.covers ∪ r.covers, l.nodes + r.nodes + 1⟩

private structure Correct (U C : Finset ι) (q : ι → ι → ℚ) (p : ι → ℚ)
    (b : ℕ) (r : Search ι) : Prop where
  bound : r.nodes < 2^(b+1)
  valid : ∀ D ∈ r.covers, C ⊆ D ∧ D ⊆ U ∧ D.card ≤ C.card + b ∧ Covers U D q p
  complete : ∀ D, C ⊆ D → D.card ≤ C.card + b → Covers U D q p →
    ∃ T ∈ r.covers, T ⊆ D

private theorem found (sub : C ⊆ U) (cover : Covers U C q p) (b : ℕ) :
    Correct U C q p b ⟨{C},1⟩ := by
  refine ⟨one_lt_pow₀ (by decide) (by omega), ?_, fun _ h _ _ => ⟨C,mem_singleton_self _,h⟩⟩
  intro D hd
  obtain rfl := mem_singleton.mp hd
  exact ⟨Subset.rfl,sub,Nat.le_add_right _ _,cover⟩

private theorem search_correct (b : ℕ) (sub : C ⊆ U) :
    Correct U C q p b (search U q p b C) := by
  induction b generalizing C with
  | zero =>
    rw [search]
    split
    next h => exact found sub h 0
    next h =>
      refine ⟨by simp, by simp, ?_⟩
      intro D cd card cover
      have eq := eq_of_subset_of_card_le cd card
      exact (h (eq.symm ▸ cover)).elim
  | succ b ih =>
    rw [search]
    split
    next h => exact found sub h _
    next h =>
      let e := (uncovered_pair h).choose
      have edge : Uncovered U C q p e := (uncovered_pair h).choose_spec
      have left := ih (insert_subset (sdiff_subset edge.1) sub)
      have right := ih (insert_subset (sdiff_subset edge.2.1) sub)
      have lsize := card_insert_of_notMem (mem_sdiff.mp edge.1).2
      have rsize := card_insert_of_notMem (mem_sdiff.mp edge.2.1).2
      refine ⟨?_, ?_, ?_⟩
      · change (search U q p b (insert e.1 C)).nodes +
          (search U q p b (insert e.2 C)).nodes + 1 < _
        rw [pow_succ]
        have := left.bound
        have := right.bound
        omega
      · intro D hd
        rcases mem_union.mp hd with hd | hd
        · obtain ⟨inc,hu,lim,cover⟩ := left.valid D hd
          exact ⟨(subset_insert ..).trans inc,hu,by omega,cover⟩
        · obtain ⟨inc,hu,lim,cover⟩ := right.valid D hd
          exact ⟨(subset_insert ..).trans inc,hu,by omega,cover⟩
      · intro D cd size cover
        rcases cover_endpoint edge cover with hi | hj
        · obtain ⟨T,ht,td⟩ := left.complete D (insert_subset hi cd) (by omega) cover
          exact ⟨T,mem_union_left _ ht,td⟩
        · obtain ⟨T,ht,td⟩ := right.complete D (insert_subset hj cd) (by omega) cover
          exact ⟨T,mem_union_right _ ht,td⟩

/-- All returned covers respect the budget. Every cover within the budget
contains a returned cover, so a shortest returned cover is minimum. -/
theorem cover_search (U : Finset ι) (q : ι → ι → ℚ) (p : ι → ℚ) (b : ℕ) :
    let r := search U q p b ∅
    r.nodes < 2^(b+1) ∧
      (∀ D ∈ r.covers, D ⊆ U ∧ D.card ≤ b ∧ Covers U D q p) ∧
      ∀ D, D.card ≤ b → Covers U D q p → ∃ T ∈ r.covers, T ⊆ D := by
  have ok := search_correct (q := q) (p := p) b (empty_subset U)
  exact ⟨ok.bound, by simpa using ok.valid, by simpa using ok.complete⟩

/-- Trying all budgets from zero through b still visits fewer than
four times 2^b nodes, even when no search stops early. -/
theorem total_nodes (U : Finset ι) (q : ι → ι → ℚ) (p : ι → ℚ) (b : ℕ) :
    ∑ j ∈ range (b + 1), (search U q p j ∅).nodes < 2^(b + 2) := by
  induction b with
  | zero =>
    simpa using (cover_search U q p 0).1.trans (by decide : 2^(0 + 1) < (2 : ℕ)^(0 + 2))
  | succ b ih =>
    rw [sum_range_succ, pow_succ, Nat.mul_two]
    exact Nat.add_lt_add ih (cover_search U q p (b+1)).1

/-- For any successful proposal, a smallest cover returned by the search
is minimum for that proposal. Completing a best assignment to it gives a
global optimizer of the original problem. -/
theorem solve_proposal (c : ℚ) (l : ι → ℚ) (sym : ∀ i j, q i j = q j i)
    {k b : ℕ} (hk : k ≤ U.card) (hit : (search U q p b ∅).covers.Nonempty) :
    ∃ C ∈ (search U q p b ∅).covers, (∀ D, Covers U D q p → C.card ≤ D.card) ∧
      (branches U C k).card ≤ 2^b ∧
      ∃ B ∈ branches U C k,
        let S := B ∪ fill U C l p q k B
        S ⊆ U ∧ S.card = k ∧ 2 * cost c l q S = branchValue U C c l p q k B ∧
          ∀ X ⊆ U, X.card = k → cost c l q S ≤ cost c l q X := by
  obtain ⟨C, hc, shortest⟩ := exists_min_image _ Finset.card hit
  obtain ⟨_,valid,complete⟩ := cover_search U q p b
  obtain ⟨sub,bound,cover⟩ := valid C hc
  obtain ⟨B, hb, best⟩ := exists_best C hk (branchValue U C c l p q k)
  refine ⟨C, hc, ?_, (branch_count U C k).trans (Nat.pow_le_pow_right (by decide) bound),
    B, hb, core_enumeration c l p q sym sub cover hb best⟩
  intro D hd
  by_cases size : D.card ≤ b
  · obtain ⟨T,ht,td⟩ := complete D size hd
    exact (shortest T ht).trans (card_le_card td)
  exact bound.trans (le_of_not_ge size)

end Search

variable {ι : Type*} [LinearOrder ι]

/-- Search exactly one ordering of each triple. -/
def triples (S : Finset ι) :=
  (S ×ˢ S ×ˢ S).filter fun t => t.1 < t.2.1 ∧ t.2.1 < t.2.2

theorem triple_count (S : Finset ι) : (triples S).card ≤ S.card.choose 3 := by
  rw [← card_powersetCard]
  apply card_le_card_of_injOn (fun t : ι × ι × ι => ({t.1,t.2.1,t.2.2} : Finset ι))
  · rintro ⟨a,b,d⟩ h
    obtain ⟨mem, ab, bd⟩ := mem_filter.mp h
    obtain ⟨ha,hbd⟩ := mem_product.mp mem
    obtain ⟨hb,hd⟩ := mem_product.mp hbd
    exact mem_powersetCard.mpr ⟨insert_subset ha (insert_subset hb (singleton_subset_iff.mpr hd)),
      card_triple_eq_three_iff.mpr ⟨ab.ne, (ab.trans bd).ne, bd.ne⟩⟩
  · rintro ⟨a,b,d⟩ h ⟨i,j,k⟩ g eq
    have h₁ : a < b ∧ b < d := (mem_filter.mp h).2
    have h₂ : i < j ∧ j < k := (mem_filter.mp g).2
    change ({a,b,d} : Finset ι) = {i,j,k} at eq
    have ha : a ∈ ({i,j,k} : Finset ι) := eq ▸ (by simp : a ∈ ({a,b,d} : Finset ι))
    have hb : b ∈ ({i,j,k} : Finset ι) := eq ▸ (by simp : b ∈ ({a,b,d} : Finset ι))
    have hd : d ∈ ({i,j,k} : Finset ι) := eq ▸ (by simp : d ∈ ({a,b,d} : Finset ι))
    simp only [mem_insert,mem_singleton] at ha hb hd
    grind

def proposals (S : Finset ι) (q : ι → ι → ℚ) :=
  insert 0 ((triples S).image fun t => anchor q t.1 t.2.1 t.2.2)

theorem mem_proposals {S : Finset ι} {q : ι → ι → ℚ} {p : ι → ℚ} :
    p ∈ proposals S q ↔ Proposed S q p := by
  simp only [proposals, mem_insert, mem_image, triples, mem_filter, mem_product, Prod.exists,
    Proposed]
  constructor
  · rintro (rfl | ⟨a,b,d,⟨⟨ha,hb,hd⟩,ab,bd⟩,rfl⟩)
    · exact .inl rfl
    · exact .inr ⟨a,ha,b,hb,d,hd,ab,bd,rfl⟩
  · rintro (rfl | ⟨a,ha,b,hb,d,hd,ab,bd,rfl⟩)
    · exact .inl rfl
    · exact .inr ⟨a,b,d,⟨⟨ha,hb,hd⟩,ab,bd⟩,rfl⟩

theorem proposal_count (S : Finset ι) (q : ι → ι → ℚ) (h : S.card ≤ 13) :
    (proposals S q).card ≤ 287 := by
  have bound := (triple_count S).trans (Nat.choose_le_choose 3 h)
  exact (card_insert_le ..).trans ((Nat.succ_le_succ (card_image_le.trans bound)).trans
    (by decide))

/-- A completed search of the proposal family decides existence over *all*
potentials, including potentials outside the family. -/
theorem search_iff {U S : Finset ι} {b : ℕ} (pos : 1 ≤ b) (size : 2 ≤ U.card)
    (sub : S ⊆ U) (ns : S.card = min U.card (b+3)) (q : ι → ι → ℚ)
    (sym : ∀ i j, q i j = q j i) :
    (∃ p, ∃ C ⊆ U, C.card ≤ b ∧ Covers U C q p) ↔
      ∃ p ∈ proposals S q, (search U q p b ∅).covers.Nonempty := by
  rw [proposal_iff pos size sub ns q sym]
  constructor
  · rintro ⟨p,hp,C,_,hc,cover⟩
    obtain ⟨T,ht,_⟩ := (cover_search U q p b).2.2 C hc cover
    exact ⟨p,mem_proposals.mpr hp,T,ht⟩
  · rintro ⟨p,hp,T,ht⟩
    exact ⟨p,mem_proposals.mp hp,T,(cover_search U q p b).2.1 T ht⟩

section Magnitudes

omit [LinearOrder ι] in
private theorem sum_bound {S : Finset ι} {n : ℕ} (size : S.card ≤ n)
    {f : ι → ℚ} {bound : ℚ} (pos : 0 ≤ bound) (h : ∀ i ∈ S, f i ≤ bound) :
    ∑ i ∈ S, f i ≤ n * bound := by
  apply (sum_le_card_nsmul S f bound h).trans
  rw [nsmul_eq_mul]
  exact mul_le_mul_of_nonneg_right (by exact_mod_cast size) pos

/-- Bound the sum of the absolute contributions before cancellation,
even counting the internal residuals in both orientations. Only individual
coefficient bounds are needed, after clearing the common denominator. -/
theorem branch_magnitude {U B T S : Finset ι} {q : ι → ι → ℚ} {p l : ι → ℚ}
    {c : ℚ} {k : ℕ} (proposal : Proposed S q p) (sample : S ⊆ U) (hk : k ≤ 120)
    (hb : B ⊆ U) (ht : T ⊆ U) (nb : B.card ≤ 10) (nt : T.card ≤ 120)
    (hc : |c| ≤ 2^40) (hl : ∀ i ∈ U, |l i| ≤ 2^40)
    (hq : ∀ i ∈ U, ∀ j ∈ U, i ≠ j → |q i j| ≤ 2^40) :
    |2*c| + (∑ i ∈ B, |unary l p k i|) + (∑ i ∈ B, ∑ j ∈ B, |residual q p i j|) +
      (∑ i ∈ T, (|unary l p k i| + ∑ j ∈ B, |residual q p i j|)) < 2^58 := by
  have twice {x : ℚ} (h : |x| ≤ 2^40) : |2*x| ≤ 2*2^40 := by
    rw [abs_mul, abs_of_pos zero_lt_two]
    exact mul_le_mul_of_nonneg_left h zero_le_two
  have pot (i : ι) (hi : i ∈ U) : |p i| ≤ 5*2^40 := by
    rcases proposal with rfl | ⟨a,ha,b,hb,d,hd,ab,bd,rfl⟩
    · norm_num
    have root : |q a b + q a d - q b d| ≤ 3*2^40 := by
      apply (abs_sub _ _).trans
      apply (add_le_add ((abs_add_le _ _).trans (add_le_add
        (hq _ (sample ha) _ (sample hb) ab.ne) (hq _ (sample ha) _ (sample hd) (ab.trans bd).ne)))
        (hq _ (sample hb) _ (sample hd) bd.ne)).trans
      norm_num
    unfold anchor
    split
    · exact root.trans (by norm_num)
    next ne =>
      exact (abs_sub _ _).trans ((add_le_add (twice (hq _ (sample ha) _ hi (Ne.symm ne))) root).trans
        (by norm_num))
  have linear (i : ι) (hi : i ∈ U) : |unary l p k i| ≤ 602*2^40 := by
    have count : |(k : ℚ) - 1| ≤ 120 := by
      have le : (k : ℚ) ≤ 120 := by exact_mod_cast hk
      exact abs_le.mpr ⟨by linarith [Nat.cast_nonneg (α := ℚ) k], by linarith⟩
    apply (abs_add_le _ _).trans
    rw [abs_mul ((k : ℚ) - 1)]
    exact (add_le_add (twice (hl i hi)) (mul_le_mul count (pot i hi)
      (abs_nonneg _) (by norm_num))).trans (by norm_num)
  have pair (i : ι) (hi : i ∈ U) (j : ι) (hj : j ∈ U) :
      |residual q p i j| ≤ 12*2^40 := by
    unfold residual
    split
    · norm_num
    next ne =>
      apply (abs_sub _ _).trans
      exact (add_le_add ((abs_sub _ _).trans (add_le_add (twice (hq _ hi _ hj ne))
        (pot i hi))) (pot j hj)).trans (by norm_num)
  have row (i : ι) (hi : i ∈ U) :
      (∑ j ∈ B, |residual q p i j|) ≤ 10*(12*2^40) :=
    sum_bound nb (by norm_num) fun j hj => pair _ hi _ (hb hj)
  have base1 := sum_bound nb (by norm_num : (0 : ℚ) ≤ 602*2^40) (fun i hi => linear i (hb hi))
  have base2 := sum_bound nb (by norm_num : (0 : ℚ) ≤ 10*(12*2^40)) (fun i hi => row i (hb hi))
  have rest := sum_bound nt (by norm_num : (0 : ℚ) ≤ 602*2^40 + 10*(12*2^40))
    (fun i hi => add_le_add (linear _ (ht hi)) (row _ (ht hi)))
  exact (add_le_add (add_le_add (add_le_add (twice hc) base1) base2) rest).trans_lt
    (by norm_num)

end Magnitudes
end Minlp.CardinalityCore
