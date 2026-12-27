module

public import Minlp.ScalingCut

@[expose] public section

/-!
# Arithmetic cost of the integral cut algorithm

The trace is part of the same recursion as the cut. It records one entry
per residual direction inspected, path link traversed, vector entry
initialized or shifted, and loop control step. An entry contains the largest
capacity or flow operand of the step, zero on pure control steps.

We count indexed array operations. An elementary step uses a fixed number
of array accesses, pointer operations, comparisons, one-bit shifts or unit
changes of an unsigned integer. A step with operand x is charged its binary
length plus n+m+B+4 for address fields and tags. The array indices are
vertex, arc and bit numbers. The model uses shared path suffixes and mutable
tables. It charges no execution or storage of the proof instrumentation.
-/

namespace Minlp.ScalingCut
open Finset Minlp.Provenance

private structure Budget (B k : ℕ) (l : List ℕ) : Prop where
  steps : l.length ≤ k
  data : ∀ x ∈ l, x < 2^B

namespace Budget

variable {B k r : ℕ} {l u : List ℕ}

private theorem weaken (h : Budget B k l) (le : k ≤ r) : Budget B r l :=
  ⟨h.steps.trans le,h.data⟩

private theorem wider (h : Budget B k l) : Budget (B+1) k l :=
  ⟨h.steps,fun x hx => (h.data x hx).trans_le (Nat.pow_le_pow_right (by decide) (by omega))⟩

private theorem append (h : Budget B k l) (g : Budget B r u) : Budget B (k+r) (l ++ u) := by
  refine ⟨by rw [List.length_append]; exact Nat.add_le_add h.steps g.steps,fun x hx => ?_⟩
  exact (List.mem_append.mp hx).elim (h.data _) (g.data _)

private theorem cons (h : Budget B k l) {x : ℕ} (hx : x < 2^B) : Budget B (k+1) (x::l) := by
  refine ⟨Nat.succ_le_succ h.steps, fun y hy => ?_⟩
  rcases List.mem_cons.mp hy with rfl|hm
  · exact hx
  exact h.data _ hm

private theorem tick (h : Budget B k l) : Budget B (k+1) (0::l) :=
  h.cons (by positivity)

private theorem zeros (B k : ℕ) : Budget B k (List.replicate k 0) := by
  refine ⟨by simp, fun x hx => ?_⟩
  rw [(List.mem_replicate.mp hx).2]
  positivity

private theorem array {E : Type*} (order : List E) {c : E → ℕ}
    (width : ∀ e, c e < 2^B) : Budget B order.length (order.map c) := by
  refine ⟨by simp, fun x hx => ?_⟩
  obtain ⟨e,_,rfl⟩ := List.mem_map.mp hx
  exact width e

private theorem cost (h : Budget B k l) (n m : ℕ) :
    bitCost n m B l ≤ k * (n + m + B + 4 + B) := by
  apply le_trans _ (Nat.mul_le_mul_right _ h.steps)
  have data := h.data
  clear h
  induction l with
  | nil => simp [bitCost]
  | cons x l ih =>
    have hx := Nat.size_le.mpr (data x List.mem_cons_self)
    have tail := ih (fun y hy => data y (List.mem_cons_of_mem _ hy))
    rw [List.length_cons,Nat.succ_mul,add_comm]
    exact Nat.add_le_add (Nat.add_le_add_left hx _) tail

end Budget

variable {E V : Type*} {c f : E → ℕ} {B : ℕ}

private theorem moves_count (order : List E) : (moves order).length = 2 * order.length := by
  induction order with
  | nil => simp [moves]
  | cons e l ih =>
    rw [moves] at ih ⊢
    simp only [List.flatMap_cons, List.length_append, ih, List.length_cons, List.length_nil]
    omega

variable [DecidableEq V]

