module

public import Minlp.ActivationCovers
public import Minlp.GreedySubmod
public import Mathlib.Data.Fintype.Sets

@[expose] public section

/-!
# Finding the greatest masks by rational queries

See the threshold construction in `indicator-activation-covers/details.tex`.
A mask query consists of one unrestricted and one forced-on submodular
minimization per coordinate. Bisection drops any interval with equal masks.
The changing coordinates partition across the two children, even if several
switch at the same score or at the midpoint.
-/

noncomputable section
open Finset
namespace Minlp.ActivationCovers.Block

variable {I : Type*} [Fintype I] [DecidableEq I] (p : Block I)

/-- The empty set of forced indicators gives the unrestricted problem. -/
def forced (s : ℝ) (C : Finset I) (A : Finset I) := p.value s (C ∪ A)

theorem forced_submodular (s : ℝ) (C A B : Finset I) :
    p.forced s C (A ∩ B) + p.forced s C (A ∪ B) ≤ p.forced s C A + p.forced s C B := by
  unfold forced
  rw [union_inter_distrib_left, union_union_distrib_left]
  exact p.ordered_value le_rfl _ _

def forcedMin (s : ℝ) (C : Finset I) := univ.inf' univ_nonempty (p.forced s C)

theorem forced_le (s : ℝ) (C A : Finset I) : p.forcedMin s C ≤ p.value s (C ∪ A) :=
  inf'_le (p.forced s C) (mem_univ A)

theorem forced_attained (s : ℝ) (C : Finset I) :
    ∃ A, p.forcedMin s C = p.value s (C ∪ A) := by
  obtain ⟨A,_,e⟩ := exists_mem_eq_inf' univ_nonempty (p.forced s C)
  exact ⟨A,e⟩

open scoped Classical in
/-- The same greedy linear program applies to each forced query. -/
theorem forced_lp (s : ℝ) (C : Finset I) :
    IsLeast (GreedySubmod.lpValues (fun A : Set I => p.forced s C A.toFinset))
      (p.forcedMin s C) := by
  apply (GreedySubmod.exact_minimum _ _ _).mp
  · obtain ⟨A,e⟩ := p.forced_attained s C
    refine ⟨⟨(A : Set I),?_⟩,?_⟩
    · simpa only [toFinset_coe, forced] using e.symm
    · rintro _ ⟨A,rfl⟩
      exact p.forced_le s C _
  · intro A B
    rw [Set.toFinset_inter, Set.toFinset_union]
    exact p.forced_submodular _ _ _ _

def query (s : ℝ) : Option I → ℝ
  | none => p.forcedMin s ∅
  | some i => p.forcedMin s {i}

theorem query_none (s : ℝ) : p.query s none = p.value s (p.greatest s) := by
  obtain ⟨A,e⟩ := p.forced_attained s ∅
  apply le_antisymm
  · simpa [query] using p.forced_le s ∅ (p.greatest s)
  · exact (p.greatest_optimal s _).trans_eq e.symm

/-- Equality of the restricted and unrestricted costs recovers exactly
the greatest minimizer, including all ties. -/
theorem discover (s : ℝ) :
    Fintype.card (Option I) = Fintype.card I + 1 ∧
    univ.filter (fun i => p.query s (some i) = p.query s none) = p.greatest s := by
  refine ⟨Fintype.card_option, ?_⟩
  ext i
  rw [mem_filter, and_iff_right (mem_univ _), query_none, query]
  obtain ⟨A,e⟩ := p.forced_attained s {i}
  constructor
  · intro eq
    have opt : p.Optimal s ({i} ∪ A) := fun B =>
      (e.symm.trans eq).trans_le (p.greatest_optimal s B)
    exact (p.exists_greatest s).choose_spec.2 _ opt (by simp)
  intro hi
  have sub : ({i} : Finset I) ⊆ p.greatest s := singleton_subset_iff.mpr hi
  exact ((p.forced_le s _ _).trans_eq (congrArg _ (union_eq_right.mpr sub))).antisymm
    ((p.greatest_optimal s _).trans_eq e.symm)

/-- Coordinates switching in the half-open score interval (l,r]. -/
def switches (l r : ℝ) := p.greatest r \ p.greatest l

theorem switch_iff {l r : ℝ} {i : I} :
    i ∈ p.switches l r ↔ ∃ θ ∈ Set.Ioc l r, ∀ s, i ∈ p.greatest s ↔ θ ≤ s := by
  rw [switches, mem_sdiff]
  constructor
  · rintro ⟨on,off⟩
    rcases p.threshold i with h|h|⟨θ,h⟩
    · exact absurd on (h r)
    · exact absurd (h l) off
    exact ⟨θ,⟨lt_of_not_ge (fun le => off ((h l).mpr le)),(h r).mp on⟩,h⟩
  rintro ⟨θ,⟨lo,hi⟩,h⟩
  exact ⟨(h r).mpr hi,fun e => lo.not_ge ((h l).mp e)⟩

theorem split_switches {l m r : ℝ} (a : l ≤ m) (b : m ≤ r) :
    p.switches l r = p.switches m r ∪ p.switches l m ∧
    (p.switches l r).card = (p.switches l m).card + (p.switches m r).card := by
  have eq := sdiff_union_sdiff_cancel (p.greatest_mono b) (p.greatest_mono a)
  refine ⟨eq.symm,?_⟩
  unfold switches
  rw [← eq, card_union_of_disjoint, Nat.add_comm]
  exact disjoint_left.mpr fun _ hx hy => (mem_sdiff.mp hx).2 (mem_sdiff.mp hy).1

