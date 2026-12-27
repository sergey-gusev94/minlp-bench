module

public import Mathlib.Algebra.Order.Archimedean.Real.Basic
public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Data.Finset.Max
public import Mathlib.Data.Fintype.Powerset
public import Mathlib.Tactic.Linarith

@[expose] public section

/-!
# Costed shortest-path searches on finite directed graphs

A table holds an exact distance and a pointer to a reverse list of arcs.
A strict improvement allocates one list cell. Access to an indexed table,
an arithmetic operation, or a bounded number of these in one scan step costs
one unit. The separate tariff H pays for a priority queue operation. A table
without a queue uses H = 0. Lists of outgoing arcs are adjacency lists.
The finite sets in the definitions specify their contents, not a search
through the arc set at every settled vertex.
-/

noncomputable section
namespace Minlp.ShortestPathWork
open Finset
open scoped Classical

structure Run (X : Type*) where
  val : X
  steps : ℕ

structure Graph (V E : Type*) where
  tail : E → V
  head : E → V
  weight : E → ℝ

abbrev Table (V E : Type*) := V → Option (ℝ × List E)

variable {V E : Type*}

def Below (T : Table V E) (y : V) (d : ℝ) := ∃ c p, T y = some (c,p) ∧ c ≤ d

/-- The test in a relaxation is a single comparison after an array lookup. -/
theorem below_iff (T : Table V E) (y : V) (d : ℝ) :
    Below T y d ↔ (match T y with | none => False | some (c,_) => c ≤ d) := by
  cases h : T y with
  | none => simp [Below,h]
  | some a => obtain ⟨c,q⟩ := a; simp [Below,h]

theorem Below.weaken {T : Table V E} {y : V} {c d : ℝ}
    (h : Below T y c) (le : c ≤ d) : Below T y d := by
  obtain ⟨a,p,ha,ac⟩ := h
  exact ⟨a,p,ha,ac.trans le⟩

def seed (S : Finset V) : Table V E :=
  fun y => if y ∈ S then some (0,[]) else none

namespace Graph

variable (G : Graph V E)

/-- The head of the list is the last edge traversed. -/
inductive Route (G : Graph V E) (x : V) : V → List E → ℝ → Prop
  | nil : G.Route x x [] 0
  | snoc (e : E) {p d} : G.Route x (G.tail e) p d →
      G.Route x (G.head e) (e::p) (d + G.weight e)

def Valid (π : V → ℝ) := ∀ e, π (G.head e) ≤ π (G.tail e) + G.weight e

/-- Every finite label stores a simple path. Each visited vertex has a
label at most the recorded cost corrected by the potential difference. -/
def Sound (S : Finset V) (π : V → ℝ) (T : Table V E) :=
  ∀ y d p, T y = some (d,p) →
    ∃ x ∈ S, G.Route x y p d ∧ (p.map G.head ++ [x]).Nodup ∧
      ∀ z ∈ p.map G.head ++ [x], Below T z (d + π z - π y)

def Complete (S : Finset V) (T : Table V E) :=
  ∀ x ∈ S, ∀ y p d, G.Route x y p d → Below T y d

def relax (old T : Table V E) (e : E) : Table V E :=
  match old (G.tail e) with
  | none => T
  | some (d,p) =>
    if Below T (G.head e) (d + G.weight e) then T
    else Function.update T (G.head e) (some (d + G.weight e, e::p))

/-- Read the tails from a frozen table. Scan each given arc once,
testing for improvement and optionally changing one key and link. -/
def visit (H : ℕ) (old T : Table V E) : List E → Run (Table V E)
  | [] => ⟨T,0⟩
  | e::l =>
    let r := visit H old T l
    ⟨G.relax old r.val e,r.steps + (1+H)⟩

variable {G} {S : Finset V} {π : V → ℝ} {T U : Table V E} {H : ℕ}
  {y : V} {d : ℝ} {p l : List E}

