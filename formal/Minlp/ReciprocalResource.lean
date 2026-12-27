module

public import Mathlib.Algebra.BigOperators.Finsupp.Basic
public import Mathlib.Algebra.Order.BigOperators.Ring.Finset
public import Mathlib.Data.Finset.Max
public import Mathlib.Data.Fintype.BigOperators
public import Mathlib.Data.Fintype.Prod
public import Mathlib.Data.Fintype.Sigma
public import Mathlib.Tactic.Abel
public import Mathlib.Tactic.Linarith

@[expose] public section

/-!
# Multiple-choice reciprocal resource certificates

See `report/topics/reciprocal-resource-certificate/method.tex`. Each resource
has its own finite selector set. The additional constraints can depend on
both the resources and their selectors. The certificate permits costs of
either sign and works over the rationals and the reals.
-/

namespace Minlp.ReciprocalResource
open Finset

variable {R : Type*} {K : R → Type*} {F : Type*} [Field F] [LinearOrder F]
  [IsStrictOrderedRing F]

structure Model (F R : Type*) (K : R → Type*) [Zero F] [LT F] where
  c : R → F
  D : ∀ r, K r → F
  positive : ∀ r k, 0 < D r k
  budget : F
  side : (R → F) → (∀ r, K r → ℕ) → Prop

namespace Model

variable (P : Model F R K)

/-- Natural selectors of sum one are automatically binary. -/
def Links [∀ r, Fintype (K r)] (x : R → F) (z : ∀ r, K r → ℕ) : Prop :=
  (∀ r, ∑ k, z r k = 1) ∧ ∀ r, x r = ∑ k, P.D r k * z r k

def Feasible [Fintype R] [∀ r, Fintype (K r)] (x : R → F) (z : ∀ r, K r → ℕ) : Prop :=
  P.Links x z ∧ ∑ r, x r ≤ P.budget ∧ P.side x z

def objective [Fintype R] (x : R → F) := ∑ r, P.c r / x r

def priced (p : F) (r : R) (k : K r) := P.c r / P.D r k + p * P.D r k

def Checked (p : F) (h : R → F) : Prop :=
  0 ≤ p ∧ ∀ r k, h r ≤ P.priced p r k

def bound [Fintype R] (p : F) (h : R → F) := ∑ r, h r - p * P.budget

variable [∀ r, Fintype (K r)] {x : R → F} {z : ∀ r, K r → ℕ}

omit [IsStrictOrderedRing F] in
theorem decode [∀ r, DecidableEq (K r)] :
    P.Links x z ↔ ∃ j : ∀ r, K r, (∀ r, x r = P.D r (j r)) ∧
      ∀ r k, z r k = if k = j r then 1 else 0 := by
  constructor
  · rintro ⟨hz, hx⟩
    have one (r) : ∃ i, ∀ k, z r k = if k = i then 1 else 0 := by
      have h := hz r
      rw [← Finsupp.equivFunOnFinite_symm_sum, Finsupp.sum_eq_one_iff] at h
      obtain ⟨i, hi⟩ := h
      refine ⟨i, fun k => ?_⟩
      have he : z r k = (Finsupp.single i 1 : K r →₀ ℕ) k := DFunLike.congr_fun hi k
      simp [he, Finsupp.single_apply, eq_comm]
    choose j hj using one
    refine ⟨j, fun r => ?_, hj⟩
    rw [hx]
    simp [hj]
  · rintro ⟨j, hx, hz⟩
    constructor <;> intro r <;> simp [hz, hx]

omit [IsStrictOrderedRing F] in
theorem positive_of_links (hx : P.Links x z) : ∀ r, 0 < x r := by
  classical
  obtain ⟨j, h, -⟩ := P.decode.mp hx
  exact fun r => (P.positive r (j r)).trans_eq (h r).symm

variable {p : F} {h : R → F}

/-- This uses the priced inequalities at just the selected columns. -/
theorem reduced_nonneg (hc : P.Checked p h) (hx : P.Links x z) (r : R) :
    0 ≤ P.c r / x r + p * x r - h r := by
  classical
  obtain ⟨j, hD, -⟩ := P.decode.mp hx
  rw [hD]
  exact sub_nonneg.mpr (hc.2 r (j r))

