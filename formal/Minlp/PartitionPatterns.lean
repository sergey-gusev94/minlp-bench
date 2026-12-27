module

public import Minlp.StationPatterns
public import Mathlib.Algebra.Order.Archimedean.Real.Basic
public import Mathlib.Data.Finset.Max
public import Mathlib.Data.Finset.Powerset
public import Mathlib.Data.Finset.SDiff

@[expose] public section

/-!
# Corrected prices and exact partition search

Supplement A, `partition-patterns`. A column is its own index, so columns
with equal support and different costs stay distinct. The recursive test
below is an exhaustive traversal at a strict target. Its correctness does
not rely on the order of siblings or on a successful heuristic.
-/

noncomputable section
namespace Minlp.PartitionPatterns
open Finset StationPatterns

variable {I J : Type*}

section Prices
variable {s : J → Finset I} {f : J → ℝ} {m : (I → ℝ) → I → ℝ}

/-- Rounding down works for negative shares too. -/
def down (Q v : ℝ) := (⌊Q*v⌋ : ℝ) / Q

theorem down_bounds {Q : ℝ} (h : 0 < Q) (v : ℝ) :
    down Q v ≤ v ∧ v < down Q v + 1/Q := by
  unfold down
  rw [← add_div]
  constructor
  · rw [div_le_iff₀ h, mul_comm v]
    exact Int.floor_le _
  · rw [lt_div_iff₀ h, mul_comm v]
    exact Int.lt_floor_add_one _

/-- The minimum of the rounded shares equals the rounded minimum. -/
theorem down_min (hm : ExactShares s f m) {Q : ℝ} (h : 0 < Q) (π : I → ℝ) (i : I) :
    IsLeast {r | ∃ j, i ∈ s j ∧ down Q (share s f π j) = r} (down Q (m π i)) := by
  obtain ⟨j, hi, eq⟩ := (hm π i).1
  refine ⟨⟨j, hi, congrArg _ eq⟩, ?_⟩
  rintro _ ⟨k, hk, rfl⟩
  apply div_le_div_of_nonneg_right _ h.le
  exact_mod_cast Int.floor_mono (mul_le_mul_of_nonneg_left
    ((hm π i).2 ⟨k, hk, rfl⟩) h.le)

theorem rounded_prices (hn : ∀ j, (s j).Nonempty) (hm : ExactShares s f m)
    {Q : ℝ} (h : 0 < Q) (π : I → ℝ) :
    ∀ j, (∑ i ∈ s j, (π i + down Q (m π i))) ≤ f j :=
  fun j => corrected_column (hn j) π _ _ fun i hi =>
    (down_bounds h _).1.trans ((hm π i).2 ⟨j, hi, rfl⟩)

/-- The strict total error estimate needs a nonempty ground set. -/
theorem loss [Fintype I] [Nonempty I] {Q : ℝ} (h : 0 < Q) (π : I → ℝ) (m : (I → ℝ) → I → ℝ) :
    corrected m π < (∑ i, (π i + down Q (m π i))) + (Fintype.card I : ℝ)/Q := by
  have hsum : (Fintype.card I : ℝ)/Q = ∑ _ : I, 1/Q := by
    simp [div_eq_mul_inv]
  rw [hsum, ← sum_add_distrib]
  apply sum_lt_sum_of_nonempty univ_nonempty
  intro i _
  linarith only [(down_bounds h (m π i)).2]
end Prices

section Search
variable [LinearOrder I] (s : J → Finset I) (f : J → ℝ) (w : I → ℝ)

/-- Exactly the elements of the residual set are covered, once each. -/
def CoversOn (R : Finset I) (P : Finset J) : Prop :=
  (∀ j ∈ P, s j ⊆ R) ∧ ∀ i ∈ R, ∃! j, j ∈ P ∧ i ∈ s j

def excessCost (j : J) := f j - ∑ i ∈ s j, w i

theorem identity {R : Finset I} {P : Finset J} (hp : CoversOn s R P) :
    (∑ j ∈ P, f j) = (∑ i ∈ R, w i) + ∑ j ∈ P, excessCost s f w j := by
  have union : P.biUnion s = R := by
    ext i
    rw [mem_biUnion]
    constructor
    · rintro ⟨j, hj, hi⟩
      exact hp.1 j hj hi
    · exact fun hi => (hp.2 i hi).exists
  have hd : Set.PairwiseDisjoint (↑P) s := by
    intro j hj k hk ne
    exact disjoint_left.mpr fun i hi hi' => ne ((hp.2 i (hp.1 j hj hi)).unique
      ⟨hj, hi⟩ ⟨hk, hi'⟩)
  simp only [excessCost, sum_sub_distrib, ← sum_biUnion hd, union]
  ring

