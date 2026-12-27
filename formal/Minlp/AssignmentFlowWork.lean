module

public import Minlp.ProvenAssignmentFlow
public import Minlp.ShortestPathWork

@[expose] public section

/-!
# Exact-operation bounds for assignment flow

Both searches use the current residual graph with real costs. Dijkstra
uses the reduced weights. Bellman–Ford uses signed weights and runs once
more from the set of all vertices to obtain the prices. Every run charges
the arithmetic and indexed table operations of the actual searches,
potential scans, and returned path updates. Heap operations have a separate
tariff. The counts concern exact operations, without a bound on bit lengths.
-/

noncomputable section
namespace Minlp.AssignmentFlow.RealModel
open Model (Vertex source sink group count)
open Finset ShortestAugment ShortestPathWork
open scoped Classical

variable {I G : Type*} [Fintype I] (D : RealModel I G)

local instance (priority := high) : DecidableEq D.Arc := fun _ _ => Classical.propDecidable _

def graph (f : Finset D.Arc) (π : Vertex I G → ℝ) : Graph (Vertex I G) D.Arc where
  tail := D.shape.network.tail f
  head := D.shape.network.head f
  weight e := D.residual f e + π (D.shape.network.tail f e) - π (D.shape.network.head f e)

variable {D} {f P : Finset D.Arc} {π : Vertex I G → ℝ} {x y : Vertex I G}
  {T : Table (Vertex I G) D.Arc} {p : List D.Arc} {d : ℝ}

private theorem trail_route (π : Vertex I G → ℝ) (h : D.shape.network.Trail f x y P) :
    ∃ q, (D.graph f π).Route x y q (D.price f P + π x - π y) := by
  induction h with
  | nil => exact ⟨[],by simp [price]; exact .nil⟩
  | @snoc e P _ fresh ih =>
    obtain ⟨q,hq⟩ := ih
    refine ⟨e::q,?_⟩
    have eq : D.price f (insert e P) + π x - π (D.shape.network.head f e) =
        D.price f P + π x - π (D.shape.network.tail f e) + (D.graph f π).weight e := by
      simp only [price,sum_insert fresh,graph]
      ring
    rw [eq]
    exact .snoc e hq

private theorem route_trail (h : (D.graph f π).Route x y p d)
    (nd : (p.map (D.graph f π).head ++ [x]).Nodup) :
    D.shape.network.Trail f x y p.toFinset ∧ d = D.price f p.toFinset + π x - π y := by
  induction h with
  | nil => exact ⟨.nil,by simp [price]⟩
  | @snoc e p d _ ih =>
    obtain ⟨hne,nd⟩ := List.nodup_cons.mp nd
    have fresh : e ∉ p.toFinset := fun he => hne
      (List.mem_append_left _ (List.mem_map_of_mem (List.mem_toFinset.mp he)))
    obtain ⟨path,eq⟩ := ih nd
    rw [List.toFinset_cons]
    refine ⟨path.snoc fresh,?_⟩
    rw [eq]
    simp only [price,sum_insert fresh,graph]
    ring

private theorem chosen {ψ : Vertex I G → ℝ}
    (ok : (D.graph f π).Sound {source} ψ T)
    (best : (D.graph f π).Complete {source} T) (hit : T sink = some (d,p)) :
    D.shortest f p.toFinset ∧ (D.graph f π).Route source sink p d := by
  obtain ⟨x,hx,path,nd,_⟩ := ok _ _ _ hit
  rw [mem_singleton] at hx
  subst x
  obtain ⟨trail,eq⟩ := route_trail path nd
  refine ⟨⟨trail,fun Q hQ => ?_⟩,path⟩
  obtain ⟨q,hq⟩ := trail_route π hQ
  obtain ⟨a,r,ha,le⟩ := best _ (mem_singleton_self _) _ _ _ hq
  change T sink = some (a,r) at ha
  change a ≤ D.price f Q + π source - π sink at le
  rw [hit,Option.some.injEq,Prod.mk.injEq] at ha
  rw [← ha.1,eq] at le
  linarith

private theorem hit_sink (best : (D.graph f π).Complete {source} T)
    (reach : D.shape.network.Reach f sink) :
    ∃ d p, T sink = some (d,p) := by
  obtain ⟨P,path⟩ := reach
  obtain ⟨q,hq⟩ := trail_route π path
  obtain ⟨d,p,hit,_⟩ := best _ (mem_singleton_self _) _ _ _ hq
  exact ⟨d,p,hit⟩