variable [Fintype R]

omit [∀ r, Fintype (K r)] [IsStrictOrderedRing F] in
theorem gap (p : F) (h x : R → F) :
    P.objective x - P.bound p h =
    (∑ r, (P.c r / x r + p * x r - h r)) + p * (P.budget - ∑ r, x r) := by
  rw [sum_sub_distrib, sum_add_distrib, ← mul_sum, mul_sub, objective, bound]
  abel

/-- Every checked vector of local lower bounds yields a global lower bound. -/
theorem floor (hc : P.Checked p h) (hx : P.Feasible x z) :
    P.bound p h ≤ P.objective x := by
  rw [← sub_nonneg, P.gap]
  exact add_nonneg (sum_nonneg fun r _ => P.reduced_nonneg hc hx.1 r)
    (mul_nonneg hc.1 (sub_nonneg.mpr hx.2.1))

theorem attainment (hc : P.Checked p h) (hx : P.Feasible x z) :
    P.objective x = P.bound p h ↔
      (∀ r, h r = P.c r / x r + p * x r) ∧ p * (P.budget - ∑ r, x r) = 0 := by
  have hnn := fun r (_ : r ∈ univ) => P.reduced_nonneg hc hx.1 r
  have hsum := sum_nonneg hnn
  have hb := mul_nonneg hc.1 (sub_nonneg.mpr hx.2.1)
  rw [← sub_eq_zero, P.gap]
  constructor
  · intro zero
    have eq : (∑ r, (P.c r / x r + p * x r - h r)) = 0 := by
      linarith only [zero, hsum, hb]
    refine ⟨fun r => ?_, by linarith only [zero, eq]⟩
    exact (sub_eq_zero.mp ((sum_eq_zero_iff_of_nonneg hnn).mp eq r (mem_univ r))).symm
  · rintro ⟨localEq, cs⟩
    simp [localEq, cs]

/-- The validator sees only the local inequalities, full primal feasibility
and objective equality. It need not know how the price or point was found. -/
theorem certificate (hc : P.Checked p h) (hx : P.Feasible x z)
    (heq : P.objective x = P.bound p h) :
    IsLeast {v | ∃ y w, P.Feasible y w ∧ P.objective y = v} (P.bound p h) := by
  refine ⟨⟨x, z, hx, heq⟩, ?_⟩
  rintro _ ⟨_, _, hy, rfl⟩
  exact P.floor hc hy

/-- The priced value at any complete choice vector. -/
def prices (p : F) (j : ∀ r, K r) (r : R) := P.priced p r (j r)

