module

public import Mathlib.Algebra.Polynomial.Derivative
public import Mathlib.Algebra.Polynomial.Div
public import Mathlib.Basic.Real.Basic
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Comparing orders of polynomial factors on the star branches

Multiply the logarithmic derivative by `X - C a` before evaluating at
`a`. The resulting coefficient is the root multiplicity, including zero
when the polynomial does not vanish there.
-/

namespace Minlp.StarMultiplicity
open Polynomial

private theorem factor_derivative (a : ℝ) (m : ℕ) (p : ℝ[X]) :
    (X - C a) * derivative ((X - C a) ^ m * p) =
      (X - C a) ^ m * (C (m : ℝ) * p + (X - C a) * derivative p) := by
  cases m with
  | zero => simp
  | succ n =>
    rw [derivative_mul, derivative_X_sub_C_pow, Nat.succ_sub_one, pow_succ]
    ring

private theorem compare_orders (a : ℝ) (m n : ℕ) (p q : ℝ[X])
    (hp : p.eval a ≠ 0) (hq : q.eval a ≠ 0)
    (he : derivative ((X - C a) ^ m * p) * ((X - C a) ^ n * q) =
      (X - C a) ^ m * p * derivative ((X - C a) ^ n * q)) : m = n := by
  have hx := X_sub_C_ne_zero a
  have h := congrArg (fun z => (X - C a) * z) he
  rw [← mul_assoc, factor_derivative, mul_left_comm (X - C a) (_ * p), factor_derivative,
    mul_mul_mul_comm, mul_mul_mul_comm _ p] at h
  have e := congrArg (eval a) (mul_left_cancel₀ (mul_ne_zero (pow_ne_zero m hx)
    (pow_ne_zero n hx)) h)
  simp only [eval_mul, eval_add, eval_C, eval_sub, eval_X, sub_self, zero_mul, add_zero] at e
  rw [mul_left_comm (eval a p), ← mul_assoc (n : ℝ)] at e
  exact Nat.cast_injective (R := ℝ) (mul_right_cancel₀ hp (mul_right_cancel₀ hq e))

/-- Equality of logarithmic derivatives forces equality of every root order. -/
theorem rootMultiplicity_eq {U V : ℝ[X]} (hu : U ≠ 0) (hv : V ≠ 0)
    (he : derivative U * V = U * derivative V) (a : ℝ) :
    U.rootMultiplicity a = V.rootMultiplicity a := by
  classical
  refine compare_orders a _ _ _ _ (eval_divByMonic_pow_rootMultiplicity_ne_zero a hu)
    (eval_divByMonic_pow_rootMultiplicity_ne_zero a hv) ?_
  simpa only [pow_mul_divByMonic_rootMultiplicity_eq] using he

end Minlp.StarMultiplicity