private theorem seed_sound (G : Graph V E) (S : Finset V) (π : V → ℝ) :
    G.Sound S π (seed S) := by
  intro y d p h
  by_cases hy : y ∈ S
  · simp [seed,hy] at h
    obtain ⟨rfl,rfl⟩ := h
    exact ⟨y,hy,.nil,by simp,by simp [Below,seed,hy]⟩
  simp [seed,hy] at h

private theorem relax_mono (G : Graph V E) (old : Table V E) (e : E)
    (h : Below T y d) : Below (G.relax old T e) y d := by
  unfold relax
  split
  · exact h
  split
  · exact h
  next bad =>
    by_cases hy : y = G.head e
    · subst y
      obtain ⟨c,p,hc,cd⟩ := h
      refine ⟨_,_,Function.update_self ..,?_⟩
      exact (lt_of_not_ge (fun le => bad ⟨c,p,hc,le⟩)).le.trans cd
    simpa [Below,Function.update_of_ne hy] using h

private theorem relax_edge (G : Graph V E) (T : Table V E) (e : E)
    (h : Below U (G.tail e) d) :
    Below (G.relax U T e) (G.head e) (d + G.weight e) := by
  obtain ⟨c,p,hc,cd⟩ := h
  unfold relax
  rw [hc]
  dsimp only
  split
  next le => exact le.weaken (add_le_add_left cd _)
  exact ⟨_,_,Function.update_self ..,add_le_add_left cd _⟩

theorem visit_steps (G : Graph V E) (H : ℕ) (U T : Table V E) (l : List E) :
    (G.visit H U T l).steps = l.length * (1+H) := by
  induction l with
  | nil => simp [visit]
  | cons _ _ ih => simp [visit,ih,Nat.succ_mul]

private theorem visit_mono (G : Graph V E) (H : ℕ) (U : Table V E) (l : List E)
    (h : Below T y d) : Below (G.visit H U T l).val y d := by
  induction l with
  | nil => exact h
  | cons e _ ih => exact G.relax_mono U e ih

private theorem visit_edge (G : Graph V E) (H : ℕ) (T : Table V E) {e : E}
    (he : e ∈ l) (h : Below U (G.tail e) d) :
    Below (G.visit H U T l).val (G.head e) (d + G.weight e) := by
  induction l with
  | nil => simp at he
  | cons a l ih =>
    rcases List.mem_cons.mp he with rfl | mem
    · exact G.relax_edge _ _ h
    exact G.relax_mono _ _ (ih mem)

private theorem visit_origin (G : Graph V E) (H : ℕ) (l : List E)
    (h : (G.visit H U T l).val y = some (d,p)) :
    T y = some (d,p) ∨ (¬Below T y d ∧ ∃ e ∈ l, ∃ c q,
      U (G.tail e) = some (c,q) ∧ y = G.head e ∧ d = c + G.weight e ∧ p = e::q) := by
  induction l with
  | nil => exact Or.inl h
  | cons e l ih =>
    rw [visit] at h
    change G.relax U (G.visit H U T l).val e y = some (d,p) at h
    have carry (same : (G.visit H U T l).val y = some (d,p)) :
        T y = some (d,p) ∨ (¬Below T y d ∧ ∃ a ∈ e::l, ∃ c q,
          U (G.tail a) = some (c,q) ∧ y = G.head a ∧ d = c + G.weight a ∧ p = a::q) := by
      rcases ih same with old | ⟨better,a,ha,rest⟩
      · exact Or.inl old
      exact Or.inr ⟨better,a,List.mem_cons_of_mem _ ha,rest⟩
    cases eq : U (G.tail e) with
    | none =>
      rw [relax,eq] at h
      exact carry h
    | some a =>
      obtain ⟨c,q⟩ := a
      rw [relax,eq] at h
      dsimp only at h
      split at h
      · exact carry h
      next bad =>
        by_cases hy : y = G.head e
        · subst y
          rw [Function.update_self,Option.some.injEq,Prod.mk.injEq] at h
          obtain ⟨rfl,rfl⟩ := h
          exact Or.inr ⟨fun old => bad (G.visit_mono _ _ _ old),e,List.mem_cons_self,
            c,q,eq,rfl,rfl,rfl⟩
        rw [Function.update_of_ne hy] at h
        exact carry h

