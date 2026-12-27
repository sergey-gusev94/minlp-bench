module

public import Minlp.ProvenFiniteEnergyCover

@[expose] public section

/-!
# A sparse queue for the binary flow elimination order

Each row stores the count and the sum of the indices of its remaining
tree columns. At count one the sum identifies the unique column. Removing
a column changes just its incident rows. Two leaves can share that column,
so a queued row is checked again when popped.
-/

noncomputable section
namespace Minlp.EnergyCover.Chords.LeafQueue

open Finset
open scoped Classical

variable {V E : Type*} [Fintype E] {A : V → E → ℝ} {T : Finset E}
  {b : V → ℕ × ℕ} {q : List V} {v : V} {e : E}

/-- Edge labels are the consecutive integers starting at zero. -/
def label (e : E) := (Fintype.equivFin E e).val

def inspect (s : ℕ × ℕ) : Option E :=
  if s.1 = 1 then
    if h : s.2 < Fintype.card E then some ((Fintype.equivFin E).symm ⟨s.2,h⟩)
    else none
  else none

/-- The full sets of active columns are used only in the invariant. -/
def active (A : V → E → ℝ) (T : Finset E) (v : V) := T.filter fun i => A v i ≠ 0

def Accurate (A : V → E → ℝ) (T : Finset E) (b : V → ℕ × ℕ) : Prop :=
  ∀ v, b v = ((active A T v).card, ∑ i ∈ active A T v, label i)

def Ready (b : V → ℕ × ℕ) (q : List V) : Prop :=
  ∀ v, (b v).1 = 1 → v ∈ q

omit [Fintype E] in
private theorem single_iff : active A T v = {e} ↔ Leaf A T e v := by
  constructor
  · intro h
    have he : e ∈ active A T v := h.symm ▸ mem_singleton_self e
    refine ⟨(mem_filter.mp he).1,(mem_filter.mp he).2,?_⟩
    intro i hi ne
    by_contra nz
    have m : i ∈ active A T v := mem_filter.mpr ⟨hi,nz⟩
    exact ne (mem_singleton.mp (h ▸ m))
  · intro h
    ext i
    by_cases hi : i = e
    · subst i
      simp [active,h.1,h.2.1]
    · simp [active,hi]
      exact fun hT => h.2.2 _ hT hi

private theorem Accurate.singleton (acc : Accurate A T b) (h : active A T v = {e}) :
    inspect (b v) = some e := by
  rw [acc v,h,card_singleton,sum_singleton]
  simp [inspect,label]

theorem Accurate.inspect_iff (acc : Accurate A T b) :
    inspect (b v) = some e ↔ Leaf A T e v := by
  rw [← single_iff]
  constructor
  · intro h
    have one : (active A T v).card = 1 := by
      by_contra ne
      simp [acc v,inspect,ne] at h
    obtain ⟨i,hi⟩ := card_eq_one.mp one
    have eq := Option.some.inj ((acc.singleton hi).symm.trans h)
    exact eq ▸ hi
  · exact acc.singleton

private theorem Accurate.pop_stale (acc : Accurate A T b) (ready : Ready b (v :: q))
    (h : inspect (b v) = (none : Option E)) : Ready b q := by
  intro w hw
  rcases List.mem_cons.mp (ready w hw) with rfl | hit
  · rw [acc w] at hw
    obtain ⟨i,hi⟩ := card_eq_one.mp hw
    rw [acc.singleton hi] at h
    contradiction
  · exact hit

private theorem Accurate.no_leaf (acc : Accurate A T b) (ready : Ready b [])
    (forest : Forest A T) : T = ∅ := by
  by_contra ne
  obtain ⟨i,w,leaf⟩ := forest T Subset.rfl (nonempty_iff_ne_empty.mpr ne)
  have eq := single_iff.mpr leaf
  have h := ready w (by rw [acc w,eq,card_singleton])
  contradiction

