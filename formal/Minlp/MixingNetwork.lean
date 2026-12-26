module

public import Minlp.Mixing

@[expose] public section

/-!
# Mixing delivery certificates with residual allowances

A point in the acceptance relaxation may carry a small amount of material
outside the exact hull. Bound this by its mass deficit. The network proof
sums over nodes and cancels internal edges, even when there are cycles or
several paths from a single error to a sink.
-/

noncomputable section
namespace Minlp.Mixing
open Finset

variable {I : Type*} {h σ x S β R Q T γ G g εD εE w κ η D : ℝ}

/-- The reconstructed row pays for each coefficient change. Monomials
include the constant one when a side has also been reconstructed. -/
theorem reconstruction {P : Finset I} {stored rebuilt monomial bound : I → ℝ}
    (box : ∀ i ∈ P, |monomial i| ≤ bound i) :
    |(∑ i ∈ P, rebuilt i * monomial i) - ∑ i ∈ P, stored i * monomial i| ≤
      ∑ i ∈ P, |rebuilt i - stored i| * bound i := by
  rw [← sum_sub_distrib]
  refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun i hi => ?_)
  rw [← sub_mul, abs_mul]
  exact mul_le_mul_of_nonneg_left (box i hi) (abs_nonneg _)

/-- Shortfall of a signed quality below the threshold. -/
def gap (h σ x : ℝ) := max (h - σ * x) 0

theorem gap_nonneg (h σ x : ℝ) : 0 ≤ gap h σ x := le_max_right _ _

/-- One input term, keeping the cost of a negative weight explicit. -/
theorem input_term (hq : max (σ * x - h) 0 ≤ Q) (hw : -γ ≤ G) (hγ : 0 ≤ γ)
    (ht : gap h σ x * max G 0 ≤ T) : (h - σ * x) * G ≤ T + Q * γ := by
  by_cases hg : 0 ≤ G
  · rw [max_eq_left hg] at ht
    exact (mul_le_mul_of_nonneg_right (le_max_left _ _) hg).trans (ht.trans
      (le_add_of_nonneg_right (mul_nonneg ((le_max_right _ _).trans hq) hγ)))
  have gt := le_of_not_ge hg
  have h₀ := (mul_nonneg (gap_nonneg _ _ _) (le_max_right _ _)).trans ht
  have bound := mul_le_mul ((le_max_left _ _).trans hq) (neg_le.mp hw)
    (neg_nonneg.mpr gt) ((le_max_right _ _).trans hq)
  linarith only [bound, h₀]

/-- Mass deficit recurrence for a single mixing record. The source bounds T
can be local box bounds or bounds propagated from other records. -/
theorem deficit {P : Finset I} {u f t q err : I → ℝ}
    (sign : |σ| = 1) (pad : 0 ≤ β) (box : gap h σ x ≤ R)
    (balance : |S - ∑ i ∈ P, f i| ≤ εE)
    (quality : |x * S - ∑ i ∈ P, u i * f i| ≤ εD)
    (upper : ∀ i ∈ P, max (σ * u i - h) 0 ≤ q i)
    (weight : ∀ i ∈ P, -(err i) ≤ f i)
    (err₀ : ∀ i ∈ P, 0 ≤ err i)
    (input : ∀ i ∈ P, gap h σ (u i) * max (f i) 0 ≤ t i) :
    gap h σ x * (S + β) ≤ εD + |h| * εE + R * β +
      ∑ i ∈ P, (t i + q i * err i) := by
  have term := sum_le_sum fun i hi => input_term (upper i hi) (weight i hi) (err₀ i hi) (input i hi)
  have shift := mul_le_mul_of_nonneg_left balance (abs_nonneg h)
  rw [← abs_mul] at shift
  have signed : |σ * (x * S - ∑ i ∈ P, u i * f i)| ≤ εD := by
    rwa [abs_mul, sign, one_mul]
  rcases le_total 0 (h - σ * x) with pos | neg
  · have cost := mul_le_mul_of_nonneg_right (show h - σ * x ≤ R from
      (le_max_left _ _).trans box) pad
    rw [gap, max_eq_left pos]
    simp only [sub_mul, mul_assoc, sum_sub_distrib, ← mul_sum] at term
    linarith only [term, cost, (abs_le.mp shift).2, (abs_le.mp signed).1]
  rw [gap, max_eq_right neg, zero_mul]
  refine add_nonneg (add_nonneg (add_nonneg ((abs_nonneg _).trans quality)
    (mul_nonneg (abs_nonneg _) ((abs_nonneg _).trans balance)))
    (mul_nonneg ((gap_nonneg _ _ _).trans box) pad)) ?_
  exact sum_nonneg fun i hi => add_nonneg
    ((mul_nonneg (gap_nonneg _ _ _) (le_max_right _ _)).trans (input i hi))
    (mul_nonneg ((le_max_right _ _).trans (upper i hi)) (err₀ i hi))

