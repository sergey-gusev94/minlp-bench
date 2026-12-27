module

public import Minlp.LineCellsCount
public import Minlp.LineCellsFeasibility

@[expose] public section

/-!
# Enumerating line cells by rational arithmetic

Each old pattern offers two candidates at an insertion. Strict feasibility
filters these candidates, assigning equality to the nonnegative side. The
cells passed on to the polygon search include their boundary points.
-/

namespace Minlp.LineCells
open Finset

variable {I : Type*} [DecidableEq I] (a b c : I → ℚ)

def rows (s u : Finset I) : Finset Row :=
  s.image fun i => if i ∈ u then ⟨a i, b i, c i, false⟩ else ⟨-a i, -b i, -c i, true⟩

def passes (s u : Finset I) : Bool :=
  let P := rows a b c s u
  let q := Row.witness P
  decide (∀ r ∈ P, r.test q.1 q.2)

variable (i : I)

/-- The candidate list duplicates each old label at most once. -/
def proposals (S : Finset (Finset I)) : Finset (Finset I) :=
  S ∪ S.image (insert i)

theorem proposals_bound (S : Finset (Finset I)) : (proposals i S).card ≤ 2*S.card := by
  rw [two_mul]
  exact (card_union_le _ _).trans (Nat.add_le_add_left card_image_le _)

/-- No call enumerates a powerset. Repeated line indices are permitted. -/
def enumerate : List I → Finset (Finset I)
  | [] => {∅}
  | j::l => (proposals j (enumerate l)).filter fun u => passes a b c (insert j l.toFinset) u

local notation "A" => (fun j => (a j : ℝ))
local notation "B" => (fun j => (b j : ℝ))
local notation "C" => (fun j => (c j : ℝ))

private theorem rows_iff (s u : Finset I) (hu : u ⊆ s) (p : ℝ × ℝ) :
    (∀ r ∈ rows a b c s u, r.holds p.1 p.2) ↔ pattern A B C s p = u := by
  rw [rows, forall_mem_image]
  constructor
  · intro h
    ext j
    rw [pattern, mem_filter]
    by_cases hj : j ∈ u
    · have e := h (hu hj)
      simp [hj, Row.holds] at e
      exact iff_of_true ⟨hu hj,e⟩ hj
    · refine iff_of_false (fun k => ?_) hj
      have e := h k.1
      simp [hj, Row.holds] at e
      have z := k.2
      simp only [eval] at z
      linarith
  · rintro rfl j hj
    by_cases h : j ∈ pattern A B C s p
    · rw [ite_eq_left h]
      exact ⟨(mem_filter.mp h).2, by simp⟩
    · rw [ite_eq_right h]
      have e : ¬ 0 ≤ eval A B C j p := fun e => h (mem_filter.mpr ⟨hj,e⟩)
      unfold eval at e
      simp [Row.holds]
      constructor <;> linarith

theorem at_witness {s u : Finset I} (hu : u ∈ patterns A B C s) :
    let q := Row.witness (rows a b c s u)
    pattern A B C s (q.1, q.2) = u := by
  obtain ⟨p,rfl⟩ := (mem_patterns _ _ _).mp hu
  have h := pattern_subset A B C s p
  exact (rows_iff a b c s _ h _).mp (Row.witness_spec ((rows_iff a b c s _ h p).mpr rfl))

private theorem passes_iff (s u : Finset I) (hu : u ⊆ s) :
    passes a b c s u ↔ u ∈ patterns A B C s := by
  simp only [passes, decide_eq_true_eq, Row.test_iff]
  constructor
  · intro h
    let q := Row.witness (rows a b c s u)
    exact (mem_patterns _ _ _).mpr ⟨(q.1,q.2), (rows_iff a b c s u hu _).mp h⟩
  · intro h
    exact (rows_iff a b c s u hu _).mpr (at_witness a b c h)

theorem enumerate_eq (l : List I) :
    enumerate a b c l = patterns A B C l.toFinset := by
  induction l with
  | nil =>
    ext u
    simp [enumerate, mem_patterns, pattern, eq_comm]
  | cons j l ih =>
    rw [enumerate, List.toFinset_cons, ih]
    ext u
    rw [mem_filter]
    constructor
    · rintro ⟨hu,h⟩
      refine (passes_iff a b c _ _ ?_).mp h
      rcases mem_union.mp hu with old|new
      · obtain ⟨p,rfl⟩ := (mem_patterns _ _ _).mp old
        exact (pattern_subset _ _ _ _ _).trans (subset_insert _ _)
      · obtain ⟨v,hv,rfl⟩ := mem_image.mp new
        obtain ⟨p,rfl⟩ := (mem_patterns _ _ _).mp hv
        exact insert_subset_insert j (pattern_subset _ _ _ _ _)
    · intro hu
      obtain ⟨p,rfl⟩ := (mem_patterns _ _ _).mp hu
      refine ⟨?_, (passes_iff a b c _ _ (pattern_subset _ _ _ _ _)).mpr hu⟩
      have old : pattern A B C l.toFinset p ∈ patterns A B C l.toFinset :=
        (mem_patterns _ _ _).mpr ⟨p,rfl⟩
      rw [pattern, filter_insert]
      split
      · exact mem_union_right _ (mem_image_of_mem _ old)
      · exact mem_union_left _ old

/-- Restricting the list of tests never increases the number of labels. -/
theorem enumerate_bound (l : List I) (v s : Finset I) (hv : ∀ j ∈ v, b j = 0)
    (hl : l.toFinset ⊆ v ∪ s) :
    (enumerate a b c l).card ≤ 1 + v.card + s.card + s.card.choose 2 + s.card*v.card := by
  rw [enumerate_eq]
  have h : patterns A B C l.toFinset ⊆
      (patterns A B C (v ∪ s)).image (fun u => l.toFinset ∩ u) := by
    intro u hu
    obtain ⟨p,rfl⟩ := (mem_patterns _ _ _).mp hu
    refine mem_image.mpr ⟨_, (mem_patterns _ _ _).mpr ⟨p,rfl⟩, ?_⟩
    ext j
    simp only [pattern, mem_inter, mem_filter]
    exact ⟨fun z => ⟨z.1,z.2.2⟩, fun z => ⟨z.1,hl z.1,z.2⟩⟩
  refine (card_le_card h).trans (card_image_le.trans (card_le A B C v s ?_))
  intro j hj
  simp [hv j hj]

/-- Number of rational feasibility tests across all insertion stages. -/
def checks : List I → ℕ
  | [] => 0
  | j::l => checks l + (proposals j (enumerate a b c l)).card

theorem checks_bound (l : List I) (v s : Finset I) (hv : ∀ j ∈ v, b j = 0)
    (hl : l.toFinset ⊆ v ∪ s) :
    checks a b c l ≤ l.length * (2 * (1 + v.card + s.card + s.card.choose 2 + s.card*v.card)) := by
  induction l with
  | nil => simp [checks]
  | cons j l ih =>
    rw [List.toFinset_cons] at hl
    have ht := (subset_insert j l.toFinset).trans hl
    rw [checks, List.length_cons, Nat.succ_mul]
    exact Nat.add_le_add (ih ht) ((proposals_bound j _).trans
      (Nat.mul_le_mul_left 2 (enumerate_bound a b c l v s hv ht)))

end Minlp.LineCells