/-- Start with zero counters and visit each given column's incident rows.
Charge one column visit and two counter additions at each incidence. -/
def build (rows : E → Finset V) : List E → (V → ℕ × ℕ) × ℕ
  | [] => (fun _ => (0,0),0)
  | i :: tail =>
    let prev := build rows tail
    let next := fun v => if v ∈ rows i then
      ((prev.1 v).1 + 1,(prev.1 v).2 + label i) else prev.1 v
    (next,1 + 2 * (rows i).card + prev.2)

theorem build_work (rows : E → Finset V) (sparse : ∀ i, (rows i).card ≤ 2)
    (L : List E) : (build rows L).2 ≤ 5 * L.length := by
  induction L with
  | nil => simp [build]
  | cons i L ih =>
    have := sparse i
    rw [build,List.length_cons]
    dsimp only
    omega

variable [DecidableEq E] [Fintype V]

theorem build_spec (L : List E) (nd : L.Nodup) :
    Accurate A L.toFinset (build (incident A) L).1 := by
  induction L with
  | nil => simp [Accurate,build,active]
  | cons i L ih =>
    obtain ⟨fresh,nd⟩ := List.nodup_cons.mp nd
    intro w
    have fact := ih nd w
    have ne : i ∉ active A L.toFinset w := by simp [active,fresh]
    have ins : active A (i :: L).toFinset w =
        if A w i ≠ 0 then insert i (active A L.toFinset w) else active A L.toFinset w := by
      simp only [active,List.toFinset_cons,filter_insert]
    rw [ins]
    by_cases zero : A w i = 0
    · simp [build,incident,zero,fact]
    · simp [build,incident,zero,fact,card_insert_of_notMem ne,sum_insert ne,add_comm]

/-- Decrement the count and the sum in the rows of just this edge. -/
def drop (rows : E → Finset V) (b : V → ℕ × ℕ) (e : E) (w : V) :=
  if w ∈ rows e then ((b w).1 - 1,(b w).2 - label e) else b w

theorem Accurate.drop (acc : Accurate A T b) (he : e ∈ T) :
    Accurate A (T.erase e) (LeafQueue.drop (incident A) b e) := by
  intro w
  have eq : active A (T.erase e) w = (active A T w).erase e := by
    ext i
    simp [active,and_assoc]
  rw [eq,LeafQueue.drop,acc w]
  by_cases h : w ∈ incident A e
  · have hit : e ∈ active A T w := mem_filter.mpr ⟨he,(mem_filter.mp h).2⟩
    rw [ite_eq_left h,card_erase_of_mem hit,← sum_erase_add _ label hit]
    simp
  · have miss : e ∉ active A T w :=
      fun ha => h (mem_filter.mpr ⟨mem_univ _,(mem_filter.mp ha).2⟩)
    rw [ite_eq_right h,erase_eq_of_notMem miss]


/-- Test the counts only on the supplied rows. -/
def leaves (W : Finset V) (b : V → ℕ × ℕ) := (W.filter fun v => (b v).1 = 1).toList

omit [Fintype V] in
private theorem leaves_length (W : Finset V) (c : V → ℕ × ℕ) :
    (leaves W c).length ≤ W.card := by
  rw [leaves,length_toList]
  exact card_filter_le ..