omit [Fintype R] [IsStrictOrderedRing F] in
/-- Each group has a unique first minimizer in selector order, even if
distinct selector indices carry the same resource quantity. -/
theorem first_min [∀ r, LinearOrder (K r)] [∀ r, Nonempty (K r)] (p : F) :
    ∃! j : ∀ r, K r, ∀ r k, P.prices p j r ≤ P.priced p r k ∧
      (P.prices p j r = P.priced p r k → j r ≤ k) := by
  have pick (r) : ∃ i, ∀ k, P.priced p r i ≤ P.priced p r k ∧
      (P.priced p r i = P.priced p r k → i ≤ k) := by
    obtain ⟨m, _, hm⟩ := exists_min_image univ (P.priced p r) univ_nonempty
    let T := univ.filter fun k => P.priced p r k = P.priced p r m
    have ht : T.Nonempty := ⟨m, mem_filter.mpr ⟨mem_univ _, rfl⟩⟩
    have he := (mem_filter.mp (T.min'_mem ht)).2
    refine ⟨T.min' ht, fun k => ⟨he.trans_le (hm k (mem_univ _)), fun h => ?_⟩⟩
    exact T.min'_le _ (mem_filter.mpr ⟨mem_univ _, h.symm.trans he⟩)
  choose j hj using pick
  refine ⟨j, hj, fun i hi => funext fun r => ?_⟩
  have eq := (hi r (j r)).1.antisymm (hj r (i r)).1
  exact ((hi r (j r)).2 eq).antisymm ((hj r (i r)).2 eq.symm)

omit [Fintype R] [IsStrictOrderedRing F] in
theorem generated_links [∀ r, DecidableEq (K r)] (j : ∀ r, K r) :
    P.Links (fun r => P.D r (j r)) (fun r k => if k = j r then 1 else 0) :=
  P.decode.mpr ⟨j, fun _ => rfl, fun _ _ => rfl⟩

/-- The best checked bound for a fixed nonnegative price equals the minimum
of the Lagrangian over all choices. Both the budget and the extra rows
are omitted from this minimum. -/
theorem dual {j : ∀ r, K r} (hj : P.Checked p (P.prices p j)) :
    IsGreatest {v | ∃ a, P.Checked p a ∧ P.bound p a = v} (P.bound p (P.prices p j)) ∧
    IsLeast {v | ∃ x z, P.Links x z ∧
      P.objective x + p * ((∑ r, x r) - P.budget) = v} (P.bound p (P.prices p j)) := by
  classical
  constructor
  · refine ⟨⟨_, hj, rfl⟩, ?_⟩
    rintro _ ⟨_, ha, rfl⟩
    exact sub_le_sub (sum_le_sum fun r _ => ha.2 r (j r)) le_rfl
  · refine ⟨⟨_, _, P.generated_links j, ?_⟩, ?_⟩
    · simp only [objective, bound, prices, priced, sum_add_distrib, ← mul_sum, mul_sub]
      abel
    · rintro _ ⟨x, _, hx, rfl⟩
      have hs := sum_nonneg (s := univ) fun r _ => P.reduced_nonneg hj hx r
      rw [mul_sub]
      linarith only [hs, P.gap p (P.prices p j) x, mul_sub p P.budget (∑ r, x r)]

/-- Ties can be resolved in any order for the point being tested. -/
theorem optimal [∀ r, DecidableEq (K r)] {j : ∀ r, K r}
    (hj : P.Checked p (P.prices p j))
    (budget : ∑ r, P.D r (j r) ≤ P.budget)
    (side : P.side (fun r => P.D r (j r)) (fun r k => if k = j r then 1 else 0))
    (slack : p = 0 ∨ ∑ r, P.D r (j r) = P.budget) :
    IsLeast {v | ∃ y w, P.Feasible y w ∧ P.objective y = v}
      (P.objective (fun r => P.D r (j r))) := by
  have hx : P.Feasible (fun r => P.D r (j r)) (fun r k => if k = j r then 1 else 0) :=
    ⟨P.generated_links j, budget, side⟩
  have eq := (P.attainment hj hx).mpr ⟨fun _ => rfl, by rcases slack with h|h <;> simp [h]⟩
  rw [eq]
  exact P.certificate hj hx eq

end Model

/-- One evaluation per selector in each of the minimization and recheck passes. -/
theorem priced_evaluations (K : R → Type*) [Fintype R] [∀ r, Fintype (K r)] :
    Fintype.card (Bool × (Σ r, K r)) = 2 * ∑ r, Fintype.card (K r) := by
  simp [Fintype.card_prod, Fintype.card_sigma]

/-- A family with a uniform duality gap. With one resource, two quantities
straddling the budget and no other constraints, only the smaller quantity
is feasible. Every price yields a bound at most the interpolated cost. -/
theorem strict_gap {c l u B p h : F} (hc : 0 < c) (hl : 0 < l) (hb : l < B) (hu : B < u)
    (lo : h ≤ c / l + p * l) (hi : h ≤ c / u + p * u) :
    h - p * B ≤ ((u - B) * (c / l) + (B - l) * (c / u)) / (u - l) ∧
      ((u - B) * (c / l) + (B - l) * (c / u)) / (u - l) < c / l := by
  have pos := sub_pos.mpr (hb.trans hu)
  have lt : c / u < c / l := div_lt_div_of_pos_left hc hl (hb.trans hu)
  constructor
  · rw [le_div_iff₀ pos]
    linarith only [mul_le_mul_of_nonneg_left lo (sub_nonneg.mpr hu.le),
      mul_le_mul_of_nonneg_left hi (sub_nonneg.mpr hb.le)]
  · rw [div_lt_iff₀ pos]
    linarith only [mul_lt_mul_of_pos_left lt (sub_pos.mpr hb)]

end Minlp.ReciprocalResource
