module

public import Minlp.ProvenOneHotRLT

@[expose] public section

/-!
# Work of set-row RLT separation

The hash model charges one operation to read or update a dictionary entry,
test membership or insert into a set. A set can be traversed in any order,
once per member. The construction builds both incidence indices and stores
both orientations of each unordered product. It detects an incompatible
product by scanning one endpoint's rows before emitting any candidates.
In the later separation scan we count calls to the incompatibility test,
without assigning constant time to the internals of that test.
-/

noncomputable section
namespace Minlp.OneHotRLT.Work
open Finset
open scoped Classical

variable {V R : Type*}

structure Index (V R : Type*) where
  rows : V → Finset R
  members : R → Finset V
  ops : ℕ

/-- One read, set insertion and write in each direction. -/
def index : List (V × R) → Index V R
  | [] => ⟨fun _ => ∅, fun _ => ∅, 0⟩
  | (k,r) :: rest =>
    let m := index rest
    ⟨Function.update m.rows k (insert r (m.rows k)),
     Function.update m.members r (insert k (m.members r)), m.ops + 6⟩

theorem index_spec (l : List (V × R)) :
    (∀ k r, r ∈ (index l).rows k ↔ (k,r) ∈ l) ∧
    (∀ k r, k ∈ (index l).members r ↔ (k,r) ∈ l) ∧ (index l).ops = 6 * l.length := by
  induction l with
  | nil => simp [index]
  | cons e l ih =>
    obtain ⟨i,s⟩ := e
    refine ⟨?_, ?_, ?_⟩
    · intro k r
      by_cases h : k = i <;> simp [index, h, ih.1]
    · intro k r
      by_cases h : r = s <;> simp [index, h, ih.2.1]
    · simp [index, ih.2.2, Nat.mul_add]

/-- Test the other endpoint against each row of the first endpoint.
An overlap stops the scan immediately. -/
def apart (S : Finset R) : List R → Bool × ℕ
  | [] => (true, 0)
  | r :: l =>
    if r ∈ S then (false, 1) else
      let result := apart S l
      (result.1, result.2 + 1)

theorem apart_spec (S : Finset R) (l : List R) :
    ((apart S l).1 = true ↔ Disjoint l.toFinset S) ∧ (apart S l).2 ≤ l.length := by
  induction l with
  | nil => simp [apart]
  | cons r l ih =>
    by_cases h : r ∈ S
    · simp [apart, h]
    · simp [apart, h, ih.1, ih.2]

/-- A hash insertion for every proposal also removes duplicates. -/
def offer (j : V) (seed : Finset (R × V)) : List R → Finset (R × V) × ℕ
  | [] => (seed, 0)
  | r :: l =>
    let result := offer j seed l
    (insert (r,j) result.1, result.2 + 1)

theorem offer_spec (j : V) (seed : Finset (R × V)) (l : List R) :
    (offer j seed l).1 = (l.toFinset.image fun r => (r,j)) ∪ seed ∧
      (offer j seed l).2 = l.length := by
  induction l with
  | nil => simp [offer]
  | cons r l ih => simp [offer, ih.1, ih.2]

structure Products (V R : Type*) where
  represented : Finset (V × V)
  keys : Finset (R × V)
  ops : ℕ

variable (rows : V → Finset R)

/-- Each product takes two insertions and two incidence lookups before
the overlap test. An incompatible product still has a column but cannot
witness a nonempty retained set for any candidate. -/
def build : List (V × V) → Products V R
  | [] => ⟨∅, ∅, 0⟩
  | (k,j) :: l =>
    let old := build l
    let pairs := insert (k,j) (insert (j,k) old.represented)
    let left := rows k
    let right := rows j
    let test := apart right left.toList
    let cost := old.ops + 4 + test.2
    if test.1 then
      let first := offer j old.keys left.toList
      let second := offer k first.1 right.toList
      ⟨pairs, second.1, cost + first.2 + second.2⟩
    else ⟨pairs, old.keys, cost⟩

def active (p : Finset (V × V)) :=
  p.filter fun e => Disjoint (rows e.1) (rows e.2)

def degreeSum (e : V × V) := (rows e.1).card + (rows e.2).card