omit [DecidableEq E] [Fintype V] in
private theorem Ready.advance (ready : Ready b (v :: q)) (rows : E → Finset V)
    (hit : v ∈ rows e) :
    Ready (drop rows b e) (q ++ leaves (rows e) (drop rows b e)) := by
  intro w hw
  apply List.mem_append.mpr
  by_cases hw' : w ∈ rows e
  · exact Or.inr (mem_toList.mpr (mem_filter.mpr ⟨hw',hw⟩))
  · rw [drop,ite_eq_right hw'] at hw
    exact Or.inl ((List.mem_cons.mp (ready w hw)).resolve_left (ne_of_mem_of_not_mem hit hw').symm)

/-- A pop and inspection cost two operations. A valid pop also emits
a pair, decrements two counters and checks the degree per incident row,
then pushes the new leaves. Lists specify the order of an abstract FIFO. -/
def peel (rows : E → Finset V) :
    ℕ → (V → ℕ × ℕ) → List V → List (E × V) × ℕ
  | 0, _, _ => ([],0)
  | _+1, _, [] => ([],0)
  | fuel+1, state, w :: tail =>
    match (inspect (state w) : Option E) with
    | none =>
      let r := peel rows fuel state tail
      (r.1,2 + r.2)
    | some i =>
      let next := drop rows state i
      let added := leaves (rows i) next
      let r := peel rows fuel next (tail ++ added)
      ((i,w) :: r.1,2 + 1 + 3 * (rows i).card + added.length + r.2)

/-- Each successful pop deletes an edge and adds at most two rows.
A stale pop strictly shortens the queue. Thus the fuel bound holds
even when both endpoints of the same edge were initially queued. -/
theorem peel_spec (sparse : ∀ i, (incident A i).card ≤ 2)
    (fuel : ℕ) (forest : Forest A T) (acc : Accurate A T b) (ready : Ready b q)
    (enough : q.length + 2 * T.card ≤ fuel) :
    Schedule A T (peel (incident A) fuel b q).1 ∧
      (peel (incident A) fuel b q).2 ≤ 2 * q.length + 13 * T.card := by
  induction fuel generalizing T b q with
  | zero =>
    have empty : T = ∅ := card_eq_zero.mp (by omega)
    rw [empty,peel]
    exact ⟨.done,Nat.zero_le _⟩
  | succ fuel ih =>
    cases q with
    | nil =>
      rw [acc.no_leaf ready forest,peel]
      exact ⟨.done,Nat.zero_le _⟩
    | cons w tail =>
      rw [List.length_cons] at enough
      rw [peel,List.length_cons]
      cases h : (inspect (b w) : Option E) with
      | none =>
        obtain ⟨plan,work⟩ := ih forest acc (acc.pop_stale ready h) (by omega)
        exact ⟨plan,by dsimp only; omega⟩
      | some i =>
        have leaf := acc.inspect_iff.mp h
        have forest' : Forest A (T.erase i) :=
          fun S sub => forest S (sub.trans (erase_subset i _))
        have hit : w ∈ incident A i := mem_filter.mpr ⟨mem_univ _,leaf.2.1⟩
        have ready' := ready.advance _ hit
        have len := leaves_length (incident A i) (drop (incident A) b i)
        have small := sparse i
        have rem := card_erase_of_mem leaf.1
        have pos := card_pos.mpr (show T.Nonempty from ⟨i,leaf.1⟩)
        obtain ⟨plan,work⟩ := ih forest' (acc.drop leaf.1) ready'
          (by rw [List.length_append]; omega)
        rw [List.length_append] at work
        exact ⟨.step leaf plan,by dsimp only; omega⟩

/-- Initialize all rows, visit the tree edges, scan the degrees once
and push the initial leaves. Charge all these steps before the pops. -/
def order (rows : E → Finset V) (S : Finset E) : List (E × V) × ℕ :=
  let init := build rows S.toList
  let first := leaves univ init.1
  let r := peel rows (Fintype.card V + 2 * S.card) init.1 first
  (r.1,Fintype.card V + init.2 + Fintype.card V + first.length + r.2)

/-- Given the incident rows of each column, a single sparse queue run
produces a valid schedule in linear work, independently of all flows. -/
theorem queue_schedule (forest : Forest A T) (sparse : ∀ i, (incident A i).card ≤ 2) :
    Schedule A T (order (incident A) T).1 ∧
      (order (incident A) T).2 ≤ 5 * Fintype.card V + 18 * T.card := by
  have acc := build_spec (A := A) T.toList (nodup_toList _)
  rw [toList_toFinset] at acc
  let init := (build (incident A) T.toList).1
  have ready : Ready init (leaves univ init) :=
    fun w hw => mem_toList.mpr (mem_filter.mpr ⟨mem_univ _,hw⟩)
  have n := leaves_length univ init
  rw [card_univ] at n
  have h := build_work (incident A) sparse T.toList
  rw [length_toList] at h
  obtain ⟨plan,work⟩ := peel_spec sparse (Fintype.card V + 2 * T.card) forest acc ready
    (by omega)
  refine ⟨plan,?_⟩
  dsimp only [order]
  unfold init at n work
  omega

end Minlp.EnergyCover.Chords.LeafQueue