private theorem flip (ok : D.valid f π)
    (tight : ∀ e ∈ P, (D.graph f π).weight e = 0) :
    D.valid (Network.push f P) π := by
  intro e
  by_cases he : e ∈ P
  · have h := tight e he
    by_cases hf : e ∈ f <;>
      simp [graph,residual,Network.tail,Network.head,Network.push,he,hf] at h ⊢ <;> linarith
  by_cases hf : e ∈ f <;> simpa [residual,Network.tail,Network.head,Network.push,he,hf] using ok e

section Update

/-- Maximum of zero and the values in the indexed array. In a Dijkstra
search, unreachable vertices contribute zero, the distance at the source. -/
def peak {V : Type*} (T : V → ℝ) : List V → ShortestPathWork.Run ℝ
  | [] => ⟨0,0⟩
  | y::ys =>
    let r := peak T ys
    ⟨max (T y) r.val,r.steps+1⟩

private theorem peak_steps {V : Type*} (T : V → ℝ) (l : List V) :
    (peak T l).steps = l.length := by
  induction l <;> simp_all [peak]

private theorem peak_le {V : Type*} (T : V → ℝ) (l : List V) (y : V) (mem : y ∈ l) :
    T y ≤ (peak T l).val := by
  induction l with
  | nil => simp at mem
  | cons a l ih =>
    rcases List.mem_cons.mp mem with rfl | old
    · exact le_max_left ..
    exact le_max_of_le_right (ih old)

variable {V E : Type*} [Fintype V]

def extend (T : Table V E) (y : V) : ℝ :=
  ((T y).getD ((peak (Graph.key T) univ.toList).val,[])).1

private theorem extend_eq {T : Table V E} {p : List E} {y : V} (h : T y = some (d,p)) :
    extend T y = d := by simp [extend,h]

private theorem extend_valid {L : Graph V E} {T : Table V E} {S : Finset V} {ψ : V → ℝ}
    (nn : ∀ e, 0 ≤ L.weight e)
    (ok : L.Sound S ψ T) (best : L.Complete S T) : L.Valid (extend T) := by
  intro e
  cases hit : T (L.tail e) with
  | none =>
    have le : extend T (L.head e) ≤ (peak (Graph.key T) univ.toList).val := by
      cases h : T (L.head e) with
      | none => simp [extend,h]
      | some a =>
        simpa [Graph.key,extend,h] using peak_le (Graph.key T) univ.toList (L.head e) (by simp)
    exact le.trans (by simpa [extend,hit] using nn e)
  | some a =>
    obtain ⟨d,p⟩ := a
    obtain ⟨x,hx,path,_⟩ := ok _ _ _ hit
    obtain ⟨b,q,hq,le⟩ := best x hx _ _ _ (.snoc e path)
    rwa [extend_eq hit,extend_eq hq]

omit [Fintype V] in
private theorem tight_path {L : Graph V E} {u : V → ℝ} {x y : V} {p : List E}
    (ok : L.Valid u) (start : u x ≤ 0)
    (path : L.Route x y p d) :
    u y ≤ d ∧ (d ≤ u y → ∀ e ∈ p, u (L.head e) = u (L.tail e) + L.weight e) := by
  induction path with
  | nil => exact ⟨start,by simp⟩
  | @snoc e p d _ ih =>
    have le := ok e
    constructor
    · linarith [ih.1]
    intro z a ha
    rcases List.mem_cons.mp ha with rfl | mem
    · linarith [ih.1]
    exact ih.2 (by linarith) _ mem

end Update

variable [Fintype G]

private theorem updated (hp : D.valid f π)
    (ok : (D.graph f π).Sound {source} 0 T)
    (best : (D.graph f π).Complete {source} T) (hit : T sink = some (d,p)) :
    D.valid (Network.push f p.toFinset) (π + extend T) := by
  have upper := extend_valid (L := D.graph f π) hp ok best
  have prior : D.valid f (π + extend T) := by
    intro e
    have h := upper e
    simp only [graph,Pi.add_apply] at h ⊢
    linarith
  obtain ⟨a,q,hq,le⟩ := best source (mem_singleton_self _) _ _ _ .nil
  have first : extend T source ≤ 0 := by rwa [extend_eq hq]
  have tight := (tight_path upper first (chosen ok best hit).2).2 (extend_eq hit).ge
  apply flip prior
  intro e he
  have eq := tight e (List.mem_toFinset.mp he)
  simp only [graph,Pi.add_apply] at eq ⊢
  linarith

