module

public import Minlp.FanLaurentRing
public import Minlp.StarForm

@[expose] public section

/-!
# Rational-exponent obstruction for the four-leaf star

Apply the same denominator clearing as for the fan, now to the
six-variable form in `signed-star-hulls`. Both conclusions hold for
every positive integer power, in particular the square substitution
used in the separation argument.
-/

namespace Minlp.StarForm

theorem not_rational_sos {ι : Type*} [Fintype ι] {κ : ι → Type*} [∀ j, Fintype (κ j)]
    {d : ℕ} (hd : 0 < d) (c : ∀ j, κ j → ℝ) (e : ∀ j, κ j → Fin 6 → ℚ)
    (heq : ∀ x : Fin 6 → ℝ, (∀ i, 0 < x i) →
      (∑ j, (Fan.rationalSum (c j) (e j) x)^2) = star (fun i => x i ^ d)) : False := by
  obtain ⟨n, hn, f, hf⟩ := Fan.polynomialize c e (polynomial d)
    (fun x hx => (heq x hx).trans (eval_polynomial d x).symm)
  apply not_sos (Nat.mul_pos hn hd) f
  intro x
  simpa only [pow_mul, eval_polynomial] using hf x

theorem not_groupRing_sos {d : ℕ} (hd : 0 < d) :
    ¬ IsSumSq (Fan.toRationalExponents (polynomial d)) := by
  intro h
  obtain ⟨n, hn, _, f, hf⟩ := Fan.groupRing_sos h
  apply not_sos (Nat.mul_pos hn hd) f
  intro x
  simpa only [pow_mul, eval_polynomial] using hf x

end Minlp.StarForm
