module

public import Minlp.FanLaurent
public import Mathlib.Algebra.MonoidAlgebra.Basic

@[expose] public section

/-!
# The fan in the group ring of rational exponents

The exponent vectors form an additive group. On positive inputs their
monomials give a multiplicative map, hence an evaluation homomorphism
from the group ring. Its restriction to ordinary polynomials is the usual
evaluation.
-/

noncomputable section
namespace Minlp.Fan
open Finset MvPolynomial

variable {σ : Type*} [Fintype σ]

def character (x : σ → ℝ) (hx : ∀ i, 0 < x i) :
    Multiplicative (σ → ℚ) →* ℝ where
  toFun a := ∏ i, x i ^ (a.toAdd i : ℝ)
  map_one' := by
    change (∏ i, x i ^ ((0:ℚ) : ℝ)) = 1
    simp
  map_mul' a b := by
    change (∏ i, x i ^ ((a.toAdd i + b.toAdd i : ℚ) : ℝ)) = _
    simp only [Rat.cast_add, Real.rpow_add (hx _), prod_mul_distrib]

def rationalEval (x : σ → ℝ) (hx : ∀ i, 0 < x i) :
    AddMonoidAlgebra ℝ (σ → ℚ) →ₐ[ℝ] ℝ := AddMonoidAlgebra.lift _ _ _ (character x hx)

theorem rationalEval_eq (x : σ → ℝ) (hx : ∀ i, 0 < x i)
    (f : AddMonoidAlgebra ℝ (σ → ℚ)) :
    rationalEval x hx f = rationalSum (fun a : f.coeff.support => f.coeff a)
      (fun a : f.coeff.support => a.val) x := by
  rw [rationalEval, AddMonoidAlgebra.lift_apply, Finsupp.sum, rationalSum]
  simp only [smul_eq_mul]
  exact sum_subtype (p := fun a => a ∈ f.coeff.support) f.coeff.support (fun _ => Iff.rfl)
    (fun a => f.coeff a * ∏ i, x i ^ (a i : ℝ))

variable [DecidableEq σ]

/-- Map the variable indexed by i to the monomial with unit exponent at i. -/
def toRationalExponents : MvPolynomial σ ℝ →ₐ[ℝ] AddMonoidAlgebra ℝ (σ → ℚ) :=
  aeval fun i => AddMonoidAlgebra.single (Pi.single i 1) 1

theorem rationalEval_polynomial (x : σ → ℝ) (hx : ∀ i, 0 < x i) (p : MvPolynomial σ ℝ) :
    rationalEval x hx (toRationalExponents p) = eval x p := by
  induction p using MvPolynomial.induction_on with
  | C a =>
    rw [toRationalExponents, aeval_C, AlgHom.commutes, eval_C]
    rfl
  | add p q hp hq => rw [map_add, map_add, hp, hq, map_add]
  | mul_X p i hp =>
    rw [map_mul, map_mul, hp, map_mul, eval_X]
    congr 1
    rw [toRationalExponents, aeval_X, rationalEval, AddMonoidAlgebra.lift_single, one_smul]
    change (∏ j, x j ^ (((Pi.single i 1 : σ → ℚ) j) : ℝ)) = x i
    rw [prod_eq_single_of_mem i (mem_univ _)]
    · simp
    intro j _ hj
    simp [Pi.single_eq_of_ne hj]

/-- An ordinary polynomial which is a sum of squares in the group ring
must become a polynomial sum of squares under some power substitution. -/
theorem groupRing_sos {p : MvPolynomial σ ℝ} (h : IsSumSq (toRationalExponents p)) :
    ∃ n : ℕ, 0 < n ∧ ∃ (k : ℕ) (g : Fin k → MvPolynomial σ ℝ), ∀ x : σ → ℝ,
      (∑ j, (eval x (g j))^2) = eval (fun i => x i ^ n) p := by
  obtain ⟨k, f, hf⟩ := finite_squares h
  let c (j : Fin k) (a : (f j).coeff.support) := (f j).coeff a
  let e (j : Fin k) (a : (f j).coeff.support) := a.val
  have eq (x : σ → ℝ) (hx : ∀ i, 0 < x i) :
      (∑ j, (rationalSum (c j) (e j) x)^2) = eval x p := by
    rw [← rationalEval_polynomial x hx, hf, map_sum]
    simp only [map_pow, rationalEval_eq, c, e]
  obtain ⟨n, hn, g, hg⟩ := polynomialize c e p eq
  exact ⟨n, hn, k, g, hg⟩

/-- The exact group-ring statement used before separation for the fan. -/
theorem not_groupRing_sos {d : ℕ} (hd : 0 < d) :
    ¬ IsSumSq (toRationalExponents (polynomial d)) := by
  intro h
  obtain ⟨n, hn, _, f, hf⟩ := groupRing_sos h
  apply not_sos (Nat.mul_pos hn hd) f
  intro x
  simpa only [pow_mul, eval_polynomial] using hf x

end Minlp.Fan