omit [Fintype G] in
private theorem signed_valid (hp : D.valid f π) : (D.graph f 0).Valid π := by
  intro e
  simpa [graph,add_comm] using hp e

private theorem recovered (hp : D.valid f π) :
    D.valid f (Graph.key ((D.graph f 0).bellman univ).val) := by
  obtain ⟨ok,best,_⟩ := Graph.bellman_spec (signed_valid hp) univ
  intro e
  obtain ⟨d,p,hp,_⟩ := best (D.shape.network.tail f e) (mem_univ _) _ _ _ .nil
  obtain ⟨x,hx,path,_⟩ := ok _ _ _ hp
  obtain ⟨c,q,hq,le⟩ := best x hx _ _ _ (.snoc e path)
  change ((D.graph f 0).bellman univ).val (D.shape.network.head f e) = some (c,q) at hq
  simp only [Graph.key,hp,hq,Option.getD_some]
  simpa [graph,add_comm] using le

section Initialization

abbrev Choice (D : RealModel I G) := Σ i, ↥(D.allowed i)

/-- One update to a group minimum for every allowed choice. -/
def minima (D : RealModel I G) : List D.Choice → ShortestPathWork.Run (G → ℝ)
  | [] => ⟨0,Fintype.card G⟩
  | a::l =>
    let r := minima D l
    let g := a.2.val
    ⟨Function.update r.val g (min (r.val g) (D.unary a.1 g)),r.steps + 1⟩

omit [Fintype I] in
private theorem minima_spec (D : RealModel I G) (l : List D.Choice) :
    (∀ a ∈ l, (D.minima l).val a.2.val ≤ D.unary a.1 a.2.val) ∧
    (D.minima l).steps = Fintype.card G + l.length := by
  induction l with
  | nil => simp [minima]
  | cons a l ih =>
    refine ⟨fun b hb => ?_,by simp [minima,ih.2,add_assoc]⟩
    rcases List.mem_cons.mp hb with rfl | old
    · simp [minima]
    have le := ih.1 b old
    by_cases eq : b.2.val = a.2.val
    · simp only [minima,eq,Function.update_self] at le ⊢
      exact min_le_of_left_le le
    simpa [minima,Function.update_of_ne eq] using le

def initial (D : RealModel I G) : ShortestPathWork.Run (Vertex I G → ℝ) :=
  let r := D.minima univ.toList
  let s := peak (-r.val) univ.toList
  ⟨Sum.elim (fun _ => 0) (Sum.elim (fun _ => 0) (Sum.elim r.val (fun _ => -s.val))),
    r.steps + s.steps + Fintype.card (Vertex I G)⟩

theorem initial_spec (D : RealModel I G) :
    D.valid ∅ D.initial.val ∧ D.initial.steps ≤
      3 * (Fintype.card (Vertex I G) + Fintype.card D.Arc) := by
  have h := D.minima_spec univ.toList
  constructor
  · intro e
    rcases e with i | (a | ⟨g,j⟩)
    · simp [residual,Network.head,Network.tail,Model.network,cost,initial,source,Model.item]
    · simpa [residual,Network.head,Network.tail,Model.network,cost,initial,Model.item,group] using
        h.1 a (by simp)
    have le := peak_le (-(D.minima univ.toList).val)
      univ.toList g (by simp)
    simp only [Pi.neg_apply] at le
    have nn : 0 ≤ D.pair g * j.val := mul_nonneg (D.nonneg g) (Nat.cast_nonneg _)
    simp [residual,Network.head,Network.tail,Model.network,cost,initial,group,sink]
    linarith
  · simp only [initial,peak_steps,h.2,length_toList,card_univ,Choice,Fintype.card_sigma,
      Fintype.card_coe,Arc,D.shape.sizes.1,D.shape.sizes.2]
    omega

end Initialization

inductive Method
  | heap (H : ℕ)
  | bellman

