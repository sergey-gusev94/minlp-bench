module

public import Minlp.BorderedZ

@[expose] public section

/-!
# Finding a consistent set of private signs

Each signed edge requires equal or opposite signs at its endpoints.
A stack carries proposed signs. A new assignment puts one proposal per
neighbor on the stack. A mismatch is a certificate of inconsistency since
the search starts a new component only when the stack is empty.

A graph operation is a constant-size step on indexed arrays and lists.
We count initialization, incidence insertions, vertex and proposal visits,
and both traversals used to prepend new proposals to the stack.
-/

noncomputable section
namespace Minlp.BorderedZ.Signs

open Finset

variable {V : Type*}

abbrev Edge (V : Type*) := V × V × Bool
abbrev Task (V : Type*) := V × Bool
abbrev Adj (V : Type*) := V → List (Task V)
abbrev Partial (V : Type*) := V → Option Bool

/-- A true label requests opposite signs. -/
def Satisfies (es : List (Edge V)) (s : V → Bool) : Prop :=
  ∀ i j b, (i,j,b) ∈ es → s j = Bool.xor (s i) b

def Respects (a : Adj V) (s : V → Bool) : Prop :=
  ∀ i j b, (j,b) ∈ a i → s j = Bool.xor (s i) b

def Symmetric (a : Adj V) : Prop := ∀ i j b, (j,b) ∈ a i → (i,b) ∈ a j

private theorem flip_back (x b : Bool) : Bool.xor (Bool.xor x b) b = x := by
  cases x <;> cases b <;> rfl

structure Graph (V : Type*) where
  adj : Adj V
  cost : ℕ

section
variable [DecidableEq V]

def push (a : Adj V) (u v : V) (b : Bool) :=
  Function.update a u ((v,b) :: a u)

private theorem mem_push (a : Adj V) (u v i j : V) (b c : Bool) :
    (j,c) ∈ push a u v b i ↔ (i = u ∧ j = v ∧ c = b) ∨ (j,c) ∈ a i := by
  by_cases h : i = u <;> simp [push, h]

variable [Fintype V]

/-- One pass over the signed edges, with one insertion per endpoint. -/
def build : List (Edge V) → Graph V
  | [] => ⟨fun _ => [], Fintype.card V⟩
  | (i,j,b) :: es =>
    let g := build es
    ⟨push (push g.adj i j b) j i b, g.cost + 2⟩

theorem mem_build (es : List (Edge V)) (i j : V) (b : Bool) :
    (j,b) ∈ (build es).adj i ↔ (i,j,b) ∈ es ∨ (j,i,b) ∈ es := by
  induction es with
  | nil => simp [build]
  | cons e es ih =>
    obtain ⟨u,v,c⟩ := e
    simp only [build, mem_push, ih, List.mem_cons, Prod.mk.injEq]
    tauto

theorem build_symmetric (es : List (Edge V)) : Symmetric (build es).adj := by
  intro i j b h
  exact (mem_build _ _ _ _).mpr ((mem_build _ _ _ _).mp h).symm

theorem respects_iff (es : List (Edge V)) (s : V → Bool) :
    Respects (build es).adj s ↔ Satisfies es s := by
  constructor
  · exact fun h i j b he => h i j b ((mem_build _ _ _ _).mpr (.inl he))
  intro h i j b he
  rcases (mem_build _ _ _ _).mp he with hij|hji
  · exact h i j b hij
  rw [h j i b hji, flip_back]

private theorem length_push (a : Adj V) (u v : V) (b : Bool) :
    ∑ i, (push a u v b i).length = (∑ i, (a i).length) + 1 := by
  have step (i : V) : (push a u v b i).length = (a i).length + if i = u then 1 else 0 := by
    by_cases h : i = u <;> simp [push, h]
  simp [step, sum_add_distrib]

theorem build_count (es : List (Edge V)) :
    (build es).cost = Fintype.card V + 2 * es.length ∧
      ∑ i, ((build es).adj i).length = 2 * es.length := by
  induction es with
  | nil => simp [build]
  | cons e es ih =>
    obtain ⟨u,v,b⟩ := e
    simp only [build, List.length_cons, length_push, ih.1, ih.2]
    omega