private theorem build_list (l : List (V × V)) :
    (∀ i j, (i,j) ∈ (build rows l).represented ↔ (i,j) ∈ l ∨ (j,i) ∈ l) ∧
    (build rows l).keys = candidates rows (active rows l.toFinset) ∧
    (build rows l).ops ≤ 4 * l.length + 2 * (l.map (degreeSum rows)).sum := by
  induction l with
  | nil => simp [build, active, candidates]
  | cons e l ih =>
    obtain ⟨k,j⟩ := e
    have test := apart_spec (rows j) (rows k).toList
    simp only [toList_toFinset, length_toList] at test
    have cost := ih.2.2
    refine ⟨?_, ?_, ?_⟩
    · intro i h
      rw [build]
      split <;> simp only [mem_insert, Prod.mk.injEq, ih.1, List.mem_cons] <;> tauto
    · rw [build]
      split
      next ok =>
        have dj := test.1.mp ok
        simp only [(offer_spec _ _ _).1, toList_toFinset, ih.2.1,
          List.toFinset_cons, active, filter_insert, ite_eq_left dj, candidates, biUnion_insert,
          sdiff_eq_self_of_disjoint dj, sdiff_eq_self_of_disjoint dj.symm]
        ac_rfl
      next fail =>
        have dj := mt test.1.mpr fail
        simp only [ih.2.1, List.toFinset_cons, active, filter_insert, ite_eq_right dj]
    · rw [build]
      have bound := test.2
      split <;> simp only [(offer_spec _ _ _).2, length_toList,
        List.length_cons, List.map_cons, List.sum_cons, degreeSum] <;> omega

/-- The two endpoint scans implement precisely the finite candidate union.
The degree sum includes the endpoints of rejected products as well. -/
theorem build_spec (p : Finset (V × V)) :
    (∀ i j, (i,j) ∈ (build rows p.toList).represented ↔ (i,j) ∈ p ∨ (j,i) ∈ p) ∧
    (build rows p.toList).keys = candidates rows (active rows p) ∧
    (build rows p.toList).ops ≤ 4 * p.card + 2 * ∑ e ∈ p, degreeSum rows e := by
  simpa only [mem_toList, toList_toFinset, length_toList, sum_map_toList]
    using build_list rows p.toList

/-- Every key has a represented compatible member, and conversely. -/
theorem key_iff (p : Finset (V × V)) (r : R) (j : V) :
    (r,j) ∈ (build rows p.toList).keys ↔
      r ∉ rows j ∧
        ∃ i, r ∈ rows i ∧ Disjoint (rows i) (rows j) ∧
          (i,j) ∈ (build rows p.toList).represented := by
  obtain ⟨repr, keys, _⟩ := build_spec rows p
  simp only [keys, mem_candidates, active, mem_filter, repr]
  simp_rw [show ∀ i, Disjoint (rows j) (rows i) ↔ Disjoint (rows i) (rows j)
    from fun _ => disjoint_comm]
  aesop

/-- Number of dictionary operations in both phases, in the supplied orders. -/
def hashOps (inc : Finset (V × R)) (p : Finset (V × V)) :=
  let m := index inc.toList
  m.ops + (build m.rows p.toList).ops

theorem hash_bound (inc : Finset (V × R)) (p : Finset (V × V)) :
    hashOps inc p ≤ 6 * inc.card + 4 * p.card +
      2 * ∑ e ∈ p, degreeSum (index inc.toList).rows e := by
  dsimp only [hashOps]
  have h := (build_spec (index inc.toList).rows p).2.2
  rw [(index_spec _).2.2, length_toList]
  omega

/-- A uniform expected probe bound per dictionary operation suffices.
The operations need not have independent probe costs. -/
theorem expected_hash {Ω : Type*} [Fintype Ω] (inc : Finset (V × R)) (p : Finset (V × V))
    (prob : Ω → ℝ) (cost : Ω → ℕ → ℝ) {C : ℝ} (hc : 0 ≤ C)
    (unit : ∀ j < hashOps inc p, ∑ w, prob w * cost w j ≤ C) :
    ∑ w, prob w * (∑ j ∈ range (hashOps inc p), cost w j) ≤
      (↑(6 * inc.card + 4 * p.card + 2 * ∑ e ∈ p, degreeSum (index inc.toList).rows e : ℕ) : ℝ) * C := by
  simp_rw [mul_sum (s := range (hashOps inc p))]
  rw [sum_comm]
  refine (sum_le_sum fun j hj => unit j (mem_range.mp hj)).trans ?_
  rw [sum_const, card_range, nsmul_eq_mul]
  exact mul_le_mul_of_nonneg_right (Nat.cast_le.mpr (hash_bound inc p)) hc

/-! ## Classification and both violations in one scan -/

structure Scan where
  upper : ℝ
  lower : ℝ
  upperTerms : ℕ
  lowerTerms : ℕ
  queries : ℕ

variable (represented : Finset (V × V)) (x : V → ℝ) (y : V → V → ℝ)

