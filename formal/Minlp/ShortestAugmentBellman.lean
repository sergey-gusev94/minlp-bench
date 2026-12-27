module

public import Minlp.ShortestAugment

@[expose] public section

/-!
# Bellman–Ford with signed residual costs

The assignment-flow appendix uses a search from the source for each
augmentation and a final pass from a zero-cost super-source for prices.
The same recurrence implements both by initializing one or all vertices.
-/

noncomputable section
open Finset
open scoped Classical

namespace Minlp.ShortestAugment.Network

variable {V E : Type*} [Fintype E] (N : Network V E)

def minimum (C : Finset ℚ) : Finset ℚ :=
  if h : C.Nonempty then {C.min' h} else ∅

private theorem candidate {C : Finset ℚ} {a : ℚ} (ha : a ∈ minimum C) : a ∈ C := by
  unfold minimum at ha
  split at ha
  next h =>
    rw [mem_singleton] at ha
    exact ha.symm ▸ C.min'_mem h
  simp at ha

/-- Each label is an empty set at infinity or a singleton at finite
distance. Each step scans the incoming residual arcs. -/
def labels (N : Network V E) (f : Finset E) (S : Finset V) : ℕ → V → Finset ℚ
  | 0, y => if y ∈ S then {0} else ∅
  | n+1, y =>
    let D := N.labels f S n
    minimum (D y ∪ (univ.filter fun e => N.head f e = y).biUnion fun e =>
      (D (N.tail f e)).image (fun a => a + N.price f e))

variable {N} {f P : Finset E} {n : ℕ} {π : V → ℚ} {x y : V} {a : ℚ} {S : Finset V}

private theorem singleton (ha : a ∈ N.labels f S n y) :
    N.labels f S n y = {a} := by
  cases n with
  | zero =>
    by_cases h : y ∈ S <;> simp [labels,h] at ha ⊢
    exact ha.symm
  | succ =>
    rw [labels] at ha ⊢
    unfold minimum at ha ⊢
    split at ha
    next h => simp [h,mem_singleton.mp ha]
    simp at ha

/-- Every finite label can be attained or improved by a residual trail.
A detour through a repeated arc can be dropped using the potential. -/
theorem witness (hp : N.Valid f π) (ha : a ∈ N.labels f S n y) :
    ∃ x ∈ S, ∃ P, N.Trail f x y P ∧ ∑ e ∈ P, N.price f e ≤ a := by
  induction n generalizing a y with
  | zero =>
    by_cases h : y ∈ S <;> simp [labels,h] at ha
    exact ⟨y,h,∅,.nil,by simp [ha]⟩
  | succ k ih =>
    rw [labels] at ha
    rcases mem_union.mp (candidate ha) with old | new
    · exact ih old
    obtain ⟨e, he, h⟩ := mem_biUnion.mp new
    obtain ⟨b, hb, rfl⟩ := mem_image.mp h
    obtain ⟨x,hx,P,t,le⟩ := ih hb
    obtain ⟨Q,q,l⟩ := t.append_bound hp
    rw [← (mem_filter.mp he).2]
    exact ⟨x,hx,Q,q,l.trans (add_le_add_left le _)⟩

private theorem improved {C : Finset ℚ} {b : ℚ} (ha : a ∈ C) (hle : a ≤ b) :
    ∃ c ∈ minimum C, c ≤ b := by
  have h : C.Nonempty := ⟨a,ha⟩
  exact ⟨_,by simp [minimum,h],(C.min'_le a ha).trans hle⟩

private theorem bound (t : N.Trail f x y P) (hx : x ∈ S) (count : P.card ≤ n) :
    ∃ a ∈ N.labels f S n y, a ≤ ∑ e ∈ P, N.price f e := by
  induction n generalizing y P with
  | zero =>
    cases t with
    | nil => simp [labels,hx]
    | snoc _ fresh => simp [fresh] at count
  | succ k ih =>
    rw [labels]
    cases t with
    | nil =>
      obtain ⟨a,ha,le⟩ := ih (y := x) (P := ∅) .nil (by simp)
      exact improved (mem_union.mpr (Or.inl ha)) le
    | @snoc e Q q fresh =>
      rw [card_insert_of_notMem fresh] at count
      obtain ⟨a,ha,le⟩ := ih q (by omega)
      apply improved (a := a + N.price f e)
      · exact mem_union.mpr (Or.inr <| mem_biUnion.mpr
          ⟨e, by simp, mem_image.mpr ⟨a,ha,rfl⟩⟩)
      rw [sum_insert fresh, add_comm (N.price f e)]
      exact add_le_add_left le _

variable [Fintype V]

/-- Bellman–Ford labels after a full set of rounds. -/
def final (N : Network V E) (f : Finset E) (S : Finset V) : V → Finset ℚ :=
  N.labels f S (Fintype.card V - 1)

private theorem global (hp : N.Valid f π) (hx : x ∈ S) (t : N.Trail f x y P) :
    ∃ a ∈ N.final f S y, a ≤ ∑ e ∈ P, N.price f e := by
  obtain ⟨Q,sub,q,sz⟩ := t.simplify
  have le := card_le_univ (insert x (Q.image (N.head f)))
  obtain ⟨a,ha,l⟩ := bound (n := Fintype.card V - 1) q hx (by omega)
  exact ⟨a,ha,l.trans (t.shorter hp sub q)⟩

/-- With just the source initialized, the terminal label equals the
price of a shortest augmenting path. -/
theorem bellman_path (hp : N.Valid f π) (ht : N.Reach f N.t) :
    ∃ P, N.Shortest f P ∧ N.final f {N.s} N.t = {∑ e ∈ P, N.price f e} := by
  obtain ⟨P,shortest,_⟩ := shortest_simple hp ht
  obtain ⟨a,ha,le⟩ := global hp (mem_singleton_self _) shortest.1
  obtain ⟨x,hx,Q,q,l⟩ := witness hp ha
  rw [mem_singleton] at hx
  subst x
  exact ⟨P,shortest,(singleton ha).trans (by rw [le_antisymm le ((shortest.2 _ q).trans l)])⟩

/-- With a zero label at every vertex, the resulting labels certify
all residual arcs, including those unreachable from the source. -/
theorem bellman (hp : N.Valid f π) :
    ∃ d : V → ℚ, (∀ v, N.final f univ v = {d v}) ∧ N.Valid f d := by
  have all (v : V) : ∃ b, b ∈ N.final f univ v := by
    obtain ⟨b,hb,_⟩ := global hp (mem_univ v) .nil
    exact ⟨b,hb⟩
  choose d hd using all
  refine ⟨d,fun v => singleton (hd v),?_⟩
  intro e
  obtain ⟨x,hx,P,t,le⟩ := witness hp (hd (N.tail f e))
  obtain ⟨Q,q,l⟩ := t.append_bound hp
  obtain ⟨a,ha,bd⟩ := global hp hx q
  have eq : a = d (N.head f e) := by
    rw [final,singleton (hd _)] at ha
    exact mem_singleton.mp ha
  have h := bd.trans (l.trans (add_le_add_left le _))
  rw [eq] at h
  by_cases he : e ∈ f <;> simp [price, reduced, tail, head, he] at h ⊢ <;> linarith

end Minlp.ShortestAugment.Network
