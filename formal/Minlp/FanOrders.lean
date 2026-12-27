module

public import Mathlib.Algebra.CharZero.Infinite
public import Mathlib.Algebra.Order.Archimedean.Real.Basic
public import Mathlib.Algebra.Polynomial.Roots

@[expose] public section

/-!
# Orders of vanishing in the five-vertex fan obstruction

For the box path argument in `resource-rank-product-hulls`, a restriction
through a zero of the fan kills the low coefficients of each square root.
On the plane of the two end vertices it suffices to know the vanishing
from one end. Every pair of distinct positive exponents summing to d
contains an exponent below d/2.
-/

open Finset Polynomial

namespace Minlp.Fan

variable {ι : Type*} [Fintype ι] {d : ℕ}

private theorem first_square (p : ℝ[X]) (k : ℕ) (h : ∀ j < k, p.coeff j = 0) :
    (p ^ 2).coeff (2*k) = (p.coeff k)^2 := by
  rw [sq, coeff_mul, sum_eq_single (k,k), sq]
  · rintro ⟨a,b⟩ hab hne
    have he : a + b = 2*k := mem_antidiagonal.mp hab
    by_cases ha : a < k
    · simp [h a ha]
    · have hb : b < k := by
        by_contra hbk
        exact hne (Prod.ext (show a = k by omega) (show b = k by omega))
      simp [h b hb]
  · simp [two_mul]

/-- A sum of squares with no terms below degree d has summands with
no terms of degree strictly below d/2. Only the even coefficients of
the total enter the induction. -/
theorem low_orders_of_coeff (f : ι → ℝ[X])
    (h : ∀ k, 2*k < d → (∑ i, f i ^ 2).coeff (2*k) = 0) :
    ∀ i k, 2*k < d → (f i).coeff k = 0 := by
  intro i k
  induction k using Nat.strong_induction_on generalizing i with
  | h k ih =>
    intro hk
    have he := h k hk
    rw [finsetSum_coeff] at he
    have hs (j : ι) : (f j ^ 2).coeff (2*k) = ((f j).coeff k)^2 :=
      first_square _ _ fun n hn => ih n hn j (by omega)
    simp_rw [hs] at he
    have hz := (sum_eq_zero_iff_of_nonneg (s := univ)
      (f := fun j => ((f j).coeff k)^2) (fun _ _ => sq_nonneg _)).mp he i (mem_univ _)
    exact sq_eq_zero_iff.mp hz

/-- Restrict the fan through a zero on the three-coordinate branch. -/
theorem low_orders (f : ι → ℝ[X]) (r : ℝ)
    (h : ∀ x : ℝ, ∑ i, ((f i).eval x)^2 = x^(2*d) + 2*r*x^d) :
    ∀ i k, 2*k < d → (f i).coeff k = 0 := by
  have he : ∑ i, f i ^ 2 = X^(2*d) + C (2*r) * X^d := by
    apply Polynomial.funext
    intro x
    simpa only [eval_finsetSum, eval_pow, eval_add, eval_mul, eval_C, eval_X] using h x
  apply low_orders_of_coeff f
  intro k hk
  rw [he, coeff_add, coeff_X_pow, coeff_C_mul_X_pow, ite_eq_right (show 2*k ≠ 2*d by omega),
    ite_eq_right hk.ne, add_zero]

private theorem middle_bound (p : ℝ[X]) (hd : 0 < d)
    (hl : ∀ k, 0 < k → 2*k < d → p.coeff k = 0) :
    2 * (p.coeff 0 * p.coeff d) ≤ (p ^ 2).coeff d := by
  have hs : ({(0,d),(d,0)} : Finset (ℕ × ℕ)) ⊆ antidiagonal d := by
    intro x hx
    simp only [mem_insert, mem_singleton] at hx
    rcases hx with rfl | rfl <;> simp
  rw [sq, coeff_mul]
  calc
    _ = ∑ x ∈ ({(0,d),(d,0)} : Finset (ℕ × ℕ)), p.coeff x.1 * p.coeff x.2 := by
      simp [hd.ne, two_mul, mul_comm (p.coeff d)]
    _ ≤ _ := by
      apply sum_le_sum_of_subset_of_nonneg hs
      rintro ⟨a,b⟩ hab hne
      have he : a + b = d := mem_antidiagonal.mp hab
      have ha : a ≠ 0 := by
        intro e
        exact hne (by simp [e, show b = d by omega])
      have hb : b ≠ 0 := by
        intro e
        exact hne (by simp [e, show a = d by omega])
      change 0 ≤ p.coeff a * p.coeff b
      rcases lt_trichotomy a b with h|h|h
      · rw [hl a (by omega) (by omega), zero_mul]
      · rw [h]
        exact mul_self_nonneg _
      · rw [hl b (by omega) (by omega), mul_zero]

/-- Both the fan and four-leaf-star restrictions have no middle term.
The two ordered pairs of endpoint exponents contribute twice the
coefficient inner product. All other contributions are nonnegative. -/
theorem plane_nonpos (f : ι → ℝ[X]) (hd : 0 < d)
    (h : ∀ x : ℝ, ∑ i, ((f i).eval x)^2 = x^(2*d) + 1)
    (hl : ∀ i k, 0 < k → 2*k < d → (f i).coeff k = 0) :
    ∑ i, (f i).coeff 0 * (f i).coeff d ≤ 0 := by
  have eq : ∑ i, f i ^ 2 = X^(2*d) + 1 := by
    apply Polynomial.funext
    intro x
    simpa only [eval_finsetSum, eval_pow, eval_add, eval_one, eval_X] using h x
  have hle : 2 * ∑ i, (f i).coeff 0 * (f i).coeff d ≤ (∑ i, f i ^ 2).coeff d := by
    rw [finsetSum_coeff, mul_sum]
    exact sum_le_sum fun i _ => middle_bound (f i) hd (hl i)
  rw [eq] at hle
  simp [coeff_X_pow, coeff_one, hd.ne', show d ≠ 2*d by omega] at hle
  exact nonpos_of_mul_nonpos_right hle zero_lt_two

/-- On the end-vertex plane each constant coefficient agrees with its
degree-d coefficient. The inner product would then equal one. -/
theorem plane_contradiction (f : ι → ℝ[X]) (hd : 0 < d)
    (h : ∀ x : ℝ, ∑ i, ((f i).eval x)^2 = x^(2*d) + 1)
    (he : ∀ i, (f i).coeff 0 = (f i).coeff d)
    (hl : ∀ i k, 0 < k → 2*k < d → (f i).coeff k = 0) : False := by
  have hle := plane_nonpos f hd h hl
  have h₀ : ∑ i, (f i).coeff 0 ^ 2 = 1 := by
    simpa [coeff_zero_eq_eval_zero, zero_pow (show 2*d ≠ 0 by omega)] using h 0
  simp_rw [← he, ← sq] at hle
  rw [h₀] at hle
  exact one_pos.not_ge hle

end Minlp.Fan
