module

public import Mathlib.Combinatorics.Enumerative.DoubleCounting
public import Mathlib.Data.Finset.Lattice.Lemmas
public import Mathlib.Data.Fintype.Basic

@[expose] public section

/-!
# Frontier width of Boolean interactions in thin levels

The level-width proposition in `report/topics/boolean-exact/method.tex`.
An interaction graph is represented by its adjacency relation. The upper bound
needs only a bound on degrees into the preceding level. The proof gives an
alternative to ordering path and cycle components, using double counting.
-/

namespace Minlp.BooleanWidth

open Finset
open scoped Classical

variable {V : Type*} (edge : V → V → Prop)

/-- Vertices in the preceding level that still need to be remembered. -/
private noncomputable def live (old todo : Finset V) : Finset V :=
  old.filter fun x => ∃ y ∈ todo, edge x y

private theorem mem_live {old todo : Finset V} {x : V} :
    x ∈ live edge old todo ↔ x ∈ old ∧ ∃ y ∈ todo, edge x y :=
  mem_filter

variable [DecidableEq V]

/-- Place the last remaining neighbor of an old vertex whenever possible.
Otherwise each live vertex needs at least two edges, so there are at most
as many live vertices as remaining ones and any choice fits the bound. -/
private theorem step (old todo : Finset V) (hne : todo.Nonempty)
    (deg : ∀ y ∈ todo, (old.bipartiteBelow edge y).card ≤ 2) :
    ∃ y ∈ todo, (live edge old (todo.erase y)).card + 1 ≤
      max (live edge old todo).card (todo.card + 1) := by
  have mono (y : V) : live edge old (todo.erase y) ⊆ live edge old todo := by
    intro x hx
    obtain ⟨h, z, hz, e⟩ := (mem_live edge).mp hx
    exact (mem_live edge).mpr ⟨h, z, (mem_erase.mp hz).2, e⟩
  by_cases light : ∃ x ∈ live edge old todo, (todo.bipartiteAbove edge x).card ≤ 1
  · obtain ⟨x, hx, h⟩ := light
    obtain ⟨_, y, hy, hxy⟩ := (mem_live edge).mp hx
    refine ⟨y, hy, le_trans (card_lt_card ⟨mono y, ?_⟩) (le_max_left ..)⟩
    intro rev
    obtain ⟨_, z, hz, hxz⟩ := (mem_live edge).mp (rev hx)
    exact (mem_erase.mp hz).1 (card_le_one_iff.mp h
      ((mem_bipartiteAbove edge).mpr ⟨(mem_erase.mp hz).2, hxz⟩)
      ((mem_bipartiteAbove edge).mpr ⟨hy, hxy⟩))
  · have two (x) (hx : x ∈ live edge old todo) : 2 ≤ (todo.bipartiteAbove edge x).card := by
      exact Nat.lt_of_not_ge (fun h => light ⟨x, hx, h⟩)
    have atMost (y) (hy : y ∈ todo) :
        ((live edge old todo).bipartiteBelow edge y).card ≤ 2 := by
      refine (card_le_card ?_).trans (deg y hy)
      intro x hx
      obtain ⟨hx', e⟩ := (mem_bipartiteBelow edge).mp hx
      exact (mem_bipartiteBelow edge).mpr ⟨((mem_live edge).mp hx').1, e⟩
    have count := card_mul_le_card_mul edge two atMost
    obtain ⟨y, hy⟩ := hne
    have := card_le_card (mono y)
    exact ⟨y, hy, by omega⟩

/-- Within a level the frontier is bounded by the live old vertices plus
the entire placed part of the new level. The list satisfies this estimate
at every split, including the two endpoints. -/
private theorem orderLevel (old todo : Finset V)
    (deg : ∀ y ∈ todo, (old.bipartiteBelow edge y).card ≤ 2) :
    ∃ l : List V, l.Nodup ∧ l.toFinset = todo ∧
      ∀ p q : List V, l = p ++ q →
        (live edge old q.toFinset).card + p.length ≤
          max (live edge old todo).card (todo.card + 1) := by
  induction todo using Finset.eraseInduction with
  | _ todo ih =>
    rcases todo.eq_empty_or_nonempty with h | h
    · subst todo
      refine ⟨[], by simp, by simp, ?_⟩
      intro p q he
      obtain ⟨rfl, rfl⟩ := List.append_eq_nil_iff.mp he.symm
      simp
    obtain ⟨y, hy, cut⟩ := step edge old todo h deg
    obtain ⟨l, hnd, hset, bound⟩ := ih y hy fun z hz => deg z (mem_erase.mp hz).2
    refine ⟨y :: l, List.nodup_cons.mpr ⟨?_, hnd⟩, ?_, ?_⟩
    · rw [← List.mem_toFinset, hset]
      exact notMem_erase _ _
    · rw [List.toFinset_cons, hset, insert_erase hy]
    intro p q he
    cases p with
    | nil =>
      simp only [List.nil_append] at he
      subst q
      rw [List.toFinset_cons, hset, insert_erase hy]
      simp
    | cons z p =>
      obtain ⟨rfl, hq⟩ := List.cons.inj he
      have := bound p q hq
      have := card_erase_add_one hy
      rw [List.length_cons]
      omega

variable [Fintype V] (level : V → ℕ)

/-- The level indices start at zero. Empty levels are allowed. -/
def layer (i : ℕ) : Finset V := univ.filter fun x => level x = i

private def preceding (i : ℕ) : Finset V := univ.filter fun x => level x + 1 = i

/-- The actual placed vertices with a neighbor outside the placed set. -/
noncomputable def frontier (placed : Finset V) : Finset V :=
  placed.filter fun x => ∃ y ∉ placed, edge x y

/-- A level order lists every level exactly once in increasing level index.
Each vertex belongs to its unique level, so concatenation enumerates all vertices. -/
def LevelOrder (order : ℕ → List V) : Prop :=
  ∀ i, (order i).Nodup ∧ (order i).toFinset = layer level i

/-- Every cut in the concatenation occurs after earlier levels and a prefix
of the current level. The empty and full prefixes are both included. -/
def WidthAtMost (order : ℕ → List V) (k : ℕ) : Prop :=
  ∀ i (p q : List V), order i = p ++ q →
    (frontier edge ((univ.filter fun x => level x < i) ∪ p.toFinset)).card ≤ k

private theorem frontier_subset
    (adj : ∀ x y, edge x y → level y ≤ level x + 1)
    (i : ℕ) (p q : List V) (hs : (p ++ q).toFinset = layer level i) :
    frontier edge ((univ.filter fun x => level x < i) ∪ p.toFinset) ⊆
      live edge (preceding level i) q.toFinset ∪ p.toFinset := by
  intro x hx
  obtain ⟨h, y, hy, e⟩ := mem_filter.mp hx
  rcases mem_union.mp h with hx' | hx'
  · have hxi := (mem_filter.mp hx').2
    have hyi : i ≤ level y := Nat.le_of_not_gt fun hlt =>
      hy (mem_union.mpr (.inl (mem_filter.mpr ⟨mem_univ _, hlt⟩)))
    have hxy := adj x y e
    have hym : y ∈ layer level i := mem_filter.mpr ⟨mem_univ _, by omega⟩
    rw [← hs, List.toFinset_append] at hym
    have hyq := (mem_union.mp hym).resolve_left fun hmem => hy (mem_union.mpr (.inr hmem))
    exact mem_union.mpr (.inl ((mem_live edge).mpr
      ⟨mem_filter.mpr ⟨mem_univ _, by omega⟩, y, hyq, e⟩))
  · exact mem_union.mpr (.inr hx')

/-- The width is at most the largest level size plus one. This holds even
if a vertex has more than two neighbors in the following level. -/
theorem upper (k : ℕ)
    (size : ∀ i, (layer level i).card ≤ k)
    (adj : ∀ x y, edge x y → level y ≤ level x + 1)
    (thin : ∀ i y, y ∈ layer level (i + 1) → ((layer level i).bipartiteBelow edge y).card ≤ 2) :
    ∃ order, LevelOrder level order ∧ WidthAtMost edge level order (k + 1) := by
  have deg (i : ℕ) (y : V) (hy : y ∈ layer level i) :
      ((preceding level i).bipartiteBelow edge y).card ≤ 2 := by
    cases i with
    | zero => simp [preceding, bipartiteBelow]
    | succ j =>
      have heq : preceding level (j+1) = layer level j := by
        ext x
        simp [layer, preceding]
      rw [heq]
      exact thin j y hy
  choose order nodup covers prefixBound using fun i =>
    orderLevel edge (preceding level i) (layer level i) (deg i)
  refine ⟨order, fun i => ⟨nodup i, covers i⟩, ?_⟩
  intro i p q eq
  have hs := covers i
  rw [eq] at hs
  have hprev : (live edge (preceding level i) (layer level i)).card ≤ k := by
    refine (card_le_card ?_).trans (size (i-1))
    intro x hx
    have := (mem_filter.mp ((mem_live edge).mp hx).1).2
    exact mem_filter.mpr ⟨mem_univ _, by omega⟩
  apply (card_le_card (frontier_subset edge level adj i p q hs)).trans
  apply (card_union_le _ _).trans
  exact (Nat.add_le_add_left p.toFinset_card_le _).trans
    ((prefixBound i p q eq).trans (max_le (Nat.le_succ_of_le hprev) (Nat.succ_le_succ (size i))))

/-- When a vertex of the second level is placed, two neighbors in the
second level keep each first-level vertex live. A neighbor in the third
level keeps the newly placed vertex live as well. -/
theorem lower
    (hne : (layer level 1).Nonempty)
    (two : ∀ x ∈ layer level 0, 2 ≤ ((layer level 1).bipartiteAbove edge x).card)
    (next : ∀ y ∈ layer level 1, ∃ z ∈ layer level 2, edge y z)
    {order : ℕ → List V} (ho : LevelOrder level order)
    {w : ℕ} (hw : WidthAtMost edge level order w) :
    (layer level 0).card + 1 ≤ w := by
  have h := (ho 1).2
  cases he : order 1 with
  | nil =>
    rw [he, List.toFinset_nil] at h
    exact (hne.ne_empty h.symm).elim
  | cons y q =>
    have hy : y ∈ layer level 1 := by rw [← h, he]; simp
    have hy1 := (mem_filter.mp hy).2
    have hcut := hw 1 [y] q he
    have hset : ((univ.filter fun x => level x < 1) ∪ [y].toFinset) =
        insert y (layer level 0) := by
      ext x
      simp [layer, Nat.lt_one_iff]
    rw [hset] at hcut
    have hy0 : y ∉ layer level 0 := by simp [layer, hy1]
    rw [← card_insert_of_notMem hy0]
    refine (card_le_card ?_).trans hcut
    intro x hx
    refine mem_filter.mpr ⟨hx, ?_⟩
    rcases mem_insert.mp hx with rfl | hx0
    · obtain ⟨z, hz, e⟩ := next _ hy
      have hz2 := (mem_filter.mp hz).2
      have hzx : z ≠ x := fun eq => by subst z; omega
      exact ⟨z, by simp [layer, hz2, hzx], e⟩
    · have smaller : ({y} : Finset V).card < ((layer level 1).bipartiteAbove edge x).card := by
        rw [card_singleton]
        exact two x hx0
      obtain ⟨z, hz, hzy⟩ := exists_mem_notMem_of_card_lt_card smaller
      obtain ⟨hzm, e⟩ := (mem_bipartiteAbove edge).mp hz
      have hz1 := (mem_filter.mp hzm).2
      exact ⟨z, by simp [layer, hz1, show z ≠ y by simpa using hzy], e⟩

/-- Sharpness among level orders. Regular degree-two transitions between
at least three nonempty equally sized levels imply these hypotheses.
Only the first three levels are needed for the lower bound. -/
theorem sharp (k : ℕ)
    (size : ∀ i, (layer level i).card ≤ k)
    (adj : ∀ x y, edge x y → level y ≤ level x + 1)
    (thin : ∀ i y, y ∈ layer level (i + 1) → ((layer level i).bipartiteBelow edge y).card ≤ 2)
    (full : (layer level 0).card = k)
    (hne : (layer level 1).Nonempty)
    (two : ∀ x ∈ layer level 0, 2 ≤ ((layer level 1).bipartiteAbove edge x).card)
    (next : ∀ y ∈ layer level 1, ∃ z ∈ layer level 2, edge y z) :
    IsLeast {w : ℕ | ∃ order, LevelOrder level order ∧ WidthAtMost edge level order w} (k+1) := by
  refine ⟨upper edge level k size adj thin, ?_⟩
  rintro w ⟨order, ho, hw⟩
  rw [← full]
  exact lower edge level hne two next ho hw

end Minlp.BooleanWidth
