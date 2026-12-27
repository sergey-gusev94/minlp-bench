module

public import Minlp.FrustratedRowsWork

@[expose] public section

/-!
# Adjacency scans for short cycles

For one start u, stream the pairs (q,v) with q adjacent to u and v
adjacent to q. A bucket for v receives the middle vertices. The first
insertion records v in a list of cells to visit and reset. Process all
buckets of u before starting another row. Only the current row needs
storage, even if the total number of visits is quadratic.
-/

noncomputable section
namespace Minlp.Frustrated.Short
open ShortestPathWork Finset
open scoped Classical

variable {V X : Type*}

structure Lists (V : Type*) where
  adj : V → Finset V
  symm : ∀ u v, v ∈ adj u ↔ u ∈ adj v
  loopless : ∀ u, u ∉ adj u

structure Bins (V : Type*) where
  slot : V → List V
  touched : List V

def scatter : List (V × V) → Run (Bins V)
  | [] => ⟨⟨fun _ => [],[]⟩,0⟩
  | (q,v)::l =>
    let r := scatter l
    let a := r.val.slot v
    let t := if a = [] then v::r.val.touched else r.val.touched
    ⟨⟨Function.update r.val.slot v (q::a),t⟩,r.steps+1⟩

theorem scatter_spec (l : List (V × V)) :
    let r := scatter l
    r.steps = l.length ∧ r.val.touched.length ≤ l.length ∧ r.val.touched.Nodup ∧
    (∀ v, v ∈ r.val.touched ↔ r.val.slot v ≠ []) ∧
    ∀ q v, q ∈ r.val.slot v ↔ (q,v) ∈ l := by
  induction l with
  | nil => simp [scatter]
  | cons a l ih =>
    obtain ⟨q,v⟩ := a
    obtain ⟨steps,count,nd,mem,slots⟩ := ih
    refine ⟨by simp [scatter,steps],?_,?_,fun z => ?_,fun x z => ?_⟩
    · simp only [scatter,List.length_cons]
      split
      · rw [List.length_cons]
        omega
      omega
    · simp only [scatter]
      split
      next eq => simp [mem,eq,nd]
      exact nd
    · by_cases h : z = v
      · subst z
        by_cases eq : (scatter l).val.slot v = [] <;> simp [scatter,eq,mem]
      simp [scatter,Function.update_of_ne h]
      split <;> simp [mem,h]
    by_cases h : z = v
    · subst z
      simp [scatter,slots]
    simp [scatter,h,slots]

variable [Fintype V]

theorem scatter_size (l : List (V × V)) :
    (∑ v, ((scatter l).val.slot v).length) = l.length := by
  induction l with
  | nil => simp [scatter]
  | cons a l ih =>
    obtain ⟨q,v⟩ := a
    rw [← add_sum_erase _ _ (mem_univ v)]
    have rest : ∑ z ∈ univ.erase v, ((scatter ((q,v)::l)).val.slot z).length =
        ∑ z ∈ univ.erase v, ((scatter l).val.slot z).length := by
      refine sum_congr rfl fun z hz => ?_
      simp [scatter,Function.update_of_ne (mem_erase.mp hz).1]
    rw [rest]
    rw [← add_sum_erase _ _ (mem_univ v)] at ih
    simp only [scatter,Function.update_self,List.length_cons]
    omega

namespace Lists

variable (N : Lists V)

def degree (u : V) := (N.adj u).card
def W := ∑ v, (N.degree v)^2
def entries := ∑ v, N.degree v
def starts := univ.filter (fun v => 0 < N.degree v)

def wedges (u : V) :=
  (N.adj u).toList.flatMap (fun q => (N.adj q).toList.map fun v => (q,v))

omit [Fintype V] in
theorem wedges_length (u : V) :
    (N.wedges u).length = ∑ q ∈ N.adj u, N.degree q := by
  simp only [wedges,List.length_flatMap,List.length_map,length_toList]
  rw [← List.sum_toFinset _ (nodup_toList _),toList_toFinset]
  rfl