private theorem Sound.visit (h : G.Sound S π T) (valid : G.Valid π) (H : ℕ) (l : List E) :
    G.Sound S π (G.visit H T T l).val := by
  intro y d p hit
  rcases G.visit_origin H l hit with old | ⟨better,e,_,c,q,hq,rfl,rfl,rfl⟩
  · obtain ⟨x,hx,path,nd,bd⟩ := h _ _ _ old
    exact ⟨x,hx,path,nd,fun z hz => G.visit_mono _ _ _ (bd z hz)⟩
  obtain ⟨x,hx,path,nd,bd⟩ := h _ _ _ hq
  have inc := valid e
  refine ⟨x,hx,.snoc e path,List.nodup_cons.mpr ⟨?_,nd⟩,?_⟩
  · intro rep
    exact better ((bd _ rep).weaken (by linarith))
  intro z hz
  rcases List.mem_cons.mp hz with rfl | mem
  · rw [add_sub_cancel_right]
    exact ⟨_,_,hit,le_rfl⟩
  exact G.visit_mono _ _ _ ((bd _ mem).weaken (by linarith))

variable [Fintype V]

theorem Sound.length (h : G.Sound S π T) (hit : T y = some (d,p)) :
    p.length + 1 ≤ Fintype.card V := by
  obtain ⟨x,_,_,nd,_⟩ := h _ _ _ hit
  have le := card_le_univ (p.map G.head ++ [x]).toFinset
  rw [List.toFinset_card_of_nodup nd] at le
  simpa using le

def Seeded (S : Finset V) (T : Table V E) : Prop := ∀ x ∈ S, Below T x 0

def Closed (A : Finset V) (T : Table V E) :=
  ∀ e, G.tail e ∈ A → ∀ d, Below T (G.tail e) d →
    Below T (G.head e) (d + G.weight e)

omit [Fintype V] in
private theorem seed_init (S : Finset V) : Seeded S (seed (E := E) S) :=
  fun x hx => ⟨0,[],by simp [seed,hx],le_rfl⟩

omit [Fintype V] in
private theorem Seeded.visit (h : Seeded S T) (G : Graph V E) (H : ℕ) (l : List E) :
    Seeded S (G.visit H T T l).val := fun x hx => G.visit_mono _ _ _ (h x hx)

section Bellman
variable [Fintype E]

/-- Initialize V cells. Each round copies V cells, then relaxes all arcs
from the previous table and writes strict improvements in the copy. -/
def rounds (G : Graph V E) (S : Finset V) : ℕ → Run (Table V E)
  | 0 => ⟨seed S,Fintype.card V⟩
  | n+1 =>
    let r := rounds G S n
    let s := G.visit 0 r.val r.val univ.toList
    ⟨s.val,r.steps + Fintype.card V + s.steps⟩

def bellman (G : Graph V E) (S : Finset V) := G.rounds S (Fintype.card V - 1)

private theorem rounds_props (valid : G.Valid π) (S : Finset V) (n : ℕ) :
    G.Sound S π (G.rounds S n).val ∧ Seeded S (G.rounds S n).val ∧
    (G.rounds S n).steps = Fintype.card V + n * (Fintype.card V + Fintype.card E) := by
  induction n with
  | zero => exact ⟨G.seed_sound S π,seed_init _,by simp [rounds]⟩
  | succ n ih =>
    refine ⟨ih.1.visit valid _ _,ih.2.1.visit _ _ _,?_⟩
    simp [rounds,visit_steps,ih.2.2,Nat.succ_mul,Nat.add_assoc]