def Method.allowance (m : Method) (n a : ℕ) : ℕ :=
  match m with
  | .heap h => 6 * (n+a) * (1+h)
  | .bellman => (n+2) * (n+a)

abbrev State (D : RealModel I G) := Finset D.Arc × (Vertex I G → ℝ)

/-- Mark the returned path by following its pointers, and toggle the
marked bits in a pass over the arcs. -/
def send (D : RealModel I G) (f : Finset D.Arc) (T : Table (Vertex I G) D.Arc) :
    ShortestPathWork.Run (Finset D.Arc) :=
  let p := ((T sink).getD (0,[])).2
  ⟨Network.push f p.toFinset,p.length + Fintype.card D.Arc⟩

/-- The Dijkstra update computes the maximum once and adds the increments
in a second linear pass. The other branch needs no potentials. -/
def advance (D : RealModel I G) (m : Method) (s : D.State) :
    ShortestPathWork.Run D.State :=
  match m with
  | .heap H =>
    let r := (D.graph s.1 s.2).dijkstra H {source}
    let u := D.send s.1 r.val
    let a := peak (Graph.key r.val) univ.toList
    let π' := fun v => s.2 v + ((r.val v).getD (a.val,[])).1
    ⟨(u.val,π'),r.steps + u.steps + a.steps + Fintype.card (Vertex I G)⟩
  | .bellman =>
    let r := (D.graph s.1 0).bellman {source}
    let u := D.send s.1 r.val
    ⟨(u.val,0),r.steps + u.steps⟩

def progress (D : RealModel I G) (m : Method) (n : ℕ) (s : D.State) :=
  D.Run n s.1 ∧ ∀ H, m = .heap H → D.valid s.1 s.2

private theorem advance_spec {n : ℕ} {s : D.State} {m : Method} (ok : D.progress m n s)
    (lt : n < Fintype.card I) :
    D.progress m (n+1) (D.advance m s).val ∧
    (D.advance m s).steps ≤ m.allowance (Fintype.card (Vertex I G)) (Fintype.card D.Arc) := by
  have opt := D.ssp.2 _ _ ok.1
  obtain ⟨g,hg⟩ := D.network_exists
  have reach := Network.reach_of_larger opt.1 hg.1 lt
  cases m with
  | heap H =>
    have hp := ok.2 H rfl
    obtain ⟨good,best,le⟩ := Graph.dijkstra_spec (G := D.graph s.1 s.2) hp H {source}
    obtain ⟨d,p,hit⟩ := hit_sink best reach
    have size := good.length hit
    simp only [advance,send,hit,Option.getD_some,peak_steps,length_toList,card_univ,
      Method.allowance]
    refine ⟨⟨ok.1.step (chosen good best hit).1,fun _ _ => updated hp good best hit⟩,?_⟩
    rw [Nat.mul_assoc,Nat.mul_add _ 1,Nat.mul_one] at le ⊢
    omega
  | bellman =>
    obtain ⟨ψ,hψ⟩ := potentials opt
    obtain ⟨good,best,eq⟩ := Graph.bellman_spec (signed_valid hψ) {source}
    obtain ⟨d,p,hit⟩ := hit_sink best reach
    have size := good.length hit
    simp only [advance,send,hit,Option.getD_some,eq,Method.allowance]
    refine ⟨⟨ok.1.step (chosen good best hit).1,by simp⟩,?_⟩
    have le := Nat.mul_le_mul_right (Fintype.card (Vertex I G) + Fintype.card D.Arc)
      (Nat.sub_le (Fintype.card (Vertex I G)) 1)
    rw [Nat.add_mul]
    omega

/-- One unit is sent on each iteration. Arc setup and the zero flow
are charged on entry. -/
def solve (D : RealModel I G) (m : Method) : ℕ → ShortestPathWork.Run D.State
  | 0 =>
    let r := match m with
      | .heap _ => D.initial
      | .bellman => ⟨0,0⟩
    ⟨(∅,r.val),Fintype.card D.Arc + r.steps⟩
  | n+1 =>
    let r := solve D m n
    let a := D.advance m r.val
    ⟨a.val,r.steps + a.steps⟩

theorem solve_spec (D : RealModel I G) (m : Method) (n : ℕ) (hn : n ≤ Fintype.card I) :
    D.progress m n (D.solve m n).val ∧
    (D.solve m n).steps ≤ 4 * (Fintype.card (Vertex I G) + Fintype.card D.Arc) +
      n * m.allowance (Fintype.card (Vertex I G)) (Fintype.card D.Arc) := by
  induction n with
  | zero =>
    cases m with
    | heap H =>
      refine ⟨⟨.start,fun _ _ => D.initial_spec.1⟩,?_⟩
      have le := D.initial_spec.2
      simp only [solve,zero_mul]
      omega
    | bellman =>
      refine ⟨⟨.start,by simp⟩,?_⟩
      simp only [solve,zero_mul]
      omega
  | succ n ih =>
    obtain ⟨ok,le⟩ := ih (by omega)
    obtain ⟨next,work⟩ := advance_spec ok hn
    refine ⟨next,?_⟩
    rw [solve,Nat.succ_mul n]
    exact (Nat.add_le_add le work).trans_eq (Nat.add_assoc ..)

def finish (D : RealModel I G) (m : Method) : ShortestPathWork.Run D.State :=
  let r := D.solve m (Fintype.card I)
  match m with
  | .heap _ => r
  | .bellman =>
    let u := (D.graph r.val.1 0).bellman univ
    ⟨(r.val.1,Graph.key u.val),r.steps + u.steps + Fintype.card (Vertex I G)⟩

theorem finish_spec (D : RealModel I G) (m : Method) :
    D.optimal (Fintype.card I) (D.finish m).val.1 ∧
    D.valid (D.finish m).val.1 (D.finish m).val.2 ∧
    ∃ x, Model.Decodes (M := D.shape) (D.finish m).val.1 x ∧
      D.Certificate x (prices (D.finish m).val.2) := by
  have ok := (D.solve_spec m _ le_rfl).1
  have opt := D.ssp.2 _ _ ok.1
  have h : D.optimal (Fintype.card I) (D.finish m).val.1 ∧
      D.valid (D.finish m).val.1 (D.finish m).val.2 := by
    cases m with
    | heap H => exact ⟨opt,ok.2 H rfl⟩
    | bellman =>
      obtain ⟨π,hp⟩ := potentials opt
      exact ⟨opt,recovered hp⟩
  obtain ⟨x,dx⟩ := Model.decode h.1.1
  exact ⟨h.1,h.2,x,dx,prices_from_potentials dx h.2⟩

private theorem sparse_enough (D : RealModel I G) (used : ∀ g, ∃ i, g ∈ D.allowed i)
    (pos : 1 ≤ Fintype.card I) :
    2 ≤ Fintype.card (Vertex I G) ∧
    Fintype.card (Vertex I G) + Fintype.card D.Arc ≤ 5 * Fintype.card D.Arc := by
  obtain ⟨eq,le⟩ := D.check_size used
  have sizes := D.shape.sizes
  change Fintype.card D.Check ≤ 2 * Fintype.card D.shape.Arc at le
  change 2 ≤ Fintype.card (Vertex I G) ∧ Fintype.card (Vertex I G) + Fintype.card D.shape.Arc ≤ 5 * Fintype.card D.shape.Arc
  omega

/-- With a binary indexed heap take H proportional to one plus the
binary logarithm of the vertex count. The bound includes initialization. -/
theorem heap_work (D : RealModel I G) (used : ∀ g, ∃ i, g ∈ D.allowed i)
    (pos : 1 ≤ Fintype.card I) (H : ℕ) :
    (D.finish (.heap H)).steps ≤ 50 * Fintype.card I * Fintype.card D.Arc * (1+H) := by
  have size := (D.sparse_enough used pos).2
  have le := (D.solve_spec (.heap H) _ le_rfl).2
  let n := Fintype.card I
  let a := Fintype.card D.Arc
  have bound : (D.finish (.heap H)).steps ≤ 4 * (5*a) + n*(6*(5*a)*(1+H)) :=
    le.trans (Nat.add_le_add (Nat.mul_le_mul_left _ size)
      (Nat.mul_le_mul_left _ (Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ size))))
  have enough : 4 * (5*a) ≤ n * (4*(5*a)*(1+H)) := by
    have h := Nat.mul_le_mul pos (Nat.mul_le_mul_left (4*(5*a)) (Nat.le_add_right 1 H))
    simpa [n] using h
  exact bound.trans ((Nat.add_le_add_right enough _).trans_eq (by unfold n a; ring))

