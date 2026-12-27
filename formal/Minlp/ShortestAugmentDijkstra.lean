module

public import Minlp.ShortestAugment

@[expose] public section

/-!
# Dijkstra's algorithm for assignment-flow augmentation

Choose a residual arc with minimum tentative distance across the cut
from settled to unsettled vertices. Each step settles one new vertex.
-/

noncomputable section
open Finset
open scoped Classical

namespace Minlp.ShortestAugment.Network

variable {V E : Type*} [Fintype E] (N : Network V E)

def frontier (f : Finset E) (A : Finset V) : Finset E :=
  univ.filter fun e => N.tail f e ∈ A ∧ N.head f e ∉ A

def key (f : Finset E) (π D : V → ℚ) (e : E) : ℚ :=
  D (N.tail f e) + N.reduced f π e

def settle (f : Finset E) (π D : V → ℚ) (e : E) (v : V) : ℚ :=
  if v = N.head f e then N.key f π D e else D v

/-- After settling the source, each step takes a cheapest crossing arc. -/
inductive Scan (N : Network V E) (f : Finset E) (π : V → ℚ) :
    ℕ → Finset V → (V → ℚ) → Prop
  | start : N.Scan f π 0 {N.s} 0
  | step {k : ℕ} {A : Finset V} {D : V → ℚ} {e : E} :
    N.Scan f π k A D → e ∈ N.frontier f A →
    (∀ j ∈ N.frontier f A, N.key f π D e ≤ N.key f π D j) →
    N.Scan f π (k+1) (insert (N.head f e) A) (N.settle f π D e)

private def Settled (f : Finset E) (π : V → ℚ) (A : Finset V) (D : V → ℚ) : Prop :=
  N.s ∈ A ∧ ∀ x ∈ A,
    (∃ P, N.Trail f N.s x P ∧ (∀ j ∈ P, N.head f j ∈ A) ∧ D x = ∑ j ∈ P, N.reduced f π j) ∧
    ∀ Q, N.Trail f N.s x Q → D x ≤ ∑ j ∈ Q, N.reduced f π j

variable {N} {f P : Finset E} {A : Finset V} {π D : V → ℚ} {y : V} {n : ℕ}

/-- A route to an unsettled vertex must cross the cut. The tentative
distance at that crossing already bounds the route's full cost from below. -/
private theorem crossing (hp : N.Valid f π) (ha : N.Settled f π A D)
    (path : N.Trail f N.s y P) (outside : y ∉ A) :
    ∃ e ∈ N.frontier f A, N.key f π D e ≤ ∑ j ∈ P, N.reduced f π j := by
  induction path with
  | nil => exact (outside ha.1).elim
  | @snoc e Q t fresh ih =>
    rw [sum_insert fresh, add_comm]
    by_cases he : N.tail f e ∈ A
    · exact ⟨e, by simp [frontier,he,outside], add_le_add_left ((ha.2 _ he).2 _ t) _⟩
    obtain ⟨j,hj,le⟩ := ih he
    exact ⟨j,hj,le.trans (le_add_of_nonneg_right (hp _))⟩

private theorem Scan.correct (hp : N.Valid f π) (h : N.Scan f π n A D) :
    N.Settled f π A D := by
  induction h with
  | start =>
    refine ⟨mem_singleton_self _,fun x hx => ?_⟩
    rw [mem_singleton] at hx
    subst x
    exact ⟨⟨∅,.nil,by simp,by simp⟩,fun Q _ => sum_nonneg (fun j _ => hp j)⟩
  | @step k B d e _ fe best ih =>
    obtain ⟨inside,outside⟩ := (mem_filter.mp fe).2
    refine ⟨mem_insert_of_mem ih.1,fun x hx => ?_⟩
    rcases mem_insert.mp hx with rfl | old
    · obtain ⟨P,t,covered,eq⟩ := (ih.2 _ inside).1
      have fresh : e ∉ P := fun h => outside (covered e h)
      refine ⟨⟨insert e P,t.snoc fresh,?_,?_⟩,?_⟩
      · intro j hj
        rcases mem_insert.mp hj with rfl | mem
        · exact mem_insert_self ..
        exact mem_insert_of_mem (covered _ mem)
      · simp [settle,key,eq,sum_insert fresh,add_comm]
      intro Q q
      obtain ⟨j,hj,le⟩ := crossing hp ih q outside
      simpa [settle] using (best _ hj).trans le
    obtain ⟨⟨P,t,covered,eq⟩,le⟩ := ih.2 _ old
    have ne : x ≠ N.head f e := fun eq => outside (eq ▸ old)
    simp only [settle, ite_eq_right ne]
    exact ⟨⟨P,t,fun j hj => mem_insert_of_mem (covered j hj),eq⟩,le⟩

