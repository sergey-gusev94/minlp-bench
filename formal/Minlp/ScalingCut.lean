module

public import Minlp.ScalingCutSearch

@[expose] public section

/-!
# Largest minimum source side by binary capacity scaling

A phase doubles a maximum flow for the halved capacities. The preceding
minimum cut costs at most twice its old cost plus the number of arcs.
Hence at most that many unit augmentations are needed to recover a
maximum flow. The final backward search gives the largest minimum side.
All choices, including ties in path construction, use the input arc order.
-/

namespace Minlp.ScalingCut
open Finset Minlp.Provenance

variable {E V : Type*}

def half (c : E → ℕ) (e : E) := c e / 2

def twice (f : E → ℕ) (e : E) := 2 * f e

/-- A visit to one residual direction can install one link, and a
complete search scans both directions of every arc once per vertex. -/
def searchSteps (n m : ℕ) := n+1 + n*(2*m+1)

/-- The base case has one control step. Each nonempty iteration
inspects the search result and can traverse at most n path links. -/
def phaseSteps (n m : ℕ) := 1 + m*(1 + searchSteps n m + (n+1))

def operations (n m B : ℕ) :=
  (m+1) + B*(1 + m + m + phaseSteps n m) + searchSteps n m + n

/-- One step consists of a bounded number of indexed word accesses
and tests, unit shifts or unit increments. Charge a step with largest
data operand x its binary length plus an allowance for indices into
the vertex, arc and bit-position arrays. The trace excludes proof-only
variables such as the total flow and the sums defining cut values. -/
def bitCost (n m B : ℕ) (log : List ℕ) :=
  (log.map fun x => (n + m + B + 4) + x.size).sum

def bitBound (n m B : ℕ) := operations n m B * (n + m + B + 4 + B)

variable [Fintype V] [DecidableEq E] [DecidableEq V]

/-- Stop if the sink is unreachable from the source, or after k pushes. -/
def phase (N : Network E V) (c : E → ℕ) (s t : V) (order : List E) :
    ℕ → (E → ℕ) → Run (E → ℕ)
  | 0, f => ⟨f,[0]⟩
  | k+1, f =>
    let r := search N c f t order
    match r.val s with
    | none => ⟨f, 0 :: r.log⟩
    | some p =>
      let g := augment f p
      let h := phase N c s t order k g.val
      ⟨h.val, 0 :: (r.log ++ g.log ++ h.log)⟩

variable [Fintype E]

/-- Process capacities from the most significant bit to the least.
Halving and doubling are entrywise array shifts. -/
def scale (N : Network E V) (s t : V) (order : List E) :
    ℕ → (E → ℕ) → Run (E → ℕ)
  | 0, _ => ⟨fun _ => 0, List.replicate (Fintype.card E + 1) 0⟩
  | b+1, c =>
    let r := scale N s t order b (half c)
    let g := twice r.val
    let h := phase N c s t order (Fintype.card E) g
    ⟨h.val, 0 :: (order.map c ++ r.log ++ order.map g ++ h.log)⟩

def run (N : Network E V) (c : E → ℕ) (s t : V) (order : List E) (B : ℕ) : Run (Finset V) :=
  let r := scale N s t order B c
  let q := search N c r.val t order
  ⟨(reached q.val)ᶜ, r.log ++ q.log ++ List.replicate (Fintype.card V) 0⟩

def side (N : Network E V) (c : E → ℕ) (s t : V) (order : List E) (B : ℕ) :=
  (run N c s t order B).val

def trace (N : Network E V) (c : E → ℕ) (s t : V) (order : List E) (B : ℕ) :=
  (run N c s t order B).log

variable {N : Network E V} {c f : E → ℕ} {s t : V} {order : List E} {v : ℕ}

omit [Fintype V] [DecidableEq E] [DecidableEq V] in
theorem cut_half (N : Network E V) (c : E → ℕ) (A : Finset V) :
    cut N c A ≤ 2 * cut N (half c) A + Fintype.card E := by
  let U := N.outgoing (A : Set V)
  calc
    _ ≤ ∑ i ∈ U, (2 * half c i + 1) :=
      sum_le_sum fun i _ => by unfold half; omega
    _ = 2 * cut N (half c) A + U.card := by rw [sum_add_distrib, ← mul_sum]; simp [cut,U]
    _ ≤ _ := Nat.add_le_add_left (card_le_univ U) _

omit [Fintype V] [DecidableEq E] in
theorem double_feasible (h : Feasible N (half c) s t f v) :
    Feasible N c s t (twice f) (2*v) := by
  constructor
  · intro i
    have e := h.box i
    unfold half at e
    unfold twice
    omega
  · intro S
    have eq : net N (twice f) S = 2 * net N f S := by
      rw [net, net, mul_sum]
      exact sum_congr rfl fun _ _ => by simp [twice, mul_assoc]
    rw [eq,h.balance]
    simp [mul_assoc]

