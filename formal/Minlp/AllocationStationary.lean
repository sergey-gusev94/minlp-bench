module

public import Minlp.BoxRational

@[expose] public section

/-!
# Stationarity systems on allocation faces

See `report/theory/resource-rank-product-hulls/details.tex`. The objective
is `xᵀ Q x - 2 bᵀ x`. The symmetric matrix may be indefinite. Each status
fixes some coordinates at their bounds and gives one linear system on
the remaining coordinates. Redundant equality rows are allowed. We ask
for uniqueness of the allocation only, so redundant multipliers do not
exclude an otherwise nonsingular candidate.
-/

namespace Minlp.AllocationStationary

open BoxRational

variable {V J : Type*} [Fintype V] (A : J → V → ℚ) (h : J → ℚ) (l u : V → ℚ)
    (Q : V → V → ℚ) (b : V → ℚ)

/-- A free coordinate has status `none`. The other two statuses set it at
the lower or upper bound. A fixed coordinate needs just one status. -/
def Canonical (s : V → Option Bool) : Prop :=
  ∀ i, l i = u i → s i = some false

def Feasible (x : V → ℝ) : Prop :=
  (∀ i, (l i : ℝ) ≤ x i ∧ x i ≤ (u i : ℝ)) ∧
    ∀ j, (∑ i, (A j i : ℝ) * x i) = h j

variable [Fintype J]

/-- The equations alone impose no bounds on the free coordinates.
The multipliers are scaled by a factor of one half. -/
structure Stationary (s : V → Option Bool) (x : V → ℝ) : Prop where
  lower : ∀ i, s i = some false → x i = l i
  upper : ∀ i, s i = some true → x i = u i
  eqn : ∀ j, (∑ i, (A j i : ℝ) * x i) = h j
  gradient : ∃ m : J → ℝ, ∀ i, s i = none → grad Q b x i = ∑ j, (A j i : ℝ) * m j

/-- A rational candidate also supplies rational multipliers. -/
structure Candidate (s : V → Option Bool) (y : V → ℚ) : Prop where
  canonical : Canonical l u s
  feasible : Feasible A h l u (fun i => (y i : ℝ))
  stationary : Stationary A h l u Q b s (fun i => (y i : ℝ))
  isolated : ∀ z, Stationary A h l u Q b s z → z = fun i => (y i : ℝ)
  multipliers : ∃ m : J → ℚ, ∀ i, s i = none → slope Q b y i = ∑ j, A j i * m j

variable {A h l u Q b} {s : V → Option Bool} {y z : V → ℚ}

/-- One allocation per linear system suffices. -/
theorem Candidate.unique (hy : Candidate A h l u Q b s y)
    (hz : Candidate A h l u Q b s z) : y = z := by
  funext i
  exact Rat.cast_injective (α := ℝ) (congrFun (hz.isolated _ hy.stationary) i)

end Minlp.AllocationStationary
