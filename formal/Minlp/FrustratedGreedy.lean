module

public import Minlp.FrustratedScan
public import Minlp.FrustratedWalks

@[expose] public section

/-!
# Streaming short-cycle packing

A triangle scan is followed by a fresh adjacency scan for four-cycles.
Opposite parity lists at one opposite pair are matched from the front.
A step charges a bounded number of edge accesses, exact arithmetic
operations and writes on a cycle of at most four edges. The residual
array starts with the given capacities and the support starts empty.
-/

noncomputable section
namespace Minlp.Frustrated.Short
open Finset ShortestPathWork
open scoped Classical

variable {V E : Type*} [DecidableEq E]

structure Atoms (V E : Type*) where
  N : Lists V
  id : V → V → E
  left : E → V
  right : E → V
  incidence : ∀ x y, y ∈ N.adj x → Edge left right x (id x y) y
  bit : E → Bool
  cap : E → ℝ
  nonneg : ∀ e, 0 ≤ cap e

structure Stock (V E : Type*) where
  residual : E → ℝ
  support : List (List (V × E) × ℝ)

def edges (l : List (V × E)) := (l.map Prod.snd).toFinset

def Stock.draw (s : Stock V E) (e : E) :=
  (s.support.map (fun a => if e ∈ edges a.1 then a.2 else 0)).sum

/-- The support stores a weight and a short cycle. Each update changes
only the residuals of the three or four participating edges. -/
def takeCycle (s : Stock V E) (l : List (V × E)) : Stock V E :=
  if h : (edges l).Nonempty then
    let e := ((edges l).exists_min_image s.residual h).choose
    let a := s.residual e
    if 0 < a then
      ⟨fun j => s.residual j - if j ∈ edges l then a else 0,(l,a)::s.support⟩
    else s
  else s

namespace Atoms

variable (A : Atoms V E) {x y q r : V}

def pathBit (x y q : V) := A.bit (A.id x q) ^^ A.bit (A.id q y)

def triple (x y q : V) :=
  [(x,A.id x q),(q,A.id q y),(y,A.id x y)]

def quad (x y q r : V) :=
  [(x,A.id x q),(q,A.id q y),(y,A.id r y),(r,A.id x r)]

def Column (l : List (V × E)) :=
  (∃ k, Cycle (Edge A.left A.right) A.bit k l) ∧ l.length ≤ 4

omit [DecidableEq E] in
private theorem distinct (h : y ∈ A.N.adj x) : x ≠ y :=
  fun eq => A.N.loopless x (eq ▸ h)

omit [DecidableEq E] in
private theorem rev (h : y ∈ A.N.adj x) : Edge A.left A.right y (A.id x y) x :=
  (or_comm.mp (A.incidence x y h))

omit [DecidableEq E] in
private theorem triple_cycle (adj : y ∈ A.N.adj x)
    (via : q ∈ A.N.adj x ∧ y ∈ A.N.adj q)
    (odd : A.pathBit x y q ≠ A.bit (A.id x y)) :
    A.Column (A.triple x y q) := by
  refine ⟨⟨x,⟨rfl,q,A.incidence _ _ via.1,rfl,y,A.incidence _ _ via.2,rfl,x,A.rev adj,rfl⟩,
    ?_,?_,by simp [triple]⟩,by simp [triple]⟩
  · have diff : mark (A.pathBit x y q) * mark (A.bit (A.id x y)) = -1 := by
      cases eq : A.pathBit x y q <;> cases s : A.bit (A.id x y) <;> simp [eq,s,mark] at odd ⊢
    simpa [mask,triple,pathBit,mark_mul,mul_assoc] using diff
  simp [triple,A.distinct adj,A.distinct via.1,A.distinct via.2]

omit [DecidableEq E] in
private theorem quad_cycle (xy : x ≠ y)
    (via : q ∈ A.N.adj x ∧ y ∈ A.N.adj q) (way : r ∈ A.N.adj x ∧ y ∈ A.N.adj r)
    (even : A.pathBit x y q = false) (odd : A.pathBit x y r = true) :
    A.Column (A.quad x y q r) := by
  have qr : q ≠ r := fun eq => by subst r; simp [even] at odd
  refine ⟨⟨x,⟨rfl,q,A.incidence _ _ via.1,rfl,y,A.incidence _ _ via.2,rfl,r,A.rev way.2,
    rfl,x,A.rev way.1,rfl⟩,?_,?_,by simp [quad]⟩,by simp [quad]⟩
  · have diff : mark (A.pathBit x y q) * mark (A.pathBit x y r) = -1 := by simp [even,odd,mark]
    rw [pathBit,pathBit,mark_mul,mark_mul,mul_comm (mark (A.bit (A.id x r)))] at diff
    simpa [mask,quad,mul_assoc] using diff
  simp [quad,xy,qr,A.distinct via.1,A.distinct via.2,A.distinct way.1,
    (A.distinct way.2).symm]

