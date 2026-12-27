module

public import Minlp.ProvenOnehotTransportFloor

@[expose] public section

/-!
# Work of the conditional path bound

We charge distance and coefficient reads, writes, target tests, additions,
minima and the arithmetic in the prices. A weight has a value and its own
evaluation cost. Tables denote indexed arrays with one charge per access.
An adjacency list may give its arcs in any order, with no repetitions.
-/

noncomputable section
namespace Minlp.TransportFloor.DAG.Work
open Finset
open scoped Classical

variable {A V : Type*} (G : DAG A V)

/-- An undefined distance contributes no candidate. -/
def optMin (S : Finset A) (f : A → ℝ) : Option ℝ :=
  if h : S.Nonempty then some (S.inf' h f) else none

def improve (a : ℝ) : Option ℝ → Option ℝ
  | none => some a
  | some b => some (min a b)

private theorem insert_min (S : Finset A) (f : A → ℝ) (i : A) :
    optMin (insert i S) f = improve (f i) (optMin S f) := by
  by_cases h : S.Nonempty
  · rw [optMin, dite_eq_left (insert_nonempty _ _), inf'_insert h,
      optMin, dite_eq_left h, improve]
  · rw [not_nonempty_iff_eq_empty.mp h]
    simp [optMin, improve]

/-- Each arc costs two reads for its head and that vertex's distance.
Only a live successor requires a weight, an addition and a minimum. -/
def scan (w : A → ℝ × ℕ) (d : V → Option ℝ) : List A → Option ℝ × ℕ
  | [] => (none, 0)
  | i :: l =>
    let r := scan w d l
    match d (G.dst i) with
    | none => (r.1, r.2 + 2)
    | some z =>
      let p := w i
      (improve (p.1 + z) r.1, r.2 + 2 + p.2 + 2)

variable (w : A → ℝ × ℕ) {K : ℕ} (hw : ∀ i, (w i).2 ≤ K)

include hw in
theorem scan_spec (d : V → Option ℝ) (l : List A) :
    (scan G w d l).1 = optMin (l.toFinset.filter fun i => (d (G.dst i)).isSome)
      (fun i => (w i).1 + (d (G.dst i)).getD 0) ∧
      (scan G w d l).2 ≤ (K+4) * l.length := by
  induction l with
  | nil => simp [scan, optMin]
  | cons i l ih =>
    have limit := hw i
    cases h : d (G.dst i) with
    | none =>
      simp [scan, h, filter_insert, ih.1, Nat.mul_add]
      omega
    | some z =>
      simp [scan, h, filter_insert, insert_min, ih.1, Nat.mul_add]
      omega

variable [Fintype A]

structure Adjacency where
  arcs : V → List A
  unique : ∀ v, (arcs v).Nodup
  covers : ∀ v, (arcs v).toFinset = G.outgoing v

variable (adj : Adjacency G)

/-- Charge a target test and a table write, and for any other vertex
also retrieve and scan its adjacency list. -/
def visit (t a : V) (d : V → Option ℝ) : Option ℝ × ℕ :=
  if a = t then (some 0, 2) else
    let r := scan G w d (adj.arcs a)
    (r.1, r.2 + 3)

include hw in
theorem visit_spec (t a : V) (d : V → Option ℝ) :
    (visit G w adj t a d).1 = G.relax (fun i => (w i).1) t a d ∧
    (visit G w adj t a d).2 ≤ (K+4) * (1 + (G.outgoing a).card) := by
  have r := scan_spec G w hw d (adj.arcs a)
  have len := List.toFinset_card_of_nodup (adj.unique a)
  rw [adj.covers] at len
  rw [adj.covers, ← len] at r
  by_cases h : a = t
  · simp [visit, relax, h, Nat.mul_add]
    omega
  · simp only [visit, relax, ite_eq_right h, Nat.mul_add, Nat.mul_one]
    exact ⟨r.1, by omega⟩

variable [Fintype V]

/-- Process the suffix first, then update the current vertex. The initial
empty table takes one slot per vertex. -/
def walk (t : V) : List V → (V → Option ℝ) × ℕ
  | [] => (fun _ => none, Fintype.card V)
  | a :: l =>
    let r := walk t l
    let step := visit G w adj t a r.1
    (Function.update r.1 a step.1, r.2 + step.2)

include hw in
private theorem walk_list (t : V) (l : List V) :
    (walk G w adj t l).1 = G.sweep (fun i => (w i).1) t l ∧
    (walk G w adj t l).2 ≤ Fintype.card V +
      (K+4) * (l.map fun a => 1 + (G.outgoing a).card).sum := by
  induction l with
  | nil => simp [walk, sweep]
  | cons a l ih =>
    have step := visit_spec G w hw adj t a (walk G w adj t l).1
    refine ⟨?_, ?_⟩
    · simp only [walk, sweep, step.1]
      rw [ih.1]
    · simp only [walk, List.map_cons, List.sum_cons]
      rw [Nat.mul_add]
      omega

/-- During precomputation the same vertex step updates both tables. -/
def paired (b t : V) : List V → ((V → Option ℝ) × (V → Option ℝ)) × ℕ
  | [] => ((fun _ => none, fun _ => none), 2 * Fintype.card V)
  | a :: l =>
    let r := paired b t l
    let left := visit G w adj b a r.1.1
    let right := visit G w adj t a r.1.2
    ((Function.update r.1.1 a left.1, Function.update r.1.2 a right.1),
      r.2 + left.2 + right.2)

theorem paired_eq (b t : V) (l : List V) :
    paired G w adj b t l =
      (((walk G w adj b l).1, (walk G w adj t l).1),
        (walk G w adj b l).2 + (walk G w adj t l).2) := by
  induction l with
  | nil => simp [paired, walk, two_mul]
  | cons a l ih =>
    simp only [paired, walk, ih, Prod.mk.injEq, true_and]
    ac_rfl

/-! ## Independence of the topological order

The earlier distance proof uses nondecreasing ranks. Here it suffices
that each vertex comes before all its successors. This lets us use the
order from a linear traversal, without sorting the ranks.
-/

inductive Ready : List V → Prop
  | nil : Ready []
  | step {v : V} {l : List V} (tail : Ready l) (fresh : v ∉ l)
      (ahead : ∀ i, G.src i = v → G.dst i ∈ l) : Ready (v :: l)

omit [Fintype A] [Fintype V] in
theorem ready_unique {l : List V} (r : Ready G l) : l.Nodup := by
  induction r with
  | nil => exact .nil
  | step _ fresh _ ih => exact .cons fresh ih

omit [Fintype A] [Fintype V] in
private theorem ready_closed {l : List V} (r : Ready G l) (i : A) (h : G.src i ∈ l) :
    G.dst i ∈ l := by
  induction r with
  | nil => contradiction
  | step _ _ ahead ih =>
    exact List.mem_cons_of_mem _ ((List.mem_cons.mp h).elim (ahead i) ih)

omit [Fintype V] in
private theorem relax_congr (p : A → ℝ) (t v : V) (d e : V → Option ℝ)
    (eq : ∀ i, G.src i = v → d (G.dst i) = e (G.dst i)) :
    G.relax p t v d = G.relax p t v e := by
  have h : ((G.outgoing v).filter fun i => (d (G.dst i)).isSome) =
      ((G.outgoing v).filter fun i => (e (G.dst i)).isSome) := by
    refine filter_congr ?_
    intro i hi
    rw [eq i (mem_filter.mp hi).2]
  simp only [relax, h]
  split
  · rfl
  split
  next ne =>
    apply congrArg some
    refine inf'_congr ne rfl ?_
    intro i hi
    rw [eq i (mem_filter.mp (mem_filter.mp hi).1).2]
  · rfl

omit [Fintype V] in
private theorem fixed (p : A → ℝ) (t : V) {l : List V} (r : Ready G l) :
    ∀ v ∈ l, G.sweep p t l v = G.relax p t v (G.sweep p t l) := by
  induction r with
  | nil => simp
  | @step a l tail fresh ahead ih =>
    intro v hv
    have stable (i : A) (hi : G.src i = v) :
        G.sweep p t (a :: l) (G.dst i) = G.sweep p t l (G.dst i) := by
      have mem : G.dst i ∈ l := by
        rcases List.mem_cons.mp hv with h | h
        · exact ahead i (hi.trans h)
        · exact ready_closed G tail i (hi ▸ h)
      rw [sweep, Function.update_of_ne (show G.dst i ≠ a from
        fun eq => fresh (eq ▸ mem))]
    rw [relax_congr G p t v _ _ stable, sweep]
    by_cases eq : v = a
    · subst v
      rw [Function.update_self]
    · rw [Function.update_of_ne eq]
      exact ih v ((List.mem_cons.mp hv).resolve_left eq)

omit [Fintype A] [Fintype V] in
private theorem of_ranks {l : List V} (nd : l.Nodup)
    (sorted : l.Pairwise (fun i j => G.rank i ≤ G.rank j))
    (closed : ∀ i, G.src i ∈ l → G.dst i ∈ l) : Ready G l := by
  induction l with
  | nil => exact .nil
  | cons a l ih =>
    obtain ⟨first,rest⟩ := List.pairwise_cons.mp sorted
    have later (i : A) (h : G.src i ∈ a :: l) : G.dst i ∈ l := by
      have le : G.rank a ≤ G.rank (G.src i) := by
        rcases List.mem_cons.mp h with he | hm
        · rw [he]
        · exact first _ hm
      exact (List.mem_cons.mp (closed i h)).resolve_left
        fun e => (le.trans_lt (G.forward i)).ne (congrArg G.rank e.symm)
    obtain ⟨fresh,unique⟩ := List.nodup_cons.mp nd
    exact .step (ih unique rest (fun i hi => later i (List.mem_cons_of_mem a hi)))
      fresh (fun i hi => later i (by simp [hi]))

omit [Fintype A] in
private theorem rank_order : Ready G G.order := by
  have perm : G.order.Perm univ.toList := List.mergeSort_perm _ _
  refine of_ranks G (perm.symm.nodup univ.nodup_toList) ?_ (by simp [order])
  simpa only [order, decide_eq_true_eq] using List.pairwise_mergeSort
    (le := fun a b => decide (G.rank a ≤ G.rank b))
    (by simp only [decide_eq_true_eq]; exact fun _ _ _ => le_trans)
    (by simp only [Bool.or_eq_true, decide_eq_true_eq]; exact fun _ _ => le_total _ _)
    univ.toList

structure Topology where
  order : List V
  ready : Ready G order
  covers : ∀ v, v ∈ order

variable (top : Topology G)

theorem sweep_eq (p : A → ℝ) (t : V) :
    G.sweep p t top.order = G.sweep p t G.order := by
  have eq {l : List V} (r : Ready G l) :
      ∀ v ∈ l, G.sweep p t l v = G.sweep p t G.order v := by
    induction r with
    | nil => simp
    | @step a l _ fresh ahead ih =>
      intro v hv
      rw [sweep]
      by_cases same : v = a
      · subst v
        rw [Function.update_self, fixed G p t (rank_order G) a (by simp [order])]
        exact relax_congr G p t a _ _ fun i h => ih _ (ahead i h)
      · rw [Function.update_of_ne same]
        exact ih v ((List.mem_cons.mp hv).resolve_left same)
  exact funext fun v => eq top.ready v (top.covers v)

def weight (l : List V) := (l.map fun v => 1 + (G.outgoing v).card).sum

theorem topology_weight : weight G top.order = Fintype.card V + Fintype.card A := by
  have perm : top.order.Perm univ.toList :=
    (List.perm_ext_iff_of_nodup (ready_unique G top.ready) univ.nodup_toList).mpr
      (by simp [top.covers])
  have same : top.order.Perm G.order := perm.trans (List.mergeSort_perm _ _).symm
  exact (same.map _).sum_eq.trans (sweep_visits G)

include hw in
theorem ordered_walk (t : V) :
    (walk G w adj t top.order).1 = G.sweep (fun i => (w i).1) t G.order ∧
    (walk G w adj t top.order).2 ≤ Fintype.card V +
      (K+4) * (Fintype.card V + Fintype.card A) := by
  obtain ⟨result,cost⟩ := walk_list G w hw adj t top.order
  rw [← topology_weight G top]
  exact ⟨result.trans (sweep_eq G top _ t), cost⟩


/-! ## Obtaining the order in linear work -/

structure Schedule (V : Type*) where
  done : List V
  marked : V → Bool
  ops : ℕ

structure Good (s : Schedule V) : Prop where
  ready : Ready G s.done
  marks : ∀ v, s.marked v = true ↔ v ∈ s.done

/-- A completed vertex pays for its own update and later calls
on its outgoing arcs, including calls to already marked vertices. -/
structure Advances (todo : List V) (s r : Schedule V) : Prop where
  valid : Good G r
  old : ∀ v ∈ s.done, v ∈ r.done
  add : ∀ v ∈ todo, v ∈ r.done
  origin : ∀ v ∈ r.done, v ∈ s.done ∨ ∃ u ∈ todo, G.rank u ≤ G.rank v
  work : r.ops + 3 * weight G s.done ≤ s.ops + todo.length + 3 * weight G r.done

omit [Fintype V] in
private theorem compose {s m r : Schedule V} {v : V} {l : List V}
    (left : Advances G [v] s m) (right : Advances G l m r) :
    Advances G (v :: l) s r := by
  refine ⟨right.valid, fun u h => right.old _ (left.old u h), ?_, ?_, ?_⟩
  · intro u hu
    rcases List.mem_cons.mp hu with rfl | h
    · exact right.old _ (left.add u (by simp))
    · exact right.add _ h
  · intro u hu
    rcases right.origin u hu with h | ⟨w,hw,le⟩
    · rcases left.origin u h with old | ⟨w,hw,le⟩
      · exact .inl old
      · exact .inr ⟨w,List.mem_cons.mpr (.inl (List.mem_singleton.mp hw)),le⟩
    · exact .inr ⟨w,List.mem_cons_of_mem _ hw,le⟩
  · have h := left.work
    have k := right.work
    simp only [List.length_nil, List.length_cons] at h ⊢
    omega

/-- On a first visit, finish the successors, mark the vertex and
prepend it to the order. Charge the mark test, adjacency retrieval,
mark write and list insertion plus one head read per outgoing arc. -/
def expand (sub : List V → Schedule V → Schedule V) (s : Schedule V) (v : V) :=
  if s.marked v then {s with ops := s.ops + 1} else
    let next := (adj.arcs v).map G.dst
    let r := sub next s
    ⟨v :: r.done, Function.update r.marked v true, r.ops + 4 + next.length⟩

def dfs : ℕ → List V → Schedule V → Schedule V
  | 0, _, s => s
  | n+1, todo, s => todo.foldl (expand G adj (dfs n)) s

omit [Fintype V] in
private theorem expand_spec (sub : List V → Schedule V → Schedule V)
    (s : Schedule V) (valid : Good G s) (v : V)
    (recur : Advances G ((adj.arcs v).map G.dst) s (sub ((adj.arcs v).map G.dst) s)) :
    Advances G [v] s (expand G adj sub s v) := by
  rw [expand]
  split
  next seen =>
    refine ⟨⟨valid.ready,valid.marks⟩, fun _ h => h, ?_, fun _ h => .inl h, ?_⟩
    · simpa using (valid.marks v).mp seen
    · simp
  next unseen =>
    let l := (adj.arcs v).map G.dst
    let r := sub l s
    have out (i : A) : i ∈ adj.arcs v ↔ G.src i = v := by
      rw [← List.mem_toFinset, adj.covers]
      simp [outgoing]
    have fresh : v ∉ r.done := by
      intro h
      rcases recur.origin v h with old | ⟨u,hu,le⟩
      · exact unseen ((valid.marks v).mpr old)
      · obtain ⟨i,hi,rfl⟩ := List.mem_map.mp hu
        have lt := G.forward i
        rw [(out i).mp hi] at lt
        exact lt.not_ge le
    have ready : Ready G (v :: r.done) :=
      .step recur.valid.ready fresh fun i hi =>
        recur.add _ (List.mem_map.mpr ⟨i,(out i).mpr hi,rfl⟩)
    refine ⟨⟨ready,?_⟩, fun _ h => List.mem_cons_of_mem _ (recur.old _ h), ?_, ?_, ?_⟩
    · intro u
      by_cases e : u = v
      · simp [e]
      · simp [e, recur.valid.marks]
    · simp
    · intro u hu
      rcases List.mem_cons.mp hu with rfl | h
      · exact .inr ⟨u, by simp, le_rfl⟩
      rcases recur.origin u h with old | ⟨w,hw,le⟩
      · exact .inl old
      · obtain ⟨i,hi,rfl⟩ := List.mem_map.mp hw
        have lt := G.forward i
        rw [(out i).mp hi] at lt
        exact .inr ⟨v,by simp,lt.le.trans le⟩
    · have len := List.toFinset_card_of_nodup (adj.unique v)
      rw [adj.covers] at len
      have step := recur.work
      simp only [weight, List.map_cons, List.sum_cons, List.length_map,
        List.length_singleton] at step ⊢
      omega

omit [Fintype V] in
theorem dfs_spec {M : ℕ} (upper : ∀ v, G.rank v ≤ M) (n : ℕ)
    (todo : List V) (s : Schedule V) (valid : Good G s)
    (fuel : ∀ v ∈ todo, M < G.rank v + n) :
    Advances G todo s (dfs G adj n todo s) := by
  induction n generalizing todo s with
  | zero =>
    have h : todo = [] := by
      by_contra ne
      obtain ⟨v,hv⟩ := List.exists_mem_of_ne_nil _ ne
      exact (upper v).not_gt (by simpa using fuel v hv)
    subst todo
    exact ⟨valid,fun _ h => h,by simp,fun _ h => .inl h,by simp [dfs]⟩
  | succ n ih =>
    rw [dfs]
    induction todo generalizing s with
    | nil => exact ⟨valid,fun _ h => h,by simp,fun _ h => .inl h,by simp⟩
    | cons v l rest =>
      have sub := ih ((adj.arcs v).map G.dst) s valid (by
        intro u hu
        obtain ⟨i,hi,rfl⟩ := List.mem_map.mp hu
        have src : G.src i = v := by
          rw [← List.mem_toFinset, adj.covers] at hi
          exact (mem_filter.mp hi).2
        have lt := G.forward i
        rw [src] at lt
        have atv := fuel v (by simp)
        omega)
      have step := expand_spec G adj _ _ valid v sub
      exact compose G step (rest _ step.valid fun u hu => fuel u (List.mem_cons_of_mem _ hu))

/-- One rank read and comparison per vertex suffice to set a
recursion limit. Its size does not determine the number of visits. -/
def maxRank : List V → ℕ × ℕ
  | [] => (0,0)
  | v :: l =>
    let r := maxRank l
    (max (G.rank v) r.1, r.2 + 2)

omit [Fintype A] [Fintype V] in
theorem maxRank_spec (l : List V) :
    (∀ v ∈ l, G.rank v ≤ (maxRank G l).1) ∧ (maxRank G l).2 = 2 * l.length := by
  induction l with
  | nil => simp [maxRank]
  | cons v l ih =>
    refine ⟨?_, by simp [maxRank, ih.2, Nat.mul_add]⟩
    intro u h
    rcases List.mem_cons.mp h with rfl | hm
    · exact le_max_left _ _
    · exact (ih.1 u hm).trans (le_max_right _ _)

/-- Initialize the marks once and visit the vertices in any order. -/
def schedule :=
  let m := maxRank G univ.toList
  dfs G adj (m.1 + 1) univ.toList ⟨[],fun _ => false,m.2 + Fintype.card V⟩

theorem schedule_spec :
    Advances G univ.toList
      ⟨[],fun _ => false,(maxRank G univ.toList).2 + Fintype.card V⟩ (schedule G adj) := by
  have upper := (maxRank_spec G univ.toList).1
  exact dfs_spec G adj (fun v => upper v (by simp))
    ((maxRank G univ.toList).1 + 1) univ.toList
    ⟨[],fun _ => false,(maxRank G univ.toList).2 + Fintype.card V⟩
    ⟨.nil,by simp⟩ (by intro v _; omega)

def topology : Topology G :=
  ⟨(schedule G adj).done, (schedule_spec G adj).valid.ready,
    fun v => (schedule_spec G adj).add v (by simp)⟩

theorem order_work :
    (schedule G adj).ops ≤ 7 * Fintype.card V + 3 * Fintype.card A := by
  have h := (schedule_spec G adj).work
  change (schedule G adj).ops + 3 * weight G [] ≤
    (maxRank G univ.toList).2 + Fintype.card V +
    (univ : Finset V).toList.length + 3 * weight G (topology G adj).order at h
  rw [topology_weight, (maxRank_spec _ _).2, length_toList, card_univ] at h
  omega

/-! ## Computing the two conditional distances for each arc -/

variable (F : Costs A)

abbrev Row (V : Type*) := (V → Option ℝ) × Option ℝ

/-- Each weight is a single interaction lookup. In addition to the
paired pass, read both endpoints, retrieve and store the suffix distance. -/
def computeRow (t : V) (i : A) : Row V × ℕ :=
  let r := paired G (fun j => (F.q i j,1)) adj (G.src i) t top.order
  ((r.1.1, r.1.2 (G.dst i)), r.2 + 4)

theorem row_work (t : V) (i : A) :
    (computeRow G adj top F t i).1 = G.distances F t i ∧
    (computeRow G adj top F t i).2 ≤ 16 * (Fintype.card V + Fintype.card A) := by
  have pass := ordered_walk G (fun j => (F.q i j,1)) (K := 1) (fun _ => le_rfl) adj top
  have hn : 0 < Fintype.card V := Fintype.card_pos_iff.mpr ⟨t⟩
  dsimp only [computeRow]
  rw [paired_eq]
  refine ⟨?_, ?_⟩
  · rw [distances, pairSweep_eq]
    simp only [(pass (G.src i)).1, (pass t).1]
  · have left := (pass (G.src i)).2
    have right := (pass t).2
    dsimp only
    omega

structure Tables (A V : Type*) where
  data : A → Row V
  ops : ℕ
  retained : ℕ
  peak : ℕ

def blank : Tables A V := ⟨fun _ => (fun _ => none,none),0,0,0⟩

/-- Keep the first table as a row and release the second as soon as
its one required entry has been copied. Count one row pointer write.
The peak counts both working arrays and the copied entry together. -/
def collect (t : V) : List A → Tables A V
  | [] => blank
  | i :: l =>
    let old := collect t l
    let r := computeRow G adj top F t i
    ⟨Function.update old.data i r.1, old.ops + r.2 + 1,
      old.retained + (Fintype.card V + 1),
      max old.peak (old.retained + (2 * Fintype.card V + 1))⟩

theorem collect_spec (t : V) (l : List A) :
    (∀ i ∈ l, (collect G adj top F t l).data i = G.distances F t i) ∧
    (collect G adj top F t l).ops ≤ l.length * (17 * (Fintype.card V + Fintype.card A)) ∧
    (collect G adj top F t l).retained = l.length * (Fintype.card V + 1) ∧
    (collect G adj top F t l).peak ≤ l.length * (2 * Fintype.card V + 1) := by
  induction l with
  | nil => simp [collect,blank]
  | cons i l ih =>
    obtain ⟨data,cost,retained,peak⟩ := ih
    obtain ⟨row,work⟩ := row_work G adj top F t i
    have hn := Fintype.card_pos_iff.mpr (show Nonempty V from ⟨t⟩)
    simp only [collect, List.length_cons, Nat.succ_mul l.length]
    refine ⟨?_, by omega, by rw [retained], ?_⟩
    · intro j hj
      by_cases h : j = i
      · subst j
        rw [Function.update_self, row]
      · rw [Function.update_of_ne h]
        exact data j ((List.mem_cons.mp hj).resolve_left h)
    · have le := Nat.mul_le_mul_left l.length
        (show Fintype.card V + 1 ≤ 2 * Fintype.card V + 1 by omega)
      exact max_le (by omega) (by omega)

/-- If there are no arcs, no order or working arrays are needed. -/
def precompute (t : V) : Tables A V :=
  if Fintype.card A = 0 then blank else
    let r := collect G adj (topology G adj) F t univ.toList
    { r with ops := r.ops + (schedule G adj).ops }

/-- The operation count includes construction of the topological order.
Space here counts distance cells, including the temporary sink arrays. -/
theorem precompute_work (t : V) :
    (precompute G adj F t).data = G.distances F t ∧
    (precompute G adj F t).ops ≤ 24 * Fintype.card A * (Fintype.card V + Fintype.card A) ∧
    (precompute G adj F t).retained = Fintype.card A * (Fintype.card V + 1) ∧
    (precompute G adj F t).peak ≤ 3 * Fintype.card A * Fintype.card V := by
  rw [precompute]
  split
  next empty =>
    have := Fintype.card_eq_zero_iff.mp empty
    refine ⟨funext fun i => isEmptyElim i, ?_⟩
    simp [blank]
  next live =>
    have spec := collect_spec G adj (topology G adj) F t univ.toList
    simp only [length_toList, card_univ, mem_toList, mem_univ, forall_true_left] at spec
    obtain ⟨data,cost,retained,peak⟩ := spec
    refine ⟨funext data, ?_, retained, ?_⟩
    · have prep := order_work G adj
      have absorb := Nat.mul_le_mul_right (Fintype.card V + Fintype.card A)
        (show 1 ≤ Fintype.card A by omega)
      dsimp only
      rw [Nat.mul_assoc]
      rw [mul_left_comm (Fintype.card A) 17] at cost
      omega
    · have hn := Fintype.card_pos_iff.mpr (show Nonempty V from ⟨t⟩)
      refine peak.trans ((Nat.mul_le_mul_left _ (show 2 * Fintype.card V + 1 ≤
        3 * Fintype.card V by omega)).trans_eq ?_)
      ring

/-! ## Reusing the prefix and distance tables -/

structure State (A : Type*) where
  value : ℝ
  interaction : A → ℝ

def state (P : Finset A) : State A := ⟨F.value P, F.cross P⟩

omit [Fintype A] in
theorem initial : state F ∅ = ⟨F.c,fun _ => 0⟩ := by
  simp [state, Costs.value]
  funext i
  simp [Costs.cross]

/-- Read the old interaction and a coefficient, add them and write
the new entry. Each arc occurs exactly once in the full traversal. -/
def extendTable (s : State A) (i : A) : List A → (A → ℝ) × ℕ
  | [] => (fun _ => 0,0)
  | j :: l =>
    let r := extendTable s i l
    (Function.update r.1 j (F.q j i + s.interaction j), r.2 + 4)

omit [Fintype A] in
theorem extendTable_spec (s : State A) (i : A) (l : List A) :
    (∀ j ∈ l, (extendTable F s i l).1 j = F.q j i + s.interaction j) ∧
    (extendTable F s i l).2 = 4 * l.length := by
  induction l with
  | nil => simp [extendTable]
  | cons k l ih =>
    refine ⟨?_, by simp [extendTable, ih.2, Nat.mul_add]⟩
    intro j h
    by_cases e : j = k
    · simp [e,extendTable]
    · simp only [extendTable, Function.update_of_ne e]
      exact ih.1 _ ((List.mem_cons.mp h).resolve_left e)

/-- The scalar update takes two indexed reads and two additions. -/
def extend (s : State A) (i : A) : State A × ℕ :=
  let r := extendTable F s i univ.toList
  (⟨s.value + F.e i + s.interaction i,r.1⟩,r.2 + 4)

variable [DecidableEq A]

omit [Fintype V] in
theorem extend_work {P : Finset A} {a : V} {i : A} (p : G.Path a (G.src i) P) :
    (extend F (state F P) i).1 = state F (insert i P) ∧
    (extend F (state F P) i).2 ≤ 8 * Fintype.card A := by
  obtain ⟨cross,value⟩ := extend_prefix F p
  obtain ⟨table,cost⟩ := extendTable_spec F (state F P) i univ.toList
  refine ⟨?_, ?_⟩
  · simp only [extend, state, value, State.mk.injEq, true_and]
    exact funext fun j => (table j (by simp)).trans (cross j).symm
  · have pos : 0 < Fintype.card A := Fintype.card_pos_iff.mpr ⟨i⟩
    rw [length_toList, card_univ] at cost
    dsimp only [extend]
    omega

/-- Read a row pointer and the two distances. If both are present,
read the linear and prefix coefficients and use four arithmetic operations. -/
def quote (cache : Tables A V) (s : State A) (a : V) (i : A) : ℝ × ℕ :=
  let row := cache.data i
  match row.1 a, row.2 with
  | some x, some y => (F.e i + s.interaction i + (x+y)/2, 9)
  | _, _ => (0, 3)

omit [Fintype A] [Fintype V] [DecidableEq A] in
theorem quote_work (cache : Tables A V) (s : State A) (a : V) (i : A) :
    (quote F cache s a i).2 ≤ 9 := by
  dsimp only [quote]
  split <;> norm_num

/-- Return no bound when the suffix cannot reach the sink. -/
def evaluate (cache : Tables A V) (s : State A) (a t : V) : Option ℝ × ℕ :=
  let r := walk G (quote F cache s a) adj t top.order
  match r.1 a with
  | none => (none,r.2 + 1)
  | some z => (some (s.value + z), r.2 + 2)

/-- One pass, using the precomputed rows and the current prefix state.
The returned bound is exactly the one used by the search. -/
theorem bound_work (P : Finset A) (a t : V) :
    let cache := precompute G adj F t
    let result := evaluate G adj top F cache (state F P) a t
    result.1 = (if ∃ S, G.Path a t S then some (G.bound F P a t) else none) ∧
    result.2 ≤ 16 * (Fintype.card V + Fintype.card A) := by
  let cache := precompute G adj F t
  have prices : (fun i => (quote F cache (state F P) a i).1) = G.tablePrice F P a t := by
    funext i
    simp only [quote, cache, (precompute_work G adj F t).1, state, tablePrice]
    cases (G.distances F t i).1 a <;> cases (G.distances F t i).2 <;> rfl
  obtain ⟨result,cost⟩ := ordered_walk G _ (quote_work F cache (state F P) a) adj top t
  rw [prices] at result
  dsimp only [cache] at cost
  have pos : 0 < Fintype.card V := Fintype.card_pos_iff.mpr ⟨t⟩
  dsimp only [evaluate]
  rw [result]
  by_cases live : ∃ S, G.Path a t S
  · obtain ⟨S,p⟩ := live
    rw [sweep_bound F P p, ite_eq_left ⟨S,p⟩]
    refine ⟨?_, ?_⟩
    · simp [state]
    · dsimp only
      omega
  · rw [sweep_exact, target, ite_eq_right live, ite_eq_right live]
    exact ⟨rfl,by dsimp only; omega⟩

end Minlp.TransportFloor.DAG.Work