private theorem sweep_budget (N : Network E V) (box : ∀ e, f e ≤ c e) (width : ∀ e, c e < 2^B)
    (as : List (Move E)) {r : Run (Paths E V)} {k : ℕ} (start : Budget B k r.log) :
    Budget B (k + as.length) (sweep N c f as r).log := by
  induction as generalizing r k with
  | nil => exact start
  | cons a as ih =>
    have h := start.cons (max_lt (width a.1) ((box a.1).trans_lt (width a.1)))
    apply Budget.weaken (ih (r := ⟨inspect N c f a r.val, max (c a.1) (f a.1)::r.log⟩) h)
    simp only [List.length_cons]
    omega

variable [Fintype V]

private theorem search_budget (N : Network E V) (box : ∀ e, f e ≤ c e) (width : ∀ e, c e < 2^B)
    (t : V) (order : List E) :
    Budget B (searchSteps (Fintype.card V) order.length) (search N c f t order).log := by
  suffices ∀ k : ℕ, Budget B (Fintype.card V+1 + k*(2*order.length+1))
      (scans N c f t order k).log from this _
  intro k
  induction k with
  | zero => simpa [scans] using Budget.zeros B (Fintype.card V+1)
  | succ k ih =>
    let r := scans N c f t order k
    apply Budget.weaken (sweep_budget N box width (moves order) (r := ⟨r.val,0::r.log⟩) ih.tick)
    rw [moves_count,Nat.succ_mul k]
    omega

variable [Fintype E] [DecidableEq E] {order : List E}

private theorem phase_budget (N : Network E V) (box : ∀ e, f e ≤ c e) (width : ∀ e, c e < 2^B)
    (s t : V) (cover : ∀ e, e ∈ order) (k : ℕ) :
    Budget B (1 + k*(1 + searchSteps (Fintype.card V) order.length + (Fintype.card V+1)))
      (phase N c s t order k f).log := by
  induction k generalizing f with
  | zero => simpa [phase] using Budget.zeros B 1
  | succ k ih =>
    have q := search_budget N box width t order
    simp only [phase,Nat.succ_mul]
    cases hp : (search N c f t order).val s with
    | none => exact q.tick.weaken (by omega)
    | some p =>
      have path := (search_spec N box t cover).2.2.2 _ _ hp
      have a : Budget B (Fintype.card V + 1) (augment f p).log := by
        refine ⟨?_,path.sizes B width⟩
        rw [augment_steps]
        exact Nat.succ_le_succ (path.short.le.trans (card_le_univ _))
      exact ((q.append a).append (ih path.box)).tick.weaken (by omega)

private theorem scale_budget (N : Network E V) (c : E → ℕ) (s t : V) (order : List E) (B : ℕ)
    (hst : s ≠ t) (cover : ∀ e, e ∈ order) (width : ∀ e, c e < 2^B)
    (size : order.length = Fintype.card E) :
    let n := Fintype.card V
    let m := Fintype.card E
    Budget B (m+1 + B*(1+m+m+phaseSteps n m)) (scale N s t order B c).log := by
  induction B generalizing c with
  | zero => simpa [scale] using Budget.zeros 0 (Fintype.card E+1)
  | succ b ih =>
    obtain ⟨⟨w,h⟩,_⟩ := scale_done N (half c) s t order b hst cover (half_width width)
    have first := Budget.array order width
    have previous := (ih (half c) (half_width width)).wider
    have second := Budget.array order (fun i => ((double_feasible h).box i).trans_lt (width i))
    have phaseBound := phase_budget N (double_feasible h).box width s t cover (Fintype.card E)
    rw [size] at first second phaseBound
    apply Budget.weaken (((first.append previous).append second).append phaseBound).tick
    rw [Nat.succ_mul]
    unfold phaseSteps
    omega

private theorem run_budget (N : Network E V) (c : E → ℕ) (s t : V) (order : List E) (B : ℕ)
    (hst : s ≠ t) (cover : ∀ e, e ∈ order) (width : ∀ e, c e < 2^B)
    (size : order.length = Fintype.card E) :
    Budget B (operations (Fintype.card V) (Fintype.card E) B) (trace N c s t order B) := by
  have r := scale_budget N c s t order B hst cover width size
  obtain ⟨⟨_,h⟩,_⟩ := scale_done N c s t order B hst cover width
  have q := search_budget N h.box width t order
  rw [size] at q
  exact (r.append q).append (Budget.zeros _ _)

