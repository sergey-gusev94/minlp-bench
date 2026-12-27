module

public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Algebra.BigOperators.Ring.Finset
public import Mathlib.Algebra.Order.Field.Rat
public import Mathlib.Data.Finset.Sort
public import Mathlib.Data.Finset.Powerset
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Residual covers for signed Boolean quadratics with a prescribed count

The mathematical results of `report/topics/cardinality-core/method.tex`.
A set of indices represents the bits equal to one. Sum both orientations
of each unordered pair and divide by two. Diagonal entries are ignored.

The proofs use arbitrary signed rational data. `core_enumeration` gives
a minimizing assignment by completing each admissible core assignment
in score order. `proposal_iff` proves completeness of the triple proposals
for every positive cover budget.
-/

namespace Minlp.CardinalityCore

open Finset

section FiniteSets

variable {ι : Type*} [DecidableEq ι]

/-- The cost of choosing exactly the indices in `S`, for symmetric `q`. -/
def cost (c : ℚ) (l : ι → ℚ) (q : ι → ι → ℚ) (S : Finset ι) : ℚ :=
  c + ∑ i ∈ S, l i + (∑ i ∈ S, ∑ j ∈ S, if i = j then 0 else q i j) / 2

def residual (q : ι → ι → ℚ) (p : ι → ℚ) (i j : ι) : ℚ :=
  if i = j then 0 else 2 * q i j - p i - p j

def unary (l p : ι → ℚ) (k : ℕ) (i : ι) : ℚ :=
  2 * l i + (k - 1 : ℚ) * p i

/-- Every nonzero residual edge in the ground set `U` meets `C`. -/
def Covers (U C : Finset ι) (q : ι → ι → ℚ) (p : ι → ℚ) : Prop :=
  ∀ i ∈ U \ C, ∀ j ∈ U \ C, residual q p i j = 0

/-- On a set of size `k`, each potential contributes to `k-1` distinct pairs. -/
private theorem count (S : Finset ι) (p : ι → ℚ) :
    (∑ i ∈ S, ∑ j ∈ S, if i = j then 0 else p i) =
      (S.card - 1 : ℚ) * ∑ i ∈ S, p i := by
  rw [mul_sum]
  refine sum_congr rfl fun i hi => ?_
  rw [← sum_erase_add _ _ hi]
  have vanish : ∀ j ∈ S.erase i, (if i = j then (0 : ℚ) else p i) = p i :=
    fun j hj => ite_eq_right (mem_erase.mp hj).1.symm
  rw [sum_congr rfl vanish, sum_const, card_erase_of_mem hi, nsmul_eq_mul,
    Nat.cast_sub (card_pos.mpr ⟨i, hi⟩)]
  simp

/-- Arbitrary vertex potentials preserve the cost after the linear coefficient shift. -/
theorem count_slice (c : ℚ) (l p : ι → ℚ) (q : ι → ι → ℚ) (S : Finset ι)
    {k : ℕ} (hk : S.card = k) :
    2 * cost c l q S = 2 * c + ∑ i ∈ S, unary l p k i +
      (∑ i ∈ S, ∑ j ∈ S, residual q p i j) / 2 := by
  subst k
  have h (i j : ι) : residual q p i j =
      2 * (if i = j then 0 else q i j) - (if i = j then 0 else p i) -
        (if j = i then 0 else p j) := by
    by_cases e : i = j <;> simp [residual, e, Ne.symm]
  have right : (∑ i ∈ S, ∑ j ∈ S, if j = i then 0 else p j) =
      (S.card - 1 : ℚ) * ∑ j ∈ S, p j := by rw [sum_comm, count]
  simp only [cost, unary, h, sum_add_distrib, sum_sub_distrib, ← mul_sum, right, count]
  ring

/-- Constant part on the branch selecting precisely `B` in the cover. -/
def base (c : ℚ) (l p : ι → ℚ) (q : ι → ι → ℚ) (k : ℕ) (B : Finset ι) : ℚ :=
  2 * c + ∑ i ∈ B, unary l p k i + (∑ i ∈ B, ∑ j ∈ B, residual q p i j) / 2

def score (l p : ι → ℚ) (q : ι → ι → ℚ) (k : ℕ) (B : Finset ι) (i : ι) : ℚ :=
  unary l p k i + ∑ j ∈ B, residual q p i j