/-- Initial box certificates. S can be the padded stock or a positive part. -/
theorem initial {B : ℝ} (box : gap h σ x ≤ R) (hi : S ≤ B) (hs : 0 ≤ S) :
    gap h σ x * S ≤ R * B :=
  mul_le_mul box hi hs ((gap_nonneg _ _ _).trans box)

/-- Transport a deficit from the source record, rescaling both sign and
threshold. K and H come from the group upper bound. -/
theorem source_deficit {a K H : ℝ} (ha : a ≠ 0)
    (hs : 0 ≤ S) (hk : 0 ≤ K) (hh : 0 ≤ H)
    (weight : G ≤ K * S + H) (box : gap h σ (a * x) ≤ R)
    (upstream : gap (h / |a|) (σ * a / |a|) x * S ≤ D) :
    gap h σ (a * x) * max G 0 ≤ |a| * K * D + R * H := by
  have pa := abs_pos.mpr ha
  have scale : gap h σ (a * x) = |a| * gap (h / |a|) (σ * a / |a|) x := by
    unfold gap
    rw [mul_max_of_nonneg _ _ pa.le, mul_sub, mul_zero, mul_div_cancel₀ _ pa.ne',
      ← mul_assoc |a|, mul_div_cancel₀ _ pa.ne', mul_assoc]
  have hG := max_le weight (add_nonneg (mul_nonneg hk hs) hh)
  refine (mul_le_mul_of_nonneg_left hG (gap_nonneg _ _ _)).trans ?_
  rw [mul_add]
  refine add_le_add ?_ (mul_le_mul_of_nonneg_right box hh)
  rw [scale]
  exact (le_of_eq (by ring)).trans
    (mul_le_mul_of_nonneg_left upstream (mul_nonneg pa.le hk))

/-- Simultaneous refinement of any family of mass deficits. Each step
can use all records from the previous round, including its own record. -/
theorem refine_deficit {mass : I → ℝ} {cost : ℕ → I → ℝ}
    (base : ∀ i, mass i ≤ cost 0 i)
    (step : ∀ n, (∀ i, mass i ≤ cost n i) →
      ∀ i, ∃ d, mass i ≤ d ∧ cost (n + 1) i = min (cost n i) d) (n : ℕ) :
    ∀ i, mass i ≤ cost n i := by
  induction n with
  | zero => exact base
  | succ n ih =>
    intro i
    obtain ⟨d, hd, update⟩ := step n ih i
    rw [update]
    exact le_min (ih i) hd

/-- The delivery cap remains valid at zero padded stock and for either sign
of the specification coefficient. -/
theorem delivery_cap (gate : Gate w) {a b ρ ε : ℝ}
    (ha : a ≠ 0) (sign : |a| * σ = a) (spec : a * x + b * gate.z ≤ ρ + ε)
    (hg : 0 < g) (margin : (ρ - b + |b| * gate.δ + ε) / |a| ≤ h - g)
    (hs : 0 ≤ S) (hk : 0 ≤ κ) (dom : w ≤ κ * S + η)
    (mass : gap h σ x * S ≤ D) : w ≤ max gate.leak (κ * D / g + η) := by
  rcases gate.branches ha sign spec with off | on
  · exact le_max_of_le_left off
  have gap_le : g ≤ gap h σ x :=
    le_max_of_le_left (by linarith only [on, margin])
  have bound := (mul_le_mul_of_nonneg_right gap_le hs).trans mass
  refine le_max_of_le_right (dom.trans (add_le_add_left ?_ _))
  rw [le_div_iff₀ hg, mul_assoc, mul_comm S]
  exact mul_le_mul_of_nonneg_left bound hk

/-- Each edge has one value and one pair of endpoints. A missing source
denotes a boundary feed. A missing destination denotes a sink. -/
structure Network (V E : Type*) where
  src : E → Option V
  dst : E → Option V
  flow : E → ℝ
  quality : E → ℝ
  c : V → ℝ
  stock : V → ℝ
  γ : E → ℝ
  Q : E → ℝ
  R : V → ℝ
  β : V → ℝ
  εD : V → ℝ
  εE : V → ℝ

namespace Network
variable {V E : Type*} [Fintype V] [Fintype E] [DecidableEq V] (N : Network V E)

def incoming (i : V) := univ.filter fun e => N.dst e = some i
def outgoing (i : V) := univ.filter fun e => N.src e = some i
def sinks := univ.filter fun e => N.dst e = none

/-- Pointwise balance and box premises. Partition is an identity, whereas
the incoming stock and quality balances admit residuals. -/
structure Accepted (h σ : ℝ) : Prop where
  sign : |σ| = 1
  source : ∀ e i, N.src e = some i → N.quality e = N.c i
  boundary : ∀ e, N.src e = none → h ≤ σ * N.quality e
  partition : ∀ i, (∑ e ∈ N.outgoing i, N.flow e) = N.stock i
  balance : ∀ i, |N.stock i - ∑ e ∈ N.incoming i, N.flow e| ≤ N.εE i
  quality : ∀ i, |N.c i * N.stock i - ∑ e ∈ N.incoming i, N.quality e * N.flow e| ≤ N.εD i
  weight : ∀ e, -N.γ e ≤ N.flow e
  err₀ : ∀ e, 0 ≤ N.γ e
  pad : ∀ i, 0 ≤ N.β i
  box : ∀ i, gap h σ (N.c i) ≤ N.R i
  upper : ∀ e, max (σ * N.quality e - h) 0 ≤ N.Q e

def charge (h σ : ℝ) (e : E) := gap h σ (N.quality e) * max (N.flow e) 0

/-- The incoming error includes every boundary feed. Outgoing error
includes every terminal stock and disposal sink. -/
def cost (h : ℝ) (i : V) :=
  N.εD i + |h| * N.εE i + N.R i * N.β i +
    (∑ e ∈ N.incoming i, N.Q e * N.γ e) + ∑ e ∈ N.outgoing i, N.R i * N.γ e

def total (h : ℝ) := ∑ i, N.cost h i

variable {N}

omit [Fintype V] in
theorem node (ok : N.Accepted h σ) (i : V) :
    (∑ e ∈ N.outgoing i, N.charge h σ e) ≤
      (∑ e ∈ N.incoming i, N.charge h σ e) + N.cost h i := by
  have inflow := deficit (t := N.charge h σ) ok.sign (ok.pad i) (ok.box i)
    (ok.balance i) (ok.quality i) (fun e _ => ok.upper e)
    (fun e _ => ok.weight e) (fun e _ => ok.err₀ e) (fun _ _ => le_rfl)
  rw [sum_add_distrib] at inflow
  have one (e : E) (he : e ∈ N.outgoing i) :
      N.charge h σ e ≤ gap h σ (N.c i) * N.flow e + N.R i * N.γ e := by
    rw [charge, ok.source e i (mem_filter.mp he).2]
    have g₀ := gap_nonneg h σ (N.c i)
    have extend : max (N.flow e) 0 ≤ N.flow e + N.γ e :=
      max_le (le_add_of_nonneg_right (ok.err₀ e)) (by linarith only [ok.weight e])
    refine (mul_le_mul_of_nonneg_left extend g₀).trans ?_
    rw [mul_add]
    exact add_le_add_right (mul_le_mul_of_nonneg_right (ok.box i) (ok.err₀ e)) _
  have outflow := sum_le_sum one
  rw [sum_add_distrib, ← mul_sum, ok.partition] at outflow
  have pad := mul_nonneg (gap_nonneg h σ (N.c i)) (ok.pad i)
  unfold cost
  linarith only [inflow, outflow, pad]

private theorem endpoints (p : E → Option V) (f : E → ℝ) :
    (∑ i : V, ∑ e with p e = some i, f e) + (∑ e with p e = none, f e) =
      ∑ e, f e := by
  simp_rw [sum_filter]
  rw [sum_comm, ← sum_add_distrib]
  apply sum_congr rfl
  intro e _
  cases p e <;> simp

/-- Aggregate deficit bound. The complete edge sum computed from source
fibers equals the same sum computed from destination fibers. Hence all
internal charges cancel once, independent of path multiplicity. -/
theorem network (ok : N.Accepted h σ) :
    ∑ e ∈ N.sinks, N.charge h σ e ≤ N.total h := by
  have boundary : (∑ e with N.src e = none, N.charge h σ e) = 0 := by
    refine sum_eq_zero fun e he => ?_
    have lo := ok.boundary e (mem_filter.mp he).2
    rw [charge, gap, max_eq_right (sub_nonpos.mpr lo), zero_mul]
  have src := endpoints N.src (N.charge h σ)
  have dst := endpoints N.dst (N.charge h σ)
  rw [boundary, add_zero] at src
  have all := sum_le_sum (s := univ) fun i _ => node ok i
  rw [sum_add_distrib] at all
  unfold outgoing incoming at all
  unfold sinks total
  linarith only [src, dst, all]

/-- Turn any subset of terminal edges with a common positive gap into a
single delivery cap. Each gate only needs the disjunction in Gate.branches. -/
theorem aggregate (ok : N.Accepted h σ) {W : Finset E} (sub : W ⊆ N.sinks)
    (hg : 0 < g) {leak : E → ℝ} (hl : ∀ e ∈ W, 0 ≤ leak e)
    (branch : ∀ e ∈ W, N.flow e ≤ leak e ∨ σ * N.quality e ≤ h - g) :
    ∑ e ∈ W, N.flow e ≤ N.total h / g + ∑ e ∈ W, leak e := by
  have nn (e : E) : 0 ≤ N.charge h σ e :=
    mul_nonneg (gap_nonneg _ _ _) (le_max_right _ _)
  have one (e : E) (he : e ∈ W) :
      (N.flow e - leak e) * g ≤ N.charge h σ e := by
    rcases branch e he with off | on
    · exact (mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr off) hg.le).trans (nn e)
    have gap_le : g ≤ gap h σ (N.quality e) :=
      le_max_of_le_left (by linarith only [on])
    rw [mul_comm]
    exact (mul_le_mul_of_nonneg_left ((sub_le_self _ (hl e he)).trans
      (le_max_left _ _)) hg.le).trans (mul_le_mul_of_nonneg_right gap_le (le_max_right _ _))
  rw [← sub_le_iff_le_add, le_div_iff₀ hg, ← sum_sub_distrib, sum_mul]
  exact (sum_le_sum one).trans ((sum_le_sum_of_subset_of_nonneg sub
    (fun e _ _ => nn e)).trans (network ok))