end

/-! ## Invariants of stack propagation -/

def Agrees (c : Partial V) (s : V → Bool) :=
  ∀ i b, c i = some b → s i = b

def Honors (q : List (Task V)) (s : V → Bool) :=
  ∀ i b, (i,b) ∈ q → s i = b

/-- Every missing vertex still has a visit scheduled. The stack contains
all unsatisfied obligations of colored vertices. If the graph is satisfiable,
some satisfying coloring extends both the assignments and proposals. -/
structure Good (a : Adj V) (r : List V) (q : List (Task V)) (c : Partial V) : Prop where
  covered : ∀ i, c i = none → i ∈ r ∨ ∃ b, (i,b) ∈ q
  closed : ∀ i b, c i = some b → ∀ j f, (j,f) ∈ a i →
    c j = some (Bool.xor b f) ∨ (j, Bool.xor b f) ∈ q
  possible : (∃ s, Respects a s) → ∃ s, Respects a s ∧ Agrees c s ∧ Honors q s

def assignments (c : Partial V) (i : V) := (c i).getD false

def propose (b : Bool) (e : Task V) : Task V := (e.1, Bool.xor b e.2)

variable {a : Adj V} {r : List V} {q : List (Task V)} {c : Partial V} {u : V} {b : Bool}

namespace Good

theorem done (h : Good a [] [] c) : Respects a (assignments c) := by
  intro i j f he
  cases hi : c i with
  | none => simpa using h.covered i hi
  | some d =>
    have hj := (h.closed i d hi j f he).resolve_right (by simp)
    simp [assignments, hi, hj]

private theorem swap (x y z : Bool) :
    Bool.xor (Bool.xor x y) z = Bool.xor (Bool.xor x z) y := by
  cases x <;> cases y <;> cases z <;> rfl

/-- At an empty stack there are no edges between colored and uncolored
vertices. Reversing all uncolored signs preserves a solution, so a new
component may start with either sign. -/
theorem start (h : Good a (u :: r) [] c) (sym : Symmetric a) :
    Good a r [(u, assignments c u)] c := by
  constructor
  · intro i hi
    rcases h.covered i hi with hm|hm
    · rcases List.mem_cons.mp hm with rfl|mem
      · exact .inr ⟨_, List.mem_cons_self⟩
      exact .inl mem
    simp at hm
  · intro i d hi j f he
    exact .inl ((h.closed i d hi j f he).resolve_right (by simp))
  intro can
  obtain ⟨s, hs, hc, _⟩ := h.possible can
  have cross (i j : V) (f : Bool) (he : (j,f) ∈ a i) (hi : c i = none) : c j = none := by
    cases hj : c j with
    | none => rfl
    | some d =>
      have hbad := h.closed j d hj i f (sym i j f he)
      simp [hi] at hbad
  let t (i : V) := if c i = none then Bool.xor (s i) (s u) else s i
  refine ⟨t, ?_, ?_, ?_⟩
  · intro i j f he
    have eq : c i = none ↔ c j = none := ⟨cross i j f he, cross j i f (sym i j f he)⟩
    by_cases hi : c i = none
    · simp only [t, hi, eq.mp hi, ↓reduceIte, hs i j f he, swap (s i) f (s u)]
    simp [t, hi, mt eq.mpr hi, hs i j f he]
  · intro i d hi
    simp [t, hi, hc i d hi]
  · intro i d hd
    obtain ⟨rfl, rfl⟩ := Prod.mk.inj (List.mem_singleton.mp hd)
    cases hi : c i with
    | none => simp [t, hi, assignments]
    | some d => simp [t, hi, assignments, hc i d hi]

theorem conflict (h : Good a r ((u,b) :: q) c) {d : Bool} (hu : c u = some d) (ne : b ≠ d) :
    ¬ ∃ s, Respects a s := by
  intro can
  obtain ⟨s, _, hc, hq⟩ := h.possible can
  exact ne ((hq u b List.mem_cons_self).symm.trans (hc u d hu))

