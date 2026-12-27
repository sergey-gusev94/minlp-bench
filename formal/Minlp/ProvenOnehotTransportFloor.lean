module

public import Minlp.TransportFloorPaid
public import Minlp.TransportFloorGrid
public import Mathlib.Data.List.Sort

@[expose] public section

/-!
# Fractional assignment relaxations and depth-first path search

The master can be any set of real vectors containing the binary feasible
points. In the acyclic path problem, each node can improve its incumbent
by completing the prefix at the linearized prices. The search then applies
the integer cutoff and passes the incumbent between siblings.
-/

noncomputable section
namespace Minlp.TransportFloor
open Finset
open scoped Classical

variable {A V : Type*}

/-- Minimization over a product of item simplices, with a nonempty
set of available options for each item. -/
theorem simplex_minimum {I : Type*} (K : Finset I) (opt : I → Finset A)
    (ne : ∀ i, (opt i).Nonempty) (g : A → ℝ) :
    IsLeast {v : ℝ | ∃ x : I → A → ℝ,
      (∀ i ∈ K, ∀ a ∈ opt i, 0 ≤ x i a) ∧
      (∀ i ∈ K, ∑ a ∈ opt i, x i a = 1) ∧
      ∑ i ∈ K, ∑ a ∈ opt i, g a * x i a = v}
      (∑ i ∈ K, (opt i).inf' (ne i) g) := by
  constructor
  · choose best mem val using fun i => exists_mem_eq_inf' (ne i) g
    refine ⟨fun i a => if best i = a then 1 else 0, ?_, ?_, ?_⟩
    · intro i _ a _
      dsimp only
      split <;> norm_num
    · intro i _
      simp [mem i]
    · refine sum_congr rfl fun i _ => ?_
      simp [mul_ite, mem i, val i]
  · rintro _ ⟨x,pos,total,rfl⟩
    refine sum_le_sum fun i hi => ?_
    calc
      _ = ∑ a ∈ opt i, (opt i).inf' (ne i) g * x i a := by
        rw [← mul_sum, total i hi, mul_one]
      _ ≤ _ := sum_le_sum fun a ha =>
        mul_le_mul_of_nonneg_right (inf'_le g ha) (pos i hi a ha)

/-- Subtracting a reference column and testing a single nonzero pivot
recognizes precisely the arrays with rank at most one after row offsets. -/
theorem pivot_test {I J K : Type*} [Field K] (q : I → J → K) (r c : J) (p : I)
    (pivot : q p c - q p r ≠ 0) :
    (∃ (α β : I → K) (d : J → K), ∀ i j, q i j = α i + β i * d j) ↔
      ∀ i j, q i j = q i r + (q i c - q i r) / (q p c - q p r) * (q p j - q p r) := by
  constructor
  · rintro ⟨α,β,d,h⟩ i j
    field_simp
    simp only [h]
    ring
  · exact fun h => ⟨fun i => q i r, fun i => (q i c - q i r) / (q p c - q p r),
      fun j => q p j - q p r, h⟩

theorem zero_differences {I J K : Type*} [Field K] (q : I → J → K) (r : J)
    (zero : ∀ i j, q i j - q i r = 0) :
    ∃ (α β : I → K) (d : J → K), ∀ i j, q i j = α i + β i * d j := by
  refine ⟨fun i => q i r, fun _ => 0, fun _ => 0, ?_⟩
  intro i j
  simpa using sub_eq_zero.mp (zero i j)

/-- Substituting one selected label in each row leaves exactly the
line-distance objective in the span bound. -/
theorem span_objective {I J : Type*} {r : ℕ} (E : Finset J) (u v : J → I)
    (m w : J → ℝ) (x : I → Fin r) :
    let z := fun i a => if x i = a then (1 : ℝ) else 0
    ∑ e ∈ E, ∑ a : Fin r, ∑ b : Fin r,
      (m e + w e * |(a.val : ℝ) - b.val|) * z (u e) a * z (v e) b =
    ∑ e ∈ E, (m e + w e * |((x (u e)).val : ℝ) - (x (v e)).val|) := by
  simp [mul_ite]

variable [Fintype A] [DecidableEq A]

/-- Any lower bound on the fractional relaxation suffices. No minimum
or feasible point in the relaxation is needed as a separate hypothesis. -/
theorem Costs.fractional_master (F : Costs A) (X : Set (Finset A)) (Q : Set (A → ℝ))
    (T : A → ℝ) (L : ℝ) (contain : ∀ S ∈ X, Costs.bit S ∈ Q)
    (ht : ∀ S ∈ X, ∀ i ∈ S, T i ≤ F.cross S i)
    (lower : ∀ x ∈ Q, L ≤ F.c + ∑ i, (F.e i + T i / 2) * x i)
    (S : Finset A) (hs : S ∈ X) :
    L ≤ F.value S ∧ ∀ z : ℤ, F.value S = z → ⌈L⌉ ≤ z := by
  have price := lower _ (contain S hs)
  simp only [Costs.bit, mul_ite, mul_one, mul_zero, ← sum_filter, filter_mem_eq_inter,
    univ_inter] at price
  have h := price.trans (F.conditioned S T (ht S hs))
  exact ⟨h, fun z hz => Int.ceil_le.mpr (h.trans_eq hz)⟩

namespace DAG

variable {G : DAG A V} {s a t : V} {P B S : Finset A}

omit [Fintype A] in
theorem Path.same_ends (h : G.Path t t S) : S = ∅ := by
  by_contra hn
  obtain ⟨i,hi⟩ := nonempty_iff_ne_empty.mpr hn
  have ends := h.between hi
  exact (G.forward i).not_ge (ends.2.trans ends.1)

def outgoing (G : DAG A V) (a : V) : Finset A := univ.filter (fun i => G.src i = a)

def children (G : DAG A V) (F : Costs A) (a t : V) (P : Finset A) : List A :=
  let key := fun i => G.bound F (insert i P) (G.dst i) t
  (G.outgoing a).toList.mergeSort (fun i j => decide (key i ≤ key j))

theorem mem_children {F : Costs A} {i : A} :
    i ∈ G.children F a t P ↔ G.src i = a := by simp [children, outgoing]

/-- Choose one shortest suffix at the current prices. -/
def cheapest (G : DAG A V) (w : A → ℝ) (a t : V) (h : ∃ S, G.Path a t S) : Finset A :=
  (shortest w h.choose_spec).1.choose

theorem cheapest_spec (w : A → ℝ) (h : ∃ S, G.Path a t S) :
    G.Path a t (G.cheapest w a t h) ∧
    G.distance w a t = ∑ i ∈ G.cheapest w a t h, w i :=
  (shortest w h.choose_spec).1.choose_spec

def better (F : Costs A) (B R : Finset A) :=
  if F.value R < F.value B then R else B

omit [Fintype A] in
private theorem better_spec (F : Costs A) (hb : G.Path s t B) (hr : G.Path s t S) :
    G.Path s t (better F B S) ∧ F.value (better F B S) ≤ F.value B ∧
      F.value (better F B S) ≤ F.value S := by
  unfold better
  split
  · rename_i h
    exact ⟨hr,h.le,le_rfl⟩
  · rename_i h
    exact ⟨hb,le_rfl,le_of_not_gt h⟩

/-- Each recursive call processes one child before the next sibling.
The depth needed by any reachable suffix is at most its rank difference. -/
def visit (G : DAG A V) (F : Costs A) (t : V) : ℕ → V → Finset A → Finset A → Finset A
  | 0, _, _, B => B
  | n+1, a, P, B =>
    if a = t then better F B P
    else if h : ∃ S, G.Path a t S then
      let R := G.cheapest (G.price F P a t) a t h
      let I := better F B (P ∪ R)
      if F.value I ≤ (⌈G.bound F P a t⌉ : ℝ) then I
      else (G.children F a t P).foldl (fun W i => visit G F t n (G.dst i) (insert i P) W) I
    else B

omit [Fintype A] in
private theorem children_spec (F : Costs A) (l : List A) (f : Finset A → A → Finset A)
    (step : ∀ i ∈ l, ∀ W, G.Path s t W →
      G.Path s t (f W i) ∧ F.value (f W i) ≤ F.value W ∧
      ∀ R, G.Path (G.dst i) t R → F.value (f W i) ≤ F.value (insert i P ∪ R))
    (hb : G.Path s t B) :
    G.Path s t (l.foldl f B) ∧ F.value (l.foldl f B) ≤ F.value B ∧
      ∀ i ∈ l, ∀ R, G.Path (G.dst i) t R → F.value (l.foldl f B) ≤ F.value (insert i P ∪ R) := by
  induction l generalizing B with
  | nil => exact ⟨hb,le_rfl,by simp⟩
  | cons i l ih =>
    obtain ⟨p,le,cut⟩ := step i List.mem_cons_self B hb
    obtain ⟨q,le',sub⟩ := ih (fun j hj => step j (List.mem_cons_of_mem i hj)) p
    refine ⟨q,le'.trans le,?_⟩
    intro j hj R hr
    rcases List.mem_cons.mp hj with rfl | hj
    · exact le'.trans (cut R hr)
    · exact sub j hj R hr

/-- The returned incumbent is feasible and dominates both the input
incumbent and every completion of the input prefix. -/
theorem visit_spec (F : Costs A) (integral : ∀ Q, G.Path s t Q → ∃ z : ℤ, F.value Q = z)
    {n : ℕ} (fuel : G.rank t - G.rank a < n) (p : G.Path s a P) (hb : G.Path s t B) :
    let W := G.visit F t n a P B
    G.Path s t W ∧ F.value W ≤ F.value B ∧
      ∀ S, G.Path a t S → F.value W ≤ F.value (P ∪ S) := by
  induction n generalizing a P B with
  | zero => omega
  | succ n ih =>
    rw [visit]
    by_cases eq : a = t
    · subst a
      rw [ite_eq_left rfl]
      obtain ⟨ok,le,paid⟩ := better_spec F hb p
      exact ⟨ok,le,fun S h => by simpa only [h.same_ends, union_empty] using paid⟩
    rw [ite_eq_right eq]
    by_cases live : ∃ S, G.Path a t S
    · rw [dite_eq_left live]
      let R := G.cheapest (G.price F P a t) a t live
      let I := better F B (P ∪ R)
      have hr : G.Path a t R := (cheapest_spec _ live).1
      obtain ⟨ok,le,_⟩ := better_spec F hb (p.append hr)
      by_cases cut : F.value I ≤ (⌈G.bound F P a t⌉ : ℝ)
      · rw [ite_eq_left cut]
        refine ⟨ok,le,?_⟩
        intro S hs
        obtain ⟨z,hz⟩ := integral _ (p.append hs)
        exact cut.trans ((Int.cast_le.mpr (Int.ceil_le.mpr
          ((prefix_bound F p hs).trans_eq hz))).trans_eq hz.symm)
      rw [ite_eq_right cut]
      have progress : G.rank a < G.rank t := by
        obtain ⟨T,r⟩ := live
        cases r with
        | nil => contradiction
        | @step i _ _ r => exact (G.forward i).trans_le r.le
      let f := fun W i => G.visit F t n (G.dst i) (insert i P) W
      have step (i : A) (hi : i ∈ G.children F a t P) (W : Finset A) (hw : G.Path s t W) :
          G.Path s t (f W i) ∧ F.value (f W i) ≤ F.value W ∧
          ∀ Q, G.Path (G.dst i) t Q → F.value (f W i) ≤ F.value (insert i P ∪ Q) := by
        have src := mem_children.mp hi
        have ahead := G.forward i
        rw [src] at ahead
        have tail : G.Path a (G.dst i) {i} := src ▸ Path.step (Path.nil _)
        have ext := p.append tail
        rw [show ({i} : Finset A) = insert i ∅ from rfl, union_insert, union_empty] at ext
        exact ih (by omega) ext hw
      obtain ⟨found,cheap,all⟩ := children_spec F _ f step ok
      refine ⟨found,cheap.trans le,?_⟩
      intro S hs
      cases hs with
      | nil => contradiction
      | @step i _ Q rest =>
        rw [union_insert, ← insert_union]
        exact all i (mem_children.mpr rfl) Q rest
    · rw [dite_eq_right live]
      exact ⟨hb,le_rfl,fun S hs => (live ⟨S,hs⟩).elim⟩

/-- Seed the depth-first search with a shortest path for the root prices. -/
def search (G : DAG A V) (F : Costs A) (s t : V) (live : ∃ S, G.Path s t S) :=
  G.visit F t (G.rank t - G.rank s + 1) s ∅ (G.cheapest (G.price F ∅ s t) s t live)

theorem search_optimal (F : Costs A) (live : ∃ S, G.Path s t S)
    (integral : ∀ Q, G.Path s t Q → ∃ z : ℤ, F.value Q = z) :
    G.Path s t (G.search F s t live) ∧
      ∀ S, G.Path s t S → F.value (G.search F s t live) ≤ F.value S := by
  obtain ⟨found,_,best⟩ := visit_spec F integral (Nat.lt_succ_self _) (.nil _)
    (cheapest_spec (G.price F ∅ s t) live).1
  exact ⟨found, fun S hs => by simpa only [search, empty_union] using best S hs⟩

/-! ## A reverse topological pass for every distance table -/

/-- An unreachable target has no distance. -/
def target (G : DAG A V) (w : A → ℝ) (t a : V) : Option ℝ :=
  if ∃ S, G.Path a t S then some (G.distance w a t) else none

/-- Only arcs to vertices with a finite distance enter the minimum. -/
def relax (G : DAG A V) (w : A → ℝ) (t a : V) (d : V → Option ℝ) : Option ℝ :=
  if a = t then some 0 else
  let arcs := (G.outgoing a).filter fun i => (d (G.dst i)).isSome
  if h : arcs.Nonempty then some (arcs.inf' h fun i => w i + (d (G.dst i)).getD 0)
  else none

private theorem relax_target (w : A → ℝ) (d : V → Option ℝ)
    (ready : ∀ i, G.src i = a → d (G.dst i) = G.target w t (G.dst i)) :
    G.relax w t a d = G.target w t a := by
  by_cases same : a = t
  · subst a
    obtain ⟨R,hR,e⟩ := (shortest w (Path.nil (G := G) t)).1
    rw [hR.same_ends, sum_empty] at e
    rw [relax, ite_eq_left rfl, target, ite_eq_left ⟨∅, .nil t⟩, e]
  let arcs := (G.outgoing a).filter fun i => (d (G.dst i)).isSome
  have use (i : A) : i ∈ arcs ↔ G.src i = a ∧ ∃ S, G.Path (G.dst i) t S := by
    by_cases e : G.src i = a
    · simp [arcs, outgoing, e, ready i e, target]
    · simp [arcs, outgoing, e]
  have value (i : A) (hi : i ∈ arcs) : (d (G.dst i)).getD 0 = G.distance w (G.dst i) t := by
    obtain ⟨e,h⟩ := (use i).mp hi
    rw [ready i e, target, ite_eq_left h]
    rfl
  rw [relax, ite_eq_right same, target]
  by_cases live : ∃ S, G.Path a t S
  · obtain ⟨⟨i,e,h,hv⟩,lb⟩ := bellman w live.choose_spec same
    have hi := (use i).mpr ⟨e,h⟩
    have ne : arcs.Nonempty := ⟨i,hi⟩
    rw [dite_eq_left ne, ite_eq_left live]
    apply congrArg some
    apply le_antisymm
    · apply (inf'_le _ hi).trans
      rw [value i hi, hv]
    · apply le_inf'
      intro j hj
      obtain ⟨src,S,p⟩ := (use j).mp hj
      rw [value j hj]
      exact lb j src S p
  · have hn : ¬arcs.Nonempty := by
      rintro ⟨i,hi⟩
      obtain ⟨e,S,p⟩ := (use i).mp hi
      exact live ⟨_, e ▸ Path.step p⟩
    rw [dite_eq_right hn, ite_eq_right live]

/-- Process each vertex after all its successors. -/
def sweep (G : DAG A V) (w : A → ℝ) (t : V) : List V → V → Option ℝ
  | [] => fun _ => none
  | a :: rest =>
    let d := sweep G w t rest
    Function.update d a (G.relax w t a d)

private theorem sweep_valid (w : A → ℝ) (t : V) {l : List V}
    (sorted : l.Pairwise (fun i j => G.rank i ≤ G.rank j))
    (closed : ∀ i, G.src i ∈ l → G.dst i ∈ l) :
    ∀ a ∈ l, G.sweep w t l a = G.target w t a := by
  induction l with
  | nil => simp
  | cons a l ih =>
    obtain ⟨first,rest⟩ := List.pairwise_cons.mp sorted
    have follows (i : A) (hi : G.src i ∈ a :: l) : G.dst i ∈ l := by
      have ahead := G.forward i
      have base : G.rank a ≤ G.rank (G.src i) := by
        rcases List.mem_cons.mp hi with h | h
        · rw [h]
        · exact first _ h
      rcases List.mem_cons.mp (closed i hi) with e | h
      · exact ((base.trans_lt ahead).ne (congrArg G.rank e.symm)).elim
      · exact h
    have sub := ih rest (fun i hi => follows i (List.mem_cons_of_mem a hi))
    intro v hv
    rw [sweep]
    by_cases eq : v = a
    · subst v
      rw [Function.update_self]
      exact relax_target w _ (fun i hi => sub _ (follows i (by simp [hi])))
    · rw [Function.update_of_ne eq]
      exact sub v ((List.mem_cons.mp hv).resolve_left eq)

variable [Fintype V]

def order (G : DAG A V) : List V :=
  univ.toList.mergeSort (fun a b => decide (G.rank a ≤ G.rank b))

theorem sweep_exact (G : DAG A V) (w : A → ℝ) (t : V) :
    G.sweep w t G.order = G.target w t := by
  have sorted : G.order.Pairwise (fun i j => G.rank i ≤ G.rank j) := by
    simpa only [order, decide_eq_true_eq] using List.pairwise_mergeSort
      (le := fun i j => decide (G.rank i ≤ G.rank j))
      (by simp only [decide_eq_true_eq]; exact fun _ _ _ => le_trans)
      (by simp only [Bool.or_eq_true, decide_eq_true_eq]; exact fun _ _ => le_total _ _)
      univ.toList
  funext a
  exact sweep_valid w t sorted (by simp [order]) a (by simp [order])

omit [DecidableEq A] in
/-- Count one visit per vertex and one scan per outgoing arc. -/
theorem sweep_visits (G : DAG A V) :
    (G.order.map (fun a => 1 + (G.outgoing a).card)).sum =
      Fintype.card V + Fintype.card A := by
  have perm : G.order.Perm univ.toList := List.mergeSort_perm _ _
  rw [(perm.map _).sum_eq, sum_map_toList, sum_add_distrib]
  have partition : (univ : Finset A).card = ∑ a, (G.outgoing a).card :=
    card_eq_sum_card_fiberwise (f := G.src) (fun i _ => mem_univ _)
  rw [← partition]
  simp

/-- With two targets the same reverse order updates both tables together. -/
def pairSweep (G : DAG A V) (w : A → ℝ) (b t : V) :
    List V → (V → Option ℝ) × (V → Option ℝ)
  | [] => (fun _ => none, fun _ => none)
  | a :: rest =>
    let d := pairSweep G w b t rest
    (Function.update d.1 a (G.relax w b a d.1), Function.update d.2 a (G.relax w t a d.2))

omit [Fintype V] [DecidableEq A] in
theorem pairSweep_eq (G : DAG A V) (w : A → ℝ) (b t : V) (l : List V) :
    G.pairSweep w b t l = (G.sweep w b l, G.sweep w t l) := by
  induction l with
  | nil => rfl
  | cons a l ih => rw [pairSweep, ih, sweep, sweep]

/-- Retain all distances to the tail of each arc but only one distance
to the sink, from that arc's head. -/
def distances (G : DAG A V) (F : Costs A) (t : V) (i : A) : (V → Option ℝ) × Option ℝ :=
  let d := G.pairSweep (F.q i) (G.src i) t G.order
  (d.1, d.2 (G.dst i))

/-- Only arcs with both distances can occur on a suffix. The value
assigned to any other arc never enters the cost of a suffix. -/
def tablePrice (G : DAG A V) (F : Costs A) (P : Finset A) (a t : V) (i : A) : ℝ :=
  match (G.distances F t i).1 a, (G.distances F t i).2 with
  | some x, some y => F.e i + F.cross P i + (x+y)/2
  | _, _ => 0

theorem table_price (F : Costs A) (P : Finset A) (p : G.Path a t S) {i : A} (hi : i ∈ S) :
    G.tablePrice F P a t i = G.price F P a t i := by
  obtain ⟨X,Y,px,py,_⟩ := p.split hi
  simp only [tablePrice, distances, pairSweep_eq, sweep_exact, target,
    ite_eq_left (show ∃ R, G.Path a (G.src i) R from ⟨X,px⟩),
    ite_eq_left (show ∃ R, G.Path (G.dst i) t R from ⟨Y,py⟩), price, conditional]

/-- Once the conditional tables are available, one more pass supplies
the suffix term of the exact prefix bound. -/
theorem sweep_bound (F : Costs A) (P : Finset A) (p : G.Path a t S) :
    G.sweep (G.tablePrice F P a t) t G.order a =
      some (G.bound F P a t - F.value P) := by
  have prices (R : Finset A) (h : G.Path a t R) :
      ∑ i ∈ R, G.tablePrice F P a t i = ∑ i ∈ R, G.price F P a t i :=
    sum_congr rfl fun _ hi => table_price F P h hi
  rw [sweep_exact, target, ite_eq_left ⟨S,p⟩, bound, add_sub_cancel_left]
  apply congrArg some
  obtain ⟨L,pl,el⟩ := (shortest (G.tablePrice F P a t) p).1
  obtain ⟨R,pr,er⟩ := (shortest (G.price F P a t) p).1
  exact le_antisymm
    ((shortest _ pr).2.trans_eq ((prices R pr).trans er.symm))
    ((shortest _ pl).2.trans_eq ((prices L pl).symm.trans el.symm))

omit [DecidableEq A] in
/-- Numbers of vertex and outgoing-arc visits in the paired passes, and of
retained entries indexed by an arc and either a vertex or the sink query. -/
theorem precomputation_counts (G : DAG A V) :
    (∑ _i : A, (G.order.map (fun a => 1 + (G.outgoing a).card)).sum) =
      Fintype.card A * (Fintype.card V + Fintype.card A) ∧
    Fintype.card (A × Option V) = Fintype.card A * (Fintype.card V + 1) := by
  simp only [sweep_visits, sum_const, card_univ, smul_eq_mul, Fintype.card_prod,
    Fintype.card_option, and_self]

omit [Fintype V] [Fintype A] in
/-- Extending a prefix adds one coefficient to each interaction entry.
The objective update uses the entry for the chosen arc before the update. -/
theorem extend_prefix (F : Costs A) {i : A} (p : G.Path s (G.src i) P) :
    (∀ j, F.cross (insert i P) j = F.q j i + F.cross P j) ∧
    F.value (insert i P) = F.value P + F.e i + F.cross P i := by
  have fresh : i ∉ P := fun hi => (G.forward i).not_ge (p.between hi).2
  refine ⟨fun j => sum_insert fresh, ?_⟩
  have h := F.split P {i} (by simpa using fresh)
  rw [show ({i} : Finset A) = insert i ∅ from rfl, union_insert, union_empty] at h
  simpa [Costs.cross, F.diag, add_assoc] using h

end DAG

/-! ## A family on which the cutoff cannot prune an exponential layer

Each of n+2 stages offers two parallel arcs. Only the last two stages cost
anything. Selecting a true arc there costs one, and selecting both false
arcs also costs one. The conditional bound on each false arc can instead
use a true arc at the other stage.
-/
namespace Parallel

abbrev Edge (n : ℕ) := Fin (n+2) × Bool
abbrev Node (n : ℕ) := Fin (n+3)

def chain (n : ℕ) : DAG (Edge n) (Node n) where
  src i := i.1.castSucc
  dst i := i.1.succ
  rank := Fin.val
  forward _ := Nat.lt_succ_self _

def charge (n : ℕ) : Costs (Edge n) where
  c := 0
  e i := if n ≤ i.1.val ∧ i.2 = true then 1 else 0
  q i j := if n ≤ i.1.val ∧ n ≤ j.1.val ∧ i.2 = false ∧ j.2 = false ∧ i.1 ≠ j.1
    then 1 else 0
  symm i j := by simp [and_left_comm, ne_comm]
  diag i := by simp

def route {n : ℕ} (x : ℕ → Bool) (a b : Node n) : Finset (Edge n) :=
  univ.filter fun i => a.val ≤ i.1.val ∧ i.1.val < b.val ∧ x i.1.val = i.2

variable {n : ℕ} {a b : Node n} {P : Finset (Edge n)}

private theorem route_path {n : ℕ} {a b : Node n} (x : ℕ → Bool) (ab : a ≤ b) :
    (chain n).Path a b (route x a b) := by
  rcases ab.eq_or_lt with same | lt
  · subst a
    have e : route x b b = ∅ := by
      ext i
      simp [route]
      omega
    rw [e]
    exact .nil _
  have start : a.val < n+2 := lt_of_lt_of_le lt (Nat.le_of_lt_succ b.isLt)
  let i : Edge n := (⟨a.val,start⟩, x a.val)
  have next : (chain n).dst i ≤ b := lt
  have step := DAG.Path.step (i := i) (route_path x next)
  have e : route x a b = insert i (route x ((chain n).dst i) b) := by
    ext j
    rw [route, route, mem_insert, mem_filter, mem_filter]
    simp only [mem_univ, true_and, chain, Fin.val_succ, i,
      Prod.ext_iff, Fin.ext_iff]
    constructor
    · rintro ⟨lo,hi,hx⟩
      rcases lo.eq_or_lt with eq | gap
      · exact .inl ⟨eq.symm, by rwa [eq, eq_comm]⟩
      · exact .inr ⟨gap,hi,hx⟩
    · rintro (⟨e,f⟩ | ⟨lo,hi,hx⟩)
      · rw [e,f]
        exact ⟨le_rfl,lt,rfl⟩
      · exact ⟨by omega,hi,hx⟩
  rw [e]
  exact step
termination_by b.val - a.val
decreasing_by
  change b.val - (a.val+1) < b.val - a.val
  change a.val < b.val at lt
  omega

private theorem stage (p : (chain n).Path a b P) {k : ℕ} (lo : a.val ≤ k) (hi : k < b.val) :
    ∃ i ∈ P, i.1.val = k := by
  induction p with
  | nil => omega
  | @step i _ _ _ ih =>
    change i.1.val ≤ k at lo
    rcases lo.eq_or_lt with eq | lt
    · exact ⟨i,mem_insert_self _ _,eq⟩
    · obtain ⟨j,hj,e⟩ := ih lt hi
      exact ⟨j,mem_insert_of_mem hj,e⟩

def finish (n : ℕ) : Node n := Fin.last (n+2)

theorem positive (p : (chain n).Path 0 (finish n) P) : 0 < (charge n).value P := by
  have pos (i : Edge n) (_ : i ∈ P) : 0 ≤ (charge n).e i := by
    simp only [charge]
    split <;> norm_num
  have pair (i j : Edge n) (_ : j ∈ P) : 0 ≤ (charge n).q i j := by
    simp only [charge]
    split <;> norm_num
  have nonneg (i : Edge n) (_ : i ∈ P) : 0 ≤ (charge n).cross P i := sum_nonneg (pair i)
  have unary := sum_nonneg pos
  have pairs := sum_nonneg nonneg
  rw [Costs.value, show (charge n).c = 0 from rfl]
  by_cases paid : ∃ i ∈ P, n ≤ i.1.val ∧ i.2 = true
  · obtain ⟨i,hi,h⟩ := paid
    have bound := single_le_sum pos hi
    rw [show (charge n).e i = 1 from ite_eq_left h] at bound
    linarith
  obtain ⟨i,hi,ei⟩ := stage p (k := n) (Nat.zero_le _) (Nat.lt_succ_of_lt (Nat.lt_succ_self _))
  obtain ⟨j,hj,ej⟩ := stage p (k := n+1) (Nat.zero_le _) (Nat.lt_succ_self _)
  have unpaid (k : Edge n) (hk : k ∈ P) (costly : n ≤ k.1.val) : k.2 = false := by
    by_contra! bad
    exact paid ⟨k,hk,costly,by simpa using bad⟩
  have forced : (charge n).q i j = 1 := by
    have il := ei.ge
    have jl : n ≤ j.1.val := by omega
    exact ite_eq_left ⟨il,jl,unpaid i hi il,unpaid j hj jl,by omega⟩
  have at_least := (single_le_sum (pair i) hj).trans (single_le_sum nonneg hi)
  rw [forced] at at_least
  linarith

private theorem conditional_le {i : Edge n}
    (hi : i ∈ route (fun _ => false) a (finish n)) :
    (chain n).conditional (charge n) a (finish n) i ≤ 0 := by
  let x := fun k => decide (k ≠ i.1.val)
  obtain ⟨lo,up,h⟩ := (mem_filter.mp hi).2
  have chosen : i ∈ route x a (finish n) :=
    mem_filter.mpr ⟨mem_univ _,lo,up,by simp [x,h.symm]⟩
  have p := route_path x (show a ≤ finish n from Fin.le_last _)
  apply (DAG.conditional_exact (charge n) p chosen).2.trans
  apply sum_nonpos
  intro j hj
  have same : j.2 = false → j.1 = i.1 := by
    intro f
    have e := (mem_filter.mp hj).2.2.2
    simp [x,f] at e
    exact Fin.ext e
  have no : (charge n).q i j = 0 :=
    ite_eq_right (fun z => z.2.2.2.2 (same z.2.2.2.1).symm)
  exact no.le

/-- At every prefix up to and including stage n, even an optimal
incumbent fails the integer cutoff. -/
theorem unprunable (p : (chain n).Path 0 a P) (ha : a.val ≤ n) :
    (∃ S, (chain n).Path a (finish n) S) ∧
    ∀ Q, (chain n).Path 0 (finish n) Q →
      (⌈(chain n).bound (charge n) P a (finish n)⌉ : ℝ) < (charge n).value Q := by
  have early (j : Edge n) (hj : j ∈ P) : j.1.val < n :=
    lt_of_lt_of_le (show j.1.val < a.val from (p.between hj).2) ha
  have zero (i : Edge n) : (charge n).cross P i = 0 := by
    refine sum_eq_zero fun j hj => ?_
    exact ite_eq_right (fun h => (early j hj).not_ge h.2.1)
  have unary : ∑ i ∈ P, (charge n).e i = 0 := by
    refine sum_eq_zero fun i hi => ?_
    exact ite_eq_right (fun h => (early i hi).not_ge h.1)
  have free : (charge n).value P = 0 := by
    rw [Costs.value, unary, sum_eq_zero (fun i _ => zero i)]
    simp [charge]
  have tail := route_path (fun _ => false) (show a ≤ finish n from Fin.le_last _)
  have bound : (chain n).bound (charge n) P a (finish n) ≤ 0 := by
    rw [DAG.bound, free, zero_add]
    apply (DAG.shortest _ tail).2.trans
    refine sum_nonpos fun i hi => ?_
    have unused : (charge n).e i = 0 := by
      have h : false = i.2 := (mem_filter.mp hi).2.2.2
      simp [charge, h.symm]
    rw [DAG.price, unused, zero, zero_add, zero_add]
    exact div_nonpos_of_nonpos_of_nonneg (conditional_le hi) (by norm_num)
  refine ⟨⟨_,tail⟩,fun Q hQ => lt_of_le_of_lt ?_ (positive hQ)⟩
  exact Int.cast_nonpos.mpr (Int.ceil_nonpos.mpr bound)

def layer (n : ℕ) : Node n := ⟨n,by omega⟩

/-- A graph with 2(n+2) arcs has at least 2^n distinct prefixes at one
layer. Every earlier prefix also fails the cutoff. -/
theorem exponential_layer (n : ℕ) :
    Fintype.card (Edge n) = (n+2)*2 ∧
    ∃ paths : Finset (Finset (Edge n)), paths.card = 2^n ∧
      ∀ P ∈ paths, (chain n).Path 0 (layer n) P ∧
        ∀ Q, (chain n).Path 0 (finish n) Q →
          (⌈(chain n).bound (charge n) P (layer n) (finish n)⌉ : ℝ) < (charge n).value Q := by
  let full (x : Fin n → Bool) (k : ℕ) := if hk : k < n then x ⟨k,hk⟩ else false
  let f (x : Fin n → Bool) := route (full x) 0 (layer n)
  have inj : Function.Injective f := by
    intro x y eq
    funext j
    let i : Edge n := (⟨j.val,by omega⟩, x j)
    have hx : i ∈ f x := mem_filter.mpr ⟨mem_univ _,Nat.zero_le _,j.isLt,
      by simp [full,i,j.isLt]⟩
    rw [eq] at hx
    have hy := (mem_filter.mp hx).2.2.2
    simpa [full,i,j.isLt] using hy.symm
  refine ⟨by simp [Edge, Fintype.card_prod], univ.image f, ?_, ?_⟩
  · rw [card_image_of_injective _ inj, card_univ, Fintype.card_fun, Fintype.card_fin,
      Fintype.card_bool]
  · intro P hp
    obtain ⟨x,_,rfl⟩ := mem_image.mp hp
    have p : (chain n).Path 0 (layer n) (f x) := route_path _ (Fin.zero_le _)
    exact ⟨p,(unprunable p le_rfl).2⟩

end Parallel
end Minlp.TransportFloor