variable [Fintype E]

structure Valid (s : Stock V E) : Prop where
  nonneg : ∀ e, 0 ≤ s.residual e
  balance : ∀ e, s.residual e + s.draw e = A.cap e
  legal : ∀ a ∈ s.support, A.Column a.1 ∧ 0 < a.2
  room : s.support.length + (active s.residual).card ≤ Fintype.card E

def empty : Stock V E := ⟨A.cap,[]⟩

theorem empty_valid : A.Valid A.empty :=
  ⟨A.nonneg,by simp [empty,Stock.draw],by simp [empty],
    by simpa [empty] using card_le_univ (active A.cap)⟩

variable {A} {s : Stock V E} {l : List (V × E)}

theorem Valid.take (ok : A.Valid s) (col : A.Column l) :
    A.Valid (takeCycle s l) ∧ ∃ e ∈ edges l, (takeCycle s l).residual e = 0 := by
  have ne : (edges l).Nonempty := by
    obtain ⟨_,_,_,_,len⟩ := col.1
    cases l with
    | nil => simp at len
    | cons a l => exact ⟨a.2,by simp [edges]⟩
  unfold takeCycle
  rw [dite_eq_left ne]
  dsimp only
  let i := ((edges l).exists_min_image s.residual ne).choose
  obtain ⟨hi,least⟩ := ((edges l).exists_min_image s.residual ne).choose_spec
  split
  next pos =>
    obtain ⟨bounds,smaller⟩ := greedy_step ok.nonneg hi pos least
    refine ⟨⟨fun j => (bounds j).1,fun e => ?_,fun a ha => ?_,?_⟩,i,hi,?_⟩
    · have bal := ok.balance e
      simp only [Stock.draw,List.map_cons,List.sum_cons] at bal ⊢
      linarith
    · rcases List.mem_cons.mp ha with rfl | old
      · exact ⟨col,pos⟩
      exact ok.legal _ old
    · simpa only [List.length_cons,add_assoc,add_comm 1] using
        (Nat.add_le_add_left smaller s.support.length).trans ok.room
    simp [i,hi]
  next notpos => exact ⟨ok,i,hi,le_antisymm (le_of_not_gt notpos) (ok.nonneg _)⟩

variable (A)

def packTriangles (x y : V) (s : Stock V E) : List V → Run (Stock V E)
  | [] => ⟨s,0⟩
  | q::t =>
    let r := packTriangles x y s t
    let a := if A.pathBit x y q = A.bit (A.id x y) then r.val
      else takeCycle r.val (A.triple x y q)
    ⟨a,r.steps+1⟩

private theorem packTriangles_spec (ok : A.Valid s)
    (adj : y ∈ A.N.adj x) (t : List V) (paths : A.N.Paths x y t) :
    A.Valid (A.packTriangles x y s t).val ∧ (A.packTriangles x y s t).steps = t.length := by
  induction t with
  | nil => exact ⟨ok,rfl⟩
  | cons q t ih =>
    obtain ⟨good,work⟩ := ih fun i hi => paths i (List.mem_cons_of_mem _ hi)
    refine ⟨?_,by simp [packTriangles,work]⟩
    simp only [packTriangles]
    split
    · exact good
    next ne =>
      exact (good.take (A.triple_cycle adj (paths q List.mem_cons_self) ne)).1

def triangleJob : Job V (Stock V E) := fun x y t s =>
  if y ∈ A.N.adj x then
    let r := A.packTriangles x y s t
    ⟨r.val,r.steps + 1⟩
  else ⟨s,1⟩

private theorem triangle_bound : Bound A.N A.triangleJob A.Valid 1 := by
  intro x y t paths s ok
  unfold triangleJob
  split
  next adj =>
    obtain ⟨good,work⟩ := A.packTriangles_spec ok adj t paths
    exact ⟨good,by simp [work]⟩
  exact ⟨ok,by simp⟩

def spent (x y q : V) (s : Stock V E) :=
  s.residual (A.id x q) = 0 ∨ s.residual (A.id q y) = 0

/-- Whichever side advances, at least one of its edges is exhausted.
This includes paths that were already spent on a previous cycle. -/
theorem advance_spent (ok : A.Valid s)
    (col : A.Column (A.quad x y q r)) :
    let t := takeCycle s (A.quad x y q r)
    A.spent x y q t ∨ A.spent x y r t := by
  obtain ⟨e,mem,zero⟩ := (ok.take col).2
  simp only [edges,quad,List.mem_toFinset,List.map_cons,List.map_nil,
    List.mem_cons,List.not_mem_nil,or_false] at mem
  rcases mem with rfl | rfl | rfl | rfl
  · exact Or.inl (Or.inl zero)
  · exact Or.inl (Or.inr zero)
  · exact Or.inr (Or.inr zero)
  exact Or.inr (Or.inl zero)