theorem filter_column (dual : ∀ j, (∑ i ∈ s j, w i) ≤ f j)
    {R : Finset I} {P : Finset J} {U : ℝ} (hp : CoversOn s R P)
    (better : (∑ j ∈ P, f j) < U) {j : J} (hj : j ∈ P) :
    (∑ i ∈ R, w i) + excessCost s f w j < U := by
  rw [identity s f w hp] at better
  exact lt_of_le_of_lt (add_le_add le_rfl (single_le_sum
    (f := excessCost s f w) (fun k _ => sub_nonneg.mpr (dual k)) hj)) better

variable [DecidableEq J]

theorem extend {R : Finset I} {j : J} {P : Finset J} (sub : s j ⊆ R)
    (hp : CoversOn s (R \ s j) P) :
    CoversOn s R (insert j P) := by
  constructor
  · intro k hk
    rcases mem_insert.mp hk with rfl | h
    · exact sub
    · exact (hp.1 k h).trans sdiff_subset
  · intro i hi
    by_cases h : i ∈ s j
    · refine ⟨j, ⟨mem_insert_self _ _, h⟩, ?_⟩
      rintro k ⟨hk, hi'⟩
      rcases mem_insert.mp hk with eq | h'
      · exact eq
      · exact False.elim ((mem_sdiff.mp (hp.1 k h' hi')).2 h)
    obtain ⟨k, ⟨hk, hi'⟩, hu⟩ := hp.2 i (mem_sdiff.mpr ⟨hi, h⟩)
    refine ⟨k, ⟨mem_insert_of_mem hk, hi'⟩, ?_⟩
    rintro l ⟨hl, hi''⟩
    rcases mem_insert.mp hl with rfl | h'
    · exact (h hi'').elim
    · exact hu l ⟨h', hi''⟩