private theorem separate {U C B T : Finset ι} (hb : B ⊆ C) (ht : T ⊆ U \ C) :
    Disjoint B T :=
  disjoint_left.mpr fun _ hi hj => (mem_sdiff.mp (ht hj)).2 (hb hi)

/-- Fixing the cover bits leaves a linear objective on the other bits. -/
theorem branch_cost (c : ℚ) (l p : ι → ℚ) (q : ι → ι → ℚ)
    (sym : ∀ i j, q i j = q j i) {U C B T : Finset ι} {k : ℕ}
    (cover : Covers U C q p) (hb : B ⊆ C) (ht : T ⊆ U \ C) (hk : B.card + T.card = k) :
    2 * cost c l q (B ∪ T) = base c l p q k B + ∑ i ∈ T, score l p q k B i := by
  have d := separate hb ht
  have symm (i j : ι) : residual q p i j = residual q p j i := by
    by_cases e : i = j
    · rw [e]
    simp only [residual, ite_eq_right e, ite_eq_right (Ne.symm e), sym i j]
    ring
  have cross : ∑ i ∈ B, ∑ j ∈ T, residual q p i j =
      ∑ j ∈ T, ∑ i ∈ B, residual q p j i := by
    rw [sum_comm]
    exact sum_congr rfl fun j _ => sum_congr rfl fun i _ => symm i j
  have vanish : ∑ i ∈ T, ∑ j ∈ T, residual q p i j = 0 :=
    sum_eq_zero fun i hi => sum_eq_zero fun j hj => cover i (ht hi) j (ht hj)
  rw [count_slice c l p q _ ((card_union_of_disjoint d).trans hk)]
  simp only [base, score, sum_union d, sum_add_distrib, cross, vanish]
  ring

section Scores

variable {K : Type*} [AddCommMonoid K] [LinearOrder K] [IsOrderedAddMonoid K]

/-- A lowest-score subset has minimum sum among all subsets of that size.
Equal scores may occur on both sides of the split. -/
theorem lowest_sum {S T : Finset ι} (v : ι → K) (hcard : S.card = T.card)
    (h : ∀ i ∈ S, ∀ j ∈ T \ S, v i ≤ v j) : ∑ i ∈ S, v i ≤ ∑ j ∈ T, v j := by
  by_cases ne : (T \ S).Nonempty
  · obtain ⟨j, hj, least⟩ := exists_min_image _ v ne
    have hle := sum_le_card_nsmul (S \ T) v (v j)
      fun i hi => h i (mem_sdiff.mp hi).1 j hj
    rw [card_sdiff_comm hcard] at hle
    have low := hle.trans (card_nsmul_le_sum _ _ _ least)
    rw [← sum_sdiff (inter_subset_left (s₁ := S) (s₂ := T)),
      ← sum_sdiff (inter_subset_right (s₁ := S) (s₂ := T)),
      sdiff_inter_self_left, sdiff_inter_self_right]
    exact add_le_add_left low _
  · have eq : T = S := eq_of_subset_of_card_le
      (sdiff_eq_empty_iff_subset.mp (not_nonempty_iff_eq_empty.mp ne)) hcard.le
    rw [eq]

/-- Take a prefix after sorting by score. -/
noncomputable def cheapest (A : Finset ι) (v : ι → K) (r : ℕ) : Finset ι :=
  ((A.toList.mergeSort (fun i j => decide (v i ≤ v j))).take r).toFinset

theorem cheapest_spec (A : Finset ι) (v : ι → K) (r : ℕ) (hr : r ≤ A.card) :
    cheapest A v r ⊆ A ∧ (cheapest A v r).card = r ∧
    ∀ T ⊆ A, T.card = r → ∑ i ∈ cheapest A v r, v i ≤ ∑ i ∈ T, v i := by
  let L := A.toList.mergeSort (fun i j => decide (v i ≤ v j))
  have hm (i : ι) : i ∈ L ↔ i ∈ A := List.mem_mergeSort.trans mem_toList
  have hn : L.Nodup := (List.mergeSort_perm _ _).symm.nodup A.nodup_toList
  have hc : (L.take r).toFinset.card = r := by
    rw [List.toFinset_card_of_nodup (hn.sublist (List.take_sublist ..))]
    simp [L, Nat.min_eq_left hr]
  refine ⟨fun i hi => (hm i).mp (List.mem_of_mem_take (List.mem_toFinset.mp hi)), hc, ?_⟩
  have order : L.Pairwise (fun i j => v i ≤ v j) := by
    simpa using List.pairwise_mergeSort (le := fun i j => decide (v i ≤ v j))
      (by simp; exact fun i j k => le_trans)
      (by simp; exact fun i j => le_total _ _) A.toList
  rw [← List.take_append_drop r L, List.pairwise_append] at order
  intro T hT ht
  refine lowest_sum v (hc.trans ht.symm) fun i hi j hj => ?_
  obtain ⟨hjt, hjs⟩ := mem_sdiff.mp hj
  have hjL := (hm j).mpr (hT hjt)
  rw [← List.take_append_drop r L, List.mem_append] at hjL
  exact order.2.2 i (List.mem_toFinset.mp hi) j
    (hjL.resolve_left fun hj => hjs (List.mem_toFinset.mpr hj))