/-- The additional all-vertices Bellman–Ford run and the final potential
readout are included. There is no heap in this bound. -/
theorem bellman_work (D : RealModel I G) (used : ∀ g, ∃ i, g ∈ D.allowed i)
    (pos : 1 ≤ Fintype.card I) :
    (D.finish .bellman).steps ≤
      30 * Fintype.card I * Fintype.card (Vertex I G) * Fintype.card D.Arc := by
  let n := Fintype.card I
  let v := Fintype.card (Vertex I G)
  let a := Fintype.card D.Arc
  obtain ⟨large,size⟩ := D.sparse_enough used pos
  obtain ⟨ok,le⟩ := D.solve_spec .bellman _ le_rfl
  obtain ⟨ψ,hψ⟩ := potentials (D.ssp.2 _ _ ok.1)
  have eq := (Graph.bellman_spec (signed_valid hψ) univ).2.2
  have bound : (D.finish .bellman).steps ≤ 4*(v+a) + n*((v+2)*(v+a)) +
      (v + (v-1)*(v+a)) + v := by
    simp only [finish,eq]
    exact Nat.add_le_add_right (Nat.add_le_add_right le _) _
  have h1 : 4*(v+a) ≤ (2*v)*(v+a) :=
    Nat.mul_le_mul_right _ (by change 2 ≤ v at large; omega)
  have h2 : v + (v-1)*(v+a) + v ≤ (2*v)*(v+a) := by
    have hv : v+2 ≤ 2*v := by change 2 ≤ v at large; omega
    refine le_trans ?_ (Nat.mul_le_mul_right _ hv)
    have le' := Nat.mul_le_mul_right (v+a) (Nat.sub_le v 1)
    rw [Nat.add_mul]
    omega
  have h3 : (2*v)*(v+a) ≤ n*((2*v)*(v+a)) := by
    simpa [n] using (Nat.mul_le_mul_right ((2*v)*(v+a)) pos)
  have h4 : n*((v+2)*(v+a)) ≤ n*((2*v)*(v+a)) :=
    Nat.mul_le_mul_left _ (Nat.mul_le_mul_right _ (by change 2 ≤ v at large; omega))
  have b : (D.finish .bellman).steps ≤ n*((6*v)*(v+a)) := by
    rw [show n*((6*v)*(v+a)) = 3*(n*((2*v)*(v+a))) by ring]
    omega
  refine b.trans ((Nat.mul_le_mul_left n (Nat.mul_le_mul_left (6*v) size)).trans ?_)
  change n*(6*v*(5*a)) ≤ 30*n*v*a
  exact le_of_eq (by ring)