/-- Derive the aggregate bound directly from the chosen gate rows and
product specifications. Only the specified sinks need gates. -/
theorem gated (ok : N.Accepted h σ) {W : Finset E} (sub : W ⊆ N.sinks)
    (hg : 0 < g) {leak : E → ℝ}
    (rows : ∀ e ∈ W, ∃ (gate : Gate (N.flow e)) (a b ρ ε : ℝ),
      gate.leak = leak e ∧ a ≠ 0 ∧ |a| * σ = a ∧
      a * N.quality e + b * gate.z ≤ ρ + ε ∧
      (ρ - b + |b| * gate.δ + ε) / |a| ≤ h - g) :
    ∑ e ∈ W, N.flow e ≤ N.total h / g + ∑ e ∈ W, leak e := by
  apply aggregate ok sub hg
  · intro e he
    obtain ⟨gate, _, _, _, _, hl, _⟩ := rows e he
    exact hl ▸ gate.leak_nonneg
  intro e he
  obtain ⟨gate, _, _, _, _, hl, ha, sign, spec, margin⟩ := rows e he
  rw [← hl]
  exact (gate.branches ha sign spec).imp_right fun on => on.trans margin

/-- Exact specialization. Zero row and bound errors and zero leakage
force every specified sink to have zero delivery. -/
theorem exact_zero (ok : N.Accepted h σ) {W : Finset E} (sub : W ⊆ N.sinks)
    (hg : 0 < g) (branch : ∀ e ∈ W, N.flow e ≤ 0 ∨ σ * N.quality e ≤ h - g)
    (hD : ∀ i, N.εD i = 0) (hE : ∀ i, N.εE i = 0)
    (hβ : ∀ i, N.β i = 0) (hγ : ∀ e, N.γ e = 0)
    {e : E} (he : e ∈ W) : N.flow e = 0 := by
  have cap := aggregate ok sub hg (leak := fun _ => 0) (fun _ _ => le_rfl) branch
  have nonneg (k : E) : 0 ≤ N.flow k := by simpa [hγ] using ok.weight k
  refine le_antisymm ((single_le_sum (fun k _ => nonneg k) he).trans ?_) (nonneg e)
  simpa [total, cost, hD, hE, hβ, hγ] using cap

