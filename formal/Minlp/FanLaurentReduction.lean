module

public import Mathlib.Algebra.MvPolynomial.Expand
public import Mathlib.Algebra.MvPolynomial.Funext
public import Mathlib.Algebra.MvPolynomial.NoZeroDivisors
public import Mathlib.Analysis.SpecialFunctions.Pow.Real
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Removing rational and negative exponents from sums of squares

For a polynomial target it suffices to assume an identity on the strictly
positive orthant. Substitute a common power to clear denominators and
multiply the factors by a common monomial to clear negative exponents.
The resulting polynomial identity holds on all real inputs. At a coordinate
hyperplane the squared terms cannot cancel, so one can divide the same
monomial back out of every factor.
-/

noncomputable section
namespace Minlp.Fan
open Finset MvPolynomial

variable {σ ι : Type*} [Fintype ι]

/-- Splitting off the constant term in one variable. -/
private theorem split_at [DecidableEq σ] (i : σ) (p : MvPolynomial σ ℝ) :
    ∃ q : MvPolynomial σ ℝ, ∀ x : σ → ℝ,
      eval x p = eval (Function.update x i 0) p + x i * eval x q := by
  induction p using MvPolynomial.induction_on with
  | C a => exact ⟨0, by simp⟩
  | add p q hp hq =>
    obtain ⟨f, hf⟩ := hp
    obtain ⟨g, hg⟩ := hq
    refine ⟨f + g, fun x => ?_⟩
    simp only [map_add, hf x, hg x]
    ring
  | mul_X p j ih =>
    by_cases h : j = i
    · subst j
      exact ⟨p, fun x => by simp [mul_comm]⟩
    obtain ⟨f, hf⟩ := ih
    refine ⟨f * X j, fun x => ?_⟩
    simp only [map_mul, eval_X, Function.update_of_ne h, hf x]
    ring

private def squares (ι : Type*) [Fintype ι] (p : MvPolynomial σ ℝ) :=
  ∃ f : ι → MvPolynomial σ ℝ, (∑ j, f j ^ 2) = p

private theorem remove_variable (i : σ) (p : MvPolynomial σ ℝ)
    (h : squares ι (X i ^ 2 * p)) : squares ι p := by
  classical
  obtain ⟨f, hf⟩ := h
  have factor (j : ι) : X i ∣ f j := by
    obtain ⟨g, hg⟩ := split_at i (f j)
    refine ⟨g, MvPolynomial.funext fun x => ?_⟩
    let y := Function.update x i 0
    have hz : ∑ j, (eval y (f j))^2 = 0 := by
      simpa [y] using congrArg (eval y) hf
    have hzero := (sum_eq_zero_iff_of_nonneg (fun j _ => sq_nonneg _)).mp hz j (mem_univ j)
    rw [hg x, show eval y (f j) = 0 from sq_eq_zero_iff.mp hzero, zero_add, map_mul, eval_X]
  choose g hg using factor
  refine ⟨g, mul_left_cancel₀ (pow_ne_zero 2 (X_ne_zero i)) ?_⟩
  rw [← hf, mul_sum]
  exact sum_congr rfl fun j _ => by rw [hg j, mul_pow]