theorem augment_feasible (h : Feasible N c s t f v) (cover : ∀ e, e ∈ order)
    {p : List (Move E)} (hp : (search N c f t order).val s = some p) :
    Feasible N c s t (augment f p).val (v+1) := by
  have path := (search_spec N h.box t cover).2.2.2 _ _ hp
  refine ⟨path.box,fun S => ?_⟩
  rw [path.change,h.balance]
  simp [add_mul]

private theorem no_path (h : Feasible N c s t f v) (cover : ∀ e, e ∈ order)
    {A : Finset V} (hs : s ∈ A) (ht : t ∉ A) (tight : cut N c A ≤ v) :
    (search N c f t order).val s = none := by
  cases hp : (search N c f t order).val s with
  | none => rfl
  | some p =>
    have h' := (augment_feasible h cover hp).bound hs ht
    omega

/-- A single cut with gap at most k suffices to bound the number of
augmentations from the given feasible flow. -/
theorem phase_done (h : Feasible N c s t f v) (cover : ∀ e, e ∈ order)
    {A : Finset V} (hs : s ∈ A) (ht : t ∉ A) (k : ℕ) (budget : cut N c A ≤ v+k) :
    let g := (phase N c s t order k f).val
    (∃ w, Feasible N c s t g w) ∧ (search N c g t order).val s = none := by
  induction k generalizing f v with
  | zero => exact ⟨⟨v,h⟩, no_path h cover hs ht budget⟩
  | succ k ih =>
    simp only [phase]
    cases hp : (search N c f t order).val s with
    | none => exact ⟨⟨v,h⟩,hp⟩
    | some p => exact ih (augment_feasible h cover hp) (by omega)

private theorem at_rest (h : Feasible N c s t f v) (cover : ∀ e, e ∈ order)
    (stop : (search N c f t order).val s = none) :
    let A := (reached (search N c f t order).val)ᶜ
    s ∈ A ∧ t ∉ A ∧ cut N c A = v ∧
    ∀ U : Finset V, s ∈ U → t ∉ U → cut N c U = v → U ⊆ A := by
  obtain ⟨ht,hc,largest,_⟩ := search_spec N h.box t cover
  have hs : s ∈ (reached (search N c f t order).val)ᶜ :=
    mem_compl.mpr fun hr => mem_reached.mp hr stop
  exact ⟨hs,ht,(h.tight hs ht).mpr hc,
    fun U hu hu' eq => largest U ((h.tight hu hu').mp eq) hu'⟩

omit [Fintype V] [Fintype E] [DecidableEq E] [DecidableEq V] in
theorem half_width {B : ℕ} (width : ∀ e, c e < 2^(B+1)) :
    ∀ e, half c e < 2^B := by
  intro e
  have h := width e
  rw [pow_succ] at h
  unfold half
  omega

/-- Binary scaling terminates with a feasible integral flow and no
augmenting path. The value and the preceding cut are used only in the
proof, so neither is an arithmetic input to the next phase. -/
theorem scale_done (N : Network E V) (c : E → ℕ) (s t : V) (order : List E) (B : ℕ)
    (hst : s ≠ t) (cover : ∀ e, e ∈ order) (width : ∀ e, c e < 2^B) :
    let f := (scale N s t order B c).val
    (∃ w, Feasible N c s t f w) ∧ (search N c f t order).val s = none := by
  induction B generalizing c with
  | zero =>
    have h : Feasible N c s t (fun _ => 0) 0 :=
      ⟨fun _ => Nat.zero_le _, fun _ => by simp [net]⟩
    have cap : cut N c {s} ≤ 0 := by
      have e (i) : c i = 0 := by have := width i; simp at this; exact this
      simp [cut,e]
    exact ⟨⟨0,h⟩, no_path h cover (mem_singleton_self _) (by simp [hst.symm]) cap⟩
  | succ b ih =>
    obtain ⟨⟨w,h⟩,stop⟩ := ih (half c) (half_width width)
    obtain ⟨hs,ht,eq,_⟩ := at_rest h cover stop
    apply phase_done (double_feasible h) cover hs ht
    rw [← eq]
    exact cut_half N c _

/-- The solver returns an actual minimum source side containing every
other minimum source side, for every arc enumeration that covers the graph. -/
theorem largest (N : Network E V) (c : E → ℕ) (s t : V) (order : List E) (B : ℕ)
    (hst : s ≠ t) (cover : ∀ e, e ∈ order) (width : ∀ e, c e < 2^B) :
    let A := side N c s t order B
    s ∈ A ∧ t ∉ A ∧ (∀ U : Finset V, s ∈ U → t ∉ U → cut N c A ≤ cut N c U) ∧
    ∀ U : Finset V, s ∈ U → t ∉ U → cut N c U = cut N c A → U ⊆ A := by
  obtain ⟨⟨_,h⟩,stop⟩ := scale_done N c s t order B hst cover width
  obtain ⟨hs,ht,eq,large⟩ := at_rest h cover stop
  exact ⟨hs,ht, fun _ hu hu' => eq.le.trans (h.bound hu hu'),
    fun U hu hu' same => large U hu hu' (same.trans eq)⟩

end Minlp.ScalingCut