/-- Use h 0 for the score, keeping h 1 zero in the two-feature chart. -/
def axis (s : ℝ) (i : Fin 2) := if i = 0 then s else 0

structure Search where
  leaves : Finset (ℚ × ℚ)
  midpoints : Finset ℚ

def splitAt (l r : ℚ) : ℚ := (l+r)/2

/-- Endpoints are queried once. A split needs only the new midpoint. -/
def bisect (l r : ℚ) : ℕ → Search
  | 0 => if p.switches l r = ∅ then ⟨∅,∅⟩ else ⟨{(l,r)},∅⟩
  | n+1 =>
    if p.switches l r = ∅ then ⟨∅,∅⟩ else
    let m := splitAt l r
    let a := bisect l m n
    let b := bisect m r n
    ⟨a.leaves ∪ b.leaves, insert m (a.midpoints ∪ b.midpoints)⟩

theorem splitAt_bounds {l r : ℚ} (h : l ≤ r) : l ≤ splitAt l r ∧ splitAt l r ≤ r := by
  unfold splitAt
  constructor <;> linarith

/-- The number of different-endpoint intervals at each depth is at most m.
Through n levels the algorithm needs at most nm midpoint queries. -/
theorem query_bound (n : ℕ) {l r : ℚ} (h : l ≤ r) :
    (p.bisect l r n).leaves.card ≤ (p.switches l r).card ∧
    (p.bisect l r n).midpoints.card ≤ n * (p.switches l r).card := by
  induction n generalizing l r with
  | zero =>
    rw [bisect]
    split
    · simp
    · rename_i hn
      simpa using card_pos.mpr (nonempty_iff_ne_empty.mpr hn)
  | succ n ih =>
    rw [bisect]
    split
    · simp
    rename_i hn
    obtain ⟨hl,hr⟩ := splitAt_bounds h
    have eq := (p.split_switches (Rat.cast_le.mpr hl) (Rat.cast_le.mpr hr)).2
    obtain ⟨al,am⟩ := ih hl
    obtain ⟨bl,bm⟩ := ih hr
    refine ⟨(card_union_le _ _).trans ((Nat.add_le_add al bl).trans_eq eq.symm),?_⟩
    refine (card_insert_le _ _).trans ?_
    rw [Nat.succ_mul]
    apply Nat.add_le_add _ (card_pos.mpr (nonempty_iff_ne_empty.mpr hn))
    rw [eq, Nat.mul_add]
    exact (card_union_le _ _).trans (Nat.add_le_add am bm)

/-- The leaves cover every coordinate that changes, with changes exactly
at a midpoint charged to the left child. -/
theorem covers_switch (n : ℕ) {l r : ℚ} (h : l ≤ r) {i : I} (hi : i ∈ p.switches l r) :
    ∃ w ∈ (p.bisect l r n).leaves, i ∈ p.switches w.1 w.2 := by
  induction n generalizing l r with
  | zero =>
    rw [bisect, ite_eq_right (ne_empty_of_mem hi)]
    exact ⟨(l,r), mem_singleton_self _, hi⟩
  | succ n ih =>
    rw [bisect, ite_eq_right (ne_empty_of_mem hi)]
    obtain ⟨hl,hr⟩ := splitAt_bounds h
    rw [(p.split_switches (Rat.cast_le.mpr hl) (Rat.cast_le.mpr hr)).1, mem_union] at hi
    rcases hi with hi|hi
    · obtain ⟨w,hw,e⟩ := ih hr hi
      exact ⟨w,mem_union_right _ hw,e⟩
    obtain ⟨w,hw,e⟩ := ih hl hi
    exact ⟨w,mem_union_left _ hw,e⟩

theorem leaf (n : ℕ) {l r : ℚ} (h : l ≤ r) {w : ℚ × ℚ}
    (hw : w ∈ (p.bisect l r n).leaves) :
    l ≤ w.1 ∧ w.2 ≤ r ∧ (w.2-w.1)*2^n = r-l ∧ (p.switches w.1 w.2).Nonempty := by
  induction n generalizing l r with
  | zero =>
    rw [bisect] at hw
    split at hw
    · exact (notMem_empty _ hw).elim
    rename_i hn
    have e : w = (l,r) := mem_singleton.mp hw
    subst w
    simp [nonempty_iff_ne_empty, hn]
  | succ n ih =>
    rw [bisect] at hw
    split at hw
    · exact (notMem_empty _ hw).elim
    obtain ⟨hl,hr⟩ := splitAt_bounds h
    rw [pow_succ, ← mul_assoc]
    rcases mem_union.mp hw with hw|hw
    · obtain ⟨a,b,e,d⟩ := ih hl hw
      exact ⟨a,b.trans hr,by rw [e]; unfold splitAt; ring,d⟩
    obtain ⟨a,b,e,d⟩ := ih hr hw
    exact ⟨hl.trans a,b,by rw [e]; unfold splitAt; ring,d⟩

end Minlp.ActivationCovers.Block
