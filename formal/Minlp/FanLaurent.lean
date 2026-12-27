module

public import Minlp.Fan
public import Minlp.FanLaurentReduction

@[expose] public section

/-!
# Fan obstruction for rational exponents

The fan in the four-vertex path arguments of `resource-rank-product-hulls`
and `signed-star-hulls` admits no finite sum of rational-exponent squares.
The result already holds on the open positive orthant, where every
monomial has its usual real value, including those with negative powers.
-/

namespace Minlp.Fan
open MvPolynomial

/-- Taking d = 2 gives the rational-exponent obstruction used for
separation. Each square can have its own finite list of monomials. -/
theorem not_rational_sos {ι : Type*} [Fintype ι] {κ : ι → Type*} [∀ j, Fintype (κ j)]
    {d : ℕ} (hd : 0 < d) (c : ∀ j, κ j → ℝ) (e : ∀ j, κ j → Fin 5 → ℚ)
    (heq : ∀ x : Fin 5 → ℝ, (∀ i, 0 < x i) →
      (∑ j, (rationalSum (c j) (e j) x)^2) = fan (fun i => x i ^ d)) : False := by
  obtain ⟨n, hn, f, hf⟩ := polynomialize c e (polynomial d)
    (fun x hx => (heq x hx).trans (eval_polynomial d x).symm)
  apply not_sos (Nat.mul_pos hn hd) f
  intro x
  simpa only [pow_mul, eval_polynomial] using hf x

end Minlp.Fan
