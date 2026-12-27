module

public import Minlp.MixingNetwork

@[expose] public section

/-!
# A tighter error bound for mixing networks

The inventory correction is unnecessary after summing over a network
whose outgoing weights partition each stock exactly. At a fixed accepted
point the two possible errors for an internal edge have opposite signs
inside their positive parts. Only the larger of the two box bounds is
needed. The final theorem combines the delivery cap with product inventory.
-/

noncomputable section

namespace Minlp.Mixing.Network

open Finset

variable {V E : Type*} (N : Network V E)

/-- The multiplier for a negative inflow is absent at a sink. -/
def inRate (e : E) := (N.dst e).elim 0 fun _ => N.Q e

/-- The multiplier for a negative outflow is absent at a boundary source. -/
def outRate (e : E) := (N.src e).elim 0 N.R

variable [Fintype V] [Fintype E]

/-- Use one rate per edge and omit the stock padding. -/
def reduced (h : ℝ) :=
  (∑ i, (N.εD i + |h| * N.εE i)) + ∑ e, max (N.inRate e) (N.outRate e) * N.γ e

variable [DecidableEq V]

private theorem by_edge (h : ℝ) :
    N.total h = (∑ i, (N.εD i + |h| * N.εE i + N.R i * N.β i)) +
      ∑ e, (N.inRate e + N.outRate e) * N.γ e := by
  simp only [total, cost, incoming, outgoing, sum_filter]
  rw [sum_add_distrib, sum_add_distrib, add_assoc]
  congr 1
  rw [sum_comm, sum_comm (s := univ) (t := univ) (f := fun i e =>
    if N.src e = some i then N.R i * N.γ e else 0)]
  rw [← sum_add_distrib]
  refine sum_congr rfl fun e _ => ?_
  cases hs : N.src e <;> cases hd : N.dst e <;> simp [inRate, outRate, hs, hd, add_mul]

/-- Use the actual gaps in a pointwise proof. The outgoing partition
is an identity for the original stock, so zero padding is admissible. -/
private def point (h σ : ℝ) : Network V E :=
  { N with
    R := fun i => gap h σ (N.c i)
    Q := fun e => max (σ * N.quality e - h) 0
    β := fun _ => 0 }

variable {N} {h σ g : ℝ}

omit [Fintype V] in
private theorem point_ok (ok : N.Accepted h σ) : (N.point h σ).Accepted h σ :=
  ⟨ok.sign, ok.source, ok.boundary, ok.partition, ok.balance, ok.quality, ok.weight,
    ok.err₀, fun _ => le_rfl, fun _ => le_rfl, fun _ => le_rfl⟩

omit [Fintype V] in
private theorem point_rate (ok : N.Accepted h σ) (e : E) :
    (N.point h σ).inRate e + (N.point h σ).outRate e ≤ max (N.inRate e) (N.outRate e) := by
  cases hs : N.src e with
  | none =>
    cases hd : N.dst e
    · simp [point, inRate, outRate, hs, hd]
    · simp only [point, inRate, outRate, hs, hd, Option.elim_some, Option.elim_none, add_zero]
      exact (ok.upper e).trans (le_max_left _ _)
  | some i =>
    have he := ok.source e i hs
    cases hd : N.dst e with
    | none =>
      simpa [point, inRate, outRate, hs, hd] using (ok.box i).trans (le_max_right 0 (N.R i))
    | some j =>
      simp only [point, inRate, outRate, hs, hd, Option.elim_some]
      rcases le_total h (σ * N.c i) with hi|hi
      · rw [gap, max_eq_right (sub_nonpos.mpr hi), add_zero]
        exact (ok.upper e).trans (le_max_left _ _)
      · rw [he, max_eq_right (sub_nonpos.mpr hi), zero_add]
        exact (ok.box i).trans (le_max_right _ _)

private theorem point_total (ok : N.Accepted h σ) :
    (N.point h σ).total h ≤ N.reduced h := by
  rw [by_edge, reduced]
  apply add_le_add
  · simp [point]
  · exact sum_le_sum fun e _ => mul_le_mul_of_nonneg_right (point_rate ok e) (ok.err₀ e)