private theorem rounds_bound (valid : G.Valid π) {x : V} (hx : x ∈ S)
    (path : G.Route x y p d) (n : ℕ) (short : p.length ≤ n) :
    Below (G.rounds S n).val y d := by
  induction path generalizing n with
  | nil => exact (rounds_props valid S n).2.1 _ hx
  | snoc e path ih =>
    cases n with
    | zero => simp at short
    | succ n =>
      exact G.visit_edge 0 _ (e := e) (l := univ.toList) (by simp)
        (ih n (by simpa using short))

/-- V − 1 rounds suffice even with ties and zero-cost cycles. A strict
improvement in the next round would still have a simple path, so the
previous round would already have achieved its distance. -/
theorem bellman_spec (valid : G.Valid π) (S : Finset V) :
    G.Sound S π (G.bellman S).val ∧ G.Complete S (G.bellman S).val ∧
    (G.bellman S).steps = Fintype.card V +
      (Fintype.card V - 1) * (Fintype.card V + Fintype.card E) := by
  let n := Fintype.card V - 1
  obtain ⟨good,init,steps⟩ := rounds_props valid S n
  refine ⟨good,?_,steps⟩
  intro x hx y p d path
  induction path with
  | nil => exact init _ hx
  | @snoc e p d path ih =>
    have next : Below (G.rounds S (n+1)).val (G.head e) (d + G.weight e) :=
      G.visit_edge 0 _ (l := univ.toList) (e := e) (by simp) ih
    obtain ⟨a,q,hit,le⟩ := next
    have ok := (rounds_props valid S (n+1)).1
    have bound := ok.length hit
    obtain ⟨z,hz,route,_⟩ := ok _ _ _ hit
    exact (rounds_bound valid hz route n (by omega)).weaken le

end Bellman

section Dijkstra

/-- Specification of an indexed heap. A key is present exactly for a
finite unsettled label. A delete-min can break ties arbitrarily. -/
def active (A : Finset V) (T : Table V E) :=
  univ.filter fun y => y ∉ A ∧ (T y).isSome

def key (T : Table V E) (y : V) : ℝ := ((T y).getD (0,[])).1

def pop (A : Finset V) (T : Table V E) : Option V :=
  if h : (active A T).Nonempty then
    some ((active A T).exists_min_image (key T) h).choose
  else none

variable {A : Finset V}

private theorem pop_some (h : pop A T = some y) :
    y ∉ A ∧ ∃ d p, T y = some (d,p) ∧
      ∀ z ∉ A, ∀ a q, T z = some (a,q) → d ≤ a := by
  unfold pop at h
  split at h
  next ne =>
    obtain ⟨mem,best⟩ := ((active A T).exists_min_image (key T) ne).choose_spec
    rw [Option.some.injEq] at h
    rw [h] at mem best
    obtain ⟨ha,ht⟩ := (mem_filter.mp mem).2
    obtain ⟨⟨d,p⟩,hd⟩ := Option.isSome_iff_exists.mp ht
    refine ⟨ha,d,p,hd,fun z hz a q hq => ?_⟩
    simpa [key,hd,hq] using best z (mem_filter.mpr ⟨mem_univ _,hz,by simp [hq]⟩)
  simp at h

private theorem pop_none (h : pop A T = none) (hy : y ∉ A) (hit : T y = some (d,p)) :
    False := by
  have ne : (active A T).Nonempty := ⟨y,mem_filter.mpr ⟨mem_univ _,hy,by simp [hit]⟩⟩
  simp [pop,ne] at h

def Final (G : Graph V E) (S A : Finset V) (T : Table V E) :=
  ∀ x ∈ S, ∀ y ∈ A, ∀ p d, G.Route x y p d → Below T y d