theorem drop (h : Good a r ((u,b) :: q) c) (hu : c u = some b) : Good a r q c := by
  constructor
  · intro i hi
    rcases h.covered i hi with hr | ⟨d, hd⟩
    · exact .inl hr
    rcases List.mem_cons.mp hd with eq|mem
    · obtain ⟨rfl, rfl⟩ := Prod.mk.inj eq
      simp [hi] at hu
    exact .inr ⟨d, mem⟩
  · intro i d hi j f he
    rcases h.closed i d hi j f he with hj|hj
    · exact .inl hj
    rcases List.mem_cons.mp hj with eq|mem
    · obtain ⟨rfl, rfl⟩ := Prod.mk.inj eq
      exact .inl hu
    exact .inr mem
  · intro can
    obtain ⟨s, hs, hc, hq⟩ := h.possible can
    exact ⟨s, hs, hc, fun i d hd => hq i d (List.mem_cons_of_mem _ hd)⟩

variable [DecidableEq V]

theorem expand (h : Good a r ((u,b) :: q) c) (hu : c u = none) :
    Good a r ((a u).map (propose b) ++ q) (Function.update c u (some b)) := by
  constructor
  · intro i hi
    by_cases eq : i = u
    · simp [eq] at hi
    rw [Function.update_of_ne eq] at hi
    rcases h.covered i hi with hr | ⟨d, hd⟩
    · exact .inl hr
    exact .inr ⟨d, List.mem_append_right _ ((List.mem_cons.mp hd).resolve_left
      (fun e => eq (Prod.mk.inj e).1))⟩
  · intro i d hi j f he
    by_cases eq : i = u
    · subst i
      simp at hi
      subst d
      exact .inr (List.mem_append_left _ (List.mem_map.mpr ⟨(j,f), he, rfl⟩))
    rw [Function.update_of_ne eq] at hi
    rcases h.closed i d hi j f he with hj|hj
    · have ne : j ≠ u := fun e => by simp [e, hu] at hj
      exact .inl (by rwa [Function.update_of_ne ne])
    rcases List.mem_cons.mp hj with e|mem
    · obtain ⟨rfl, rfl⟩ := Prod.mk.inj e
      exact .inl (Function.update_self _ _ _)
    exact .inr (List.mem_append_right _ mem)
  · intro can
    obtain ⟨s, hs, hc, hq⟩ := h.possible can
    have su := hq u b List.mem_cons_self
    refine ⟨s, hs, ?_, ?_⟩
    · intro i d hi
      by_cases eq : i = u
      · subst i
        simp at hi
        exact su.trans hi
      exact hc i d (by rwa [Function.update_of_ne eq] at hi)
    · intro i d hd
      rcases List.mem_append.mp hd with hp|mem
      · obtain ⟨⟨j,f⟩, he, eq⟩ := List.mem_map.mp hp
        obtain ⟨rfl, rfl⟩ := Prod.mk.inj eq
        rw [hs u j f he, su]
      exact hq i d (List.mem_cons_of_mem _ mem)

end Good

/-! ## A linear bound for the traversal -/

structure Result (V : Type*) where
  answer : Option (V → Bool)
  cost : ℕ

def Result.add (x : Result V) (t : ℕ) : Result V := ⟨x.answer, x.cost + t⟩

def Correct (a : Adj V) : Option (V → Bool) → Prop
  | none => ¬ ∃ s, Respects a s
  | some s => Respects a s

variable [DecidableEq V]