/-- The sharper bound never exceeds the original total and still
controls the sum of deficit times positive flow over every sink. -/
theorem reduced_network (ok : N.Accepted h σ) :
    (∑ e ∈ N.sinks, N.charge h σ e) ≤ N.reduced h ∧ N.reduced h ≤ N.total h := by
  refine ⟨(network (point_ok ok)).trans (point_total ok), ?_⟩
  rw [reduced, by_edge]
  apply add_le_add
  · exact sum_le_sum fun i _ => le_add_of_nonneg_right
      (mul_nonneg ((gap_nonneg _ _ _).trans (ok.box i)) (ok.pad i))
  · refine sum_le_sum fun e _ => mul_le_mul_of_nonneg_right ?_ (ok.err₀ e)
    have hi : 0 ≤ N.inRate e := by
      unfold inRate
      cases N.dst e
      · exact le_rfl
      · exact (le_max_right _ _).trans (ok.upper e)
    have ho : 0 ≤ N.outRate e := by
      unfold outRate
      cases N.src e with
      | none => exact le_rfl
      | some i => exact (gap_nonneg _ _ _).trans (ok.box i)
    exact max_le (le_add_of_nonneg_right ho) (le_add_of_nonneg_left hi)

variable {W : Finset E} {leak : E → ℝ}

/-- The improved budget also applies to the delivery bound computed
from the chosen gates and their corresponding specification rows. -/
theorem reduced_gated (ok : N.Accepted h σ) (sub : W ⊆ N.sinks) (hg : 0 < g)
    (rows : ∀ e ∈ W, ∃ (gate : Gate (N.flow e)) (a b ρ ε : ℝ),
      gate.leak = leak e ∧ a ≠ 0 ∧ |a| * σ = a ∧
      a * N.quality e + b * gate.z ≤ ρ + ε ∧
      (ρ - b + |b| * gate.δ + ε) / |a| ≤ h - g) :
    ∑ e ∈ W, N.flow e ≤ N.reduced h / g + ∑ e ∈ W, leak e :=
  (gated (point_ok ok) sub hg rows).trans
    (add_le_add_left (div_le_div_of_nonneg_right (point_total ok) hg.le) _)

/-- Assign each specified sink to its delivery period. The inventory
inequalities now yield a contradiction directly from the gate rows,
bounds on other inflows, and the strict total demand comparison. -/
theorem inventory_gap (ok : N.Accepted h σ) (sub : W ⊆ N.sinks) (hg : 0 < g)
    (gates : ∀ e ∈ W, ∃ (gate : Gate (N.flow e)) (a b ρ ε : ℝ),
      gate.leak = leak e ∧ a ≠ 0 ∧ |a| * σ = a ∧
      a * N.quality e + b * gate.z ≤ ρ + ε ∧
      (ρ - b + |b| * gate.δ + ε) / |a| ≤ h - g)
    {n : ℕ} (period : E → ℕ) (periods : ∀ e ∈ W, period e < n)
    {stock outside cap demand ε : ℕ → ℝ} {L U : ℝ}
    (initial : stock 0 ≤ U) (final : L ≤ stock n)
    (rows : ∀ t ∈ range n, stock (t+1) - stock t ≤
      (∑ e ∈ W with period e = t, N.flow e) + outside t - demand t + ε t)
    (other : ∀ t ∈ range n, outside t ≤ cap t)
    (margin : N.reduced h / g + (∑ e ∈ W, leak e) <
      L - U + (∑ t ∈ range n, demand t) - (∑ t ∈ range n, ε t) - ∑ t ∈ range n, cap t) :
    False := by
  have lower := inventory (delivery := fun t => ∑ e ∈ W with period e = t, N.flow e)
    initial final rows other
  rw [sum_fiberwise_of_maps_to (fun e he => mem_range.mpr (periods e he))] at lower
  exact margin.not_ge (lower.trans (reduced_gated ok sub hg gates))

end Minlp.Mixing.Network