omit [Fintype V] in
private theorem boundary (nn : ∀ e, 0 ≤ G.weight e) (init : Seeded S T)
    (closed : G.Closed A T) (done : G.Final S A T)
    {x : V} (hx : x ∈ S) (path : G.Route x y p d) (outside : y ∉ A) :
    ∃ z ∉ A, Below T z d := by
  induction path with
  | nil => exact ⟨_,outside,init _ hx⟩
  | snoc e path ih =>
    by_cases mem : G.tail e ∈ A
    · exact ⟨_,outside,closed e mem _ (done _ hx _ mem _ _ path)⟩
    obtain ⟨z,hz,le⟩ := ih mem
    exact ⟨z,hz,le.weaken (le_add_of_nonneg_right (nn e))⟩


private theorem Final.add (done : G.Final S A T) (nn : ∀ e, 0 ≤ G.weight e)
    (init : Seeded S T) (closed : G.Closed A T) (h : pop A T = some y) :
    G.Final S (insert y A) T := by
  obtain ⟨outside,c,q,hc,best⟩ := pop_some h
  intro x hx v hv p d path
  rcases mem_insert.mp hv with rfl | mem
  · obtain ⟨z,hz,a,r,ha,le⟩ := boundary nn init closed done hx path outside
    exact ⟨c,q,hc,(best z hz a r ha).trans le⟩
  exact done x hx v mem p d path

variable [Fintype E]

def out (G : Graph V E) (x : V) := (univ.filter fun e => G.tail e = x).toList

omit [Fintype V] [Fintype E] in
/-- Every prefix of the adjacency scan leaves settled labels unchanged.
Thus a successful installation only inserts or decreases an unsettled key.
The table has at most one heap entry per vertex. -/
theorem settled_keys (nn : ∀ e, 0 ≤ G.weight e)
    (ok : G.Sound S 0 T) (done : G.Final S A T) (hy : y ∈ A)
    (H : ℕ) (l : List E) : (G.visit H T T l).val y = T y := by
  have sound := ok.visit (show G.Valid 0 from fun e => by simpa using nn e) H l
  cases hit : (G.visit H T T l).val y with
  | none =>
    cases old : T y with
    | none => rfl
    | some a =>
      obtain ⟨d,p⟩ := a
      obtain ⟨_,_,h,_⟩ := G.visit_mono H T l (show Below T y d from ⟨_,_,old,le_rfl⟩)
      rw [hit] at h
      contradiction
  | some a =>
    obtain ⟨d,p⟩ := a
    obtain ⟨x,hx,path,_⟩ := sound _ _ _ hit
    exact ((G.visit_origin H l hit).resolve_right
      (fun h => h.1 (done x hx y hy p d path))).symm

omit [Fintype V] in
private theorem visit_closed (closed : G.Closed A T) (done : G.Final S (insert y A) T)
    (ok : G.Sound S 0 (G.visit H T T (G.out y)).val) :
    G.Closed (insert y A) (G.visit H T T (G.out y)).val := by
  intro e tail d le
  obtain ⟨c,p,hp,cd⟩ := le
  obtain ⟨x,hx,path,_⟩ := ok _ _ _ hp
  have old := (done _ hx _ tail _ _ path).weaken cd
  rcases mem_insert.mp tail with eq | mem
  · exact G.visit_edge _ _ (by simp [out,eq]) old
  exact G.visit_mono _ _ _ (closed e mem d old)

/-- Each pop finalizes a fresh vertex and scans its adjacency list.
The fuel permits one successful pop per vertex. -/
def drain (G : Graph V E) (H : ℕ) : ℕ → Finset V → Table V E → Run (Table V E)
  | 0, _, T => ⟨T,0⟩
  | k+1, A, T =>
    match pop A T with
    | none => ⟨T,1+H⟩
    | some y =>
      let r := G.visit H T T (G.out y)
      let s := drain G H k (insert y A) r.val
      ⟨s.val,(1+H) + r.steps + s.steps⟩