/-- A root visit queues a proposal with its assigned sign or a default sign.
An uncolored vertex sends one proposal to every neighbor. Each proposed
sign is checked when popped, including those on edges closing cycles. -/
def run (a : Adj V) : ℕ → List V → List (Task V) → Partial V → Result V
  | 0, _, _, _ => ⟨none, 1⟩
  | _ + 1, [], [], c => ⟨some (assignments c), 1⟩
  | t + 1, u :: r, [], c => (run a t r [(u, assignments c u)] c).add 1
  | t + 1, r, (u,b) :: q, c =>
    match c u with
    | none => (run a t r ((a u).map (propose b) ++ q)
        (Function.update c u (some b))).add (1 + 2 * (a u).length)
    | some d => if b = d then (run a t r q c).add 1 else ⟨none, 1⟩

variable [Fintype V]

def reserve (a : Adj V) (c : Partial V) (i : V) :=
  if c i = none then 3 * (a i).length else 0

/-- Each root needs a scan and a proposal. An incidence of an uncolored
vertex still needs a map step, an append step and a proposal visit. -/
def remaining (a : Adj V) (r : List V) (q : List (Task V)) (c : Partial V) :=
  2 * r.length + q.length + ∑ i, reserve a c i

private theorem expand_work (a : Adj V) (r : List V) (q : List (Task V))
    (c : Partial V) (u : V) (b : Bool) (hu : c u = none) :
    remaining a r ((u,b) :: q) c =
      remaining a r ((a u).map (propose b) ++ q) (Function.update c u (some b)) +
        (1 + 2 * (a u).length) := by
  let c' := Function.update c u (some b)
  have step : (∑ i, reserve a c i) = 3 * (a u).length + ∑ i, reserve a c' i := by
    rw [← add_sum_erase _ (reserve a c) (mem_univ u),
      ← add_sum_erase _ (reserve a c') (mem_univ u)]
    rw [show reserve a c u = 3 * (a u).length by simp [reserve, hu],
      show reserve a c' u = 0 by simp [reserve, c'], zero_add]
    refine congrArg (_ + ·) (sum_congr rfl fun i hi => ?_)
    simp [reserve, c', (mem_erase.mp hi).1]
  simp only [remaining, step, List.length_cons, List.length_append, List.length_map, c']
  omega

private theorem run_spec (sym : Symmetric a) (ok : Good a r q c) (fuel : ℕ)
    (enough : remaining a r q c < fuel) :
    Correct a (run a fuel r q c).answer ∧ (run a fuel r q c).cost ≤ remaining a r q c + 1 := by
  induction fuel generalizing r q c with
  | zero => omega
  | succ t ih =>
    cases q with
    | nil =>
      cases r with
      | nil => exact ⟨ok.done, Nat.le_add_left _ _⟩
      | cons u r =>
        have hrem : remaining a (u :: r) [] c = remaining a r [(u, assignments c u)] c + 1 := by
          simp [remaining]
          omega
        obtain ⟨valid, cost⟩ := ih (ok.start sym) (by omega)
        rw [run]
        refine ⟨valid, ?_⟩
        simp only [Result.add]
        omega
    | cons p q =>
      obtain ⟨u,b⟩ := p
      cases hu : c u with
      | none =>
        have hrem := expand_work a r q c u b hu
        obtain ⟨valid, cost⟩ := ih (ok.expand hu) (by omega)
        simp only [run, hu, Result.add]
        exact ⟨valid, by omega⟩
      | some d =>
        by_cases eq : b = d
        · subst d
          have hrem : remaining a r ((u,b) :: q) c = remaining a r q c + 1 := by
            simp [remaining]
            omega
          obtain ⟨valid, cost⟩ := ih (ok.drop hu) (by omega)
          simp only [run, hu, ↓reduceIte, Result.add]
          exact ⟨valid, by omega⟩
        simp only [run, hu, eq, ↓reduceIte]
        exact ⟨ok.conflict hu eq, Nat.le_add_left _ _⟩

/-- Build the incidence lists and propagate signs. Reserve three vertex
passes for the root list, the initially empty colors and reading the answer.
One edge pass obtains the length used for the recursion bound. -/
def solve (es : List (Edge V)) : Result V :=
  let g := build es
  let n := Fintype.card V
  (run g.adj (2*n + 6*es.length + 1) univ.toList [] (fun _ => none)).add
    (g.cost + 3*n + es.length)

/-- For any list of equality and opposition constraints, propagation finds
a satisfying assignment or proves there is none. Work includes graph construction. -/
theorem solve_spec (es : List (Edge V)) :
    (match (solve es).answer with
      | none => ¬ ∃ s, Satisfies es s
      | some s => Satisfies es s) ∧
    (solve es).cost ≤ 6 * Fintype.card V + 9 * es.length + 1 := by
  let n := Fintype.card V
  let c : Partial V := fun _ => none
  let r := (univ : Finset V).toList
  let a := (build es).adj
  have init : Good a r [] c := by
    refine ⟨fun i _ => .inl (by simp [r]), ?_, ?_⟩
    · simp [c]
    · rintro ⟨s, hs⟩
      exact ⟨s, hs, by simp [Agrees, c], by simp [Honors]⟩
  have left : remaining a r [] c = 2*n + 6*es.length := by
    simp only [remaining, r, c, a, reserve, ↓reduceIte, ← Finset.mul_sum, (build_count es).2]
    simp [n]
    omega
  obtain ⟨valid, cost⟩ := run_spec (build_symmetric es) init (2*n + 6*es.length + 1)
    (by rw [left]; exact Nat.lt_succ_self _)
  have hvalid : Correct (build es).adj (solve es).answer := valid
  constructor
  · cases h : (solve es).answer with
    | none =>
      rw [h] at hvalid
      exact fun ⟨s, hs⟩ => hvalid ⟨s, (respects_iff es s).mpr hs⟩
    | some s =>
      rw [h] at hvalid
      exact (respects_iff es s).mp hvalid
  · rw [left] at cost
    change (run (build es).adj (2*n + 6*es.length + 1) r [] c).cost +
      ((build es).cost + 3*n + es.length) ≤ 6*n + 9*es.length + 1
    have count : (build es).cost = n + 2 * es.length := (build_count es).1
    omega

/-! ## From signed edges to a common diagonal congruence -/

variable {R X : Type*} [Field R] [LinearOrder R] [IsOrderedRing R]

def sign (R : Type*) [Neg R] [One R] (s : V → Bool) (i : V) : R :=
  if s i then -1 else 1

/-- A sign test certified on the full domain turns a successful traversal
into a single switch valid at every point of that domain. Edges may be
stored in either orientation and identically zero entries may be omitted. -/
theorem switch_domain {es : List (Edge V)} {s : V → Bool}
    (success : (solve es).answer = some s) (D : Set X) (A : X → Matrix V V R)
    (sym : ∀ z ∈ D, (A z).IsSymm)
    (cover : ∀ z ∈ D, ∀ i j, i ≠ j → A z i j = 0 ∨ ∃ b, (i,j,b) ∈ es ∨ (j,i,b) ∈ es)
    (bounds : ∀ z ∈ D, ∀ i j b, (i,j,b) ∈ es →
      if b then 0 ≤ A z i j else A z i j ≤ 0) :
    (∀ i, sign R s i = 1 ∨ sign R s i = -1) ∧
      ∀ z ∈ D, ∀ i j, i ≠ j → sign R s i * sign R s j * A z i j ≤ 0 := by
  have h := (solve_spec es).1
  rw [success] at h
  change Satisfies es s at h
  constructor
  · intro i
    cases hi : s i <;> simp [sign, hi]
  intro z hz
  have directed (i j : V) (f : Bool) (he : (i,j,f) ∈ es) :
      sign R s i * sign R s j * A z i j ≤ 0 := by
    have hf := bounds z hz i j f he
    have eq := h i j f he
    cases hi : s i <;> cases f <;> simp [sign, eq, hi] at hf ⊢ <;> exact hf
  intro i j hij
  rcases cover z hz i j hij with zero|⟨f, mem|mem⟩
  · simp [zero]
  · exact directed i j f mem
  · rw [mul_comm (sign R s i), (sym z hz).apply j i]
    exact directed j i f mem

end Minlp.BorderedZ.Signs