/-- The strict demand test rules out any accepted point. -/
theorem contradiction (ok : N.Accepted h σ) {W : Finset E} (sub : W ⊆ N.sinks)
    (hg : 0 < g) {leak : E → ℝ} (hl : ∀ e ∈ W, 0 ≤ leak e)
    (branch : ∀ e ∈ W, N.flow e ≤ leak e ∨ σ * N.quality e ≤ h - g)
    {L : ℝ} (demand : L ≤ ∑ e ∈ W, N.flow e)
    (margin : N.total h / g + ∑ e ∈ W, leak e < L) : False :=
  margin.not_ge (demand.trans (aggregate ok sub hg hl branch))

end Network

/-- Telescope the inventory rows and subtract all other inflows at their
upper bounds. The final inventory lower bound and row slacks enter once. -/
theorem inventory {n : ℕ} {stock delivery outside cap demand ε : ℕ → ℝ} {L U : ℝ}
    (initial : stock 0 ≤ U) (final : L ≤ stock n)
    (rows : ∀ t ∈ range n, stock (t+1) - stock t ≤
      delivery t + outside t - demand t + ε t)
    (other : ∀ t ∈ range n, outside t ≤ cap t) :
    L - U + (∑ t ∈ range n, demand t) - (∑ t ∈ range n, ε t) -
      (∑ t ∈ range n, cap t) ≤ ∑ t ∈ range n, delivery t := by
  have h := sum_le_sum rows
  rw [sum_range_sub, sum_add_distrib, sum_sub_distrib, sum_add_distrib] at h
  linarith only [h, initial, final, sum_le_sum other]

end Minlp.Mixing