private theorem drain_spec (nn : ∀ e, 0 ≤ G.weight e) (H k : ℕ)
    (fuel : Fintype.card V ≤ A.card + k)
    (ok : G.Sound S 0 T) (init : Seeded S T) (done : G.Final S A T)
    (closed : G.Closed A T) :
    G.Sound S 0 (G.drain H k A T).val ∧ G.Complete S (G.drain H k A T).val := by
  induction k generalizing A T with
  | zero =>
    have all : A = univ := eq_univ_of_card A (by have := card_le_univ A; omega)
    exact ⟨ok,fun x hx y => done x hx y (by simp [all])⟩
  | succ k ih =>
    rw [drain]
    cases eq : pop A T with
    | none =>
      refine ⟨ok,fun x hx y p d path => ?_⟩
      by_cases hy : y ∈ A
      · exact done x hx y hy p d path
      obtain ⟨z,hz,_,_,hit,_⟩ := boundary nn init closed done hx path hy
      exact (pop_none eq hz hit).elim
    | some y =>
      have next := done.add nn init closed eq
      have valid : G.Valid 0 := fun e => by simpa using nn e
      have hit := ok.visit valid H (G.out y)
      refine ih (A := insert y A) ?_ hit (init.visit _ _ _) ?_ (visit_closed closed next hit)
      · rw [card_insert_of_notMem (pop_some eq).1]
        omega
      exact fun x hx v hv p d path => G.visit_mono _ _ _ (next x hx v hv p d path)

private theorem arcs (G : Graph V E) (A : Finset V) :
    (∑ v ∈ A, (G.out v).length) ≤ Fintype.card E := by
  refine (sum_le_sum_of_subset (subset_univ A)).trans ?_
  simpa [out] using (sum_fiberwise univ G.tail (fun _ => (1 : ℕ))).le

private theorem drain_steps (G : Graph V E) (H k : ℕ) (A : Finset V) (T : Table V E) :
    (G.drain H k A T).steps + (∑ v ∈ A, (G.out v).length) * (1+H) ≤
    (k + Fintype.card E) * (1+H) := by
  induction k generalizing A T with
  | zero =>
    simpa [drain] using Nat.mul_le_mul_right (1+H) (G.arcs A)
  | succ k ih =>
    rw [drain,add_right_comm k, Nat.succ_mul]
    cases eq : pop A T with
    | none =>
      have le := Nat.mul_le_mul_right (1+H) (G.arcs A)
      dsimp only
      rw [Nat.add_mul]
      omega
    | some y =>
      have le := ih (insert y A) (G.visit H T T (G.out y)).val
      rw [sum_insert (pop_some eq).1,Nat.add_mul] at le
      dsimp only
      rw [visit_steps]
      omega

/-- Allocate vertex buckets and append each arc once. Initialize keys
in one vertex pass, with at most one heap insertion per vertex. -/
def dijkstra (G : Graph V E) (H : ℕ) (S : Finset V) : Run (Table V E) :=
  let r := G.drain H (Fintype.card V) ∅ (seed S)
  ⟨r.val,Fintype.card V + Fintype.card E + Fintype.card V * (1+H) + r.steps⟩

/-- This includes initialization, predecessor links, all changes to keys,
all queue extractions and the possible final empty test. H is the external
per-operation tariff of an indexed queue with at most V active keys. -/
theorem dijkstra_spec (nn : ∀ e, 0 ≤ G.weight e) (H : ℕ) (S : Finset V) :
    G.Sound S 0 (G.dijkstra H S).val ∧ G.Complete S (G.dijkstra H S).val ∧
    (G.dijkstra H S).steps ≤ 3 * (Fintype.card V + Fintype.card E) * (1+H) := by
  have h := drain_spec nn H (Fintype.card V) (A := ∅) (by simp)
    (G.seed_sound S 0) (seed_init _) (by simp [Final]) (by simp [Closed])
  refine ⟨h.1,h.2,?_⟩
  have le := G.drain_steps H (Fintype.card V) ∅ (seed S)
  simp only [dijkstra,sum_empty,zero_mul,add_zero,Nat.add_mul, mul_one,
    mul_assoc,Nat.mul_add] at le ⊢
  omega

end Dijkstra
end Graph
end Minlp.ShortestPathWork