omit [Fintype V] in
theorem bucket_spec (u v q : V) :
    q ∈ (scatter (N.wedges u)).val.slot v ↔ q ∈ N.adj u ∧ v ∈ N.adj q := by
  rw [(scatter_spec _).2.2.2.2]
  simp [wedges]

theorem visits :
    (∑ u, (N.wedges u).length) = N.W ∧ N.entries ≤ N.W ∧ N.starts.card ≤ N.W := by
  have le : N.entries ≤ N.W := sum_le_sum fun v _ => by
    rw [sq]
    exact Nat.le_mul_self _
  refine ⟨?_,le,le_trans ?_ le⟩
  · simp_rw [wedges_length]
    calc
      _ = ∑ u, ∑ q, if q ∈ N.adj u then N.degree q else 0 :=
        sum_congr rfl fun u _ => by rw [← sum_filter]; simp
      _ = N.W := by
        rw [sum_comm]
        refine sum_congr rfl fun q _ => ?_
        simp_rw [N.symm _ q]
        rw [← sum_filter]
        simp [degree,sq]
  rw [starts,card_filter]
  exact sum_le_sum fun v _ => by split <;> omega

/-- Total path cells, total touched indices and distinct occupied buckets
in a single row. In particular the path lists and touched indices each fit
in the number of adjacency entries. -/
theorem row_space (u : V) :
    let r := (scatter (N.wedges u)).val
    (∑ v, (r.slot v).length) ≤ N.entries ∧ r.touched.length ≤ N.entries ∧
      r.touched.length ≤ Fintype.card V := by
  have le : (N.wedges u).length ≤ N.entries := by
    rw [wedges_length]
    exact sum_le_sum_of_subset (subset_univ _)
  obtain ⟨_,bound,nd,_⟩ := scatter_spec (N.wedges u)
  have cells := card_le_univ (scatter (N.wedges u)).val.touched.toFinset
  rw [List.toFinset_card_of_nodup nd] at cells
  exact ⟨(scatter_size _).le.trans le,bound.trans le,cells⟩

end Lists

abbrev Job (V X : Type*) := V → V → List V → X → Run X

/-- The final step releases the touched slot for the next row. -/
def buckets (job : Job V X) (u : V) (B : Bins V) (x : X) : List V → Run X
  | [] => ⟨x,0⟩
  | v::t =>
    let r := buckets job u B x t
    let a := job u v (B.slot v) r.val
    ⟨a.val,r.steps+a.steps+1⟩

def Lists.Paths (N : Lists V) (u v : V) (l : List V) :=
  ∀ q ∈ l, q ∈ N.adj u ∧ v ∈ N.adj q

def Bound (N : Lists V) (job : Job V X) (P : X → Prop) (c : ℕ) :=
  ∀ u v l, N.Paths u v l → ∀ x, P x → P (job u v l x).val ∧ (job u v l x).steps ≤ c * (l.length+1)

variable {P : X → Prop} {c : ℕ} {job : Job V X} {x : X}

omit [Fintype V] in
private theorem buckets_bound {N : Lists V} (ok : Bound N job P c) (init : P x)
    (u : V) (B : Bins V) (paths : ∀ v, N.Paths u v (B.slot v)) (l : List V) :
    let r := buckets job u B x l
    P r.val ∧ r.steps ≤ c * ((l.map fun v => (B.slot v).length).sum + l.length) + l.length := by
  induction l with
  | nil => exact ⟨init,by simp [buckets]⟩
  | cons v l ih =>
    obtain ⟨pres,le⟩ := ok u v (B.slot v) (paths v) _ ih.1
    refine ⟨pres,?_⟩
    have h := ih.2
    simp only [buckets,List.map_cons,List.sum_cons,List.length_cons,Nat.mul_add,Nat.mul_one]
      at le h ⊢
    omega

namespace Lists