/-- Each iteration discards one exhausted head. If both sides are
spent, retaining one for a possible zero step is harmless. -/
def matchPaths (x y : V) : List V → List V → Stock V E → Run (Stock V E)
  | [], _, s => ⟨s,1⟩
  | _::_, [], s => ⟨s,1⟩
  | q::a, r::b, s =>
    let t := takeCycle s (A.quad x y q r)
    let z := if A.spent x y q t then matchPaths x y a (r::b) t
      else matchPaths x y (q::a) b t
    ⟨z.val,z.steps + 1⟩
termination_by a b _ => a.length + b.length
decreasing_by all_goals simp

def Side (x y : V) (p : Bool) (a : List V) :=
  ∀ i ∈ a, (i ∈ A.N.adj x ∧ y ∈ A.N.adj i) ∧ A.pathBit x y i = p

private theorem matchPaths_spec (xy : x ≠ y) (a b : List V)
    (left : A.Side x y false a) (right : A.Side x y true b) (ok : A.Valid s) :
    A.Valid (A.matchPaths x y a b s).val ∧
      (A.matchPaths x y a b s).steps ≤ a.length + b.length + 1 := by
  induction a generalizing b s with
  | nil => simp [matchPaths,ok]
  | cons q a ia =>
    induction b generalizing s with
    | nil => simp [matchPaths,ok]
    | cons r b ib =>
      obtain ⟨via,even⟩ := left q List.mem_cons_self
      obtain ⟨way,odd⟩ := right r List.mem_cons_self
      have col := A.quad_cycle xy via way even odd
      have good := (ok.take col).1
      rw [matchPaths]
      dsimp only
      split
      · obtain ⟨pres,work⟩ := ia _ (fun i hi => left i (List.mem_cons_of_mem _ hi)) right good
        refine ⟨pres,?_⟩
        simp only [List.length_cons] at work ⊢
        omega
      · obtain ⟨pres,work⟩ := ib (fun i hi => right i (List.mem_cons_of_mem _ hi)) good
        exact ⟨pres,by simpa [Nat.add_assoc] using Nat.succ_le_succ work⟩

omit [DecidableEq E] [Fintype E] in
private theorem split_length (p : V → Bool) (l : List V) :
    (l.filter (fun i => !p i)).length + (l.filter p).length = l.length := by
  induction l with
  | nil => simp
  | cons a l ih =>
    cases h : p a <;> simp [h] <;> omega

variable [LinearOrder V]

def squareJob : Job V (Stock V E) := fun x y t s =>
  if x < y then
    let a := t.filter (fun i => !A.pathBit x y i)
    let b := t.filter (A.pathBit x y)
    let r := A.matchPaths x y a b s
    ⟨r.val,2*t.length + r.steps + 1⟩
  else ⟨s,1⟩

private theorem square_bound : Bound A.N A.squareJob A.Valid 3 := by
  intro x y t paths s ok
  unfold squareJob
  split
  next xy =>
    have a : A.Side x y false (t.filter (fun i => !A.pathBit x y i)) := by
      intro i hi
      obtain ⟨mem,flip⟩ := List.mem_filter.mp hi
      exact ⟨paths _ mem,by simpa using flip⟩
    have b : A.Side x y true (t.filter (A.pathBit x y)) := by
      intro i hi
      obtain ⟨mem,bit⟩ := List.mem_filter.mp hi
      exact ⟨paths _ mem,bit⟩
    obtain ⟨pres,work⟩ := A.matchPaths_spec xy.ne _ _ a b ok
    rw [split_length] at work
    exact ⟨pres,by dsimp only; omega⟩
  exact ⟨ok,by dsimp only; omega⟩

variable [Fintype V]

def stream : Run (Stock V E) :=
  let r := A.N.pass A.triangleJob A.empty
  let s := A.N.pass A.squareJob r.val
  ⟨s.val,r.steps + s.steps⟩

/-- Both adjacency passes, including all zero steps, use at most
22W charged steps. The output contains only positive weights on simple
frustrated cycles. Its loads fit the input residual array. -/
theorem stream_spec :
    A.stream.steps ≤ 22 * A.N.W ∧
    A.stream.val.support.length ≤ Fintype.card E ∧
    (∀ a ∈ A.stream.val.support, A.Column a.1 ∧ 0 < a.2) ∧
    ∀ e, A.stream.val.draw e ≤ A.cap e := by
  obtain ⟨good,work⟩ := A.N.pass_bound A.triangle_bound A.empty_valid
  obtain ⟨ok,work'⟩ := A.N.pass_bound A.square_bound good
  refine ⟨?_,le_trans (Nat.le_add_right _ _) ok.room,ok.legal,fun e => ?_⟩
  · simp only [stream]
    omega
  rw [← ok.balance e]
  exact le_add_of_nonneg_left (ok.nonneg e)

end Atoms
end Minlp.Frustrated.Short