section Check

structure Tally (G : Type*) where
  cap : G → ℕ
  num : G → ℕ
  passed : Bool

/-- The unary test and the two counters use the same array entry.
Only the group of the current choice changes. -/
def tally (D : RealModel I G) (x : I → G) (p : G → ℝ) :
    List D.Choice → ShortestPathWork.Run (Tally G)
  | [] => ⟨⟨0,0,true⟩,Fintype.card G⟩
  | a::l =>
    let r := tally D x p l
    let g := a.2.val
    let c := Function.update r.val.cap g (r.val.cap g + 1)
    let k := Function.update r.val.num g (r.val.num g + if x a.1 = g then 1 else 0)
    let test := decide (D.adjusted p a.1 (x a.1) ≤ D.adjusted p a.1 g)
    ⟨⟨c,k,r.val.passed && test⟩,r.steps+1⟩

omit [Fintype I] in
private theorem tally_spec (D : RealModel I G) (x : I → G) (p : G → ℝ)
    (l : List D.Choice) (nd : l.Nodup) :
    let r := D.tally x p l
    r.steps = Fintype.card G + l.length ∧
    (r.val.passed ↔ ∀ a ∈ l, D.adjusted p a.1 (x a.1) ≤ D.adjusted p a.1 a.2.val) ∧
    ∀ g, r.val.cap g = ∑ a ∈ l.toFinset, (if a.2.val = g then 1 else 0) ∧
      r.val.num g = ∑ a ∈ l.toFinset, (if a.2.val = g ∧ x a.1 = g then 1 else 0) := by
  induction l with
  | nil => simp [tally]
  | cons a l ih =>
    obtain ⟨fresh,nd⟩ := List.nodup_cons.mp nd
    obtain ⟨work,pass,counters⟩ := ih nd
    have ff : a ∉ l.toFinset := by simpa using fresh
    refine ⟨by simp [tally,work,add_assoc],?_,fun g => ?_⟩
    · simp [tally,pass,and_comm]
    obtain ⟨cap,num⟩ := counters g
    by_cases eq : g = a.2.val
    · subst g
      simp [tally,cap,num,sum_insert ff,add_comm]
    simp [tally,Function.update_of_ne eq,cap,num,sum_insert ff,Ne.symm eq]