end Scores

/-- Enumerate the subsets of the cover and reject impossible remaining counts. -/
def branches (U C : Finset ι) (k : ℕ) : Finset (Finset ι) :=
  C.powerset.filter fun B => B.card ≤ k ∧ k - B.card ≤ (U \ C).card

theorem branch_count (U C : Finset ι) (k : ℕ) :
    (branches U C k).card ≤ 2 ^ C.card := by
  rw [← card_powerset]
  exact card_le_card (filter_subset ..)

private theorem admissible {U C B : Finset ι} {k : ℕ} :
    B ∈ branches U C k ↔ B ⊆ C ∧ B.card ≤ k ∧ k - B.card ≤ (U \ C).card := by
  simp only [branches, mem_filter, mem_powerset]

private theorem restrict {U S : Finset ι} (C : Finset ι) {k : ℕ}
    (hs : S ⊆ U) (hk : S.card = k) :
    S ∩ C ∈ branches U C k ∧ S \ C ⊆ U \ C ∧ (S \ C).card = k - (S ∩ C).card := by
  have ht : S \ C ⊆ U \ C :=
    fun _ hi => mem_sdiff.mpr ⟨hs (mem_sdiff.mp hi).1, (mem_sdiff.mp hi).2⟩
  have := card_sdiff_add_card_inter S C
  have := card_le_card ht
  exact ⟨admissible.mpr ⟨inter_subset_right, by omega, by omega⟩, ht, by omega⟩

/-- The filter recognizes precisely the branches with a feasible assignment. -/
theorem feasible_iff {U C B : Finset ι} (hc : C ⊆ U) {k : ℕ} :
    B ∈ branches U C k ↔ ∃ S ⊆ U, S.card = k ∧ S ∩ C = B := by
  constructor
  · intro h
    obtain ⟨hb, hbk, hr⟩ := admissible.mp h
    obtain ⟨T, ht, htcard⟩ := exists_subset_card_eq hr
    refine ⟨B ∪ T, union_subset (hb.trans hc) (ht.trans sdiff_subset), ?_, ?_⟩
    · rw [card_union_of_disjoint (separate hb ht), htcard, Nat.add_sub_of_le hbk]
    · ext i
      simp only [mem_inter, mem_union]
      exact ⟨fun ⟨hi, hci⟩ => hi.resolve_right fun hit => (mem_sdiff.mp (ht hit)).2 hci,
        fun hi => ⟨.inl hi, hb hi⟩⟩
  · rintro ⟨S, hs, hk, rfl⟩
    exact (restrict C hs hk).1

noncomputable def fill (U C : Finset ι) (l p : ι → ℚ) (q : ι → ι → ℚ)
    (k : ℕ) (B : Finset ι) : Finset ι :=
  cheapest (U \ C) (score l p q k B) (k - B.card)

/-- Twice the cost of a filled branch when the residual edges meet the cover. -/
noncomputable def branchValue (U C : Finset ι) (c : ℚ) (l p : ι → ℚ) (q : ι → ι → ℚ)
    (k : ℕ) (B : Finset ι) : ℚ :=
  base c l p q k B + ∑ i ∈ fill U C l p q k B, score l p q k B i