/-- The bound includes the final backward search and construction of
the source side. All numerical data in the trace fit in the original
capacity width, even during path updates. -/
theorem steps (N : Network E V) (c : E → ℕ) (s t : V) (order : List E) (B : ℕ)
    (hst : s ≠ t) (cover : ∀ e, e ∈ order) (width : ∀ e, c e < 2^B)
    (size : order.length = Fintype.card E) :
    (trace N c s t order B).length ≤ operations (Fintype.card V) (Fintype.card E) B ∧
    ∀ x ∈ trace N c s t order B, x.size ≤ B := by
  have h := run_budget N c s t order B hst cover width size
  exact ⟨h.steps,fun x hx => Nat.size_le.mpr (h.data x hx)⟩

/-- The allowance for address fields covers the three indices and
four extra flags, including a distinct null marker. -/
theorem index_width (n m B : ℕ) :
    n.size + m.size + B.size + 4 ≤ n + m + B + 4 := by
  have h (k : ℕ) := Nat.size_le.mpr (Nat.lt_two_pow_self (n := k))
  exact Nat.add_le_add_right (Nat.add_le_add (Nat.add_le_add (h n) (h m)) (h B)) _

/-- A polynomial bit charge in the number of vertices and arcs and
the binary input width of the integral capacities. -/
theorem cost (N : Network E V) (c : E → ℕ) (s t : V) (order : List E) (B : ℕ)
    (hst : s ≠ t) (cover : ∀ e, e ∈ order) (width : ∀ e, c e < 2^B)
    (size : order.length = Fintype.card E) :
    bitCost (Fintype.card V) (Fintype.card E) B (trace N c s t order B) ≤
      bitBound (Fintype.card V) (Fintype.card E) B :=
  (run_budget N c s t order B hst cover width size).cost _ _

/-- A single degree-five polynomial in the sum of the three input
dimensions bounds the full indexed arithmetic charge. -/
theorem bitBound_polynomial (n m B : ℕ) :
    bitBound n m B ≤ 8 * (n+m+B+1)^5 := by
  let d := n+m+B
  have hn : n ≤ d := by unfold d; omega
  have hm : m ≤ d := by unfold d; omega
  have hb : B ≤ d := by unfold d; omega
  calc
    _ ≤ bitBound d d d := by
      unfold bitBound operations phaseSteps searchSteps
      gcongr
    _ ≤ 8 * (d+1)^5 := by
      unfold bitBound operations phaseSteps searchSteps
      ring_nf
      omega

/-- The scaled flow attains the minimum cut. All integral maximum flows
give exactly the same set of unreached vertices in the final search. -/
theorem maximum_flow (N : Network E V) (c : E → ℕ) (s t : V) (order : List E) (B : ℕ)
    (hst : s ≠ t) (cover : ∀ e, e ∈ order) (width : ∀ e, c e < 2^B) :
    let A := side N c s t order B
    let z := cut N c A
    Feasible N c s t (scale N s t order B c).val z ∧
      (∀ g w, Feasible N c s t g w → w ≤ z) ∧
      ∀ g, Feasible N c s t g z → (reached (search N c g t order).val)ᶜ = A := by
  intro A z
  obtain ⟨hs,ht,_,maximal⟩ := largest N c s t order B hst cover width
  obtain ⟨⟨w,h⟩,_⟩ := scale_done N c s t order B hst cover width
  have eq : z = w := (h.tight hs ht).mpr (search_spec N h.box t cover).2.1
  refine ⟨eq.symm ▸ h, fun _ _ hg => hg.bound hs ht, fun g hg => ?_⟩
  obtain ⟨ht',closed,contains,_⟩ := search_spec N hg.box t cover
  have sub := contains A ((hg.tight hs ht).mp rfl) ht
  exact Subset.antisymm (maximal _ (sub hs) ht' ((hg.tight (sub hs) ht').mpr closed)) sub

end Minlp.ScalingCut
