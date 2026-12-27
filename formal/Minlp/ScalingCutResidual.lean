module

public import Minlp.Provenance
public import Mathlib.Algebra.BigOperators.Ring.Finset
public import Mathlib.Data.Nat.Size
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Integral cuts and residual moves

A directed arc has its own index. Opposite arcs, parallel arcs and loops are
allowed. A move either increases an arc flow by one or cancels one unit.
On any source side the gap between the capacity and the flow value is the
sum of the outward residual capacities. Its vanishing characterizes the
source sides closed under all enabled moves.
-/

namespace Minlp.ScalingCut
open Finset Minlp.Provenance

variable {E V : Type*}

/-- The direction flag is true for a forward move. -/
abbrev Move (E : Type*) := E × Bool

def start (N : Network E V) (a : Move E) : V :=
  if a.2 then N.src a.1 else N.dst a.1

def finish (N : Network E V) (a : Move E) : V :=
  if a.2 then N.dst a.1 else N.src a.1

def enabled (c f : E → ℕ) (a : Move E) : Bool :=
  if a.2 then decide (f a.1 < c a.1) else decide (0 < f a.1)

def push [DecidableEq E] (f : E → ℕ) (a : Move E) : E → ℕ :=
  Function.update f a.1 (if a.2 then f a.1 + 1 else f a.1 - 1)

def Closed (N : Network E V) (c f : E → ℕ) (S : Finset V) : Prop :=
  ∀ a, enabled c f a → start N a ∈ S → finish N a ∈ S

noncomputable def cut [Fintype E] (N : Network E V) (c : E → ℕ) (S : Finset V) : ℕ :=
  ∑ e ∈ N.outgoing (S : Set V), c e

variable [DecidableEq V]

def mark (S : Finset V) (v : V) : ℤ := if v ∈ S then 1 else 0

variable [Fintype E]

def net (N : Network E V) (f : E → ℕ) (S : Finset V) : ℤ :=
  ∑ e, (f e : ℤ) * (mark S (N.src e) - mark S (N.dst e))

/-- Balance on all vertex sets, including the singleton sets. The
flow value is a proof parameter, never computed by the algorithm. -/
structure Feasible (N : Network E V) (c : E → ℕ) (s t : V) (f : E → ℕ) (v : ℕ) : Prop where
  box : ∀ e, f e ≤ c e
  balance : ∀ S, net N f S = (v : ℤ) * (mark S s - mark S t)

variable {N : Network E V} {c f : E → ℕ} {s t : V} {v : ℕ}

private def slack (N : Network E V) (c f : E → ℕ) (S : Finset V) (e : E) : ℤ :=
  (if N.src e ∈ S ∧ N.dst e ∉ S then (c e : ℤ) else 0) -
    f e * (mark S (N.src e) - mark S (N.dst e))

private theorem gap (N : Network E V) (c f : E → ℕ) (S : Finset V) :
    (cut N c S : ℤ) - net N f S = ∑ e, slack N c f S e := by
  rw [cut, Network.outgoing, Nat.cast_sum, sum_filter, net, ← sum_sub_distrib]
  refine sum_congr rfl fun e _ => ?_
  simp [slack]

omit [Fintype E] in
private theorem slack_spec (N : Network E V) (box : ∀ e, f e ≤ c e) (S : Finset V) (e : E) :
    0 ≤ slack N c f S e ∧ (slack N c f S e = 0 ↔
      ∀ d, enabled c f (e,d) → start N (e,d) ∈ S → finish N (e,d) ∈ S) := by
  have he := box e
  by_cases a : N.src e ∈ S <;> by_cases b : N.dst e ∈ S <;>
    simp [slack, mark, a, b, Bool.forall_bool, enabled, start, finish]
  omega

theorem Feasible.bound (hf : Feasible N c s t f v) {S : Finset V} (hs : s ∈ S) (ht : t ∉ S) :
    v ≤ cut N c S := by
  have h := sum_nonneg (s := univ) fun e _ => (slack_spec N hf.box S e).1
  rw [← gap, hf.balance] at h
  simp only [mark, hs, ht, ↓reduceIte, sub_zero, mul_one] at h
  omega

theorem Feasible.tight (hf : Feasible N c s t f v) {S : Finset V} (hs : s ∈ S) (ht : t ∉ S) :
    cut N c S = v ↔ Closed N c f S := by
  have h := gap N c f S
  rw [hf.balance] at h
  simp only [mark, hs, ht, ↓reduceIte, sub_zero, mul_one] at h
  rw [← Nat.cast_inj (R := ℤ), ← sub_eq_zero, h, sum_eq_zero_iff_of_nonneg
    (fun i _ => (slack_spec N hf.box S i).1)]
  constructor
  · rintro hz ⟨e,d⟩
    exact (slack_spec N hf.box S e).2.mp (hz e (mem_univ e)) d
  · intro hc e _
    exact (slack_spec N hf.box S e).2.mpr fun d => hc (e,d)

variable [DecidableEq E]

omit [Fintype E] in
theorem push_box (box : ∀ e, f e ≤ c e) {a : Move E} (ha : enabled c f a) :
    ∀ e, push f a e ≤ c e := by
  intro e
  by_cases h : e = a.1
  · subst e
    have he := box a.1
    cases a with
    | mk i d => cases d <;> simp [push, enabled] at he ha ⊢ <;> omega
  simpa [push, h] using box e

theorem push_net (N : Network E V) {a : Move E} (ha : enabled c f a) (S : Finset V) :
    net N (push f a) S = net N f S + (mark S (start N a) - mark S (finish N a)) := by
  rw [← sub_eq_iff_eq_add', net, net, ← sum_sub_distrib,
    sum_eq_single_of_mem a.1 (mem_univ _)]
  · rcases a with ⟨e,d⟩
    cases d
    · simp [enabled] at ha
      simp [push, start, finish, Nat.cast_sub ha]
      ring
    · simp [push, start, finish]
      ring
  · intro e _ he
    simp [push, he]

end Minlp.ScalingCut