/-- Mark and unmark the neighbours of u, and start one adjacency scan
per neighbour. Each path is generated once and scattered once. -/
def process (N : Lists V) (job : Job V X) (u : V) (x : X) : Run X :=
  let paths := N.wedges u
  let b := scatter paths
  let r := buckets job u b.val x b.val.touched
  ⟨r.val,1 + 3*N.degree u + paths.length + b.steps + r.steps⟩

def rows (N : Lists V) (job : Job V X) (x : X) : List V → Run X
  | [] => ⟨x,0⟩
  | u::l =>
    let r := rows N job x l
    let s := N.process job u r.val
    ⟨s.val,r.steps + s.steps⟩

/-- The caller supplies adjacency lists of nonisolated vertices. A mark
is a bit in the current row and is cleared before the next row. -/
def pass (N : Lists V) (job : Job V X) (x : X) := N.rows job x N.starts.toList

def rowBound (N : Lists V) (c : ℕ) (u : V) :=
  1 + 3*N.degree u + (2*c+3)*(N.wedges u).length

private theorem process_bound (N : Lists V) (ok : Bound N job P c) (init : P x)
    (u : V) : P (N.process job u x).val ∧ (N.process job u x).steps ≤ N.rowBound c u := by
  let l := N.wedges u
  let B := (scatter l).val
  obtain ⟨steps,bound,nd,_⟩ := scatter_spec l
  have len : (B.touched.map fun v => (B.slot v).length).sum ≤ l.length := by
    rw [← List.sum_toFinset _ nd]
    exact (sum_le_sum_of_subset (subset_univ _)).trans_eq (scatter_size l)
  obtain ⟨pres,le⟩ := buckets_bound ok init u B
    (fun v q hq => (N.bucket_spec u v q).mp hq) B.touched
  have work : (buckets job u B x B.touched).steps ≤ c*(l.length+l.length)+l.length :=
    le.trans (Nat.add_le_add (Nat.mul_le_mul_left _ (Nat.add_le_add len bound)) bound)
  refine ⟨pres,?_⟩
  change 1 + 3*N.degree u + l.length + (scatter l).steps + (buckets job u B x B.touched).steps ≤
    1 + 3*N.degree u + (2*c+3)*l.length
  rw [steps,Nat.add_mul,Nat.mul_assoc]
  rw [Nat.mul_add] at work
  omega

private theorem rows_bound (N : Lists V) (ok : Bound N job P c) (init : P x) (l : List V) :
    P (N.rows job x l).val ∧ (N.rows job x l).steps ≤ (l.map (N.rowBound c)).sum := by
  induction l with
  | nil => exact ⟨init,le_rfl⟩
  | cons u l ih =>
    obtain ⟨pres,le⟩ := N.process_bound ok ih.1 u
    exact ⟨pres,(Nat.add_le_add ih.2 le).trans_eq (Nat.add_comm ..)⟩

theorem pass_bound (N : Lists V) (ok : Bound N job P c) (init : P x) :
    P (N.pass job x).val ∧ (N.pass job x).steps ≤ (2*c+7)*N.W := by
  obtain ⟨pres,le⟩ := N.rows_bound ok init N.starts.toList
  rw [← List.sum_toFinset _ (nodup_toList _),toList_toFinset] at le
  refine ⟨pres,le.trans ?_⟩
  obtain ⟨paths,entries,active⟩ := N.visits
  have wedges : (∑ u ∈ N.starts, (N.wedges u).length) ≤ N.W :=
    (sum_le_sum_of_subset (subset_univ _)).trans_eq paths
  have degrees : (∑ u ∈ N.starts, N.degree u) ≤ N.W :=
    (sum_le_sum_of_subset (subset_univ _)).trans entries
  unfold rowBound
  simp only [sum_add_distrib,sum_const,smul_eq_mul,mul_one,← mul_sum]
  refine (Nat.add_le_add (Nat.add_le_add active (Nat.mul_le_mul_left 3 degrees))
    (Nat.mul_le_mul_left _ wedges)).trans_eq ?_
  ring

end Lists
end Minlp.Frustrated.Short