/-- Once the frontier is empty, every reachable distance is final. -/
theorem Scan.distances (hp : N.Valid f π) (h : N.Scan f π n A D)
    (stop : N.frontier f A = ∅) : N.Distances f π D := by
  have ha := h.correct hp
  intro x hx
  have mem : x ∈ A := by
    by_contra outside
    obtain ⟨P,t⟩ := hx
    obtain ⟨e,he,_⟩ := crossing hp ha t outside
    simp [stop] at he
  obtain ⟨⟨P,t,_,eq⟩,le⟩ := ha.2 _ mem
  exact ⟨⟨P,t,eq⟩,le⟩

theorem Scan.size (h : N.Scan f π n A D) : A.card = n + 1 := by
  induction h with
  | start => simp
  | step _ fe _ ih => rw [card_insert_of_notMem (mem_filter.mp fe).2.2, ih]

variable [Fintype V]

/-- Every search can finish in at most |V| − 1 steps after the source. -/
theorem Scan.finish (h : N.Scan f π n A D) :
    ∃ m B d, n ≤ m ∧ m < Fintype.card V ∧ N.Scan f π m B d ∧
      N.frontier f B = ∅ ∧ ∀ x ∈ A, x ∈ B ∧ d x = D x := by
  suffices ∀ k, Fintype.card V ≤ n + k →
      ∃ m B d, n ≤ m ∧ m < Fintype.card V ∧ N.Scan f π m B d ∧
        N.frontier f B = ∅ ∧ ∀ x ∈ A, x ∈ B ∧ d x = D x from
    this (Fintype.card V) (by omega)
  intro k
  induction k generalizing n A D with
  | zero =>
    intro le
    have bound := card_le_univ A
    rw [h.size] at bound
    omega
  | succ k ih =>
    intro le
    rcases (N.frontier f A).eq_empty_or_nonempty with stop | more
    · have bound := card_le_univ A
      rw [h.size] at bound
      exact ⟨n,A,D,le_rfl,bound,h,stop,fun _ hx => ⟨hx,rfl⟩⟩
    obtain ⟨e,fe,best⟩ := (N.frontier f A).exists_min_image (N.key f π D) more
    obtain ⟨m,B,d,lt,sm,done,stop,old⟩ := ih (h.step fe best) (by omega)
    refine ⟨m,B,d,by omega,sm,done,stop,fun x hx => ?_⟩
    have ne : x ≠ N.head f e := fun eq => (mem_filter.mp fe).2.2 (eq ▸ hx)
    simpa [settle,ne] using old x (mem_insert_of_mem hx)

/-- A completed search supplies the path for the next push and the
distances for the potential update. -/
theorem Scan.augment (hp : N.Valid f π) (h : N.Scan f π n A D)
    (stop : N.frontier f A = ∅) (ht : N.Reach f N.t) :
    ∃ P, N.Shortest f P ∧ D N.t = ∑ j ∈ P, N.reduced f π j ∧
      N.Valid (push f P) (π + N.increment f D) := by
  have dist := h.distances hp stop
  obtain ⟨⟨P,t,eq⟩,bound⟩ := dist N.t ht
  have shortest : N.Shortest f P := by
    refine ⟨t, fun Q q => ?_⟩
    have le := bound Q q
    rw [eq,t.reduced_sum,q.reduced_sum] at le
    exact le_of_add_le_add_right le
  exact ⟨P,shortest,eq,dijkstra hp dist shortest⟩

end Minlp.ShortestAugment.Network