private theorem remove_power (i : σ) (n : ℕ) (p : MvPolynomial σ ℝ)
    (h : squares ι ((X i ^ n)^2 * p)) : squares ι p := by
  induction n with
  | zero => simpa using h
  | succ n ih =>
    rw [pow_succ' (X i) n, mul_pow, mul_assoc] at h
    exact ih (remove_variable i _ h)

private theorem remove_monomial (s : Finset σ) (n : ℕ) (p : MvPolynomial σ ℝ)
    (h : squares ι ((∏ i ∈ s, X i ^ n)^2 * p)) : squares ι p := by
  classical
  induction s using Finset.induction_on with
  | empty => simpa using h
  | @insert i s hi ih =>
    rw [prod_insert hi, mul_pow, mul_assoc] at h
    exact ih (remove_power i n _ h)

/-- One substitution and one shift suffice for any finite list of signed
rational exponents. This also covers an empty list. -/
private theorem clear {S : Type*} [Fintype S] (e : S → ℚ) :
    ∃ d : ℕ, 0 < d ∧ ∃ N : ℕ, ∃ E : S → ℕ, ∀ s, (E s : ℝ) = N + d * (e s : ℝ) := by
  let d := ∏ s, (e s).den
  have hd : 0 < d := prod_pos fun _ _ => Rat.den_pos _
  have integral (s : S) : ∃ z : ℤ, (z : ℚ) = d * e s := by
    obtain ⟨k, hk⟩ := dvd_prod_of_mem (fun t => (e t).den) (mem_univ s)
    refine ⟨k * (e s).num, ?_⟩
    change d = _ at hk
    rw [hk, Nat.cast_mul, Int.cast_mul, Int.cast_natCast, mul_comm ((e s).den : ℚ),
      mul_assoc, Rat.den_mul_eq_num]
  choose z hz using integral
  let N := ∑ s, (z s).natAbs
  refine ⟨d, hd, N, fun s => ((N:ℤ) + z s).toNat, fun s => ?_⟩
  have h : (z s).natAbs ≤ N := single_le_sum (f := fun t => (z t).natAbs)
    (fun _ _ => Nat.zero_le _) (mem_univ s)
  have hn : 0 ≤ (N:ℤ) + z s := by omega
  have h' : ((((N:ℤ) + z s).toNat : ℕ) : ℝ) = (N:ℝ) + (z s:ℝ) := by
    exact_mod_cast Int.toNat_of_nonneg hn
  rw [h']
  congr 1
  simpa using congrArg (Rat.cast : ℚ → ℝ) (hz s)

variable [Fintype σ]

/-- A finite sum of monomials on the positive orthant. The exponents
may be negative, rational, repeated, or zero. -/
def rationalSum {κ : Type*} [Fintype κ] (c : κ → ℝ) (e : κ → σ → ℚ) (x : σ → ℝ) : ℝ :=
  ∑ k, c k * ∏ i, (x i) ^ (e k i : ℝ)

/-- Every rational-exponent representation of a polynomial as a sum
of squares yields a polynomial representation after a common positive
integer power substitution. The number of squares stays the same. -/
theorem polynomialize {κ : ι → Type*} [∀ j, Fintype (κ j)]
    (c : ∀ j, κ j → ℝ) (e : ∀ j, κ j → σ → ℚ) (p : MvPolynomial σ ℝ)
    (h : ∀ x : σ → ℝ, (∀ i, 0 < x i) →
      (∑ j, (rationalSum (c j) (e j) x)^2) = eval x p) :
    ∃ d : ℕ, 0 < d ∧ ∃ f : ι → MvPolynomial σ ℝ, ∀ x : σ → ℝ,
      (∑ j, (eval x (f j))^2) = eval (fun i => x i ^ d) p := by
  obtain ⟨d, hd, N, E, hE⟩ := clear
    (fun s : (Σ j, κ j) × σ => e s.1.1 s.1.2 s.2)
  let f : ι → MvPolynomial σ ℝ := fun j =>
    ∑ k, C (c j k) * ∏ i, X i ^ E (⟨j,k⟩, i)
  let m : MvPolynomial σ ℝ := ∏ i, X i ^ N
  have eval_f (x : σ → ℝ) (hx : ∀ i, 0 < x i) (j : ι) :
      eval x (f j) = eval x m * rationalSum (c j) (e j) (fun i => x i ^ d) := by
    simp only [f, m, map_sum, map_prod, map_mul, map_pow, eval_C, eval_X, rationalSum, mul_sum]
    refine sum_congr rfl fun k _ => ?_
    rw [mul_left_comm _ (c j k), ← prod_mul_distrib]
    congr 1
    refine prod_congr rfl fun i _ => ?_
    rw [← Real.rpow_natCast (x i) (E _), hE, Real.rpow_add (hx i), Real.rpow_natCast,
      Real.rpow_natCast_mul (hx i).le]
  have hs : squares ι (m^2 * MvPolynomial.expand d p) := by
    refine ⟨f, MvPolynomial.funext_set (fun _ => Set.Ioi 0)
      (fun _ => Set.Ioi_infinite (0 : ℝ)) (fun x hx => ?_)⟩
    have pos (i : σ) : 0 < x i := hx i (Set.mem_univ _)
    simp only [map_sum, map_pow, map_mul, eval_f x pos, mul_pow, ← mul_sum, eval_expand]
    exact congrArg (fun y => (eval x m)^2 * y) (h (fun i => x i ^ d)
      (fun i => pow_pos (pos i) _))
  obtain ⟨g, hg⟩ := remove_monomial univ N _ hs
  refine ⟨d, hd, g, fun x => ?_⟩
  simpa only [map_sum, map_pow, eval_expand] using! congrArg (eval x) hg

end Minlp.Fan