def groupCheck (D : RealModel I G) (p : G → ℝ) (r : Tally G) :
    List G → ShortestPathWork.Run Bool
  | [] => ⟨r.passed,0⟩
  | g::l =>
    let s := groupCheck D p r l
    let k := r.num g
    let lo := decide (0 < k → D.pair g * (k - 1 : ℝ) ≤ p g)
    let hi := decide (k < r.cap g → p g ≤ D.pair g * k)
    ⟨s.val && lo && hi,s.steps+1⟩

omit [Fintype I] in
private theorem group_spec (D : RealModel I G) (p : G → ℝ) (r : Tally G)
    (l : List G) :
    (D.groupCheck p r l).steps = l.length ∧
    ((D.groupCheck p r l).val ↔ r.passed ∧
      ∀ g ∈ l, (0 < r.num g → D.pair g * (r.num g - 1 : ℝ) ≤ p g) ∧
        (r.num g < r.cap g → p g ≤ D.pair g * r.num g)) := by
  induction l with
  | nil => simp [groupCheck]
  | cons g l ih =>
    simp only [groupCheck,ih.1,List.length_cons,Bool.and_eq_true,decide_eq_true_eq,
      ih.2,List.forall_mem_cons,true_and]
    tauto

def verify (D : RealModel I G) (x : I → G) (p : G → ℝ) : ShortestPathWork.Run Bool :=
  let r := D.tally x p univ.toList
  let s := D.groupCheck p r.val univ.toList
  ⟨s.val,r.steps + s.steps⟩

/-- One initialization per group, one step per allowed choice, then
one pair of marginal tests per group. A valid assignment is the input. -/
theorem verify_spec (D : RealModel I G) (used : ∀ g, ∃ i, g ∈ D.allowed i)
    {x : I → G} (hx : D.shape.valid x) (p : G → ℝ) :
    ((D.verify x p).val ↔ D.Certificate x p) ∧
    (D.verify x p).steps = (∑ i, (D.allowed i).card) + 2 * Fintype.card G ∧
    (D.verify x p).steps ≤ 2 * Fintype.card D.Arc := by
  obtain ⟨work,pass,counters⟩ := D.tally_spec x p univ.toList (nodup_toList _)
  let r := (D.tally x p univ.toList).val
  obtain ⟨work',ts⟩ := D.group_spec p r univ.toList
  have eq (g : G) : r.cap g = D.shape.cap g ∧ r.num g = count x g := by
    obtain ⟨hc,hk⟩ := counters g
    rw [toList_toFinset] at hc hk
    exact ⟨hc.trans (accumulate (D := D) hx g).1,hk.trans (accumulate (D := D) hx g).2⟩
  have cost : (D.verify x p).steps = (∑ i, (D.allowed i).card) + 2 * Fintype.card G := by
    change (D.tally x p univ.toList).steps + (D.groupCheck p r univ.toList).steps = _
    rw [work,work']
    simp only [length_toList,card_univ,Choice,Fintype.card_sigma,Fintype.card_coe]
    omega
  refine ⟨?_,cost,cost.le.trans ((D.check_size used).1.ge.trans (D.check_size used).2)⟩
  change (D.groupCheck p r univ.toList).val ↔ _
  simp only [ts,show r.passed = true ↔ _ from pass,mem_toList,mem_univ,true_implies]
  simp_rw [(eq _).1,(eq _).2]
  constructor
  · rintro ⟨hu,hg⟩
    exact ⟨fun i g h => hu ⟨i,g,h⟩,fun g => (hg g).1,fun g => (hg g).2⟩
  intro cert
  exact ⟨fun a => cert.unary a.1 a.2.val a.2.property,fun g => ⟨cert.down g,cert.up g⟩⟩

end Check
end Minlp.AssignmentFlow.RealModel