theorem remove {R : Finset I} {j : J} {P : Finset J} (hp : CoversOn s R P)
    (hj : j ∈ P) : CoversOn s (R \ s j) (P.erase j) := by
  constructor
  · intro k hk i hi
    obtain ⟨ne, h⟩ := mem_erase.mp hk
    have hi' := hp.1 k h hi
    exact mem_sdiff.mpr ⟨hi', fun h' => ne ((hp.2 i hi').unique ⟨h, hi⟩ ⟨hj, h'⟩)⟩
  · intro i hi
    obtain ⟨hi', hi''⟩ := mem_sdiff.mp hi
    obtain ⟨k, ⟨hk, hm⟩, hu⟩ := hp.2 i hi'
    have hne : k ≠ j := by rintro rfl; exact hi'' hm
    exact ⟨k, ⟨mem_erase.mpr ⟨hne, hk⟩, hm⟩,
      fun l hl => hu l ⟨(mem_erase.mp hl.1).2, hl.2⟩⟩

/-- The cutoff is expressed in remaining objective units. Sorting children
by excess allows all later siblings to be skipped at the first failed test. -/
def reaches : ℕ → Finset I → ℝ → Prop
  | 0, R, U => R = ∅ ∧ 0 < U
  | n+1, R, U => if h : R.Nonempty then
      ∃ j, R.min' h ∈ s j ∧ s j ⊆ R ∧
        (∑ i ∈ R, w i) + excessCost s f w j < U ∧
        reaches n (R \ s j) (U - f j)
    else 0 < U


omit [DecidableEq J] [LinearOrder I] in
theorem empty_cost (hn : ∀ j, (s j).Nonempty) (U : ℝ) :
    0 < U ↔ ∃ P, CoversOn s ∅ P ∧ (∑ j ∈ P, f j) < U := by
  constructor
  · exact fun h => ⟨∅, by simp [CoversOn], by simpa using h⟩
  · rintro ⟨P, hp, h⟩
    have he : P = ∅ := eq_empty_iff_forall_notMem.mpr fun j hj =>
      (hn j).ne_empty (subset_empty.mp (hp.1 j hj))
    simpa [he] using h

theorem exact_search (hn : ∀ j, (s j).Nonempty) (dual : ∀ j, (∑ i ∈ s j, w i) ≤ f j)
    {n : ℕ} {R : Finset I} (hsize : R.card ≤ n) (U : ℝ) :
    reaches s f w n R U ↔ ∃ P, CoversOn s R P ∧ (∑ j ∈ P, f j) < U := by
  induction n generalizing R U with
  | zero =>
    have hr := card_eq_zero.mp (Nat.eq_zero_of_le_zero hsize)
    rw [hr, reaches, and_iff_right rfl, empty_cost s f hn U]
  | succ n ih =>
    rw [reaches]
    split
    next hr =>
      have lt (j : J) (hm : R.min' hr ∈ s j) : (R \ s j).card ≤ n := by
        have hs : R \ s j ⊂ R := ⟨sdiff_subset,
          fun h => (mem_sdiff.mp (h (min'_mem R hr))).2 hm⟩
        have := card_lt_card hs
        omega
      constructor
      · rintro ⟨j, hm, sub, _, h⟩
        obtain ⟨P, hp, hu⟩ := (ih (lt j hm) _).mp h
        have hj : j ∉ P := fun hj => (mem_sdiff.mp (hp.1 j hj hm)).2 hm
        refine ⟨insert j P, extend s sub hp, ?_⟩
        rw [sum_insert hj]
        linarith only [hu]
      · rintro ⟨P, hp, hu⟩
        obtain ⟨j, hj, hm⟩ := (hp.2 _ (min'_mem R hr)).exists
        refine ⟨j, hm, hp.1 j hj, filter_column s f w dual hp hu hj,
          (ih (lt j hm) _).mpr ⟨P.erase j, remove s hp hj, ?_⟩⟩
        rw [← add_sum_erase P f hj] at hu
        linarith only [hu]
    next hr =>
      rw [not_nonempty_iff_eq_empty.mp hr, empty_cost s f hn U]

theorem failed_round (hn : ∀ j, (s j).Nonempty) (dual : ∀ j, (∑ i ∈ s j, w i) ≤ f j)
    {R : Finset I} {U : ℝ} (fail : ¬ reaches s f w R.card R U) {P : Finset J}
    (hp : CoversOn s R P) : U ≤ ∑ j ∈ P, f j :=
  le_of_not_gt fun h => fail ((exact_search s f w hn dual le_rfl U).mpr ⟨P, hp, h⟩)

/-- A successful traversal of the retained columns can close the whole
problem at its best leaf. All strictly better covers would also have
survived the initial filter. -/
theorem successful_round [Fintype J] (hn : ∀ j, (s j).Nonempty)
    (dual : ∀ j, (∑ i ∈ s j, w i) ≤ f j) {R : Finset I} {U : ℝ}
    (hit : reaches s f w R.card R U) :
    ∃ P, CoversOn s R P ∧ (∑ j ∈ P, f j) < U ∧
      (∀ j ∈ P, (∑ i ∈ R, w i) + excessCost s f w j < U) ∧
      ¬ reaches s f w R.card R (∑ j ∈ P, f j) := by
  classical
  let keep := univ.filter fun j => (∑ i ∈ R, w i) + excessCost s f w j < U
  let allowed := keep.powerset.filter (CoversOn s R)
  have mem (P : Finset J) (hp : CoversOn s R P) (hu : (∑ j ∈ P, f j) < U) :
      P ∈ allowed :=
    mem_filter.mpr ⟨mem_powerset.mpr fun _ hj => mem_filter.mpr
      ⟨mem_univ _, filter_column s f w dual hp hu hj⟩, hp⟩
  obtain ⟨P, hp, hu⟩ := (exact_search s f w hn dual le_rfl U).mp hit
  obtain ⟨T, ht, best⟩ := allowed.exists_min_image (fun Q => ∑ j ∈ Q, f j)
    ⟨P, mem P hp hu⟩
  have good : CoversOn s R T := (mem_filter.mp ht).2
  have lt := (best P (mem P hp hu)).trans_lt hu
  refine ⟨T, good, lt, fun _ hj => filter_column s f w dual good lt hj, fun better => ?_⟩
  obtain ⟨Q, hq, h⟩ := (exact_search s f w hn dual le_rfl _).mp better
  exact h.not_ge (best Q (mem Q hq (h.trans lt)))

end Search

/-- The final target attains the incumbent even if each step is rounded up. -/
theorem final_target {L U : ℝ} (h : L ≤ U) (up : ℝ → ℝ) (hu : ∀ t, t ≤ up t) :
    min U (up (L + (5/4 : ℝ)^13 * (U-L)/16)) = U := by
  apply min_eq_left
  apply le_trans _ (hu _)
  linarith only [h]

end Minlp.PartitionPatterns
