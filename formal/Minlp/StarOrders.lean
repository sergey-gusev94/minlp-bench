module

public import Minlp.FanOrders
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Coefficient comparisons for the four-leaf star

The two restrictions of the star agree on their common hub plane.
The resulting leaf coefficient vectors have positive inner product,
in conflict with the degree-d coefficient on their plane.
-/

open Finset Polynomial
namespace Minlp.StarForm

variable {ι : Type*} [Fintype ι] {d : ℕ}

/-- The squared norms of α, β and α+β fix the inner product of
the first and last leaf coefficients. -/
theorem cross_terms (α β θ : ι → ℝ)
    (ha : ∑ i, (α i)^2 = 1) (hb : ∑ i, (β i)^2 = 3)
    (hab : ∑ i, (α i + β i)^2 = 4) (he : ∀ i, θ i = (α i - β i)/2) :
    ∑ i, α i * θ i = 1/2 := by
  have eq : 4 * ∑ i, α i * θ i =
      3 * ∑ i, (α i)^2 + (∑ i, (β i)^2) - ∑ i, (α i + β i)^2 := by
    rw [mul_sum, mul_sum, ← sum_add_distrib, ← sum_sub_distrib]
    exact sum_congr rfl fun i _ => by rw [he]; ring
  linarith only [eq, ha, hb, hab]

/-- A positive endpoint inner product is incompatible with the
vanishing middle coefficient on the plane of leaves a and e. -/
theorem plane_contradiction (f : ι → ℝ[X]) (hd : 0 < d)
    (h : ∀ x : ℝ, ∑ i, ((f i).eval x)^2 = x^(2*d) + 1)
    (he : ∑ i, (f i).coeff 0 * (f i).coeff d = 1/2)
    (hl : ∀ i k, 0 < k → 2*k < d → (f i).coeff k = 0) : False := by
  have hle := Fan.plane_nonpos f hd h hl
  linarith only [he, hle]

end Minlp.StarForm