/-- Every minimum branch recovers a global optimizer by taking a prefix in score order. -/
theorem core_enumeration (c : ℚ) (l p : ι → ℚ) (q : ι → ι → ℚ)
    (sym : ∀ i j, q i j = q j i) {U C B : Finset ι} {k : ℕ}
    (hc : C ⊆ U) (cover : Covers U C q p) (hb : B ∈ branches U C k)
    (best : ∀ B' ∈ branches U C k, branchValue U C c l p q k B ≤ branchValue U C c l p q k B') :
    let S := B ∪ fill U C l p q k B
    S ⊆ U ∧ S.card = k ∧ 2 * cost c l q S = branchValue U C c l p q k B ∧
      ∀ X ⊆ U, X.card = k → cost c l q S ≤ cost c l q X := by
  obtain ⟨hbc, hbk, hr⟩ := admissible.mp hb
  obtain ⟨ht, htcard, _⟩ := cheapest_spec _ (score l p q k B) _ hr
  have hcount : B.card + (fill U C l p q k B).card = k :=
    htcard ▸ Nat.add_sub_of_le hbk
  have eq := branch_cost c l p q sym cover hbc ht hcount
  refine ⟨union_subset (hbc.trans hc) (ht.trans sdiff_subset),
    (card_union_of_disjoint (separate hbc ht)).trans hcount, eq, ?_⟩
  intro X hx hxk
  obtain ⟨hcore, hrem, hn⟩ := restrict C hx hxk
  obtain ⟨hsub, _, hr'⟩ := admissible.mp hcore
  have cheapest_le := (cheapest_spec _ (score l p q k (X ∩ C)) _ hr').2.2 _ hrem hn
  have hbnd : branchValue U C c l p q k B ≤ 2 * cost c l q X := by
    apply (best _ hcore).trans
    have budget := (card_inter_add_card_sdiff X C).trans hxk
    have e := branch_cost c l p q sym cover hsub hrem budget
    rw [union_comm, sdiff_union_inter] at e
    rw [e]
    exact add_le_add_right cheapest_le _
  exact (mul_le_mul_iff_right₀ (by decide : (0 : ℚ) < 2)).mp
    (le_trans (le_of_eq eq) hbnd)

/-- A feasible count always has a least branch. -/
theorem exists_best {U : Finset ι} (C : Finset ι) {k : ℕ} (hk : k ≤ U.card)
    (value : Finset ι → ℚ) :
    ∃ B ∈ branches U C k, ∀ B' ∈ branches U C k, value B ≤ value B' := by
  obtain ⟨S, hs, hsk⟩ := exists_subset_card_eq hk
  exact exists_min_image _ _ ⟨S ∩ C, (restrict C hs hsk).1⟩

/-- The proposal fixes the potential at the first vertex from three pair costs.
All other potentials are then forced by requiring its incident residuals to vanish. -/
def anchor (q : ι → ι → ℚ) (a b d i : ι) : ℚ :=
  let r := q a b + q a d - q b d
  if i = a then r else 2 * q a i - r

private theorem additive {U C : Finset ι} {q : ι → ι → ℚ} {p : ι → ℚ} (cover : Covers U C q p)
    {i j : ι} (hi : i ∈ U \ C) (hj : j ∈ U \ C) (ne : i ≠ j) :
    2 * q i j = p i + p j := by
  have h := cover i hi j hj
  rw [residual, ite_eq_right ne] at h
  linarith

/-- Any three distinct vertices outside a residual cover recover the potentials
on the entire complement of the cover. Values inside the cover do not matter. -/
theorem recover {U C : Finset ι} {q : ι → ι → ℚ} {p : ι → ℚ} (cover : Covers U C q p)
    {a b d : ι} (ha : a ∈ U \ C) (hb : b ∈ U \ C) (hd : d ∈ U \ C)
    (ab : a ≠ b) (ad : a ≠ d) (bd : b ≠ d) :
    ∀ i ∈ U \ C, anchor q a b d i = p i := by
  have root : q a b + q a d - q b d = p a := by
    linarith [additive cover ha hb ab, additive cover ha hd ad, additive cover hb hd bd]
  intro i hi
  simp only [anchor, root]
  split
  · exact congrArg p (by symm; assumption)
  · rename_i ne
    linarith [additive cover ha hi (Ne.symm ne)]

/-- For at most `budget + 3` vertices, every triple's complement suffices. -/
theorem triple_cover (U : Finset ι) (q : ι → ι → ℚ) (sym : ∀ i j, q i j = q j i)
    {budget : ℕ} (size : U.card ≤ budget + 3)
    {a b d : ι} (ha : a ∈ U) (hb : b ∈ U) (hd : d ∈ U) (ab : a ≠ b) (ad : a ≠ d)
    (bd : b ≠ d) :
    (U \ {a, b, d}).card ≤ budget ∧ Covers U (U \ {a, b, d}) q (anchor q a b d) := by
  have sub : ({a, b, d} : Finset ι) ⊆ U := by
    intro i hi
    simp only [mem_insert, mem_singleton] at hi
    rcases hi with rfl | rfl | rfl <;> assumption
  constructor
  · rw [card_sdiff_of_subset sub, card_triple_eq_three_iff.mpr ⟨ab, ad, bd⟩]
    omega
  · have inside (i : ι) (h : i ∈ U \ (U \ {a, b, d})) : i = a ∨ i = b ∨ i = d := by
      have := mem_sdiff.mp h
      simpa using (show i ∈ ({a, b, d} : Finset ι) from
        by_contra fun bad => this.2 (mem_sdiff.mpr ⟨this.1, bad⟩))
    intro i hi j hj
    rcases inside i hi with ei | ei | ei <;> subst i <;>
      rcases inside j hj with ej | ej | ej <;> subst j <;>
      simp [residual, anchor, ab, ad, bd, Ne.symm ab, Ne.symm ad, Ne.symm bd] <;>
      linarith [sym a b, sym a d, sym b d]

/-- With two vertices the zero potential already permits a singleton cover. -/
theorem two_vertices (U : Finset ι) (q : ι → ι → ℚ) (size : U.card = 2) :
    ∃ C ⊆ U, C.card = 1 ∧ Covers U C q (fun _ => 0) := by
  obtain ⟨a, b, ne, rfl⟩ := card_eq_two.mp size
  refine ⟨{a}, by simp, by simp, ?_⟩
  intro i hi j hj
  obtain ⟨hi, ni⟩ := mem_sdiff.mp hi
  obtain ⟨hj, nj⟩ := mem_sdiff.mp hj
  have ei : i = b := mem_singleton.mp ((mem_insert.mp hi).resolve_left (mt mem_singleton.mpr ni))
  have ej : j = b := mem_singleton.mp ((mem_insert.mp hj).resolve_left (mt mem_singleton.mpr nj))
  simp [residual, ei, ej]

/-- The four-point condition. All three pairings of four distinct uncovered
vertices have the same cost, regardless of the potentials. -/
theorem four_point {U C : Finset ι} {q : ι → ι → ℚ} {p : ι → ℚ} (cover : Covers U C q p)
    {a b d e : ι} (ha : a ∈ U \ C) (hb : b ∈ U \ C) (hd : d ∈ U \ C) (he : e ∈ U \ C)
    (ab : a ≠ b) (ad : a ≠ d) (ae : a ≠ e) (bd : b ≠ d) (be : b ≠ e) (de : d ≠ e) :
    q a b + q d e = q a d + q b e ∧ q a b + q d e = q a e + q b d := by
  constructor
  · linarith [additive cover ha hb ab, additive cover hd he de, additive cover ha hd ad,
      additive cover hb he be]
  · linarith [additive cover ha hb ab, additive cover hd he de, additive cover ha he ae,
      additive cover hb hd bd]

/-- If no four indices satisfy the pairing identities, every residual cover omits
at most three vertices, even when the potentials can be chosen freely. -/
theorem obstruction {U C : Finset ι} {q : ι → ι → ℚ} {p : ι → ℚ} (cover : Covers U C q p)
    (obstruct : ∀ a ∈ U, ∀ b ∈ U, ∀ d ∈ U, ∀ e ∈ U,
      a ≠ b → a ≠ d → a ≠ e → b ≠ d → b ≠ e → d ≠ e →
      ¬ (q a b + q d e = q a d + q b e ∧ q a b + q d e = q a e + q b d)) :
    U.card - 3 ≤ C.card := by
  by_contra bad
  have bound := le_card_sdiff C U
  obtain ⟨a, ha, b, hb, d, hd, e, he, ab, ad, ae, bd, be, de⟩ :=
    three_lt_card.mp (show 3 < (U \ C).card by omega)
  exact obstruct a (sdiff_subset ha) b (sdiff_subset hb) d (sdiff_subset hd) e (sdiff_subset he)
    ab ad ae bd be de (four_point cover ha hb hd he ab ad ae bd be de)

end FiniteSets

variable {ι : Type*} [LinearOrder ι]

private theorem ordered_triple {S : Finset ι} (h : 3 ≤ S.card) :
    ∃ a ∈ S, ∃ b ∈ S, ∃ d ∈ S, a < b ∧ b < d := by
  let f := S.orderEmbOfFin (rfl : S.card = S.card)
  let i : Fin S.card := ⟨0, by omega⟩
  let j : Fin S.card := ⟨1, by omega⟩
  let k : Fin S.card := ⟨2, by omega⟩
  have hs (x : Fin S.card) : f x ∈ S := S.orderEmbOfFin_mem rfl x
  have ab := f.strictMono (show i < j by exact Nat.zero_lt_one)
  have bd := f.strictMono (show j < k by exact Nat.lt_succ_self 1)
  exact ⟨f i, hs i, f j, hs j, f k, hs k, ab, bd⟩

/-- In any sampled set of at least `budget + 3` indices, an ordered triple
proposes the same cover if a shift with such a cover exists. In particular
the first thirteen indices suffice for a budget of ten. -/
theorem anchor_coverage {U C sample : Finset ι}
    {q : ι → ι → ℚ} {p : ι → ℚ} (cover : Covers U C q p) {budget : ℕ}
    (hc : C.card ≤ budget) (sub : sample ⊆ U) (size : budget + 3 ≤ sample.card) :
    ∃ a ∈ sample, ∃ b ∈ sample, ∃ d ∈ sample, a < b ∧ b < d ∧
      Covers U C q (anchor q a b d) := by
  let S := sample \ C
  have h : 3 ≤ S.card := by
    have := le_card_sdiff C sample
    dsimp [S]
    omega
  obtain ⟨a, ha, b, hb, d, hd, ab, bd⟩ := ordered_triple h
  have hu : S ⊆ U \ C :=
    fun _ hx => mem_sdiff.mpr ⟨sub (mem_sdiff.mp hx).1, (mem_sdiff.mp hx).2⟩
  refine ⟨a, sdiff_subset ha, b, sdiff_subset hb, d, sdiff_subset hd, ab, bd, ?_⟩
  have eq := recover cover (hu ha) (hu hb) (hu hd) ab.ne (ab.trans bd).ne bd.ne
  intro x hx y hy
  unfold residual
  rw [eq x hx, eq y hy]
  exact cover x hx y hy

/-- Search the zero potential and one proposal per ordered triple of sampled indices. -/
def Proposed (sample : Finset ι) (q : ι → ι → ℚ) (p : ι → ℚ) : Prop :=
  p = 0 ∨ ∃ a ∈ sample, ∃ b ∈ sample, ∃ d ∈ sample, a < b ∧ b < d ∧ p = anchor q a b d

/-- The finite proposal family is complete for the cover decision problem.
The sample may be any set of the indicated size, including the initial indices. -/
theorem proposal_iff {U sample : Finset ι} {budget : ℕ} (pos : 1 ≤ budget)
    (size : 2 ≤ U.card) (sub : sample ⊆ U) (ns : sample.card = min U.card (budget + 3))
    (q : ι → ι → ℚ) (sym : ∀ i j, q i j = q j i) :
    (∃ p, ∃ C ⊆ U, C.card ≤ budget ∧ Covers U C q p) ↔
      ∃ p, Proposed sample q p ∧ ∃ C ⊆ U, C.card ≤ budget ∧ Covers U C q p := by
  constructor
  · rintro ⟨p, C, hc, lim, cover⟩
    by_cases large : budget + 3 ≤ U.card
    · obtain ⟨a, ha, b, hb, d, hd, ab, bd, h⟩ := anchor_coverage cover lim sub (by omega)
      exact ⟨_, .inr ⟨a, ha, b, hb, d, hd, ab, bd, rfl⟩, C, hc, lim, h⟩
    by_cases two : U.card = 2
    · obtain ⟨D, hd, one, h⟩ := two_vertices U q two
      exact ⟨0, .inl rfl, D, hd, one.le.trans pos, h⟩
    obtain ⟨a, ha, b, hb, d, hd, ab, bd⟩ := ordered_triple (show 3 ≤ sample.card by omega)
    exact ⟨_, .inr ⟨a, ha, b, hb, d, hd, ab, bd, rfl⟩, U \ {a, b, d}, sdiff_subset,
      triple_cover U q sym (by omega) (sub ha) (sub hb) (sub hd) ab.ne (ab.trans bd).ne bd.ne⟩
  · rintro ⟨p, _, h⟩
    exact ⟨p, h⟩

end Minlp.CardinalityCore