/-- An incompatible choice contributes only to the lower violation.
For every compatible choice we query the product index once. -/
def scan (j : V) : List V → Scan
  | [] => ⟨-x j, x j - 1, 1, 1, 0⟩
  | i :: l =>
    let a := scan j l
    if Disjoint (rows i) (rows j) then
      if (i,j) ∈ represented then
        ⟨a.upper + y i j, a.lower + (x i - y i j),
          a.upperTerms + 1, a.lowerTerms + 2, a.queries + 2⟩
      else { a with queries := a.queries + 2 }
    else ⟨a.upper, a.lower + x i, a.upperTerms, a.lowerTerms + 1, a.queries + 1⟩

/-- The targeted rows, before duplicate coefficients are merged. -/
def scores (j : V) (G : Finset V) : Scan :=
  let K := G.filter fun i => Disjoint (rows i) (rows j) ∧ (i,j) ∈ represented
  let Z := G.filter fun i => ¬ Disjoint (rows i) (rows j)
  ⟨(∑ i ∈ K, y i j) - x j, x j + (∑ i ∈ Z, x i) - 1 + ∑ i ∈ K, (x i - y i j),
    K.card + 1, 2 * K.card + Z.card + 1,
    G.card + (G.filter fun i => Disjoint (rows i) (rows j)).card⟩

theorem scan_spec (j : V) (l : List V) (nd : l.Nodup) :
    scan rows represented x y j l = scores rows represented x y j l.toFinset := by
  induction l with
  | nil => simp [scan, scores]
  | cons i l ih =>
    obtain ⟨fresh,nd⟩ := List.nodup_cons.mp nd
    rw [scan, ih nd]
    by_cases good : Disjoint (rows i) (rows j)
    · by_cases known : (i,j) ∈ represented
      · simp [scores, good, known, filter_insert, fresh]
        ring_nf
        simp
      · simp [scores, good, known, filter_insert, fresh]
        ring
    · simp [scores, good, filter_insert, fresh]
      ring_nf
      simp

/-- The two rows contain at most two terms per member plus the
multiplier. Even a missing product takes at most two queries. -/
theorem row_work (j : V) (G : Finset V) :
    let a := scan rows represented x y j G.toList
    a.upperTerms ≤ 2 * G.card + 1 ∧ a.lowerTerms ≤ 2 * G.card + 1 ∧
    a.queries ≤ 2 * G.card := by
  let K := G.filter fun i => Disjoint (rows i) (rows j) ∧ (i,j) ∈ represented
  let Z := G.filter fun i => ¬ Disjoint (rows i) (rows j)
  have dis : Disjoint K Z := by
    rw [disjoint_left]
    exact fun _ hk hz => (mem_filter.mp hz).2 (mem_filter.mp hk).2.1
  have hkz : K.card + Z.card ≤ G.card := by
    rw [← card_union_of_disjoint dis]
    exact card_le_card (union_subset (filter_subset _ _) (filter_subset _ _))
  have sub := card_filter_le G (fun i => Disjoint (rows i) (rows j))
  simp only [scan_spec rows represented x y j G.toList G.nodup_toList, toList_toFinset, scores]
  change K.card + 1 ≤ _ ∧ 2 * K.card + Z.card + 1 ≤ _ ∧ _
  omega

/-- Separating each distinct key once. Only the product list and the
incidences are used to select row and multiplier pairs. -/
def separate (inc : Finset (V × R)) (p : Finset (V × V)) :=
  let m := index inc.toList
  let b := build m.rows p.toList
  b.keys.toList.map fun e =>
    (e, scan m.rows b.represented x y e.2 (m.members e.1).toList)

theorem separation_work (inc : Finset (V × R)) (p : Finset (V × V)) :
    let m := index inc.toList
    let b := build m.rows p.toList
    (separate x y inc p).map Prod.fst = b.keys.toList ∧
    (∀ z ∈ separate x y inc p, z.2 =
      scores m.rows b.represented x y z.1.2 (m.members z.1.1)) ∧
    ((separate x y inc p).map fun z => z.2.queries).sum ≤
      2 * ∑ e ∈ b.keys, (m.members e.1).card := by
  intro m b
  refine ⟨by simp [separate, Function.comp_def, b, m], ?_, ?_⟩
  · intro z hz
    obtain ⟨e,_,rfl⟩ := List.mem_map.mp hz
    exact (scan_spec _ _ _ _ _ _ (nodup_toList _)).trans (by rw [toList_toFinset])
  · dsimp only [separate]
    rw [List.map_map, sum_map_toList, mul_sum]
    exact sum_le_sum fun e _ => (row_work m.rows b.represented x y e.2 (m.members e.1)).2.2

end Minlp.OneHotRLT.Work
